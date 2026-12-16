
from fastapi.testclient import TestClient

from backend.app.main import app

client = TestClient(app)


def test_create_device():
    response = client.post(
        "/api/v1/devices/",
        json={
            "device_id": "TEST-ESP32-001",
            "name": "Test Sensor",
            "device_type": "ESP32",
            "location": "Lab",
        },
    )

    assert response.status_code == 201
    assert response.json()["device_id"] == "TEST-ESP32-001"


def test_duplicate_device():
    payload = {
        "device_id": "DUPLICATE-001",
        "name": "Duplicate Test",
    }

    first = client.post("/api/v1/devices/", json=payload)
    second = client.post("/api/v1/devices/", json=payload)

    assert first.status_code == 201
    assert second.status_code == 409
