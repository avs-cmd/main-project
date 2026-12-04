
from google_auth_oauthlib.flow import InstalledAppFlow
import json

# Gmail permission: send emails only
SCOPES = [
    "https://www.googleapis.com/auth/gmail.send"
]

CLIENT_SECRET_FILE = "client_secret.json"

flow = InstalledAppFlow.from_client_secrets_file(
    CLIENT_SECRET_FILE,
    scopes=SCOPES
)

credentials = flow.run_local_server(
    host="localhost",
    port=8080,
    access_type="offline",
    prompt="consent"
)

if not credentials.refresh_token:
    raise Exception(
        "Refresh token was not generated. Please authorize again."
    )

print("\nGmail authorization successful!")
print("\nYour Gmail Refresh Token is:\n")
print(credentials.refresh_token)

print("\nAuthorized Gmail account: avni.talerang@gmail.com")
