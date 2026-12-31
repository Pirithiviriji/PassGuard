
import streamlit as st

from generator import (
    generate_passphrase,
    calculate_passphrase_entropy
)

from password_checker import (
    calculate_strength,
    calculate_entropy
)

from breach_checker import check_password_breach

from dictionary_checker import check_dictionary_words


# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="PassGuard",
    page_icon="🔐",
    layout="centered"
)

st.title("🔐 PassGuard")
st.subheader("Password Security & Passphrase Generator")

st.write(
    "Check password strength, estimate entropy, "
    "detect dictionary words, and check whether "
    "a password appears in known breaches."
)

st.divider()


# ---------------- PASSWORD CHECKER ----------------

st.header("🔍 Check Your Password")

password = st.text_input(
    "Enter your password",
    type="password",
    placeholder="Enter a password to check"
)

if st.button("Check Password", type="primary"):

    if not password:
        st.warning("Please enter a password.")

    else:

        # Password strength
        strength_result = calculate_strength(password)
        entropy = calculate_entropy(password)

        st.subheader("Password Strength")

        score = strength_result["score"]
        strength = strength_result["strength"]

        st.progress(score / 100)

        st.write(f"**Strength:** {strength}")
        st.write(f"**Score:** {score}/100")
        st.write(f"**Estimated entropy:** {entropy} bits")

        # Dictionary detection
        st.subheader("📖 Dictionary Word Detection")

        dictionary_words = check_dictionary_words(password)

        if dictionary_words:
            st.warning("Common dictionary words detected!")

            st.write(
                "**Detected words:** "
                + ", ".join(dictionary_words)
            )

            st.caption(
                "Avoid using common words in your password."
            )

        else:
            st.success("No matching dictionary words detected.")

        # Breach detection
        st.subheader("🛡️ Breach Check")

        with st.spinner("Checking breach database..."):

            result = check_password_breach(password)

        if result["error"]:

            st.warning(
                "Unable to complete the breach check."
            )

            st.caption(result["error"])

        elif result["breached"]:

            st.error(
                "⚠️ This password was found in known breaches."
            )

            st.write(
                f"**Reported occurrences:** {result['count']}"
            )

        else:

            st.success(
                "No match found in the breach database."
            )

        st.info(
            "Privacy: PassGuard does not intentionally save or "
            "log the password. It is processed temporarily "
            "for this check."
        )


st.divider()


# ---------------- PASSPHRASE GENERATOR ----------------

st.header("🎲 Secure Passphrase Generator")

number_of_words = st.slider(
    "Number of words",
    min_value=3,
    max_value=12,
    value=6
)

separator = st.selectbox(
    "Choose separator",
    ["-", "_", ".", " "]
)

if st.button("Generate Passphrase"):

    try:

        passphrase = generate_passphrase(
            num_words=number_of_words,
            separator=separator
        )

        entropy = calculate_passphrase_entropy(
            number_of_words
        )

        st.success("Passphrase generated!")

        st.code(passphrase)

        st.write(f"**Words:** {number_of_words}")

        st.write(
            f"**Estimated theoretical entropy:** "
            f"{entropy} bits"
        )

        st.caption(
            "Entropy assumes independent, uniformly "
            "selected words from the wordlist."
        )

        # Generated passphrase strength
        strength_result = calculate_strength(passphrase)

        st.write(
            f"**Strength score:** "
            f"{strength_result['score']}/100 "
            f"({strength_result['strength']})"
        )

        # Dictionary detection
        dictionary_words = check_dictionary_words(
            passphrase
        )

        if dictionary_words:

            st.warning(
                "Dictionary words detected: "
                + ", ".join(dictionary_words)
            )

        else:

            st.success(
                "No matching dictionary words detected."
            )

        # Breach detection
        with st.spinner(
            "Checking generated passphrase..."
        ):

            result = check_password_breach(passphrase)

        if result["error"]:

            st.warning(
                "Unable to complete the breach check."
            )

        elif result["breached"]:

            st.error(
                f"Generated passphrase found in breaches "
                f"({result['count']} occurrences). "
                "Generate another."
            )

        else:

            st.success(
                "Generated passphrase not found "
                "in the breach database."
            )

    except (ValueError, OSError) as error:

        st.error(
            f"Could not generate passphrase: {error}"
        )


# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "🔐 PassGuard | Week 4 Cybersecurity Project"
)
