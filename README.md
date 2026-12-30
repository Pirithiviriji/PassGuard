
# PassGuard - Password Strength Checker

## About

PassGuard is a Python-based cybersecurity project
that evaluates password strength and identifies
common password patterns.

## Features

- Password length validation
- Uppercase and lowercase detection
- Number and special character detection
- Password entropy estimation
- Common password detection
- Keyboard sequence detection
- Repeated character detection
- Year pattern detection
- Automated testing using pytest

## Technologies

- Python
- Regular Expressions
- Pytest

## Installation

Clone the repository:

git clone https://github.com/Pirithiviriji/PassGuard

Navigate into the project:

cd PassGuard

Install dependencies:

pip install -r requirements.txt

## Run the Project

python passguard.py

## Run Tests

pytest -v

## Password Ratings

| Score | Rating |
|-------|--------|
| 0-3   | Weak   |
| 4-5   | Medium |
| 6-7   | Strong |

## Security Note

PassGuard performs local password strength
estimation. It does not store or transmit
passwords and does not check actual data breaches.

## Author

PIRITHIVIRIJI R
