
import os
import re

def load_wordlist():
    path = os.path.join(
        os.path.dirname(__file__),
        "wordlist.txt"
    )

    if not os.path.exists(path):
        return set()

    with open(path, "r", encoding="utf-8") as file:
        return {
            word.strip().lower()
            for word in file
            if word.strip()
        }


def check_dictionary_words(password):
    words = load_wordlist()
    password_lower = password.lower()

    found_words = []

    for word in words:
        if len(word) >= 3 and word in password_lower:
            found_words.append(word)

    return found_words
