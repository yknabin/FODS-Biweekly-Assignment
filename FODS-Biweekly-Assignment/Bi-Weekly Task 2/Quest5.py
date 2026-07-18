def grade_sorter(grades):
    """Accepts a list of grades and returns them sorted descending."""
    return sorted(grades, reverse=True)
 
 
def grade_sorter_demo():
    sample_grades = [67, 89, 45, 92, 78, 60]
    print(f"\nOriginal grades: {sample_grades}")
    print(f"Sorted (descending): {grade_sorter(sample_grades)}")
 
 