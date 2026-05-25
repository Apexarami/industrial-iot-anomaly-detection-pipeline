from dataclasses import dataclass
from typing import Dict

import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest

from src.iot_pipeline.config import FEATURE_COLUMNS, MODEL_PATH


@dataclass
class AnomalyResult:
    is_anomaly: bool
    health_score: float
    rule_flags: list[str]
    model_score: float
    severity: str


def generate_normal_training_data(rows: int = 1500) -> pd.DataFrame:
    rng = np.random.default_rng(42)

    return pd.DataFrame(
        {
            "temperature_c": rng.normal(63, 3.5, rows),
            "vibration_mm_s": rng.normal(3.2, 0.5, rows),
            "current_a": rng.normal(22, 1.6, rows),
            "pressure_bar": rng.normal(6.8, 0.22, rows),
            "speed_rpm": rng.normal(1450, 45, rows),
        }
    )


def train_isolation_forest() -> IsolationForest:
    data = generate_normal_training_data()

    model = IsolationForest(
        n_estimators=180,
        contamination=0.06,
        random_state=42,
    )
    model.fit(data[FEATURE_COLUMNS])

    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, MODEL_PATH)
    return model


def load_or_train_model() -> IsolationForest:
    if MODEL_PATH.exists():
        return joblib.load(MODEL_PATH)
    return train_isolation_forest()


def evaluate_reading(reading: Dict, model: IsolationForest | None = None) -> AnomalyResult:
    if model is None:
        model = load_or_train_model()

    row = pd.DataFrame([reading], columns=FEATURE_COLUMNS)

    model_prediction = int(model.predict(row)[0])
    raw_score = float(model.decision_function(row)[0])

    rule_flags = rule_based_flags(reading)

    model_risk = 1.0 if model_prediction == -1 else 0.0
    rule_risk = min(len(rule_flags) / 4, 1.0)

    # raw_score is usually higher for normal data. Convert it into a human readable risk score.
    normalized_model_risk = min(max((0.08 - raw_score) / 0.18, 0), 1)
    combined_risk = 0.55 * normalized_model_risk + 0.45 * rule_risk
    health_score = round(float(max(0, 100 - combined_risk * 100)), 2)

    is_anomaly = model_prediction == -1 or len(rule_flags) >= 2 or health_score < 65

    if health_score < 45:
        severity = "critical"
    elif health_score < 70:
        severity = "warning"
    else:
        severity = "normal"

    return AnomalyResult(
        is_anomaly=is_anomaly,
        health_score=health_score,
        rule_flags=rule_flags,
        model_score=round(raw_score, 4),
        severity=severity,
    )


def rule_based_flags(reading: Dict) -> list[str]:
    flags = []

    if reading["temperature_c"] > 78:
        flags.append("high_temperature")

    if reading["vibration_mm_s"] > 6.5:
        flags.append("high_vibration")

    if reading["current_a"] > 29:
        flags.append("high_current")

    if reading["pressure_bar"] < 6.1:
        flags.append("low_pressure")

    if reading["speed_rpm"] < 1300 or reading["speed_rpm"] > 1600:
        flags.append("speed_out_of_range")

    return flags
