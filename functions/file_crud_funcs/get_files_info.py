import os
from .common_funcs import get_paths, is_permitted

def validate_paths(working_dir_abs: str, target_dir: str, directory: str | None) -> str:
    if not is_permitted(working_dir_abs, target_dir):
        raise ValueError(f'Cannot list "{directory}" as it is outside the permitted working directory')
    if not os.path.isdir(target_dir):
        raise ValueError(f'"{directory}" is not a directory')

    return f'Success: "{directory}" is within the working directory'

def item_info(target_dir: str, dir_item: str) -> str:
    target_dir, target_dir_item = get_paths(target_dir, dir_item)
    return f'- {dir_item}: file_size={os.path.getsize(target_dir_item)} bytes, is_dir={os.path.isdir(target_dir_item)}'

def get_items_info(target_dir: str) -> str:
    lines = [item_info(target_dir, item) for item in os.listdir(target_dir)]
    return '\n'.join(lines)

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        working_dir_abs, target_dir = get_paths(working_directory, directory)
        validate_paths(working_dir_abs, target_dir, directory)
        return get_items_info(target_dir)

    except Exception as e:
        return f'Error: {e}'