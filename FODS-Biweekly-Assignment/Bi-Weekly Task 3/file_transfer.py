'''
Program: file_transfer.py
Description: Asks the user for a source filename and a destination
filename, then copies the content of the source file into the
destination file. Uses try/except blocks to handle a missing source
file and a permission error when writing to the destination.
'''


def transfer_file():
    """Reads content from a source file and writes it to a destination file."""

    source_filename = input("Enter the source filename: ").strip()
    destination_filename = input("Enter the destination filename: ").strip()

    try:
        with open(source_filename, "r", encoding="utf-8") as source_file:
            data = source_file.read()

    except FileNotFoundError:
        print(f"Error: The source file '{source_filename}' was not found.")
        return

    try:
        
        with open(destination_filename, "w", encoding="utf-8") as destination_file:
            destination_file.write(data)

    except PermissionError:
        print(f"Error: You do not have permission to write to "
              f"'{destination_filename}'.")
        return

    print(f"Data successfully moved from '{source_filename}' to "
          f"'{destination_filename}'.")


if __name__ == "__main__":
    transfer_file()
