"""Send a test email through an explicitly configured SMTP server."""

import os
import smtplib
from email.message import EmailMessage


def send_test_email(
    sender: str,
    recipient: str,
    body: str,
    smtp_host: str,
    smtp_port: int,
    username: str | None = None,
    password: str | None = None,
    use_tls: bool = True,
) -> None:
    message = EmailMessage()
    message["From"] = sender
    message["To"] = recipient
    message["Subject"] = "SMTP test from malware analysis lab"
    message.set_content(body)

    with smtplib.SMTP(smtp_host, smtp_port) as smtp:
        if use_tls:
            smtp.starttls()
        if username or password:
            smtp.login(username or "", password or "")
        smtp.send_message(message)


def main() -> None:
    host = os.getenv("SMTP_HOST")
    port = int(os.getenv("SMTP_PORT", "587"))
    sender = os.getenv("SMTP_SENDER")
    recipient = os.getenv("SMTP_RECIPIENT")

    if not all((host, sender, recipient)):
        print("Set SMTP_HOST, SMTP_SENDER, and SMTP_RECIPIENT before sending.")
        return

    send_test_email(
        sender=sender,
        recipient=recipient,
        body="This is a test message. No keyboard log or sensitive data was included.",
        smtp_host=host,
        smtp_port=port,
        username=os.getenv("SMTP_USERNAME"),
        password=os.getenv("SMTP_PASSWORD"),
    )
    print("Test email sent.")


if __name__ == "__main__":
    main()
