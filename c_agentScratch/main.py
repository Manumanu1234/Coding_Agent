from config import BaseConfig
from google import genai
from google.genai import types
from functions_tools.get_file_info import schema_get_files_info
from functions_tools.get_file_content import schema_get_file_content
from functions_tools.write_file_content import schema_write_file_content
from functions_tools.run_python_file import schema_run_python_file
from call_function import call_function
import sys
setttings=BaseConfig()


def main():
    print("Hello from backend!")
    client=genai.Client(api_key=setttings.GEMINI_KEY)
    print("Args: ",sys.argv)
    if len(sys.argv)<2:
        raise IndexError("Index out of boud")
        return
    user_content=sys.argv[1]
    available_functions = types.Tool(
        function_declarations=[      
        schema_get_files_info,
        schema_get_file_content,
        schema_write_file_content,
        schema_run_python_file
        ]
    )
    system_prompt = """
    You are a helpful AI coding agent.

    When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

    - List files and directories

    All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
    """
    config=types.GenerateContentConfig(tools=[available_functions],system_instruction=system_prompt)
    
    messages = [
        types.Content(
            role="user",
            parts=[types.Part(text=user_content)]
        )
    ]

    for _ in range(10): 

        res = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=config
        )
        if res.function_calls:
            messages.append(res.candidates[0].content)

            for function_call_part in res.function_calls:
                print(
                    f"Calling Function: "
                    f"{function_call_part.name}"
                    f"({function_call_part.args})"
                )

                tool_response = call_function(
                    function_call_part,
                    verbose=False
                )
                messages.append(tool_response)
        else:
            print("\nFinal Response:")
            print(res.text)
            break

if __name__ == "__main__":
    main()
    # from functions_tools.get_file_info import get_files_info
    # from functions_tools.get_file_content import get_file_content
    # # result=get_files_info("calculator")
    # # print(result)
    # # result2=get_file_content("calculator","lorem.txt")
    # # print(result2)
    # # from functions_tools.write_file_content import write_file_content
    # # write_file_content("calculator","lorem.txt","wait, this isn't lorem ipsum")
    # from functions_tools.run_python_file import run_python_file
    # print(run_python_file("calculator","main.py"))