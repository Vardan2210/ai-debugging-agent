import os

def get_paths(working_directory: str, target: str = ".") -> tuple[str,str]:
    working_dir_abs = os.path.abspath(working_directory)
    target_path = os.path.normpath(os.path.join(working_dir_abs, target))
    return working_dir_abs, target_path

def is_permitted(working_dir_abs: str, target: str) -> bool:
    if not os.path.commonpath([working_dir_abs, target]) == working_dir_abs:
        return False
    return True

