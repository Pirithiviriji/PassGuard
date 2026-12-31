# 🔐 PassGuard – Password Security & Passphrase Generator

PassGuard is a Python-based password security application built with Streamlit. It helps users evaluate password strength, estimate password entropy, detect common dictionary words, check password breaches, and generate secure passphrases.

## 🚀 Features

- **Password Strength Checker:** Evaluates password strength and provides a score out of 100.
- **Entropy Calculator:** Estimates password entropy in bits.
- **Dictionary Word Detection:** Detects common words using a local 102-word dictionary.
- **Password Breach Checker:** Checks whether a password appears in known data breaches using the Have I Been Pwned API.
- **Secure Passphrase Generator:** Generates passphrases with configurable word counts and separators.
- **Privacy-conscious Checking:** Uses temporary password processing and does not intentionally save or log passwords.

## 🛠️ Technologies Used

- Python
- Streamlit
- Requests
- Regular Expressions
- Have I Been Pwned API
- Python Randomness / Secure Random Generation

## 📂 Project Structure

```text
week-4/
│
├── app.py
├── password_checker.py
├── dictionary_checker.py
├── breach_checker.py
├── generator.py
├── wordlist.txt
├── wordlist_backup.txt
├── requirements.txt
├── README.md
│
└── screenshots/
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Pirithiviriji/PassGuard.git
```

### 2. Navigate to Week 4

```bash
cd PassGuard/week-4
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🧪 How to Use

1. Enter a password in the password checker.
2. Click **Check Password**.
3. View the password strength score and estimated entropy.
4. Review dictionary word detection results.
5. Check whether the password appears in known data breaches.
6. Use the passphrase generator to create a new passphrase.
7. Choose the number of words and separator.

## 📸 Screenshots

Application screenshots will be added here.

Example:

```text
screenshots/
├── password_checker.png
├── dictionary_detection.png
└── passphrase_generator.png
```

## 🔒 Security and Privacy

- Passwords are not intentionally stored in files or databases.
- Breach checking uses the Have I Been Pwned Pwned Passwords API.
- The API uses k-anonymity to avoid sending the complete password.
- The local dictionary is used for basic common-word detection.
- Entropy values are estimates, not guarantees of password security.

**Note:** Password strength scores and dictionary checks are heuristic. A password not found in the breach database is not guaranteed to be safe.

## 🎯 Project Objective

The main objective of PassGuard is to demonstrate practical cybersecurity concepts, including password strength evaluation, entropy estimation, dictionary-based detection, breach awareness, and secure passphrase generation.

## 👨‍💻 Author

**Pirithiviriji**

GitHub: [@Pirithiviriji](https://github.com/Pirithiviriji)

## 📄 License

This project is created for educational and cybersecurity learning purposes.

---

**PassGuard – Build Stronger Passwords, Stay Safer Online! 🔐**