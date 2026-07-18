'''
Program: random_integer_reshaping.py
Description: Generates a NumPy array of 16 random integers, sorts it
in ascending order, then reshapes it into a 4x4 matrix and an 8x2
matrix using the .reshape() method.
'''

import numpy as np


def reshape_random_array():
    """Creates, sorts, and reshapes a random 16-element integer array."""

    random_array = np.random.randint(1, 101, size=16)
    print(f"Original array (16 random integers): {random_array}")

    sorted_array = np.sort(random_array)
    print(f"\nSorted array: {sorted_array}")

    matrix_4x4 = sorted_array.reshape(4, 4)
    print(f"\nReshaped into 4x4 matrix:\n{matrix_4x4}")

    matrix_8x2 = sorted_array.reshape(8, 2)
    print(f"\nReshaped into 8x2 matrix:\n{matrix_8x2}")


if __name__ == "__main__":
    reshape_random_array()
