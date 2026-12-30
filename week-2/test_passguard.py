
import pytest

from passguard import (
    calculate_score,
    calculate_entropy,
    check_length,
    detect_common_password,
    detect_keyboard_sequence,
    detect_repeated_characters,
    detect_year,
    detect_patterns
)


def test_weak_password():
    result = calculate_score("abc123")

    assert result["rating"] == "Weak"


def test_medium_password():
    result = calculate_score("HelloWorld12")

    assert result["rating"] == "Medium"


def test_strong_password():
    result = calculate_score("RiverStone!Cloud92")

    assert result["rating"] == "Strong"


def test_entropy_calculation():
    entropy = calculate_entropy("abc123")

    assert entropy > 0


def test_empty_password_entropy():
    assert calculate_entropy("") == 0


def test_common_password_detection():
    result = detect_common_password("password")

    assert len(result) > 0


def test_keyboard_sequence_detection():
    result = detect_keyboard_sequence("qwerty123")

    assert len(result) > 0


def test_repeated_character_detection():
    result = detect_repeated_characters("aaaHello123")

    assert len(result) > 0


def test_year_detection():
    result = detect_year("Password2024!")

    assert len(result) > 0


def test_password2024_detection():
    result = detect_patterns("Password2024!")

    assert "Common word detected" in result
    assert "Year pattern detected" in result


def test_password_length():
    assert check_length("HelloWorld1234") == 2


def test_no_repeated_characters():
    result = detect_repeated_characters("HelloWorld12")

    assert result == []
