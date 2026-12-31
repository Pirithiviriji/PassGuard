
import math
import string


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

    if score >= 80:
        strength = "Strong"
    elif score >= 50:
        strength = "Medium"
    else:
        strength = "Weak"

    return {
        "score": score,
        "strength": strength
    }


def calculate_entropy(password):
    """Estimate entropy using the character pool heuristic."""

    pool_size = 0

    if any(c.islower() for c in password):
        pool_size += 26

    if any(c.isupper() for c in password):
        pool_size += 26

    if any(c.isdigit() for c in password):
        pool_size += 10

    if any(c in string.punctuation for c in password):
        pool_size += len(string.punctuation)

    if any(c.isspace() for c in password):
        pool_size += 1

    if pool_size == 0:
        return 0.0

    return round(len(password) * math.log2(pool_size), 2)
