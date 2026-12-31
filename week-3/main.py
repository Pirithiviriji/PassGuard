
import getpass
from breach_checker import check_password_breach


def calculate_strength(password):
    score = 0

    if len(password) >= 8:
        score += 25

    if any(c.isupper() for c in password):
        score += 20

    if any(c.islower() for c in password):
        score += 15

    if any(c.isdigit() for c in password):
        score += 20

    if any(not c.isalnum() for c in password):
        score += 20

    return score


def main():
    print("=" * 40)
    print("           PASSGUARD")
    print("    Password Security Checker")
    print("=" * 40)

    password = getpass.getpass("Enter your password: ")

    score = calculate_strength(password)

    if score >= 80:
        strength = "Strong"
    elif score >= 50:
        strength = "Medium"
    else:
        strength = "Weak"

    print("\n--- PASSWORD STRENGTH ---")
    print(f"Strength : {strength}")
    print(f"Score    : {score}/100")

    print("\n--- BREACH CHECK ---")
    print("Checking Have I Been Pwned database...")

    result = check_password_breach(password)

    if result["error"]:
        print("Breach Status : Unable to check")
        print("Message       :", result["error"])

    elif result["breached"]:
        print("Breach Status : BREACHED")
        print("Breach Count  :", result["count"])

    else:
        print("Breach Status : NOT FOUND")
        print("Breach Count  : 0")

    print("\n" + "=" * 40)
    print("       PASSGUARD CHECK COMPLETE")
    print("=" * 40)


if __name__ == "__main__":
    main()
