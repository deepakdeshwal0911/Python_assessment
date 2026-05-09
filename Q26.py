"""Q26. Write a program to separate vowels and consonants from a sentence and store them in different lists"""

def separate_vowels_consonants(sentence):
    vowels = []
    consonants = []

    for char in sentence:
        if char.isalpha():  # Check if the character is an alphabet
            if char.lower() in 'aeiou':  # Check if it's a vowel
                vowels.append(char)
            else:  # It's a consonant
                consonants.append(char)

    return vowels, consonants
# Example usage
sentence = "Hello World"
vowels, consonants = separate_vowels_consonants(sentence)
print(f"Vowels: {vowels}")
print(f"Consonants: {consonants}")
"""Output:
Vowels: ['e', 'o', 'o']
Consonants: ['H', 'l', 'l', 'W', 'r', 'l', 'd']
"""
