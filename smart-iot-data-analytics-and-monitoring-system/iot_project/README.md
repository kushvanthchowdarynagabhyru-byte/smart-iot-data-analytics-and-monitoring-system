# Smart IoT Data Analytics and Monitoring System

Sensors -> analytics -> database -> alerts -> web dashboard.

## Run
Requires Python 3.8+. No extra libraries.

    python main.py          # then open http://localhost:8000
    python -m unittest      # tests

## Files
| File | Purpose |
|---|---|
| sensors.py | Simulated devices, sensors and safe limits |
| analytics.py | Averages, trends, anomaly detection |
| database.py | SQLite storage (iot_data.db) |
| dashboard.py | Web page |
| main.py | Runs monitoring and the web server |
| test_project.py | Unit tests |

## Status levels
- OK: normal
- WARNING: unusual compared with recent readings (z-score)
- CRITICAL: outside the safe limits

## Notes
Sensor data is **simulated**. Possible extensions: real devices (ESP32, Raspberry Pi)
over MQTT, charts, email or SMS alerts, login, machine learning prediction.
