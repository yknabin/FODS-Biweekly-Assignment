'''
Program: employee_payroll_system.py
Description: Defines an Employee class (emp_id, full_name, department,
position, monthly_salary). Allows the user to create multiple employee
objects and save their data into 'payroll.csv'. Includes a search
function that retrieves an employee's details by emp_id, using
try/except to handle a missing payroll file.
'''

import csv
import os

FIELDNAMES = ["emp_id", "full_name", "department", "position", "monthly_salary"]


class Employee:
    """Represents a single employee record."""

    def __init__(self, emp_id, full_name, department, position, monthly_salary):
        self.emp_id = emp_id
        self.full_name = full_name
        self.department = department
        self.position = position
        self.monthly_salary = monthly_salary

    def to_dict(self):
        """Converts the employee's attributes into a dictionary for CSV writing."""
        return {
            "emp_id": self.emp_id,
            "full_name": self.full_name,
            "department": self.department,
            "position": self.position,
            "monthly_salary": self.monthly_salary
        }


def add_employees(filename="payroll.csv"):
    """Creates multiple Employee objects and saves them to payroll.csv."""

    file_exists = os.path.exists(filename)

    with open(filename, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)

        if not file_exists or os.path.getsize(filename) == 0:
            writer.writeheader()

        while True:
            print("\nEnter employee details (or type 'done' as Emp ID to stop):")
            emp_id = input("  Employee ID: ").strip()

            if emp_id.lower() == "done":
                break

            full_name = input("  Full Name: ").strip()
            department = input("  Department: ").strip()
            position = input("  Position: ").strip()
            monthly_salary = input("  Monthly Salary: ").strip()

            new_employee = Employee(emp_id, full_name, department, position, monthly_salary)
            writer.writerow(new_employee.to_dict())
            print(f"Employee '{full_name}' saved to {filename}.")


def search_employee(emp_id_to_find, filename="payroll.csv"):
    """Searches payroll.csv for a specific emp_id and displays their details."""

    try:
        with open(filename, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                if row["emp_id"] == emp_id_to_find:
                    print("\n--- Employee Found ---")
                    print(f"Employee ID    : {row['emp_id']}")
                    print(f"Full Name      : {row['full_name']}")
                    print(f"Department     : {row['department']}")
                    print(f"Position       : {row['position']}")
                    print(f"Monthly Salary : £{row['monthly_salary']}")
                    return

            print(f"No employee found with ID '{emp_id_to_find}'.")

    except FileNotFoundError:
        print(f"Error: '{filename}' was not found. Please add employees first.")


def main():
    print("1. Add Employees")
    print("2. Search for an Employee")
    choice = input("Choose an option (1 or 2): ").strip()

    if choice == "1":
        add_employees()
    elif choice == "2":
        emp_id = input("Enter the Employee ID to search for: ").strip()
        search_employee(emp_id)
    else:
        print("Invalid choice.")


if __name__ == "__main__":
    main()
