from sqlalchemy.orm import Session
from app.models.ride import Ride
from app.models.user import Customer
from app.services.mapbox_service import get_distance_duration

BASE_FARE = 50
PER_KM_RATE = 12
PER_MIN_RATE = 2


def estimate_fare(data):
    result = get_distance_duration(
        (data.pickup_lat, data.pickup_lng),
        (data.drop_lat, data.drop_lng),
    )

    fare = (
        BASE_FARE
        + result["distance_km"] * PER_KM_RATE
        + result["duration_min"] * PER_MIN_RATE
    )

    return {
        "distance_km": round(result["distance_km"], 2),
        "duration_min": round(result["duration_min"], 2),
        "fare": round(fare, 2),
    }


def create_ride(db: Session, user: Customer, data):
    fare_data = estimate_fare(data)

    ride = Ride(
        customer_id=user.id,
        pickup_address=data.pickup_address,
        drop_address=data.drop_address,
        pickup_lat=data.pickup_lat,
        pickup_lng=data.pickup_lng,
        drop_lat=data.drop_lat,
        drop_lng=data.drop_lng,
        distance_km=fare_data["distance_km"],
        fare_amount=fare_data["fare"],
        status="REQUESTED",
    )

    db.add(ride)
    db.commit()
    db.refresh(ride)
    return ride



def cancel_ride(db: Session, user: Customer, ride_id: int):
    ride = db.query(Ride).filter(
        Ride.id == ride_id,
        Ride.customer_id == user.id,
        Ride.status.in_(["REQUESTED", "ACCEPTED"])
    ).first()

    if not ride:
        return None

    ride.status = "CANCELLED"
    db.commit()
    db.refresh(ride)
    return ride


def get_ride_status(db: Session, user: Customer, ride_id: int):
    return db.query(Ride).filter(
        Ride.id == ride_id,
        Ride.customer_id == user.id
    ).first()


def get_active_ride(db: Session, user: Customer):
    return db.query(Ride).filter(
        Ride.customer_id == user.id,
        Ride.status.in_(["REQUESTED", "ACCEPTED", "STARTED"])
    ).first()


def get_ride_history(db: Session, user: Customer):
    return db.query(Ride).filter(
        Ride.customer_id == user.id
    ).order_by(Ride.created_at.desc()).all()
