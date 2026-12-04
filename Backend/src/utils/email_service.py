
import smtplib
from email.message import EmailMessage

from src.utils.settings import (
    SMTP_HOST,
    SMTP_PORT,
    SMTP_USERNAME,
    SMTP_APP_PASSWORD,
)


def send_reset_email(
    receiver_email,
    reset_link,
    portal_name="Talerang Admin Portal"
):
    if not SMTP_USERNAME or not SMTP_APP_PASSWORD:
        raise RuntimeError("Gmail SMTP settings are missing.")

    message = EmailMessage()
    message["Subject"] = f"{portal_name} - Reset Your Password"
    message["From"] = SMTP_USERNAME
    message["To"] = receiver_email

    message.set_content(
        f"""
Hello,

We received a request to reset your password for the
{portal_name}.

Click the link below to create a new password:

{reset_link}

This link expires in 30 minutes and can only be used once.

If you did not request this reset, please ignore this email.

Regards,
Talerang Team
"""
    )

    with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
        server.starttls()
        server.login(SMTP_USERNAME, SMTP_APP_PASSWORD)
        server.send_message(message)
