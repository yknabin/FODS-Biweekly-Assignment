'''
Program: vehicle_class.py
Description: Defines a Vehicle class with attributes vin_number, make,
model, manufacturing_year, and color. Instantiates a Vehicle object
using user input and uses a method to display the vehicle's full
profile.
'''


class Vehicle:
    """Represents a vehicle with basic identifying details."""

    def __init__(self, vin_number, make, model, manufacturing_year, color):
        self.vin_number = vin_number
        self.make = make
        self.model = model
        self.manufacturing_year = manufacturing_year
        self.color = color

    def display_profile(self):
        """Prints a formatted summary of the vehicle's details."""
        print("\n--- Vehicle Profile ---")
        print(f"VIN Number       : {self.vin_number}")
        print(f"Make             : {self.make}")
        print(f"Model            : {self.model}")
        print(f"Manufacturing Yr : {self.manufacturing_year}")
        print(f"Color            : {self.color}")


def main():
    print("Enter the vehicle's details:")
    vin_number = input("VIN Number: ").strip()
    make = input("Make: ").strip()
    model = input("Model: ").strip()
    manufacturing_year = input("Manufacturing Year: ").strip()
    color = input("Color: ").strip()

    my_vehicle = Vehicle(vin_number, make, model, manufacturing_year, color)
    my_vehicle.display_profile()


if __name__ == "__main__":
    main()
