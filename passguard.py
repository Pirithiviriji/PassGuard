
import math
import string
import getpass
import re
from pathlib import Path


# =====================================
# PASSGUARD - PASSWORD STRENGTH CHECKER
# =====================================

def check_length(password):
    """Check password length."""

    length = len(password)

    if length >= 16:
        return 3
    elif length >= 12:
        return 2
    elif length >= 8:
        return 1
    else:
        return 0


def check_character_types(password):
    """Check lowercase, uppercase, digits and symbols."""

    score = 0
    tips = []

    if any(c.islower() for c in password):
        score += 1
    else:
        tips.append("Add lowercase letters.")

    if any(c.isupper() for c in password):
        score += 1
    else:
        tips.append("Add uppercase letters.")

    if any(c.isdigit() for c in password):
        score += 1
    else:
        tips.append("Add numbers.")

    if any(c in string.punctuation for c in password):
        score += 1
    else:
        tips.append("Add special characters.")

    return score, tips


def calculate_entropy(password):
    """Estimate password entropy in bits."""

    pool_size = 0

    if any(c.islower() for c in password):
        pool_size += 26

    if any(c.isupper() for c in password):
        pool_size += 26

    if any(c.isdigit() for c in password):
        pool_size += 10

    if any(c in string.punctuation for c in password):
        pool_size += 32

    if pool_size == 0 or len(password) == 0:
        return 0.0

    entropy = len(password) * math.log2(pool_size)

    return round(entropy, 2)


def load_common_passwords():
    """Load common passwords from common_passwords.txt."""

    file_path = Path(__file__).parent / "common_passwords.txt."

    if not file_path.exists():
        return set()

    with open(file_path, "r", encoding="utf-8") as file:
        return {
            line.strip().lower()
            for line in file
            if line.strip()
        }


def detect_common_password(password):
    """Detect common passwords and common words."""

    password = password.lower()

    common_passwords = load_common_passwords()

    detected = []

    for word in common_passwords:

        if password == word:
            detected.append("Common password detected")
            break

        if len(word) >= 4 and word in password:
            detected.append("Common word detected")
            break

    return detected


def detect_keyboard_sequence(password):
    """Detect keyboard and number sequences."""

    password = password.lower()

    sequences = [
        "qwerty",
        "asdf",
        "zxcv",
        "1234",
        "2345",
        "3456",
        "4567",
        "5678",
        "6789",
        "9876",
        "8765",
        "7654",
        "6543",
        "5432",
        "4321",
        "abcd",
        "bcde",
        "cdef"
    ]

    detected = []

    for sequence in sequences:
        if sequence in password:
            detected.append("Keyboard or number sequence detected")
            break

    return detected


def detect_repeated_characters(password):
    """Detect three or more consecutive repeated characters."""

    if re.search(r"(.)\1{2,}", password):
        return ["Repeated characters detected"]

    return []


def detect_year(password):
    """Detect years from 1900 to 2099."""

    if re.search(r"(19|20)\d{2}", password):
        return ["Year pattern detected"]

    return []


def detect_patterns(password):
    """Run all password pattern checks."""

    warnings = []

    warnings.extend(detect_common_password(password))
    warnings.extend(detect_keyboard_sequence(password))
    warnings.extend(detect_repeated_characters(password))
    warnings.extend(detect_year(password))

    return warnings


def calculate_score(password):
    """Calculate final password strength score."""

    length_score = check_length(password)

    type_score, tips = check_character_types(password)

    base_score = length_score + type_score

    warnings = detect_patterns(password)

    # Reduce score for detected patterns.
    penalty = min(len(warnings), 3)

    final_score = max(0, base_score - penalty)

    if final_score <= 3:
        rating = "Weak"

    elif final_score <= 5:
        rating = "Medium"

    else:
        rating = "Strong"

    return {
        "score": final_score,
        "rating": rating,
        "entropy": calculate_entropy(password),
        "warnings": warnings,
        "tips": tips
    }


def display_result(password):

    result = calculate_score(password)

    print("\n========== PASSGUARD ==========")

    print("Password Strength Checker")

    print("===============================")

    print(f"Score   : {result['score']}/7")

    print(f"Rating  : {result['rating']}")

    print(f"Entropy : {result['entropy']} bits")

    if result["warnings"]:

        print("\nPattern Warnings:")

        for warning in result["warnings"]:
            print("- " + warning)

    else:
        print("\nNo common patterns detected.")

    if result["tips"]:

        print("\nSuggestions:")

        for tip in result["tips"]:
            print("- " + tip)

    print("===============================")


def main():

    print("===============================")

    print("          PASSGUARD")

    print("    Password Strength Checker")

    print("===============================")

    print("\nNote: Your password input will be hidden.")

    try:

        password = getpass.getpass("\nEnter your password: ")

        if not password:
            print("Password cannot be empty.")
            return

        display_result(password)

    except (EOFError, KeyboardInterrupt):
        print("\nInput cancelled.")

    except Exception as error:
        print("Error:", error)


if __name__ == "__main__":
    main()
