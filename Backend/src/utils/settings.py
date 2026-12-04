
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")
JWT_ALGORITHM = os.getenv("JWT_ALGORITHM", "HS256")

JWT_ACCESS_TOKEN_EXPIRE_MINUTES = int(
    os.getenv("JWT_ACCESS_TOKEN_EXPIRE_MINUTES", "60")
)

if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL is missing from Backend/.env")

if not JWT_SECRET_KEY:
    raise RuntimeError("JWT_SECRET_KEY is missing from Backend/.env")

GMAIL_CLIENT_ID = os.getenv("GMAIL_CLIENT_ID")
GMAIL_CLIENT_SECRET = os.getenv("GMAIL_CLIENT_SECRET")
GMAIL_REFRESH_TOKEN = os.getenv("GMAIL_REFRESH_TOKEN")
GMAIL_SENDER_EMAIL = os.getenv("GMAIL_SENDER_EMAIL")

# Admin frontend URL
ADMIN_FRONTEND_URL = os.getenv(
    "ADMIN_FRONTEND_URL",
    "http://127.0.0.1:5501/admin.html"
)

# Student frontend URL
STUDENT_FRONTEND_URL = os.getenv(
    "STUDENT_FRONTEND_URL",
    "http://127.0.0.1:5500/index.html"
)
