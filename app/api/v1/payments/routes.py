from fastapi import APIRouter

router = APIRouter(prefix="/payment", tags=["Payment"])

@router.get("/methods")
def payment_methods():
    return []

@router.post("/add-card")
def add_card():
    return {}

@router.post("/remove-card")
def remove_card():
    return {}

@router.post("/pay")
def pay():
    return {}

@router.get("/invoice/{ride_id}")
def invoice(ride_id: int):
    return {}
