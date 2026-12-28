from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func

from app.database import Base


class Vehicle(Base):
    __tablename__ = "vehicles"

    id = Column(Integer, primary_key=True, index=True)

    registration_number = Column(
        String(20),
        unique=True,
        nullable=False
    )

    make = Column(String(100), nullable=False)
    model = Column(String(100), nullable=False)
    year = Column(Integer)

    fuel_type = Column(String(30))
    status = Column(String(30), default="Available")

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )