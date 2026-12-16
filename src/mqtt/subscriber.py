
import paho.mqtt.client as mqtt

BROKER = "localhost"
PORT = 1883
TOPIC = "iot-central/devices/ESP32-001/telemetry"


def on_connect(client, userdata, flags, reason_code, properties):
    print(f"Connected with result: {reason_code}")
    client.subscribe(TOPIC)
    print(f"Subscribed to: {TOPIC}")


def on_message(client, userdata, message):
    payload = message.payload.decode()
    print(f"[{message.topic}] {payload}")


client = mqtt.Client(
    callback_api_version=mqtt.CallbackAPIVersion.VERSION2,
    client_id="iot-central-subscriber"
)

client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER, PORT, 60)
client.loop_forever()
