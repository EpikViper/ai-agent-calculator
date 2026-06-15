import os
from config import MAX_CHARACTERS
from google.genai import types

def get_files_info(working_directory: str, directory: str = ".") -> str:

    try:
        working_dir = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir, directory))
        valid_target_dir = os.path.commonpath([working_dir, target_dir]) == working_dir
    except:
        return f"Error: standard library isn't working as expected"
    
    if not os.path.isdir(target_dir):
        return f'Error: "{directory}" is not a directory'

    if valid_target_dir is False: 
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    else:
        files: list[str] = []
        try:
            dir_files = os.listdir(target_dir)
        except:
            return f"Error: os.listdir isn't working as expected"
            
        for item in dir_files:
            name = item
            try:
                abs_path = os.path.join(target_dir, item)
                size = os.path.getsize(abs_path)
            except:
                return f"Error: getsize isn't working as expected"

            try:    
                is_dir = os.path.isdir(abs_path)
            except:
                return f"Error: getsize isn't working as expected"

            files.append(f"- {name}: file_size={size}, is_dir={is_dir}")
            
        return "\n".join(files)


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
