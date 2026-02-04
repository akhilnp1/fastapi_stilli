from sqlalchemy.orm import Session
from datetime import datetime

from app.models.user import Customer
from app.utils.hashing import hash_password, verify_password
from app.utils.jwt import create_access_token
from app.utils.helpers import generate_otp, otp_expiry_time


def signup_user(db: Session, data):
    existing = db.query(Customer).filter(
        (Customer.email == data.email) | (Customer.phone == data.phone)
    ).first()

    if existing:
        raise ValueError("User already exists")

    otp = generate_otp()

    user = Customer(
        name=data.name,
        email=data.email,
        phone=data.phone,
        password=hash_password(data.password),
        otp_code=otp,
        otp_expires_at=otp_expiry_time()
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    # In real app → send SMS here
    print(f"OTP for {user.phone}: {otp}")

    return user


def verify_user_otp(db: Session, phone: str, otp: str):
    user = db.query(Customer).filter(Customer.phone == phone).first()

    if not user:
        raise ValueError("User not found")

    if user.otp_code != otp:
        raise ValueError("Invalid OTP")

    if user.otp_expires_at < datetime.utcnow():
        raise ValueError("OTP expired")

    user.is_verified = True
    user.otp_code = None
    user.otp_expires_at = None

    db.commit()
    return True


def resend_otp(db: Session, phone: str):
    user = db.query(Customer).filter(Customer.phone == phone).first()

    if not user:
        raise ValueError("User not found")

    otp = generate_otp()
    user.otp_code = otp
    user.otp_expires_at = otp_expiry_time()

    db.commit()

    print(f"Resent OTP for {user.phone}: {otp}")
    return True


def login_user(db: Session, data):
    user = db.query(Customer).filter(Customer.email == data.email).first()

    if not user:
        raise ValueError("Invalid credentials")

    if not verify_password(data.password, user.password):
        raise ValueError("Invalid credentials")

    if not user.is_verified:
        raise ValueError("User not verified")

    token = create_access_token({"user_id": user.id})
    return token


from sqlalchemy.orm import Session
from fastapi import UploadFile
import os, uuid

from app.models.user import Customer


def get_user_profile(user: Customer):
    return user


def update_user_profile(db: Session, user: Customer, name: str):
    user.name = name
    db.commit()
    db.refresh(user)
    return user


def update_user_photo(db: Session, user: Customer, file: UploadFile):
    upload_dir = "uploads/profile_photos"
    os.makedirs(upload_dir, exist_ok=True)

    filename = f"{uuid.uuid4()}_{file.filename}"
    file_path = os.path.join(upload_dir, filename)

    with open(file_path, "wb") as f:
        f.write(file.file.read())

    user.profile_photo = file_path
    db.commit()
    db.refresh(user)

    return file_path
