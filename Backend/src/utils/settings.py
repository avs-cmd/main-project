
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

# Gmail SMTP configuration
SMTP_HOST = os.getenv("SMTP_HOST", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
SMTP_USERNAME = os.getenv("SMTP_USERNAME")
SMTP_APP_PASSWORD = os.getenv("SMTP_APP_PASSWORD")

# Admin frontend URL
ADMIN_FRONTEND_URL = os.getenv(
    "https://talerang-admin-portal.onrender.com/",
    "http://127.0.0.1:5501/admin.html"
)
# Student frontend URL
STUDENT_FRONTEND_URL = os.getenv(
    "https://talerang-campus-portal.onrender.com",
    "http://127.0.0.1:5500/index.html"
)