
from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field


class DeviceCreate(BaseModel):
    device_id: str = Field(min_length=3, max_length=100)
    name: str = Field(min_length=2, max_length=100)
    device_type: str = "ESP32"
    location: str | None = None


class DeviceResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    device_id: str
    name: str
    device_type: str
    location: str | None
    status: str
    created_at: datetime


class SensorReadingCreate(BaseModel):
    temperature: float | None = Field(
        default=None,
        ge=-50,
        le=150,
    )

    humidity: float | None = Field(
        default=None,
        ge=0,
        le=100,
    )


class SensorReadingResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    device_id: int
    temperature: float | None
    humidity: float | None
    recorded_at: datetime
