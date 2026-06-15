import os
from google.genai import types

def write_file(working_directory: str, file_path: str, content: str) -> str:
    abs_working = os.path.abspath(working_directory)
    abs_target = os.path.normpath(os.path.join(abs_working, file_path))

    # if not os.path.isfile(abs_target):
    #     return f'Error: File not found or is not a regular file: "{file_path}"'

    if os.path.commonpath([abs_working, abs_target]) != abs_working: 
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    if os.path.isdir(file_path):
        return f'Error: Cannot write to "{file_path}" as it is a directory'

    try:
        os.makedirs(os.path.dirname(abs_target), exist_ok=True)
    except:
        pass

    try:
        with open(abs_target, "w") as f:
            f.write(content)
    except:
        return f'Error: opening the file'

    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes to the file that you specify, while deleting what was there before",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to write to, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The actual content that should be written to the specified file",
            ),
        },
        required=["file_path"]
    ),
)