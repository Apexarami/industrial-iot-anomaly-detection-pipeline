from pathlib import Path
import os

from dotenv import load_dotenv

load_dotenv()

MQTT_HOST = os.getenv("MQTT_HOST", "localhost")
MQTT_PORT = int(os.getenv("MQTT_PORT", "1883"))
MQTT_TOPIC = os.getenv("MQTT_TOPIC", "factory/machine01/sensors")

INFLUX_URL = os.getenv("INFLUX_URL", "http://localhost:8086")
INFLUX_TOKEN = os.getenv("INFLUX_TOKEN", "industrial-demo-token")
INFLUX_ORG = os.getenv("INFLUX_ORG", "demo-org")
INFLUX_BUCKET = os.getenv("INFLUX_BUCKET", "machine-health")

MODEL_PATH = Path("models/isolation_forest_machine_health.joblib")
CSV_LOG_PATH = Path("data/anomaly_events.csv")

FEATURE_COLUMNS = [
    "temperature_c",
    "vibration_mm_s",
    "current_a",
    "pressure_bar",
    "speed_rpm",
]
