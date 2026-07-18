def word_frequency_counter(words):
    """Takes a list of words and returns a dictionary of frequencies."""
    frequency = {}
    for word in words:
        word = word.lower()
        frequency[word] = frequency.get(word, 0) + 1
    return frequency
 
 
def word_frequency_demo():
    sample_words = ["apple", "banana", "apple", "orange", "banana", "apple"]
    print(f"\nSample word list: {sample_words}")
    result = word_frequency_counter(sample_words)
    print(f"Word Frequencies: {result}")
 