from functions.get_file_content import get_file_content

# res1 = get_file_content("calculator", "lorem.txt")
# print(f"Result for 'lorem.txt':\n{res1}")

res2 = get_file_content("calculator", "main.py")
print(f"Result for 'main.py':\n{res2}")

res3 = get_file_content("calculator", "pkg/calculator.py")
print(f"\nResult for 'pkg/calculator.py':\n{res3}")

res4 = get_file_content("calculator", "/bin/cat")
print(f"\nResult for '/bin/cat':\n{res4}")

res5 = get_file_content("calculator", "pkg/does_not_exist.py")
print(f"\nResult for 'pkg/does_not_exist.py':\n{res5}")