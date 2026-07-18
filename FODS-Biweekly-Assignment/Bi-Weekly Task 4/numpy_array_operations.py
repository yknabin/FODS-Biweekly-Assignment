'''
Program: numpy_array_operations.py
Description: Generates a NumPy array containing 10 floating-point
numbers and performs basic statistical operations on it: total sum,
mean (average), maximum value, and minimum value.
'''

import numpy as np


def analyse_array():
    """Creates a NumPy array of 10 floats and displays summary statistics."""

    data = np.array([12.5, 8.3, 19.7, 4.1, 15.6, 22.9, 6.4, 11.2, 17.8, 9.0])

    print(f"Array: {data}")

    total_sum = np.sum(data)
    mean_value = np.mean(data)
    max_value = np.max(data)
    min_value = np.min(data)

    print(f"\nTotal Sum : {total_sum:.2f}")
    print(f"Mean      : {mean_value:.2f}")
    print(f"Maximum   : {max_value:.2f}")
    print(f"Minimum   : {min_value:.2f}")


if __name__ == "__main__":
    analyse_array()
