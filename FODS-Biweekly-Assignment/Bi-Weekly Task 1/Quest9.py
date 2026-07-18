def inventory_menu():
    total = 0.0
 
    while True:
        print("\n----- Shop Menu -----")
        print("1. Add item price to total")
        print("2. Apply 10% discount to total")
        print("3. View final total and exit")
        choice = input("Enter your choice (1-3): ").strip()
 
        if choice == "1":
            try:
                price = float(input("Enter item price: £"))
                total += price
                print(f"Item added. Running total: £{total:.2f}")
            except ValueError:
                print("Invalid price entered. Please enter a number.")
 
        elif choice == "2":
            total -= total * 0.10
            print(f"10% discount applied. New total: £{total:.2f}")
 
        elif choice == "3":
            print(f"\nFinal Total: £{total:.2f}")
            print("Thank you for shopping with us!")
            break
 
        else:
            print("Invalid choice. Please select 1, 2, or 3.")
 