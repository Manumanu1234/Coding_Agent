import os
from google.genai import types

def get_files_info(working_directory, directory=None):
    abs_working_dir = os.path.abspath(working_directory)

    if directory is None:
        abs_directory = abs_working_dir
    else:
        abs_directory = os.path.abspath(
            os.path.join(working_directory, directory)
        )
    if not abs_directory.startswith(abs_working_dir):
        return f'Error: Cannot access "{directory}" outside working directory'

    if not os.path.isdir(abs_directory):
        return f'Error: "{directory}" is not a directory'

    final_response = ""

    for content in os.listdir(abs_directory):
        content_path = os.path.join(abs_directory, content)
        size = os.path.getsize(content_path)
        is_dir = os.path.isdir(content_path)

        final_response += (
            f"- {content}: file_size={size} bytes, is_dir={is_dir}\n"
        )

    return final_response



schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)