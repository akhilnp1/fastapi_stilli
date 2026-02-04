from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime
from sqlalchemy.sql import func
from app.config.database import Base

class Ride(Base):
    __tablename__ = "rides"

    id = Column(Integer, primary_key=True, index=True)

    customer_id = Column(Integer, ForeignKey("customers.id"), nullable=False)

    pickup_address = Column(String(255))
    drop_address = Column(String(255))

    pickup_lat = Column(Float)
    pickup_lng = Column(Float)
    drop_lat = Column(Float)
    drop_lng = Column(Float)

    distance_km = Column(Float)
    fare_amount = Column(Float)

    status = Column(String(30), default="REQUESTED")

    created_at = Column(DateTime(timezone=True), server_default=func.now())
