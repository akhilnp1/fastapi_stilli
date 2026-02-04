from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, TIMESTAMP
from app.config.database import Base

class Vehicle(Base):
    __tablename__ = "vehicles"

    id = Column(Integer, primary_key=True)
    driver_id = Column(Integer, ForeignKey("drivers.id"))
    vehicle_type = Column(String(50))
    vehicle_number = Column(String(50))
    model = Column(String(50))
    color = Column(String(30))
    seat_capacity = Column(Integer)
    is_active = Column(Boolean, default=True)
    created_at = Column(TIMESTAMP)
