from typing import Union

def add(x: float, y: float) -> float:
    return x + y

def subtract(x: float, y: float) -> float:
    return x - y

def multiply(x: float, y: float) -> float:
    return x * y

def divide(x: float, y: float) -> float:
    """Divides the first number by the second number."""
    if y == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return x / y

def calculator():
    print("Simple Calculator")

    operations = {
        '1': (add, '+'),
        '2': (subtract, '-'),
        '3': (multiply, '*'),
        '4': (divide, '/'),
    }

    print("Select operation:")
    for key, (_, symbol) in operations.items():
        print(f"{key}. {symbol}")

    choice = input("Enter choice (1/2/3/4): ")

    if choice in operations:
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            
            operation_func, symbol = operations[choice]
            result = operation_func(num1, num2)
            print(f"{num1} {symbol} {num2} = {result}")

        except ValueError:
            print("Invalid input. Please enter numeric values.")
        except ZeroDivisionError as e:
            print(f"Error: {e}")
    else:
        print("Invalid choice. Please select from 1 to 4.")

if __name__ == "__main__":
    calculator()