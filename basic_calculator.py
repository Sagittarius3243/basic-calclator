def basic_calculator():
    try:
        num1 = 10
        num2 = 5
        operation = "+"

        if operation == "+":
            result = num1 + num2
            print(f"{num1} + {num2} = {result}")

        elif operation == "-":
            result = num1 - num2
            print(f"{num1} - {num2} = {result}")

        elif operation == "*":
            result = num1 * num2
            print(f"{num1} * {num2} = {result}")

        elif operation == "/":
            if num2 == 0:
                print("Error: Division by zero is not allowed.")
            else:
                result = num1 / num2
                print(f"{num1} / {num2} = {result}")

        else:
            print("Invalid operation. Please enter one of +, -, *, / (e.g., '+').")

    except ValueError:
        print("Invalid input. Please enter numeric values.")


if __name__ == "__main__":
    basic_calculator()