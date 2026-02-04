from pydantic import BaseModel, EmailStr

class UserSignupSchema(BaseModel):
    name: str
    email: EmailStr
    phone: str
    password: str


class UserLoginSchema(BaseModel):
    email: EmailStr
    password: str


class OTPVerifySchema(BaseModel):
    phone: str
    otp: str


class OTPResendSchema(BaseModel):
    phone: str
    

from typing import Optional

class UserProfileResponse(BaseModel):
    id: int
    name: str
    email: str
    phone: str
    profile_photo: Optional[str] = None
    is_verified: bool

    class Config:
        from_attributes = True



class ProfileUpdateSchema(BaseModel):
    name: str
