"""Groq API provider implementation."""

import json
import os

from groq import AsyncGroq

from .base import (
    Provider,
    ProviderError,
    ProviderResponse,
    TextBlock,
    ToolUseBlock,
)


def _normalize_messages(messages: list[dict]) -> list[dict]:
    """Convert Anthropic-format messages to OpenAI/Groq format."""
    result = []
    for msg in messages:
        role = msg["role"]
        content = msg["content"]

        if role == "assistant":
            if isinstance(content, str):
                result.append(msg)
                continue

            text_parts = []
            tool_calls = []
            for block in content:
                if block["type"] == "text":
                    text_parts.append(block["text"])
                elif block["type"] == "tool_use":
                    tool_calls.append({
                        "id": block["id"],
                        "type": "function",
                        "function": {
                            "name": block["name"],
                            "arguments": json.dumps(block["input"]),
                        },
                    })

            new_msg = {"role": "assistant"}
            combined = "\n".join(text_parts)
            if combined:
                new_msg["content"] = combined
            if tool_calls:
                new_msg["tool_calls"] = tool_calls
            result.append(new_msg)

        elif role == "user" and isinstance(content, list) and content and content[0].get("type") == "tool_result":
            for block in content:
                result.append({
                    "role": "tool",
                    "tool_call_id": block["tool_use_id"],
                    "content": block["content"],
                })

        else:
            result.append(msg)

    return result


class GroqProvider(Provider):
    """Groq API implementation using the OpenAI-compatible SDK."""

    def __init__(
        self,
        model: str = "llama-3.3-70b-versatile",
        max_tokens: int = 4096,
        api_key: str | None = None,
    ) -> None:
        self.model = model
        self.max_tokens = max_tokens
        self.client = AsyncGroq(api_key=api_key or os.getenv("GROQ_API_KEY"))

    async def send(
        self,
        messages: list[dict],
        tools: list[dict],
        system_prompt: str,
    ) -> ProviderResponse:
        """Send messages to Groq API and return normalized response."""
        try:
            groq_messages = [{"role": "system", "content": system_prompt}]
            groq_messages.extend(_normalize_messages(messages))

            kwargs: dict = {
                "model": self.model,
                "max_tokens": self.max_tokens,
                "messages": groq_messages,
            }

            if tools:
                kwargs["tools"] = [
                    {
                        "type": "function",
                        "function": {
                            "name": t["name"],
                            "description": t.get("description", ""),
                            "parameters": t["input_schema"],
                        },
                    }
                    for t in tools
                ]
                kwargs["tool_choice"] = "auto"

            response = await self.client.chat.completions.create(**kwargs)

        except Exception as e:
            raise ProviderError(str(e)) from e

        choice = response.choices[0]
        msg = choice.message

        content: list[TextBlock | ToolUseBlock] = []

        if msg.content:
            content.append(TextBlock(text=msg.content))

        if msg.tool_calls:
            for tc in msg.tool_calls:
                args = json.loads(tc.function.arguments)
                content.append(
                    ToolUseBlock(
                        id=tc.id,
                        name=tc.function.name,
                        input=args,
                    )
                )

        return ProviderResponse(thinking=None, content=content)
