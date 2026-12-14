"""Interactive command-line calculator."""
from calculator import calculate

MENU = """
=== BASIC PYTHON CALCULATOR ===
+   Addition
-   Subtraction
*   Multiplication
/   Division
%   Modulus
**  Exponentiation
q   Quit
"""


def main():
    print(MENU)
    while True:
        operator = input("Choose operation (+, -, *, /, %, **, q): ").strip()
        if operator.lower() == "q":
            print("Thank you for using the calculator!")
            break
        if operator not in {"+", "-", "*", "/", "%", "**"}:
            print("Invalid operation. Try again.\n")
            continue
        try:
            a = float(input("First number: "))
            b = float(input("Second number: "))
            print(f"Result: {calculate(a, operator, b):g}\n")
        except ValueError as error:
            print(f"Input error: {error}\n")
        except ZeroDivisionError as error:
            print(f"Math error: {error}\n")


if __name__ == "__main__":
    main()
