# 1. Get user inputs
num1 = int(input("Enter first number: "))
op = input("Enter operator (+, -, *, /): ").strip()
num2 = int(input("Enter second number: "))

result = None

# 2. Perform calculation based on the operator
if op == "+":
    result = num1 + num2
elif op == "-":
    result = num1 - num2
elif op == "*":
    result = num1 * num2
elif op == "/":
    if num2 != 0:
        result = num1 / num2
    else:
        result = "Error: Cannot divide by zero."
else:
    result = "Error: Invalid operator."

# 3. Print the final result
print("\n--- Result ---")
if isinstance(result, str):
    print(result)  # Prints the error message if something went wrong
else:
    print(f"{num1} {op} {num2} = {result}")