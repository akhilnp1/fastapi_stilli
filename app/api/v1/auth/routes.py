from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.v1.auth.schemas import (
    UserSignupSchema,
    UserLoginSchema,
    OTPVerifySchema,
    OTPResendSchema
)
from app.api.v1.auth.services import (
    signup_user,
    verify_user_otp,
    resend_otp,
    login_user
)
from app.config.database import get_db


from fastapi import Depends, UploadFile, File

from app.config.database import get_db
from app.utils.jwt import get_current_user
from app.models.user import Customer
from app.api.v1.auth.schemas import UserProfileResponse, ProfileUpdateSchema
from app.api.v1.auth.services import (
    get_user_profile,
    update_user_profile,
    update_user_photo,
)



router = APIRouter(prefix="/auth/user", tags=["User Auth"])


@router.post("/signup")
def signup(data: UserSignupSchema, db: Session = Depends(get_db)):
    try:
        user = signup_user(db, data)
        return {"message": "Signup successful. OTP sent."}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/verify-otp")
def verify_otp(data: OTPVerifySchema, db: Session = Depends(get_db)):
    try:
        verify_user_otp(db, data.phone, data.otp)
        return {"message": "OTP verified successfully"}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/resend-otp")
def resend(data: OTPResendSchema, db: Session = Depends(get_db)):
    try:
        resend_otp(db, data.phone)
        return {"message": "OTP resent"}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/login")
def login(data: UserLoginSchema, db: Session = Depends(get_db)):
    try:
        token = login_user(db, data)
        return {"access_token": token}
    except ValueError as e:
        raise HTTPException(status_code=401, detail=str(e))

@router.get("/profile", response_model=UserProfileResponse)
def user_profile(
    current_user: Customer = Depends(get_current_user)
):
    return get_user_profile(current_user)



@router.put("/profile/update", response_model=UserProfileResponse)
def user_profile_update(
    data: ProfileUpdateSchema,
    db: Session = Depends(get_db),
    current_user: Customer = Depends(get_current_user)
):
    return update_user_profile(db, current_user, data.name)



@router.put("/update-photo")
def user_update_photo(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: Customer = Depends(get_current_user)
):
    path = update_user_photo(db, current_user, file)
    return {
        "message": "Photo updated successfully",
        "profile_photo": path
    }


# DRIVER AUTH
@router.post("/driver/signup")
def driver_signup():
    return {"message": "Driver signup"}

@router.post("/driver/login")
def driver_login():
    return {"message": "Driver login"}

@router.post("/driver/verify-otp")
def driver_verify_otp():
    return {"message": "Driver OTP verified"}

@router.post("/driver/resend-otp")
def driver_resend_otp():
    return {"message": "Driver OTP resent"}

@router.get("/driver/profile")
def driver_profile():
    return {"profile": {}}

@router.put("/driver/profile/update")
def driver_profile_update():
    return {"message": "Driver profile updated"}

@router.post("/driver/upload-documents")
def driver_upload_documents():
    return {"message": "Documents uploaded"}

@router.get("/driver/document-status")
def driver_document_status():
    return {"status": "pending"}
