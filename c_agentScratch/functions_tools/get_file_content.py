import os
from google.genai import types
MAX_CHARS=10000

def get_file_content(working_directory,file_path):
    abs_working_dir=os.path.abspath(working_directory)
    abs_file_path=os.path.abspath(os.path.join(abs_working_dir,file_path))
    if not abs_file_path.startswith(abs_working_dir):
        return f"Error: {file_path} is not in working dir"
    if not os.path.isfile(abs_file_path):
        return f"Error {file_path} is not a file"
    file_content_string=""
    try:
        with open(abs_file_path,"r") as f:
            file_content_string=f.read(MAX_CHARS)
            if len(file_content_string)>=MAX_CHARS:
                file_content_string+=(
                    f"...File {file_path} truncated at 10000 characters"
                )
                
        return file_content_string
    except Exception as e:
        return "Exception reading file: {e}"

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description=(
        "Reads the contents of a file relative to the working directory. "
        "Returns up to 10000 characters of the file content."
    ),
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description=(
                    "Path to the file to read, relative to the working directory."
                ),
            ),
        },
        required=["file_path"],
    ),
)