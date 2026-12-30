
import getpass


# 1. Check password length
def check_length(pw):
    if len(pw) >= 16:
        return 3
    elif len(pw) >= 12:
        return 2
    elif len(pw) >= 8:
        return 1
    else:
        return 0


# 2. Check lowercase letters
def check_lowercase(pw):
    return any(c.islower() for c in pw)


# 3. Check uppercase letters
def check_uppercase(pw):
    return any(c.isupper() for c in pw)


# 4. Check digits
def check_digits(pw):
    return any(c.isdigit() for c in pw)


# 5. Check symbols
def check_symbols(pw):
    return any(not c.isalnum() and not c.isspace() for c in pw)


# 6. Main password checking function
def check_password(pw):

    score = check_length(pw)

    if check_lowercase(pw):
        score += 1

    if check_uppercase(pw):
        score += 1

    if check_digits(pw):
        score += 1

    if check_symbols(pw):
        score += 1

    # Display password strength
    if score <= 3:
        strength = "Weak"
    elif score <= 5:
        strength = "Medium"
    else:
        strength = "Strong"

    print("\n----- PassGuard Result -----")
    print("Password Score:", score, "/ 7")
    print("Password Strength:", strength)

    # Give improvement tips
    print("\nSuggestions:")

    tips = []

    if len(pw) < 12:
        tips.append("Use at least 12 characters.")

    if not check_lowercase(pw):
        tips.append("Add at least one lowercase letter.")

    if not check_uppercase(pw):
        tips.append("Add at least one uppercase letter.")

    if not check_digits(pw):
        tips.append("Add at least one digit.")

    if not check_symbols(pw):
        tips.append("Add at least one symbol.")

    if not tips:
        print("Great! Your password meets all the basic checks.")
    else:
        for tip in tips:
            print("-", tip)

    print("----------------------------")


# 7. Main program
def main():

    print("==========================")
    print("       PASSGUARD")
    print(" Password Strength Checker")
    print("==========================")

    password = getpass.getpass("Enter your password: ")

    if not password:
        print("Password cannot be empty.")
        return

    check_password(password)


if __name__ == "__main__":
    main()
