import importlib.util
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

from cryptography.fernet import Fernet

from ransomware.decrypt import decrypt_sample
from ransomware.encrypt import encrypt_sample, generate_key
from keylogger.keyboard_demo import DEMO_EVENTS, KeyboardLogger
smtp_spec = importlib.util.spec_from_file_location(
    "smtp_demo",
    Path(__file__).parents[1] / "email" / "smtp_demo.py",
)
smtp_module = importlib.util.module_from_spec(smtp_spec)
assert smtp_spec.loader is not None
smtp_spec.loader.exec_module(smtp_module)
send_test_email = smtp_module.send_test_email


class RansomwareTests(unittest.TestCase):
    def test_encrypt_and_decrypt_in_memory_sample(self):
        original = b"dados ficticios"
        key = generate_key()
        ciphertext = encrypt_sample(original, key)

        self.assertNotEqual(ciphertext, original)
        self.assertEqual(decrypt_sample(ciphertext, key), original)

    def test_wrong_key_is_rejected(self):
        ciphertext = encrypt_sample(b"fiction", generate_key())
        with self.assertRaises(ValueError):
            decrypt_sample(ciphertext, Fernet.generate_key())


class KeyloggerTests(unittest.TestCase):
    def test_logger_records_only_explicit_sample_events(self):
        with tempfile.TemporaryDirectory() as tmp:
            log_file = Path(tmp) / "log.txt"
            logger = KeyboardLogger(log_file)
            logger.record_sample(DEMO_EVENTS)
            self.assertEqual(log_file.read_text(encoding="utf-8"), "hello[ENTER]")


class SMTPTests(unittest.TestCase):
    def test_send_test_email_uses_tls_login_and_sends_message(self):
        smtp_instance = Mock()
        smtp_instance.__enter__ = Mock(return_value=smtp_instance)
        smtp_instance.__exit__ = Mock(return_value=False)

        with patch.object(smtp_module.smtplib, "SMTP", return_value=smtp_instance):
            send_test_email(
                sender="sender@example.test",
                recipient="recipient@example.test",
                body="test only",
                smtp_host="smtp.example.test",
                smtp_port=587,
                username="user",
                password="password",
            )

        smtp_instance.starttls.assert_called_once()
        smtp_instance.login.assert_called_once_with("user", "password")
        smtp_instance.send_message.assert_called_once()


if __name__ == "__main__":
    unittest.main()
