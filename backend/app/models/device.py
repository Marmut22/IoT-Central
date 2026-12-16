
from datetime import datetime, timezone

from sqlalchemy import Column, DateTime, Integer, String
from sqlalchemy.orm import relationship

from backend.app.database.session import Base


class Device(Base):
    __tablename__ = "devices"

    id = Column(Integer, primary_key=True, index=True)

    device_id = Column(
        String(100),
        unique=True,
        index=True,
        nullable=False,
    )

    name = Column(String(100), nullable=False)
    device_type = Column(String(50), default="ESP32")
    location = Column(String(150), nullable=True)

    status = Column(String(20), default="offline")

    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
    )

    readings = relationship(
        "SensorReading",
        back_populates="device",
        cascade="all, delete-orphan",
    )
