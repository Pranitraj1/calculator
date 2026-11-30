# Command-Line Calculator

A beginner-friendly Python command-line calculator for Task 4.

## Features

- Addition (`+`)
- Subtraction (`-`)
- Multiplication (`*`)
- Division (`/`)
- Exponentiation (`**`)
- Menu-driven command-line interface
- Repeats until the user chooses Exit
- Handles invalid menu choices and non-numeric input
- Prevents division by zero

## Requirements

- Python 3 installed on your computer
- VS Code (recommended, but optional)

No external Python libraries are required.

## Run in VS Code

1. Extract the downloaded ZIP file.
2. Open the `command_line_calculator` folder in VS Code.
3. Open **Terminal > New Terminal**.
4. Run:

   ```bash
   python main.py
   ```

   If that command does not work on Windows, try:

   ```bash
   py main.py
   ```

## How to use

1. Select an operation by entering a number from 1 to 5.
2. Enter the first number.
3. Enter the second number.
4. Read the result.
5. Choose another operation or enter `6` to exit.

## Example

```text
========================================
       COMMAND-LINE CALCULATOR
========================================

Choose an operation:
1. Addition       (+)
2. Subtraction    (-)
3. Multiplication (*)
4. Division       (/)
5. Exponentiation (**)
6. Exit

Enter your choice (1-6): 1
Enter the first number: 10
Enter the second number: 5

Addition completed successfully.
Result: 15
```

## Project structure

```text
command_line_calculator/
|-- main.py
|-- README.md
```

## Concepts used

- Python functions
- `input()` and `print()`
- `if` conditions
- `while` loop
- Dictionary
- Exception handling (`try`, `except`)
- Basic arithmetic operators
