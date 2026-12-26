import json


def format_json_output(expression: str, result: float, indent: int = 2) -> str:
    number = int(result) if result.is_integer() else result
    return json.dumps({"expression": expression, "result": number}, indent=indent)
