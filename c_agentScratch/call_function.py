from functions_tools.get_file_info import get_files_info
from functions_tools.get_file_content import get_file_content
from functions_tools.write_file_content import write_file_content
from functions_tools.run_python_file import run_python_file

from google.genai import types

working_directory = "calculator"


def call_function(function_call_part, verbose=False):

    if verbose:
        print(
            f"Calling Function: "
            f"{function_call_part.name}"
            f"({function_call_part.args})"
        )
    else:
        print(f"- Calling Function: {function_call_part.name}")

    result = ""

    if function_call_part.name == "get_files_info":
        result = get_files_info(
            working_directory,
            **function_call_part.args
        )

    elif function_call_part.name == "get_file_content":
        result = get_file_content(
            working_directory,
            **function_call_part.args
        )

    elif function_call_part.name == "write_file_content":
        result = write_file_content(
            working_directory,
            **function_call_part.args
        )

    elif function_call_part.name == "run_python_file":
        result = run_python_file(
            working_directory,
            **function_call_part.args
        )

    else:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_call_part.name,
                    response={
                        "error": (
                            f"Unknown function: "
                            f"{function_call_part.name}"
                        )
                    },
                )
            ],
        )

    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_call_part.name,
                response={"result": result},
            )
        ],
    )