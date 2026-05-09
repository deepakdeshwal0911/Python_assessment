'''Q32. Write a Python program that validates user age for voting eligibility and handles invalid numeric and
non-numeric inputs gracefully.'''
def validate_voting_age():
    try:
        age = int(input("Please enter your age: "))
        if age < 0:
            print("Error: Age cannot be negative.")
        elif age < 18:
            print("You are not eligible to vote.")
        else:
            print("You are eligible to vote.")
    except ValueError:
        print("Error: Invalid input. Please enter a numeric value for age.")
# Call the function to validate voting age
validate_voting_age()
'''Output:
Please enter your age: 25
You are eligible to vote.
'''
