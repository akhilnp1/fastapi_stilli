from fastapi import APIRouter

router = APIRouter(prefix="/driver", tags=["Driver"])

@router.post("/online")
def driver_online():
    return {"status": "online"}

@router.post("/offline")
def driver_offline():
    return {"status": "offline"}

@router.post("/update-location")
def driver_update_location():
    return {}

@router.get("/ride-requests")
def ride_requests():
    return []

@router.post("/ride/accept")
def accept_ride():
    return {}

@router.post("/ride/reject")
def reject_ride():
    return {}

@router.post("/arrival")
def arrival():
    return {}

@router.post("/start-trip")
def start_trip():
    return {}

@router.post("/end-trip")
def end_trip():
    return {}

@router.post("/cancel-trip")
def cancel_trip():
    return {}

# from fastapi import APIRouter

# router = APIRouter(prefix="/driver", tags=["Driver"])

# @router.get("/nearby")
# def nearby_drivers(lat: float, lng: float):
#     return {"drivers": []}
