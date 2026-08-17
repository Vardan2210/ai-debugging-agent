import os
from .common_funcs import get_paths, is_permitted
from configs.config import MAX_CHARS



def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        working_dir_abs, target_path = get_paths(working_directory, file_path)
        if not is_permitted(working_dir_abs, target_path):
             raise ValueError(f'Cannot read "{file_path}" as it is outside the permitted working directory')
        if not os.path.isfile(target_path):
                raise ValueError(f'File not found or is not a regular file: "{file_path}" ')

        with open(target_path ,'r') as f:
            content = f.read(MAX_CHARS)
            if f.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        return content
        

    except Exception as e:
        return f'Error: {e}'