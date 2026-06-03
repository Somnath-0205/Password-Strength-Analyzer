import re

password = input("Enter Password: ")

common_passwords = [
    "password",
    "123456",
    "qwerty",
    "admin"
]

if password.lower() in common_passwords:
    print("Common Password! Easily guessable.")

else:
    score = 0

    if len(password) >= 8:
        score += 1
    else:
        print("- Use at least 8 characters")

    if re.search("[A-Z]", password):
        score += 1
    else:
        print("- Add an uppercase letter")

    if re.search("[a-z]", password):
        score += 1
    else:
        print("- Add a lowercase letter")

    if re.search("[0-9]", password):
        score += 1
    else:
        print("- Add a number")

    if re.search("[@#$%^&*!]", password):
        score += 1
    else:
        print("- Add a special character")

    if score <= 2:
        print("Weak Password")
    elif score <= 4:
        print("Medium Password")
    else:
        print("Strong Password")
