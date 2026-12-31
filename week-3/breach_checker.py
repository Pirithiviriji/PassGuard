
import hashlib
import requests


HIBP_API_URL = "https://api.pwnedpasswords.com/range/"


def check_password_breach(password, timeout=5):
    """
    Check whether a password has appeared in known data breaches
    using the Have I Been Pwned k-Anonymity API.
    """

    # Step 1: Generate SHA-1 hash
    sha1_hash = hashlib.sha1(
        password.encode("utf-8")
    ).hexdigest().upper()

    # Step 2: Split hash into prefix and suffix
    prefix = sha1_hash[:5]
    suffix = sha1_hash[5:]

    # Step 3: Send ONLY the first 5 characters
    url = HIBP_API_URL + prefix

    try:
        response = requests.get(
            url,
            headers={"Add-Padding": "true"},
            timeout=timeout
        )

        response.raise_for_status()

        # Step 4: Search returned hashes locally
        for line in response.text.splitlines():

            parts = line.strip().split(":")

            if len(parts) != 2:
                continue

            returned_suffix = parts[0].upper()

            if returned_suffix == suffix:
                return {
                    "breached": True,
                    "count": int(parts[1]),
                    "error": None
                }

        # Password not found in breach database
        return {
            "breached": False,
            "count": 0,
            "error": None
        }

    except requests.exceptions.Timeout:
        return {
            "breached": None,
            "count": 0,
            "error": "Request timed out. Please try again."
        }

    except requests.exceptions.RequestException:
        return {
            "breached": None,
            "count": 0,
            "error": "Network error. Please check your internet connection."
        }

    except (ValueError, TypeError):
        return {
            "breached": None,
            "count": 0,
            "error": "Invalid response received from the breach API."
        }
