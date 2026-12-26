import sys
from pkg.calculator import Calculator
from pkg.render import format_json_output


def main() -> None:
    if len(sys.argv) < 2:
        print('Calculator App\nUsage: python main.py "<expression>"\nExample: python main.py "3 + 5"')
        return
    expression = " ".join(sys.argv[1:])
    try:
        result = Calculator().evaluate(expression)
        if result is None:
            print("Error: Expression is empty or contains only whitespace.")
        else:
            print(format_json_output(expression, result))
    except (ValueError, ArithmeticError) as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
