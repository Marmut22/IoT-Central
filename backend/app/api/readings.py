
from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from backend.app.database.session import get_db
from backend.app.models.device import Device
from backend.app.models.sensor_reading import SensorReading
from backend.app.schemas import (
    SensorReadingCreate,
    SensorReadingResponse,
)

router = APIRouter(prefix="/devices", tags=["Sensor Readings"])


@router.post(
    "/{device_id}/readings",
    response_model=SensorReadingResponse,
    status_code=201,
)
def create_reading(
    device_id: str,
    payload: SensorReadingCreate,
    db: Session = Depends(get_db),
):
    if (
        payload.temperature is None
        and payload.humidity is None
    ):
        raise HTTPException(
            status_code=422,
            detail="At least one sensor value is required",
        )

    device = db.query(Device).filter(
        Device.device_id == device_id
    ).first()

    if not device:
        raise HTTPException(
            status_code=404,
            detail="Device not found",
        )

    reading = SensorReading(
        device_id=device.id,
        **payload.model_dump(),
    )

    device.status = "online"

    db.add(reading)
    db.commit()
    db.refresh(reading)

    return reading


@router.get(
    "/{device_id}/readings",
    response_model=list[SensorReadingResponse],
)
def get_readings(
    device_id: str,
    limit: int = Query(default=50, ge=1, le=500),
    db: Session = Depends(get_db),
):
    device = db.query(Device).filter(
        Device.device_id == device_id
    ).first()

    if not device:
        raise HTTPException(
            status_code=404,
            detail="Device not found",
        )

    return (
        db.query(SensorReading)
        .filter(SensorReading.device_id == device.id)
        .order_by(SensorReading.recorded_at.desc())
        .limit(limit)
        .all()
    )
