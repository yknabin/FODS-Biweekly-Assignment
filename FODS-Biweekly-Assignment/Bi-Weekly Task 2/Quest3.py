def is_palindrome(text):
    """Accepts a string and returns True if it's a palindrome,
    ignoring case and spaces."""
    cleaned = text.replace(" ", "").lower()
    return cleaned == cleaned[::-1]
 
 
def palindrome_checker_demo():
    text = input("Enter a string to check for palindrome: ")
    if is_palindrome(text):
        print(f'"{text}" is a PALINDROME.')
    else:
        print(f'"{text}" is NOT a palindrome.')
 