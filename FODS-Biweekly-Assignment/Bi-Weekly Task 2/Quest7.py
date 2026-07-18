def count_vowels(text):
    """Returns a dictionary showing how many times each vowel appears,
    ignoring case."""
    text = text.lower()
    vowels = "aeiou"
    counts = {v: 0 for v in vowels}
    for char in text:
        if char in vowels:
            counts[char] += 1
    return counts
 
 
def vowel_counter_demo():
    text = input("Enter a sentence: ")
    print(f"Vowel counts: {count_vowels(text)}")
 