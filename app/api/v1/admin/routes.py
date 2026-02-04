from fastapi import APIRouter

router = APIRouter(prefix="/admin", tags=["Admin"])

@router.get("/users")
def users():
    return []

@router.get("/drivers")
def drivers():
    return []

@router.put("/driver/approval")
def approve_driver():
    return {}

@router.put("/driver/block")
def block_driver():
    return {}

@router.put("/user/block")
def block_user():
    return {}

@router.get("/rides")
def rides():
    return []

@router.get("/rides/{ride_id}")
def ride_details(ride_id: int):
    return {}

@router.put("/rides/cancel")
def cancel_ride():
    return {}

@router.get("/transactions")
def transactions():
    return []
