import os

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