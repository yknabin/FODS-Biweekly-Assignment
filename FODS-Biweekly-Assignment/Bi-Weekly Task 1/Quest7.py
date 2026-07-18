def pattern_filtering():
    lower = int(input("Enter start of range (default 500): ") or 500)
    upper = int(input("Enter end of range (default 1500): ") or 1500)
 
    results = [n for n in range(lower, upper + 1) if n % 7 == 0 and n % 5 != 0]
 
    print(f"\nNumbers between {lower} and {upper} that are multiples of 7 "
          f"but NOT multiples of 5:")
    print(results)
    print(f"Count: {len(results)}")