import os
from config import MAX_CHARACTERS
from google.genai import types

def get_file_content(working_directory: str, file_path: str) -> str:
    abs_working = os.path.abspath(working_directory)
    abs_target = os.path.normpath(os.path.join(abs_working, file_path))

    if not os.path.isfile(abs_target):
        return f'Error: File not found or is not a regular file: "{file_path}"'

    if os.path.commonpath([abs_working, abs_target]) != abs_working: 
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    
    try:
        with open(abs_target, "r") as f:
            content = f.read(MAX_CHARACTERS)

            if f.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHARACTERS} characters]'
        
    except:
        return f'Error: opening and reading the file'

    return content


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the file and returns whatever's written in there in characters",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to read content from, relative to the working directory (default is the working directory itself)",
            ),
        },
        required=["file_path"]
    ),
)