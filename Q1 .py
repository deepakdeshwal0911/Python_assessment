"""Q1. Write a Python program that accepts a paragraph from the user and calculates the number of uppercase
letters, lowercase letters, digits, spaces, and special characters. Display the result in descending order based on
frequency."""
from tokenize import Special

from networkx import path_graph


def count_characters(paragraph):
    uppercase_count = 0
    lowercase_count = 0
    digit_count = 0
    space_count = 0
    special_char_count = 0

    for char in paragraph:
        if char.isupper():
            uppercase_count += 1
        elif char.islower():
            lowercase_count += 1
        elif char.isdigit():
            digit_count += 1
        elif char.isspace():
            space_count += 1
        else:
            special_char_count += 1

    character_counts = {
        'Uppercase Letters': uppercase_count,
        'Lowercase Letters': lowercase_count,
        'Digits': digit_count,
        'Spaces': space_count,
        'Special Characters': special_char_count
    }

    sorted_counts = dict(sorted(character_counts.items(), key=lambda item: item[1], reverse=True))

    for category, count in sorted_counts.items():
        print(f"{category}: {count}")


Output: path_graph = input("Enter a paragraph: ")
count_characters(path_graph) 

# Example usage:
# Enter a paragraph: Hello World! 123   
# Output:
# Spaces: 3
# Uppercase Letters: 2
# Lowercase Letters: 8
# Digits: 3
# Special Characters: 1

