
import base64
from email.message import EmailMessage

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

from src.utils.settings import (
    GMAIL_CLIENT_ID,
    GMAIL_CLIENT_SECRET,
    GMAIL_REFRESH_TOKEN,
    GMAIL_SENDER_EMAIL,
)


def send_reset_email(
    receiver_email,
    reset_link,
    portal_name="Talerang Admin Portal"
):

    credentials = Credentials(
        token=None,
        refresh_token=GMAIL_REFRESH_TOKEN,
        token_uri="https://oauth2.googleapis.com/token",
        client_id=GMAIL_CLIENT_ID,
        client_secret=GMAIL_CLIENT_SECRET,
        scopes=["https://www.googleapis.com/auth/gmail.send"],
    )

    service = build(
        "gmail",
        "v1",
        credentials=credentials,
        cache_discovery=False
    )

    message = EmailMessage()

    message["Subject"] = f"{portal_name} - Reset Your Password"
    message["From"] = GMAIL_SENDER_EMAIL
    message["To"] = receiver_email

    message.set_content(f"""
Hello,

We received a request to reset your password for {portal_name}.

Click the link below to create a new password:

{reset_link}

This link expires in 30 minutes and can only be used once.

If you did not request this reset, please ignore this email.

Regards,
Talerang Team
""")

    encoded_message = base64.urlsafe_b64encode(
        message.as_bytes()
    ).decode()

    service.users().messages().send(
        userId="me",
        body={"raw": encoded_message}
    ).execute()
