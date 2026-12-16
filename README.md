# IoT-Central

**An Open-Source IoT Platform for Device Management, MQTT Communication, and Real-Time Telemetry.**

IoT-Central is a Python-based Internet of Things (IoT) platform designed to manage connected devices, handle MQTT-based communication, and collect sensor telemetry.

The project aims to provide a centralized foundation for monitoring and managing IoT devices, starting with ESP32-based sensor nodes.

## Features

- **MQTT Communication** — Message exchange using the Eclipse Mosquitto MQTT broker.
- **Device Registry** — Register and manage IoT devices using unique device IDs.
- **Telemetry Simulation** — Simulate sensor data transmission through Python.
- **Publisher & Subscriber** — Send and receive MQTT messages using Paho MQTT.
- **Backend Foundation** — Modular backend structure for device and sensor-reading management.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| MQTT | IoT messaging protocol |
| Eclipse Mosquitto | MQTT broker |
| Paho MQTT | Python MQTT client |
| JSON | Data serialization and local registry storage |
| Git | Version control |

## Project Structure

```text
IoT-Central/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── database/
│   │   ├── models/
│   │   ├── services/
│   │   ├── main.py
│   │   └── schemas.py
│   └── tests/
│
├── data/
│   └── devices.json
│
├── docs/
│   ├── firmware/
│   ├── frontend/
│   └── infrastructure/
│
├── scripts/
│
├── src/
│   ├── mqtt/
│   │   ├── publisher.py
│   │   └── subscriber.py
│   │
│   └── registry/
│       └── device_registry.py
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/Marmut22/IoT-Central.git
cd IoT-Central
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows Git Bash:

```bash
source .venv/Scripts/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Install and Start Mosquitto

Install Eclipse Mosquitto and ensure the MQTT broker is running locally on port `1883`.

### 5. Run the MQTT Subscriber

Open a terminal:

```bash
python src/mqtt/subscriber.py
```

### 6. Run the MQTT Publisher

Open another terminal:

```bash
python src/mqtt/publisher.py
```

The publisher will simulate an IoT device transmitting temperature and humidity readings.

The subscriber will receive and display the incoming MQTT messages.

## Device Registry

Register and manage devices using:

```bash
python src/registry/device_registry.py
```

Example device:

| Property | Value |
|---|---|
| Device ID | ESP32-001 |
| Name | ESP32 Sensor Node 001 |
| Device Type | ESP32 |
| Status | registered |

Device registration data is stored locally in JSON format.

## MQTT Architecture

```text
       IoT Device
          |
          v
    MQTT Publisher
          |
          v
    Mosquitto Broker
          |
          v
    MQTT Subscriber
          |
          v
    Telemetry Processing
          |
          v
      IoT-Central
```

*The current implementation uses a Python-based device simulator. Physical ESP32 integration is part of the planned development.*

## Roadmap

- [x] Initialize project structure
- [x] Set up Python environment
- [x] Install Mosquitto MQTT broker
- [x] Implement MQTT Publisher
- [x] Implement MQTT Subscriber
- [x] Create basic Device Registry
- [ ] Integrate MQTT with Device Registry
- [ ] Implement telemetry database storage
- [ ] Develop device monitoring API
- [ ] Integrate physical ESP32 devices
- [ ] Build a web-based monitoring dashboard
- [ ] Implement real-time device status monitoring

## Project Status

**Active Development**

IoT-Central is currently under development. Features and architecture may evolve as the project progresses.

## Author

**Marmut22**

GitHub: https://github.com/Marmut22

---

*Built as an ongoing exploration of IoT systems, backend development, and network communication.*
