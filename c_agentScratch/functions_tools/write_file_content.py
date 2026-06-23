import os

def write_file_content(working_directory, file_path, content):
    abs_working_dir = os.path.abspath(working_directory)

    abs_file_path = os.path.abspath(
        os.path.join(abs_working_dir, file_path)
    )

    if os.path.commonpath([abs_working_dir, abs_file_path]) != abs_working_dir:
        return f"Error: {file_path} is not in working directory"

    parent_dir = os.path.dirname(abs_file_path)

    try:
        os.makedirs(parent_dir, exist_ok=True)

        with open(abs_file_path, "w", encoding="utf-8") as f:
            f.write(content)

        return (
            f"Successfully wrote to {file_path} "
            f"({len(content)} characters)"
        )

    except Exception as e:
        return f"Failed to write file: {file_path}, {e}"


from google.genai import types

schema_write_file_content = types.FunctionDeclaration(
    name="write_file_content",
    description=(
        "Creates or overwrites a file relative to the working "
        "directory with the provided content."
    ),
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description=(
                    "Path to the file to create or overwrite, "
                    "relative to the working directory."
                ),
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description=(
                    "The content to write into the file."
                ),
            ),
        },
        required=["file_path", "content"],
    ),
)