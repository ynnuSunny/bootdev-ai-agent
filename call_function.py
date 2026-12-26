import json
from pathlib import Path
from functions.get_files_info import get_files_info, schema_get_files_info
from functions.get_file_content import get_file_content, schema_get_file_content
from functions.write_file import write_file, schema_write_file
from functions.run_python_file import run_python_file, schema_run_python_file

WORKSPACE = Path(__file__).resolve().parent / "calculator"
available_functions = [schema_get_files_info, schema_get_file_content,
                       schema_write_file, schema_run_python_file]
function_map = {f.__name__: f for f in (get_files_info, get_file_content, write_file, run_python_file)}


def call_function(tool_call, verbose: bool = False) -> dict:
    name = tool_call.function.name
    try:
        args = json.loads(tool_call.function.arguments or "{}")
        if not isinstance(args, dict) or "working_directory" in args:
            raise ValueError("Invalid tool arguments")
        print(f" - Calling function: {name}" + (f"({args})" if verbose else ""))
        if name not in function_map:
            result = f"Error: Unknown function: {name}"
        elif name == "write_file" and args.get("file_path") not in {"README.md", "main.txt", "pkg/calculator.py"}:
            result = "Error: This path is not on the demo write list."
        else:
            result = function_map[name](str(WORKSPACE), **args)
    except (TypeError, ValueError) as error:
        result = f"Error: {error}"
    return {"role": "tool", "tool_call_id": tool_call.id, "content": result or "(empty)"}
