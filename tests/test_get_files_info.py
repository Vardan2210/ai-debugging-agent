from functions import get_files_info 

tests = [
    ("calculator", ".", f'Success: "." is within the working directory'),
    ("calculator", "pkg", f'Error: "main.py" is not a directory'),
    ("calculator", "/bin", f'Error: Cannot list "/bin" as it is outside the permitted working directory'),
    ("calculator", "../", f'Error: Cannot list "../" as it is outside the permitted working directory'),
]


for test in tests:

    print(get_files_info(test[0], test[1]))
    print('\n')
    
