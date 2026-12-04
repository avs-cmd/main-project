
import hashlib
import secrets
import logging

from datetime import datetime, timedelta, timezone

from fastapi import HTTPException
from sqlalchemy.orm import Session

from src.user.models import User, PasswordResetToken
from src.utils.auth import hash_password
from src.utils.settings import (
    ADMIN_FRONTEND_URL,
    STUDENT_FRONTEND_URL,
)
from src.utils.email_service import send_reset_email


logger = logging.getLogger(__name__)


# --------------------------------------------------
# HASH RESET TOKEN
# --------------------------------------------------

def hash_reset_token(token: str):
    return hashlib.sha256(token.encode()).hexdigest()


# --------------------------------------------------
# ADMIN - FORGOT PASSWORD
# --------------------------------------------------

def request_password_reset(db: Session, email: str):

    user = db.query(User).filter(
        User.email == email.strip().lower(),
        User.role == "admin"
    ).first()

    generic_message = {
        "message": "If the admin account exists, a reset link will be sent."
    }

    if not user:
        return generic_message

    old_tokens = db.query(PasswordResetToken).filter(
        PasswordResetToken.user_id == user.id,
        PasswordResetToken.used == False
    ).all()

    for old_token in old_tokens:
        old_token.used = True

    raw_token = secrets.token_urlsafe(32)

    token_record = PasswordResetToken(
        user_id=user.id,
        token_hash=hash_reset_token(raw_token),
        expires_at=datetime.now(timezone.utc) + timedelta(minutes=30),
        used=False
    )

    db.add(token_record)
    db.commit()

    reset_link = (
        f"{ADMIN_FRONTEND_URL.rstrip('/')}/"
        f"?reset_token={raw_token}"
    )

    try:
        send_reset_email(
            user.email,
            reset_link,
            portal_name="Talerang Admin Portal"
        )

    except Exception:
        logger.exception("ADMIN PASSWORD RESET EMAIL FAILED")
        db.delete(token_record)
        db.commit()

        raise HTTPException(
            status_code=500,
            detail="Unable to send reset email. Please try again."
        )

    return generic_message


# --------------------------------------------------
# ADMIN - RESET PASSWORD
# --------------------------------------------------

def reset_admin_password(
    db: Session,
    token: str,
    new_password: str
):

    if len(new_password) < 12 or len(new_password) > 128:
        raise HTTPException(
            status_code=400,
            detail="Password must contain between 12 and 128 characters."
        )

    token_record = db.query(PasswordResetToken).filter(
        PasswordResetToken.token_hash == hash_reset_token(token),
        PasswordResetToken.used == False
    ).first()

    if not token_record:
        raise HTTPException(
            status_code=400,
            detail="Invalid or already used reset link."
        )

    now = datetime.now(timezone.utc)
    expiry = token_record.expires_at

    if expiry.tzinfo is None:
        expiry = expiry.replace(tzinfo=timezone.utc)

    if expiry <= now:
        raise HTTPException(
            status_code=400,
            detail="Reset link has expired. Please request another."
        )

    user = db.query(User).filter(
        User.id == token_record.user_id,
        User.role == "admin"
    ).first()

    if not user:
        raise HTTPException(
            status_code=400,
            detail="Invalid reset link."
        )

    user.password = hash_password(new_password)
    token_record.used = True

    db.commit()

    return {
        "message": "Password reset successfully. Please log in."
    }


# --------------------------------------------------
# STUDENT - FORGOT PASSWORD
# --------------------------------------------------

def request_student_password_reset(
    db: Session,
    email: str
):

    user = db.query(User).filter(
        User.email == email.strip().lower(),
        User.role == "student"
    ).first()

    generic_message = {
        "message": "If the student account exists, a reset link will be sent."
    }

    if not user:
        return generic_message

    old_tokens = db.query(PasswordResetToken).filter(
        PasswordResetToken.user_id == user.id,
        PasswordResetToken.used == False
    ).all()

    for old_token in old_tokens:
        old_token.used = True

    raw_token = secrets.token_urlsafe(32)

    token_record = PasswordResetToken(
        user_id=user.id,
        token_hash=hash_reset_token(raw_token),
        expires_at=datetime.now(timezone.utc) + timedelta(minutes=30),
        used=False
    )

    db.add(token_record)
    db.commit()

    reset_link = (
        f"{STUDENT_FRONTEND_URL.rstrip('/')}/"
        f"?reset_token={raw_token}"
    )

    try:
        send_reset_email(
            user.email,
            reset_link,
            portal_name="Talerang Campus Ambassador Portal"
        )

    except Exception:
        logger.exception("STUDENT PASSWORD RESET EMAIL FAILED")

        db.delete(token_record)
        db.commit()

        raise HTTPException(
            status_code=500,
            detail="Unable to send reset email. Please try again."
        )

    return generic_message


# --------------------------------------------------
# STUDENT - RESET PASSWORD
# --------------------------------------------------

def reset_student_password(
    db: Session,
    token: str,
    new_password: str
):

    if len(new_password) < 12 or len(new_password) > 128:
        raise HTTPException(
            status_code=400,
            detail="Password must contain between 12 and 128 characters."
        )

    token_record = db.query(PasswordResetToken).filter(
        PasswordResetToken.token_hash == hash_reset_token(token),
        PasswordResetToken.used == False
    ).first()

    if not token_record:
        raise HTTPException(
            status_code=400,
            detail="Invalid or already used reset link."
        )

    now = datetime.now(timezone.utc)
    expiry = token_record.expires_at

    if expiry.tzinfo is None:
        expiry = expiry.replace(tzinfo=timezone.utc)

    if expiry <= now:
        raise HTTPException(
            status_code=400,
            detail="Reset link has expired. Please request another."
        )

    user = db.query(User).filter(
        User.id == token_record.user_id,
        User.role == "student"
    ).first()

    if not user:
        raise HTTPException(
            status_code=400,
            detail="Invalid reset link."
        )

    user.password = hash_password(new_password)
    token_record.used = True

    db.commit()

    return {
        "message": "Password reset successfully. Please log in."
    }
