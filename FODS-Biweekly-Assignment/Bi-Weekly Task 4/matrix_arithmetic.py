'''
Program: matrix_arithmetic.py
Description: Prompts the user to input two 2x2 matrices, then performs
matrix addition, subtraction, and multiplication using NumPy.
Exception handling validates that the entered matrices are compatible
(correct dimensions and valid numeric entries) before any operation
is carried out.
'''

import numpy as np


def input_matrix(matrix_name):
    """Prompts the user to enter a 2x2 matrix, row by row."""

    print(f"\nEnter {matrix_name} (2x2). Enter each row as two numbers "
          f"separated by a space.")
    rows = []

    for i in range(2):
        while True:
            row_input = input(f"  Row {i + 1}: ").strip().split()
            try:
                if len(row_input) != 2:
                    raise ValueError("Each row must contain exactly 2 numbers.")
                row = [float(value) for value in row_input]
                rows.append(row)
                break
            except ValueError as error:
                print(f"  Invalid row ({error}). Please try again.")

    return np.array(rows)


def perform_matrix_operations():
    """Collects two 2x2 matrices and performs addition, subtraction,
    and multiplication, with exception handling for dimension errors."""

    matrix_a = input_matrix("Matrix A")
    matrix_b = input_matrix("Matrix B")

    try:
    
        if matrix_a.shape != (2, 2) or matrix_b.shape != (2, 2):
            raise ValueError("Both matrices must be 2x2 for these operations.")

        addition = matrix_a + matrix_b
        subtraction = matrix_a - matrix_b
        multiplication = np.dot(matrix_a, matrix_b)

        print(f"\nMatrix A:\n{matrix_a}")
        print(f"\nMatrix B:\n{matrix_b}")
        print(f"\nAddition (A + B):\n{addition}")
        print(f"\nSubtraction (A - B):\n{subtraction}")
        print(f"\nMultiplication (A x B):\n{multiplication}")

    except ValueError as error:
        print(f"Error: {error}")
    except Exception as error:
        print(f"An unexpected error occurred: {error}")


if __name__ == "__main__":
    perform_matrix_operations()
