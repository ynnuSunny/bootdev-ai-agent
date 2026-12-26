from .schema import tool
from .paths import checked


def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        path = checked(working_directory, directory, "list")
        if not path.is_dir():
            return f'Error: "{directory}" is not a directory'
        return "\n".join(
            f"- {item.name}: file_size={item.stat().st_size} bytes, is_dir={item.is_dir()}"
            for item in sorted(path.iterdir()) if not item.is_symlink()
        )
    except Exception as error:
        return f"Error: {error}"


schema_get_files_info = tool(
    "get_files_info", 'List files in a directory with sizes and types. Use . for the root.',
    {'directory': {'type': 'string', 'description': 'Relative directory, e.g. . or pkg'}}
)
