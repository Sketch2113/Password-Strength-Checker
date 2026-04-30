def check_password_strength(password):
    score = 0

    # Length check
    if len(password) >= 8:
        score += 1

    # Lowercase check
    if any(c.islower() for c in password):
        score += 1

    # Uppercase check
    if any(c.isupper() for c in password):
        score += 1

    # Digit check
    if any(c.isdigit() for c in password):
        score += 1

    # Special character check
    special_chars = "!@#$%^&*()_+-="
    if any(c in special_chars for c in password):
        score += 1

    # Final result
    if score <= 2:
        return "Weak Password"
    elif score == 3 or score == 4:
        return "Medium Password"
    else:
        return "Strong Password"


# Main program
password = input("Enter your password: ")
result = check_password_strength(password)

print("Password Strength:", result)