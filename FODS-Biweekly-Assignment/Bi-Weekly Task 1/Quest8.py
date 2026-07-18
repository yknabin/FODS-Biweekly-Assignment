def palindrome_checker():
    raw = input("Enter a 5-digit positive integer: ").strip()
 
    
    if not raw.isdigit() or len(raw) != 5:
        print("Invalid input. Please enter a positive 5-digit integer "
              "(e.g. 12321).")
        return
 
    number_str = raw
    reversed_str = number_str[::-1]
 
    if number_str == reversed_str:
        print(f"{number_str} is a PALINDROME.")
    else:
        print(f"{number_str} is NOT a palindrome.")
 
 
