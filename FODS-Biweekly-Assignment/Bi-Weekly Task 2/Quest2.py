def area_of_circle(radius):
    return math.pi * (radius ** 2)
 
 
def perimeter_of_square(side):
    return 4 * side
 
 
def area_of_triangle(base, height):
    return 0.5 * base * height
 
 
def volume_of_cube(side):
    return side ** 3
 
 
def geometry_calculator():
    print("\n--- Geometry Calculator ---")
 
    radius = float(input("Enter radius for circle area: "))
    print(f"Area of Circle: {area_of_circle(radius):.2f}")
 
    side_sq = float(input("Enter side length for square perimeter: "))
    print(f"Perimeter of Square: {perimeter_of_square(side_sq):.2f}")
 
    base = float(input("Enter base of triangle: "))
    height = float(input("Enter height of triangle: "))
    print(f"Area of Triangle: {area_of_triangle(base, height):.2f}")
 
    side_cube = float(input("Enter side length for cube volume: "))
    print(f"Volume of Cube: {volume_of_cube(side_cube):.2f}")