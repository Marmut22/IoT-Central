
from contextlib import asynccontextmanager

from fastapi import FastAPI

from backend.app.database.session import Base, engine
from backend.app import models
from backend.app.api import devices, readings


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="IoT Central API",
    description="IoT device monitoring and management platform",
    version="1.0.0",
    lifespan=lifespan,
)

app.include_router(
    devices.router,
    prefix="/api/v1",
)

app.include_router(
    readings.router,
    prefix="/api/v1",
)


@app.get("/")
async def root():
    return {
        "name": "IoT Central",
        "status": "online",
        "version": "1.0.0",
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "iot-central-api",
    }


@app.get("/database/health")
async def database_health():
    try:
        with engine.connect() as connection:
            connection.exec_driver_sql("SELECT 1")

        return {
            "status": "connected",
            "database": "SQLite",
        }

    except Exception:
        return {
            "status": "error",
            "database": "SQLite",
        }
