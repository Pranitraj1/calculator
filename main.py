"""
Command-Line Calculator
Supports addition, subtraction, multiplication, division, and exponentiation.
"""

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b


def power(a, b):
    return a ** b


def get_number(message):
    """Ask the user for a number and keep asking until valid input is entered."""
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Invalid input! Please enter a valid number.")


def display_result(result):
    """Display whole-number results without an unnecessary .0."""
    if isinstance(result, float) and result.is_integer():
        print("Result:", int(result))
    else:
        print("Result:", result)


def calculator():
    print("=" * 40)
    print("       COMMAND-LINE CALCULATOR")
    print("=" * 40)

    while True:
        print("\nChoose an operation:")
        print("1. Addition       (+)")
        print("2. Subtraction    (-)")
        print("3. Multiplication (*)")
        print("4. Division       (/)")
        print("5. Exponentiation (**)")
        print("6. Exit")

        choice = input("\nEnter your choice (1-6): ").strip()

        if choice == "6":
            print("\nThank you for using the calculator. Goodbye!")
            break

        operations = {
            "1": ("Addition", add),
            "2": ("Subtraction", subtract),
            "3": ("Multiplication", multiply),
            "4": ("Division", divide),
            "5": ("Exponentiation", power)
        }

        if choice not in operations:
            print("Invalid choice! Please select a number from 1 to 6.")
            continue

        operation_name, operation_function = operations[choice]

        first_number = get_number("Enter the first number: ")
        second_number = get_number("Enter the second number: ")

        try:
            result = operation_function(first_number, second_number)
            print("\n" + operation_name + " completed successfully.")
            display_result(result)
        except ZeroDivisionError as error:
            print("Error:", error)
        except OverflowError:
            print("Error: The result is too large to calculate.")
        except (ValueError, TypeError) as error:
            print("Error: Could not calculate the result.", error)


if __name__ == "__main__":
    calculator()
