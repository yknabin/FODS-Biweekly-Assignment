'''
Program: list_slicing.py
Description: Prompts the user to enter a list of at least 15 numbers,
sorts the list in ascending order, then uses slicing to extract and
display elements in the index ranges 2-5, 5-10, and 10-15.
'''


def get_number_list():
    """Repeatedly prompts until the user has entered at least 15 numbers."""

    numbers = []
    print("Enter numbers one at a time. You need at least 15.")
    print("Type 'done' once you have entered 15 or more numbers.")

    while True:
        entry = input(f"Enter number {len(numbers) + 1} (or 'done'): ").strip()

        if entry.lower() == "done":
            if len(numbers) < 15:
                print(f"You have only entered {len(numbers)} numbers. "
                      f"Please enter at least 15 before finishing.")
                continue
            break

        try:
            numbers.append(float(entry))
        except ValueError:
            print("Invalid entry. Please enter a valid number.")

    return numbers


def process_list():
    """Sorts the user's list and displays specific index-range slices."""

    numbers = get_number_list()

    numbers.sort()
    print(f"\nSorted list ({len(numbers)} numbers): {numbers}")

    print(f"\nElements [2:5]  : {numbers[2:5]}")
    print(f"Elements [5:10] : {numbers[5:10]}")
    print(f"Elements [10:15]: {numbers[10:15]}")


if __name__ == "__main__":
    process_list()
