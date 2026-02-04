from pydantic import BaseModel
from datetime import datetime


class RideLocation(BaseModel):
    pickup_lat: float
    pickup_lng: float
    drop_lat: float
    drop_lng: float


class FareEstimateSchema(RideLocation):
    pickup_address: str
    drop_address: str


class RideCreateSchema(FareEstimateSchema):
    pass


class RideResponseSchema(BaseModel):
    id: int
    pickup_address: str
    drop_address: str
    distance_km: float
    fare_amount: float
    status: str
    created_at: datetime

    class Config:
        from_attributes = True

class RideCancelSchema(BaseModel):
    ride_id: int