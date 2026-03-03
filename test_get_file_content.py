from functions.get_file_content import get_file_content

test = get_file_content("calculator", "lorem.txt")
if len(test) >= 10000 and "truncated" in test:
    print("Success!!!")
else:
    print("Failure")

print(f"{get_file_content("calculator", "main.py")}\n{get_file_content("calculator", "pkg/calculator.py")}\n{get_file_content("calculator", "/bin/cat")}\n{get_file_content("calculator", "pkg/does_not_exist.py")}")