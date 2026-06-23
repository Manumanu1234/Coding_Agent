"""Quick connectivity test for the Groq API."""
import asyncio
import os
from groq import AsyncGroq


async def main():
    client = AsyncGroq(api_key=os.getenv("GROQ_API_KEY"))
    response = await client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": "Say exactly: Hello, model works!"}],
        max_tokens=100,
    )
    print("Response:", response.choices[0].message.content)


if __name__ == "__main__":
    asyncio.run(main())
