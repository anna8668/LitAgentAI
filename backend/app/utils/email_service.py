import smtplib
from email.message import EmailMessage

from app.config import (
    EMAIL_USERNAME,
    EMAIL_PASSWORD,
    SMTP_SERVER,
    SMTP_PORT,
)


def send_reset_email(receiver_email: str, reset_link: str):
    msg = EmailMessage()

    msg["Subject"] = "LitAgentAI - Password Reset"
    msg["From"] = EMAIL_USERNAME
    msg["To"] = receiver_email

    msg.set_content(
        f"""
Hello,

You requested to reset your password.

Click the link below to reset it:

{reset_link}

This link will expire in 15 minutes.

If you did not request a password reset, please ignore this email.

Regards,
LitAgentAI Team
"""
    )

    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as smtp:
        smtp.starttls()
        smtp.login(EMAIL_USERNAME, EMAIL_PASSWORD)
        smtp.send_message(msg)