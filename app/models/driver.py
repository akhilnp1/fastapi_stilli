from sqlalchemy import Column, Integer, String, Boolean, TIMESTAMP
from app.config.database import Base

class Driver(Base):
    __tablename__ = "drivers"

    id = Column(Integer, primary_key=True)
    name = Column(String(100))
    email = Column(String(100), unique=True)
    phone = Column(String(15))
    password = Column(String(255))
    is_active = Column(Boolean, default=True)
    created_at = Column(TIMESTAMP)
