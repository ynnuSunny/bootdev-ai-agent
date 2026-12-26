from functions.run_python_file import run_python_file

if __name__ == "__main__":
    print(run_python_file("calculator", "main.py"))
    print(run_python_file("calculator", "main.py", ["3 + 5"]))
    for path in ("tests.py", "../main.py", "nonexistent.py", "lorem.txt"):
        print(run_python_file("calculator", path))
