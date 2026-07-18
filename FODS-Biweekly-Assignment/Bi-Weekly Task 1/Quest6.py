def fibonacci_sequence():
    n = int(input("Enter number of Fibonacci terms to generate: "))
 
    if n <= 0:
        print("Please enter a positive number of terms.")
        return
 
    sequence = []
    a, b = 0, 1
    for _ in range(n):
        sequence.append(a)
        a, b = b, a + b
 
    print(f"\nFibonacci Sequence ({n} terms): {sequence}")
    print(f"Sum of sequence: {sum(sequence)}")
 