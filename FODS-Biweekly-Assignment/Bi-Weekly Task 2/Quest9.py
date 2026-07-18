def library_record_system():
    library = {}
 
    for i in range(1, 4):
        print(f"\nEnter details for Book {i}:")
        title = input("  Title: ")
        author = input("  Author: ")
        isbn = input("  ISBN: ")
        price = input("  Price (£): ")
 
        library[title] = {
            "Author": author,
            "ISBN": isbn,
            "Price": price
        }
 
    print("\nLibrary Record")
    print("-" * 70)
    print(f"{'Title':<20}{'Author':<20}{'ISBN':<15}{'Price':<10}")
    print("-" * 70)
    for title, details in library.items():
        print(f"{title:<20}{details['Author']:<20}"
              f"{details['ISBN']:<15}£{details['Price']:<10}")
    print("-" * 70)
 
    return library