def search_fruit(fruit_list, target_fruit):
    """Returns the index of target_fruit if found, otherwise a message."""
    if target_fruit in fruit_list:
        return fruit_list.index(target_fruit)
    return "Item not in list."
 
 
def search_fruit_demo():
    fruits = ["apple", "banana", "mango", "grape", "orange"]
    print(f"\nFruit list: {fruits}")
    search_for = input("Enter a fruit to search for: ")
    result = search_fruit(fruits, search_for)
    print(f"Result: {result}")
 