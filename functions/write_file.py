from .schema import tool, file_path
from .paths import checked


def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        path = checked(working_directory, file_path, "write to")
        if path.is_dir():
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as error:
        return f"Error: {error}"


schema_write_file = tool(
    "write_file", 'Create or replace a file with its full new contents.',
    {'file_path': file_path, 'content': {'type':'string'}}, ['file_path','content']
)
