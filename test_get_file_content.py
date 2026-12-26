from pathlib import Path
from tempfile import TemporaryDirectory
from functions.get_file_content import get_file_content

if __name__ == "__main__":
    with TemporaryDirectory() as root:
        Path(root, "lorem.txt").write_text("Lorem ipsum " * 2000)
        result = get_file_content(root, "lorem.txt")
    print(f"lorem.txt truncated: {'truncated' in result}")
    for path in ("main.py", "pkg/calculator.py", "/bin/cat", "pkg/does_not_exist.py"):
        print(get_file_content("calculator", path))
