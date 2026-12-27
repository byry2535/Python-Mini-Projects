def add(num1, num2):
    return num1 + num2

def sub(num1, num2):
    return num1 - num2

def prod(num1, num2):
    return num1 * num2

def div(num1, num2):
    if num2 == 0:
        return "Cannot divide by zero."

    return num1 / num2

def exp(num1, num2):
    return num1 ** num2

def floor_div(num1, num2):
    if num2 == 0:
        return "Cannot divide by zero."

    return num1 // num2

def mod(num1, num2):
    if num2 == 0:
        return "Cannot divide by zero."

    return num1 % num2

def main():
    while True:
        try:
            num1, op, num2 = input("Enter an expression (ex. 1 + 1): ").split()
            num1 = float(num1)
            num2 = float(num2)
        except ValueError:
            print("Invalid input. Use the format: number operator number")
            continue

        if op == "+":
            print(f"Sum: {add(num1, num2):g}")
        elif op == "-":
            print(f"Difference: {sub(num1, num2):g}")
        elif op == "*":
            print(f"Product: {prod(num1, num2):g}")
        elif op == "/":
            print(f"Quotient: {div(num1, num2):g}")
        elif op == "**":
            print(f"Exponent: {exp(num1, num2):g}")
        elif op == "//":
            print(f"Floor Quotient: {floor_div(num1, num2):g}")
        elif op == "%":
            print(f"Remainder: {mod(num1, num2):g}")
        elif op.lower() == "q":
            break
        else:
            print("Invalid operator. Use +, -, *, /, //, %, or **")

if __name__ == "__main__":
    main()