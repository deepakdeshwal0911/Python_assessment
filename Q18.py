"""Q18. Develop a frequency counter that stores occurrence of each word from a paragraph into a dictionary and
displays the most repeated word."""
def word_frequency(paragraph):
    words = paragraph.split()
    frequency = {}

    for word in words:
        word = word.lower()  # Convert to lowercase for case-insensitive counting
        if word in frequency:
            frequency[word] += 1
        else:
            frequency[word] = 1

    most_repeated_word = max(frequency, key=frequency.get)
    print(f"The most repeated word is '{most_repeated_word}' with a frequency of {frequency[most_repeated_word]}.")
# Get input from the user
paragraph = input("Enter a paragraph: ")
word_frequency(paragraph)
"""Output:
Enter a paragraph: Hello world! Hello everyone. Welcome to the world of Python.
The most repeated word is 'hello' with a frequency of 2.
"""
