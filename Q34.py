"""Q34. Write a program to encrypt a message using Caesar Cipher technique and decrypt it back to the original
message."""
def caesar_cipher_encrypt(message, shift):
    encrypted_message = ""
    for char in message:
        if char.isalpha():
            shift_amount = shift % 26
            if char.islower():
                encrypted_char = chr((ord(char) - ord('a') + shift_amount) % 26 + ord('a'))
            else:
                encrypted_char = chr((ord(char) - ord('A') + shift_amount) % 26 + ord('A'))
            encrypted_message += encrypted_char
        else:
            encrypted_message += char
    return encrypted_message
def caesar_cipher_decrypt(encrypted_message, shift):
    decrypted_message = ""
    for char in encrypted_message:
        if char.isalpha():
            shift_amount = shift % 26
            if char.islower():
                decrypted_char = chr((ord(char) - ord('a') - shift_amount) % 26 + ord('a'))
            else:
                decrypted_char = chr((ord(char) - ord('A') - shift_amount) % 26 + ord('A'))
            decrypted_message += decrypted_char
        else:
            decrypted_message += char
    return decrypted_message
# Example usage
original_message = "Hello, World!"
shift = 3
encrypted_message = caesar_cipher_encrypt(original_message, shift)
decrypted_message = caesar_cipher_decrypt(encrypted_message, shift)
print(f"Original Message: {original_message}")
print(f"Encrypted Message: {encrypted_message}")
print(f"Decrypted Message: {decrypted_message}")
"""Output:
Original Message: Hello, World!
Encrypted Message: Khoor, Zruog!
Decrypted Message: Hello, World!
"""
