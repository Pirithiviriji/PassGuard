
import secrets
from pathlib import Path


WORDLIST_PATH = Path(__file__).with_name("wordlist.txt")


def generate_passphrase(num_words=4, separator="-"):
    if not 3 <= num_words <= 12:
        raise ValueError("Choose between 3 and 12 words.")

    words = WORDLIST_PATH.read_text(
        encoding="utf-8"
    ).splitlines()

    words = [word.strip() for word in words if word.strip()]

    if len(words) < 100:
        raise ValueError("Wordlist must contain at least 100 words.")

    selected_words = [
        secrets.choice(words)
        for _ in range(num_words)
    ]

    return separator.join(selected_words)


def calculate_passphrase_entropy(num_words):
    words = WORDLIST_PATH.read_text(
        encoding="utf-8"
    ).splitlines()

    words = [word.strip() for word in words if word.strip()]

    return round(num_words * __import__("math").log2(len(words)), 2)
