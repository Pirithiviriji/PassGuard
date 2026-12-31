
import unittest
from unittest.mock import patch, Mock
import hashlib
import requests

from breach_checker import check_password_breach


class TestBreachChecker(unittest.TestCase):

    @patch("breach_checker.requests.get")
    def test_password_breached(self, mock_get):

        password = "password123"

        sha1_hash = hashlib.sha1(
            password.encode()
        ).hexdigest().upper()

        prefix = sha1_hash[:5]
        suffix = sha1_hash[5:]

        mock_response = Mock()
        mock_response.text = f"{suffix}:2266677"
        mock_response.raise_for_status.return_value = None

        mock_get.return_value = mock_response

        result = check_password_breach(password)

        self.assertTrue(result["breached"])
        self.assertEqual(result["count"], 2266677)
        self.assertIsNone(result["error"])

        # Verify only the 5-character prefix was sent
        mock_get.assert_called_once_with(
            f"https://api.pwnedpasswords.com/range/{prefix}",
            headers={"Add-Padding": "true"},
            timeout=5
        )

    @patch("breach_checker.requests.get")
    def test_password_not_breached(self, mock_get):

        mock_response = Mock()
        mock_response.text = "ABCDEF1234567890:10"
        mock_response.raise_for_status.return_value = None

        mock_get.return_value = mock_response

        result = check_password_breach("MyUniquePassword123!")

        self.assertFalse(result["breached"])
        self.assertEqual(result["count"], 0)
        self.assertIsNone(result["error"])

    @patch("breach_checker.requests.get")
    def test_network_timeout(self, mock_get):

        mock_get.side_effect = requests.exceptions.Timeout

        result = check_password_breach("password123")

        self.assertIsNone(result["breached"])
        self.assertIn("timed out", result["error"])

    @patch("breach_checker.requests.get")
    def test_network_error(self, mock_get):

        mock_get.side_effect = requests.exceptions.ConnectionError

        result = check_password_breach("password123")

        self.assertIsNone(result["breached"])
        self.assertIn("Network error", result["error"])

    @patch("breach_checker.requests.get")
    def test_server_error(self, mock_get):

        mock_response = Mock()
        mock_response.raise_for_status.side_effect = (
            requests.exceptions.HTTPError
        )

        mock_get.return_value = mock_response

        result = check_password_breach("password123")

        self.assertIsNone(result["breached"])
        self.assertIn("Network error", result["error"])


if __name__ == "__main__":
    unittest.main()
