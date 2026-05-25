import json

import paho.mqtt.client as mqtt

from src.iot_pipeline.anomaly import evaluate_reading, load_or_train_model
from src.iot_pipeline.config import MQTT_HOST, MQTT_PORT, MQTT_TOPIC
from src.iot_pipeline.storage import EventStorage


model = load_or_train_model()
storage = EventStorage()


def on_connect(client, userdata, flags, reason_code, properties=None):
    print(f"Connected to MQTT broker with reason code: {reason_code}")
    client.subscribe(MQTT_TOPIC)
    print(f"Subscribed to topic: {MQTT_TOPIC}")


def on_message(client, userdata, message):
    try:
        reading = json.loads(message.payload.decode("utf-8"))
        result = evaluate_reading(reading, model=model)
        storage.write_event(reading, result)

        status = "ANOMALY" if result.is_anomaly else "NORMAL"
        print(
            f"{status} | health={result.health_score} | severity={result.severity} | "
            f"flags={result.rule_flags} | reading={reading}"
        )
    except Exception as exc:
        print(f"Failed to process message: {exc}")


def main() -> None:
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    client.on_connect = on_connect
    client.on_message = on_message

    print(f"Connecting to MQTT broker mqtt://{MQTT_HOST}:{MQTT_PORT}")
    client.connect(MQTT_HOST, MQTT_PORT, keepalive=60)
    client.loop_forever()


if __name__ == "__main__":
    main()
