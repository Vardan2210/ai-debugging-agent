import os
from .common_funcs import get_paths, is_permitted


def write_file(working_directory: str, file_path: str, content: str) -> str:
    try : 
       working_dir_abs, target_path = get_paths(working_directory, file_path) 
       if not is_permitted(working_dir_abs, target_path):
           raise ValueError(f'Cannot write to "{file_path}" as it is outside the permitted working directory')
       
       if os.path.isdir(target_path):
           raise ValueError(f'Cannot write to "{file_path}" as it is a directory')

       arg = '/'.join(target_path.split('/')[:-1])
       os.makedirs(arg, exist_ok=True)  

       with open(target_path, 'w') as f:
           f.write(content)

       return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
       
    except Exception as e:
        return f'Error: {e}'