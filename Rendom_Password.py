import random
import string

def generate_password(length):
    # define possible characters(uppercase, lowerccase, digits, symbols)
    characters = string.ascii_letters + string.digits + string.punctuation

    # Randomly choose characters
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

# User Input
try:
    length = int(input("Enter the desired password length: "))
    if length <= 0:
        print("Password length must be greater then 0.")
    else:
        # Generate and Display
        password = generate_password(length)
        print(f"Generated Password: {password}")
except ValueError:
    print("Please enter a valid number")
