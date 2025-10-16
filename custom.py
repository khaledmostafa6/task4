def calculator(a, b, operation: str):
    op = operation.lower()
    if op == "add":
        return a + b
    elif op == "subtract":
        return a - b
    elif op == "multiply":
        return a * b
    elif op == "divide":
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return a / b
    else:
        raise ValueError(f"Unknown operation: {operation}")


print(calculator(5, 3, "add"))       # 8
print(calculator(5, 3, "subtract"))  # 2
print(calculator(5, 3, "multiply"))  # 15
print(calculator(5, 2, "divide"))    # 2.5


try:
    calculator(5, 0, "divide")
except ZeroDivisionError as e:
    print("Error:", e)