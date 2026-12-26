from .schema import tool, file_path
from config import MAX_CHARS
from .paths import checked


def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        path = checked(working_directory, file_path, "read")
        if not path.is_file():
            return f'Error: File not found or is not a regular file: "{file_path}"'
        with path.open(encoding="utf-8") as file:
            content = file.read(MAX_CHARS)
            if file.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            return content
    except Exception as error:
        return f"Error: {error}"


schema_get_file_content = tool(
    "get_file_content", 'Read a text file.', {'file_path': file_path}, ['file_path']
)
