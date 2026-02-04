from fastapi import APIRouter, Depends, HTTPException,status
from sqlalchemy.orm import Session

from app.config.database import get_db
from app.utils.jwt import get_current_user
from app.models.user import Customer
from app.api.v1.rides.schemas import (
    FareEstimateSchema,
    RideCreateSchema,
    RideResponseSchema,
    RideCancelSchema,
)
from app.api.v1.rides.services import (
    estimate_fare,
    create_ride,
    cancel_ride,
    get_ride_status,
    get_active_ride,
    get_ride_history,
)

router = APIRouter(prefix="/ride", tags=["Ride"])




@router.post("/fare-estimate")
def fare_estimate(data: FareEstimateSchema):
    return estimate_fare(data)



@router.post("/create")
def create_new_ride(
    data: RideCreateSchema,
    db: Session = Depends(get_db),
    current_user: Customer = Depends(get_current_user),
):
    ride = create_ride(db, current_user, data)

    return {
        "ride_id": ride.id,
        "status": ride.status,
        "distance_km": ride.distance_km,
        "fare_amount": ride.fare_amount,
    }




@router.post("/cancel")
def cancel_ride_api(
    data: RideCancelSchema,
    db: Session = Depends(get_db),
    current_user: Customer = Depends(get_current_user),
):
    ride = cancel_ride(db, current_user, data.ride_id)

    if not ride:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Ride not found or cannot be cancelled",
        )

    return {
        "message": "Ride cancelled successfully",
        "ride_id": ride.id,
        "status": ride.status
    }


@router.get("/status/{ride_id}", response_model=RideResponseSchema)
def ride_status(
    ride_id: int,
    db: Session = Depends(get_db),
    current_user: Customer = Depends(get_current_user),
):
    ride = get_ride_status(db, current_user, ride_id)
    if not ride:
        raise HTTPException(status_code=404, detail="Ride not found")
    return ride


@router.get("/active", response_model=RideResponseSchema | None)
def active_ride(
    db: Session = Depends(get_db),
    current_user: Customer = Depends(get_current_user),
):
    return get_active_ride(db, current_user)


@router.get("/history", response_model=list[RideResponseSchema])
def ride_history(
    db: Session = Depends(get_db),
    current_user: Customer = Depends(get_current_user),
):
    return get_ride_history(db, current_user)

