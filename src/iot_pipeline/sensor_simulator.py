import json
import random
import time

import paho.mqtt.client as mqtt

from src.iot_pipeline.config import MQTT_HOST, MQTT_PORT, MQTT_TOPIC
from src.iot_pipeline.sensor_schema import SensorReading


def generate_reading(step: int) -> SensorReading:
    anomaly_window = step % 75 in range(58, 67)

    if anomaly_window:
        temperature = random.gauss(88, 4)
        vibration = random.gauss(9.5, 1.2)
        current = random.gauss(34, 2.8)
        pressure = random.gauss(5.9, 0.35)
        state = "stress"
    else:
        temperature = random.gauss(63, 3.2)
        vibration = random.gauss(3.2, 0.6)
        current = random.gauss(22, 1.8)
        pressure = random.gauss(6.8, 0.22)
        state = "normal"

    speed = random.gauss(1450, 45)

    return SensorReading(
        machine_id="machine_01",
        timestamp=SensorReading.now_iso(),
        temperature_c=round(temperature, 2),
        vibration_mm_s=round(max(vibration, 0), 2),
        current_a=round(max(current, 0), 2),
        pressure_bar=round(max(pressure, 0), 2),
        speed_rpm=round(max(speed, 0), 2),
        operating_state=state,
    )


def main() -> None:
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    client.connect(MQTT_HOST, MQTT_PORT, keepalive=60)

    print(f"Publishing sensor data to mqtt://{MQTT_HOST}:{MQTT_PORT}/{MQTT_TOPIC}")
    step = 0

    while True:
        reading = generate_reading(step)
        payload = reading.to_json()
        client.publish(MQTT_TOPIC, payload)
        print(payload)
        step += 1
        time.sleep(1)


if __name__ == "__main__":
    main()
