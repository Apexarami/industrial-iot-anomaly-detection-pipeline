from src.iot_pipeline.anomaly import evaluate_reading, train_isolation_forest


def test_normal_reading_is_high_health():
    model = train_isolation_forest()

    reading = {
        "temperature_c": 63.0,
        "vibration_mm_s": 3.1,
        "current_a": 22.5,
        "pressure_bar": 6.8,
        "speed_rpm": 1450.0,
    }

    result = evaluate_reading(reading, model=model)

    assert result.health_score >= 60
    assert result.severity in {"normal", "warning"}


def test_anomalous_reading_is_detected():
    model = train_isolation_forest()

    reading = {
        "temperature_c": 91.0,
        "vibration_mm_s": 10.2,
        "current_a": 35.0,
        "pressure_bar": 5.8,
        "speed_rpm": 1620.0,
    }

    result = evaluate_reading(reading, model=model)

    assert result.is_anomaly is True
    assert result.health_score < 70
    assert len(result.rule_flags) >= 3
