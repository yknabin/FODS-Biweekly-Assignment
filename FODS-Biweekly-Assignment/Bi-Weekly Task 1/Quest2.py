def celsius_conversion():
    celsius = float(input("Enter temperature in Celsius: "))
 
    fahrenheit = (celsius * 9 / 5) + 32
    kelvin = celsius + 273.15
    rankine = (celsius + 273.15) * 9 / 5
 
    print("\nTemperature Conversion Table")
    print("-" * 35)
    print(f"{'Scale':<15}{'Value':>15}")
    print("-" * 35)
    print(f"{'Celsius':<15}{celsius:>15.2f}")
    print(f"{'Fahrenheit':<15}{fahrenheit:>15.2f}")
    print(f"{'Kelvin':<15}{kelvin:>15.2f}")
    print(f"{'Rankine':<15}{rankine:>15.2f}")
    print("-" * 35)
 
 