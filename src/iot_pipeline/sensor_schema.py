from dataclasses import dataclass, asdict
from datetime import datetime, timezone
import json


@dataclass
class SensorReading:
    machine_id: str
    timestamp: str
    temperature_c: float
    vibration_mm_s: float
    current_a: float
    pressure_bar: float
    speed_rpm: float
    operating_state: str

    def to_json(self) -> str:
        return json.dumps(asdict(self))

    @staticmethod
    def now_iso() -> str:
        return datetime.now(timezone.utc).isoformat()
