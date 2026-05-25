import csv
import json
from pathlib import Path
from typing import Dict

from influxdb_client import InfluxDBClient, Point, WriteOptions

from src.iot_pipeline.config import (
    CSV_LOG_PATH,
    INFLUX_BUCKET,
    INFLUX_ORG,
    INFLUX_TOKEN,
    INFLUX_URL,
)


class EventStorage:
    def __init__(self) -> None:
        self.influx_available = False
        self.client = None
        self.write_api = None

        try:
            self.client = InfluxDBClient(
                url=INFLUX_URL,
                token=INFLUX_TOKEN,
                org=INFLUX_ORG,
                timeout=3000,
            )
            health = self.client.health()
            self.influx_available = health.status == "pass"
            if self.influx_available:
                self.write_api = self.client.write_api(write_options=WriteOptions(batch_size=1))
        except Exception:
            self.influx_available = False

        CSV_LOG_PATH.parent.mkdir(parents=True, exist_ok=True)

    def write_event(self, reading: Dict, result) -> None:
        self._write_csv(reading, result)

        if self.influx_available and self.write_api is not None:
            self._write_influx(reading, result)

    def _write_csv(self, reading: Dict, result) -> None:
        fieldnames = [
            "timestamp",
            "machine_id",
            "temperature_c",
            "vibration_mm_s",
            "current_a",
            "pressure_bar",
            "speed_rpm",
            "operating_state",
            "is_anomaly",
            "health_score",
            "severity",
            "rule_flags",
            "model_score",
        ]

        file_exists = CSV_LOG_PATH.exists()

        with CSV_LOG_PATH.open("a", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            if not file_exists:
                writer.writeheader()

            writer.writerow(
                {
                    **reading,
                    "is_anomaly": result.is_anomaly,
                    "health_score": result.health_score,
                    "severity": result.severity,
                    "rule_flags": json.dumps(result.rule_flags),
                    "model_score": result.model_score,
                }
            )

    def _write_influx(self, reading: Dict, result) -> None:
        point = (
            Point("machine_health")
            .tag("machine_id", reading["machine_id"])
            .tag("severity", result.severity)
            .field("temperature_c", float(reading["temperature_c"]))
            .field("vibration_mm_s", float(reading["vibration_mm_s"]))
            .field("current_a", float(reading["current_a"]))
            .field("pressure_bar", float(reading["pressure_bar"]))
            .field("speed_rpm", float(reading["speed_rpm"]))
            .field("health_score", float(result.health_score))
            .field("is_anomaly", int(result.is_anomaly))
            .field("model_score", float(result.model_score))
        )

        self.write_api.write(
            bucket=INFLUX_BUCKET,
            org=INFLUX_ORG,
            record=point,
        )
