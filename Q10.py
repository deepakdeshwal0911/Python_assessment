"""Q10. Write a program to check whether a given string is a palindrome after removing spaces, punctuation marks,
and converting all characters to lowercase."""
import string
def is_palindrome(s):
    cleaned_string = ''.join(char.lower() for char in s if char.isalnum())
    return cleaned_string == cleaned_string[::-1]
# Get input from the user
input_string = input("Enter a string: ")
# Check if the input string is a palindrome
if is_palindrome(input_string):
    print("The string is a palindrome.")
else:
    print("The string is not a palindrome.")    


"""Output:
Enter a string: A
    man, a plan, a canal, Panama!
The string is a palindrome. 
Enter a string: Hello, World!
The string is not a palindrome.
"""