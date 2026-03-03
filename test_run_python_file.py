from functions.run_python_file import run_python_file

print(f"{run_python_file("calculator", "main.py")}\n{run_python_file("calculator", "main.py", ["3 + 5"])}\n{run_python_file("calculator", "tests.py")}\n{run_python_file("calculator", "../main.py")}\n{run_python_file("calculator", "nonexistent.py")}\n{run_python_file("calculator", "lorem.txt")}")