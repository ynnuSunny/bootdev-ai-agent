from .schema import tool, file_path
import os
import subprocess
from pathlib import Path
from .paths import checked


def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    """Run in a read-only Bubblewrap environment without network or API credentials."""
    try:
        path = checked(working_directory, file_path, "execute")
        if not path.is_file():
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if path.suffix != ".py":
            return f'Error: "{file_path}" is not a Python file'
        root = Path(working_directory).resolve()
        command = [
            "/usr/bin/bwrap", "--unshare-all", "--die-with-parent", "--new-session",
            "--ro-bind", "/usr", "/usr", "--symlink", "usr/lib", "/lib",
            "--symlink", "usr/lib64", "/lib64", "--proc", "/proc", "--dev", "/dev",
            "--tmpfs", "/tmp", "--ro-bind", str(root), "/app", "--chdir", "/app",
            "/usr/bin/python3", "-B", "/app/" + str(path.relative_to(root)), *(args or []),
        ]
        result = subprocess.run(
            command, cwd=working_directory,
            timeout=30, capture_output=True, text=True, stdin=subprocess.DEVNULL,
            env={"PATH": os.defpath, "PYTHONDONTWRITEBYTECODE": "1"},
        )
        lines = []
        if result.returncode:
            lines.append(f"Process exited with code {result.returncode}")
        if result.stdout:
            lines.append("STDOUT:\n" + result.stdout)
        if result.stderr:
            lines.append("STDERR:\n" + result.stderr)
        if not result.stdout and not result.stderr:
            lines.append("No output produced")
        return "\n".join(lines)
    except Exception as error:
        return f"Error: {error}"


schema_run_python_file = tool(
    "run_python_file", 'Run a Python file with optional string arguments.',
    {'file_path': file_path, 'args': {'type':'array','items':{'type':'string'}}}, ['file_path']
)
