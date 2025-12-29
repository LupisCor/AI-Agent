import os
from google.genai import types

def write_file(working_directory, file_path, content):
    abs_working_directory = os.path.abspath(working_directory)
    full_path = os.path.abspath(os.path.join(working_directory, file_path))
    if not os.path.commonpath([abs_working_directory, full_path]) == abs_working_directory:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    if os.path.isdir(full_path):
        return f'Error: Cannot write to "{file_path}" as it is a directory'
    
    try:
        os.makedirs(abs_working_directory, exist_ok=True)
        with open(full_path, "w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error writing files: {e}"

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description=f"Write content to designated file (overwrites previous content)",
    parameters=types.Schema(
        required=["file_path", "content"],
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to editable file, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to be writted to designated file",
            ),
        },
    ),
)