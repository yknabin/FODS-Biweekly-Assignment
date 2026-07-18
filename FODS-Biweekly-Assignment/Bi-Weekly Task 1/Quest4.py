def sphere_calculations():
    radius = float(input("Enter radius of sphere: "))
 
    diameter = 2 * radius
    circumference = 2 * math.pi * radius
    surface_area = 4 * math.pi * (radius ** 2)
    volume = (4 / 3) * math.pi * (radius ** 3)
    log_volume = math.log(volume)  
 
    print("\nSphere Calculations")
    print("-" * 30)
    print(f"Diameter        : {diameter:.4f}")
    print(f"Circumference   : {circumference:.4f}")
    print(f"Surface Area    : {surface_area:.4f}")
    print(f"Volume          : {volume:.4f}")
    print(f"ln(Volume)      : {log_volume:.4f}")
 