'''Q36. Create an ATM simulation program that repeatedly asks for PIN validation and locks the account after three
invalid attempts.'''

def atm_simulation():
    correct_pin = "1234"  # Example PIN
    attempts = 0
    max_attempts = 3

    while attempts < max_attempts:
        entered_pin = input("Please enter your PIN: ")
        if entered_pin == correct_pin:
            print("PIN validated successfully. Access granted.")
            return
        else:
            attempts += 1
            print(f"Invalid PIN. Attempt {attempts} of {max_attempts}.")

    print("Account locked due to too many invalid attempts.")
# Call the ATM simulation function
atm_simulation()
'''Output:
Please enter your PIN: 1111
Invalid PIN. Attempt 1 of 3.
Please enter your PIN: 2222
Invalid PIN. Attempt 2 of 3.
Please enter your PIN: 3333
Invalid PIN. Attempt 3 of 3.
Account locked due to too many invalid attempts.
'''
