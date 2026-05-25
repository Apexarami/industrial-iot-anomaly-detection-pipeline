# Architecture

```text
sensor_simulator.py
    |
    | MQTT messages
    v
Mosquitto broker
    |
    v
detector.py
    |
    +--> anomaly.py
    |
    +--> CSV log
    |
    +--> InfluxDB
              |
              v
          Grafana
```

## Components

### Sensor simulator

Publishes simulated industrial machine sensor readings to an MQTT topic.

### MQTT broker

Mosquitto is used as the message broker.

### Detector service

Subscribes to MQTT messages, evaluates each reading, calculates a health score, and writes the result.

### Anomaly logic

The anomaly logic combines rule based checks with an Isolation Forest model.

### Storage

The pipeline writes to InfluxDB when available and always writes to a CSV file as fallback.

### Dashboard

Grafana is included through Docker Compose for time series monitoring.
