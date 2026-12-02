def calculator():
    print("Simple Python Calculator")
    print("Operations: + (add), - (subtract), * (multiply), / (divide)")
    print("Type 'q' at any prompt to quit.\n")

    while True:
        op = input("Enter operation (+, -, *, /) or 'q' to quit: ").strip()
        if op.lower() == 'q':
            print("Goodbye!")
            break

        if op not in ('+', '-', '*', '/'):
            print("Invalid operator. Please choose +, -, *, or /.\n")
            continue

        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input. Please enter valid numbers.\n")
            continue

        if op == '+':
            result = num1 + num2
        elif op == '-':
            result = num1 - num2
        elif op == '*':
            result = num1 * num2
        elif op == '/':
            if num2 == 0:
                print("Error: Cannot divide by zero.\n")
                continue
            result = num1 / num2

        print(f"Result: {num1} {op} {num2} = {result}\n")

if __name__ == "__main__":
    calculator()