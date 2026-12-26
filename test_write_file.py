from pathlib import Path
from functions.write_file import write_file

if __name__ == "__main__":
    lorem = Path("calculator/lorem.txt")
    original = lorem.read_bytes()
    try:
        print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
        print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
        print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))
    finally:
        lorem.write_bytes(original)
