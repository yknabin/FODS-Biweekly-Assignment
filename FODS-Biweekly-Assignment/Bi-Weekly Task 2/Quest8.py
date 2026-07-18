def unique_merger(list1, list2):
    """Combines two lists, keeps only unique elements, sorted ascending."""
    combined = set(list1) | set(list2)
    return sorted(combined)
 
 
def unique_merger_demo():
    raw1 = input("Enter numbers for list 1, separated by spaces: ")
    raw2 = input("Enter numbers for list 2, separated by spaces: ")
 
    list1 = [float(x) for x in raw1.split()]
    list2 = [float(x) for x in raw2.split()]
 
    result = unique_merger(list1, list2)
    print(f"Merged unique list (ascending): {result}")
 