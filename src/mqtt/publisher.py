
import json
import time
import random
import paho.mqtt.client as mqtt

BROKER = "localhost"
PORT = 1883
TOPIC = "iot-central/devices/ESP32-001/telemetry"

client = mqtt.Client(
    callback_api_version=mqtt.CallbackAPIVersion.VERSION2,
    client_id="esp32-001-simulator"
)

client.connect(BROKER, PORT, 60)
client.loop_start()

try:
    while True:
        data = {
            "device_id": "ESP32-001",
            "temperature": round(random.uniform(25, 35), 2),
            "humidity": round(random.uniform(50, 80), 2),
            "timestamp": int(time.time())
        }

        payload = json.dumps(data)
        client.publish(TOPIC, payload)

        print(f"Published: {payload}")
        time.sleep(5)

except KeyboardInterrupt:
    print("Publisher stopped.")

finally:
    client.loop_stop()
    client.disconnect()
