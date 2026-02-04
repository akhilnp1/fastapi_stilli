from fastapi import APIRouter

router = APIRouter(prefix="/notifications", tags=["Notifications"])

@router.post("/register-device")
def register_device():
    return {}

@router.get("/list")
def list_notifications():
    return []

@router.put("/mark-read")
def mark_read():
    return {}

@router.post("/chat/send")
def chat_send():
    return {}

@router.get("/chat/messages/{ride_id}")
def chat_messages(ride_id: int):
    return []

@router.post("/call/initiate")
def call():
    return {}
