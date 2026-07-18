def arithmetic_operations(a=None, b=None):
    """Accepts two numbers and displays addition, subtraction, and
    multiplication results."""
    if a is None or b is None:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
 
    addition = a + b
    subtraction = a - b
    multiplication = a * b
 
    print(f"\n{a} + {b} = {addition}")
    print(f"{a} - {b} = {subtraction}")
    print(f"{a} * {b} = {multiplication}")
 
    return addition, subtraction, multiplication
 