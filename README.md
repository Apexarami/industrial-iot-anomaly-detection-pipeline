# Industrial IoT Anomaly Detection Pipeline

A real time industrial IoT monitoring project for detecting abnormal machine behavior from simulated sensor streams. The project uses MQTT for streaming, Python for anomaly detection, InfluxDB for time series storage, and Grafana for dashboard visualization.

This project is different from a normal web app. It demonstrates a small industrial data pipeline with streaming sensor data, machine health scoring, anomaly detection, and dashboard monitoring.

## Features

- Simulated industrial machine sensor stream
- MQTT based data transmission
- Real time anomaly detection service
- Rule based and machine learning based anomaly scoring
- Optional InfluxDB time series storage
- Grafana dashboard provisioning
- CSV fallback logging when InfluxDB is unavailable
- Docker Compose setup for Mosquitto, InfluxDB, and Grafana
- Pytest tests for anomaly detection logic
- GitHub Actions CI

## System flow

```text
Machine sensor simulator
    |
    v
MQTT broker
    |
    v
Anomaly detector service
    |
    +--> CSV fallback log
    |
    +--> InfluxDB time series storage
              |
              v
          Grafana dashboard
```

## Quick start without Docker

This mode runs the simulator and detector locally. It is good for testing the Python logic.

```powershell
python -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m src.iot_pipeline.train_model
```

Start the detector:

```powershell
python -m src.iot_pipeline.detector
```

Open another PowerShell and start the simulator:

```powershell
python -m src.iot_pipeline.sensor_simulator
```

## Full Docker based setup

Start MQTT, InfluxDB, and Grafana:

```powershell
docker compose up -d
```

Install Python dependencies locally:

```powershell
python -m pip install -r requirements.txt
python -m src.iot_pipeline.train_model
python -m src.iot_pipeline.detector
```

Open another terminal:

```powershell
python -m src.iot_pipeline.sensor_simulator
```

Grafana:

```text
http://localhost:3000
```

Default login:

```text
admin / admin
```

InfluxDB:

```text
http://localhost:8086
```

## Environment variables

The project includes a `.env.example` file.

```text
MQTT_HOST=localhost
MQTT_PORT=1883
MQTT_TOPIC=factory/machine01/sensors
INFLUX_URL=http://localhost:8086
INFLUX_TOKEN=industrial-demo-token
INFLUX_ORG=demo-org
INFLUX_BUCKET=machine-health
```

## Resume version

**Industrial IoT Anomaly Detection Pipeline**

**Goal:**  
Develop a real time monitoring pipeline for detecting abnormal machine behavior from industrial sensor streams.

**Description:**  
- Built an MQTT based sensor pipeline for streaming machine temperature, vibration, current, pressure, and speed values.  
- Implemented anomaly detection using rule based checks and an Isolation Forest model for machine health scoring.  
- Added Docker Compose setup with Mosquitto, InfluxDB, and Grafana for time series monitoring and dashboard visualization.

**Tools:**  
Python, MQTT, Paho MQTT, scikit learn, Pandas, InfluxDB, Grafana, Docker Compose, Pytest, GitHub Actions

## Limitations

- Sensor data is simulated for portfolio demonstration.
- The anomaly model is trained on synthetic normal operating data.
- Grafana dashboard provisioning may need small adjustments depending on local Docker volume behavior.
- Future work can add real PLC or OPC UA input, alerting, and model drift monitoring.
