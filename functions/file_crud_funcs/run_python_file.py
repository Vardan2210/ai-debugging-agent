import os
import subprocess
from .common_funcs import get_paths,is_permitted
def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:

    try:

        working_dir_abs, target_path = get_paths(working_directory, file_path)
        if not is_permitted(working_dir_abs, target_path):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if target_path.split('/')[-1].split('.')[-1] != 'py':
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_path]
        if args:
            command.extend(args)
        result = subprocess.run(
            command,
            cwd=working_directory,
            capture_output=True,
            text=True,
            timeout=30
        )

        output_string =""
        if result.returncode != 0:
            output_string += f'Process exited with code {result.returncode}\n'
        if not result.stderr and not result.stdout:
            output_string += f'No output produced\n'

        output_string += f'STDOUT: {result.stdout}\n'
        output_string += f'STDERR: {result.stderr}\n'

        return output_string

    except Exception as e:
        return f'Error: executing Python file: {e}'

