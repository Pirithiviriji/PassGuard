# PassGuard – Week 3: Safe Breach Check with k-Anonymity

## About the Project

PassGuard is a Python-based password security checker that evaluates password strength and checks whether a password has appeared in known data breaches using the Have I Been Pwned (HIBP) API.

This Week 3 project introduces SHA-1 hashing and k-Anonymity to protect password privacy during breach checks.

## Features

- Password strength evaluation.
- SHA-1 password hashing using Python hashlib.
- Privacy-preserving breach checking using k-Anonymity.
- Have I Been Pwned API integration.
- Displays password breach count.
- Network timeout and error handling.
- Offline unit testing using unittest and unittest.mock.

## Technologies Used

- Python 3
- hashlib
- requests
- unittest
- Have I Been Pwned API

## Project Structure

```text
week-3/
├── main.py
├── breach_checker.py
├── test_breach.py
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/Pirithiviriji/PassGuard.git
```

Navigate to the project:

```bash
cd PassGuard/week-3
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
python main.py
```

## Run Unit Tests

```bash
python -m unittest -v
```

## How k-Anonymity Works

1. The password is converted into a SHA-1 hash.
2. The hash is divided into a 5-character prefix and a 35-character suffix.
3. Only the 5-character prefix is sent to the HIBP API.
4. The returned hash suffixes are compared locally.
5. If a matching suffix is found, the breach count is displayed.

**Privacy:** The original password and complete hash are never sent to the HIBP API.

## Testing

All 5 unit tests passed successfully:

- Breached password detection.
- Safe password detection.
- Network timeout handling.
- Network error handling.
- HTTP server error handling.

All tests run without requiring an internet connection.

## Learning Outcomes

- Understanding SHA-1 hashing.
- Implementing k-Anonymity.
- Working with external REST APIs.
- Handling network errors and timeouts.
- Writing offline unit tests using mock objects.

## Author

Pirithiviriji

GitHub: https://github.com/Pirithiviriji/PassGuard

---

**Project:** PassGuard – Week 3  
**Level:** Intermediate  
**Focus:** Password Security and Privacy Protection