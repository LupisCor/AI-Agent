import os.path
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    abs_working_directory = os.path.abspath(working_directory)
    full_path = os.path.abspath(os.path.join(working_directory, file_path))
    if not os.path.commonpath([abs_working_directory, full_path]) == abs_working_directory:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(full_path):
        return f'Error: "{file_path}" does not exist or is not a regular file'
    if not full_path.endswith('.py'):
        return f'Error: "{file_path}" is not a Python file'
    
    try:
        command = ["python", full_path]
        if args:
            command.extend(args)

        runProcess = subprocess.run(command, 
                                    cwd=abs_working_directory, 
                                    capture_output=True, 
                                    timeout=30, 
                                    text=True)

        output = []

        if not runProcess.returncode == 0:
            output.append(f'Process exited with code {runProcess.returncode}')
        if not runProcess.stdout and not runProcess.stderr:
            output.append('No output produced')
        else:
            output.append(f'STDOUT: {runProcess.stdout}')
            output.append(f'STDERR: {runProcess.stderr}')
        return "\n".join(output)
    except Exception as e:
        return f"Error: executing Python file: {e}"
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description=f"Executes a specified Python file within the working directory and returns its output",
    parameters=types.Schema(
        required=["file_path"],
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to runable python file, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                ),
                description="Optional list arguments to pass to python script",
            ),
        },
    ),
)