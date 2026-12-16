
import json
from pathlib import Path
from datetime import datetime, timezone

REGISTRY_FILE = Path("data/devices.json")


def load_devices():
    if not REGISTRY_FILE.exists():
        return {}

    with open(REGISTRY_FILE, "r") as file:
        return json.load(file)


def save_devices(devices):
    REGISTRY_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(REGISTRY_FILE, "w") as file:
        json.dump(devices, file, indent=4)


def register_device(device_id, name, device_type):
    devices = load_devices()

    if device_id in devices:
        print(f"Device {device_id} already registered.")
        return

    devices[device_id] = {
        "name": name,
        "device_type": device_type,
        "status": "registered",
        "registered_at": datetime.now(timezone.utc).isoformat()
    }

    save_devices(devices)
    print(f"Device {device_id} registered successfully.")


def list_devices():
    devices = load_devices()

    if not devices:
        print("No devices registered.")
        return

    for device_id, info in devices.items():
        print(f"\nDevice ID: {device_id}")
        print(f"Name: {info['name']}")
        print(f"Type: {info['device_type']}")
        print(f"Status: {info['status']}")


if __name__ == "__main__":
    register_device(
        "ESP32-001",
        "ESP32 Sensor Node 001",
        "ESP32"
    )

    list_devices()
