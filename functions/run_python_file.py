import os 
import subprocess

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:

    abs_working = os.path.abspath(working_directory)
    abs_target = os.path.normpath(os.path.join(abs_working, file_path))
    valid_dir = os.path.commonpath([abs_working, abs_target]) == abs_working

    if not valid_dir:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(abs_target):
        return f'Error: "{file_path}" does not exist or is not a regular file'

    if abs_target[-2:] != 'py':
        return f'Error: "{file_path}" is not a Python file'

    command = ["python", abs_target]

    if args is not None:
        command.extend(args)
    try:
        process = subprocess.run(command, capture_output=True, text=True, timeout=30)
    except Exception as e:
        return f"Error: exectuting Python file: {e}"


    if process.returncode != 0:
        return f"Process exited with code {process.returncode}"
    elif len(process.stdout) == 0 and len(process.stderr) == 0:
        return "No output produced"
    else:
        return f"STDOUT: {process.stdout}" + f"STDERR: {process.stderr}"