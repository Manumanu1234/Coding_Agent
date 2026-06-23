import os
import subprocess
from google.genai import types
def run_python_file(working_directory,file_path,args=[]):
    abs_working_dir=os.path.abspath(working_directory)
    abs_file_path=os.path.abspath(os.path.join(abs_working_dir,file_path))
    if not abs_file_path.startswith(abs_working_dir):
        return f"Error: {file_path} is not in working dir"
    if not os.path.isfile(abs_file_path):
        return f"Error {file_path} is not a file"
    
    if not file_path.endswith(".py"):
        return f"Error {file_path} is not a python file."
    try:
        final_args=["python",file_path]
        final_args.extend(args)
        output=subprocess.run(
            final_args,
            cwd=working_directory,
            timeout=30,
            capture_output=True
        )
        final_string=f"""
                STDOUT: {output.stdout}
                STDERR: {output.stderr}
            """
        if output.stdout=="" and output.stderr=="":
            final_string="No output procduced.\n"
        if output.returncode!=0:
            final_string+=f"process exited with code {output.returncode}"
        return final_string
    except Exception as e:
        return f"Error excecuting python file: {e}"
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description=(
        "Executes a Python file relative to the working directory "
        "and returns its stdout, stderr, and exit code."
    ),
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description=(
                    "Path to the Python file to execute, "
                    "relative to the working directory."
                ),
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING
                ),
                description=(
                    "Optional command-line arguments "
                    "to pass to the Python file."
                ),
            ),
        },
        required=["file_path"],
    ),
)