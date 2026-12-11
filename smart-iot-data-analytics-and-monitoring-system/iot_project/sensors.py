"""Simulated IoT sensors.

To use real hardware, replace read_all() with code that receives readings
from your devices (for example over MQTT, HTTP or a serial port).
"""
import random

DEVICES = ["Room-1", "Room-2", "Machine-1"]

# sensor: (normal value, normal variation, low limit, high limit, unit)
SENSORS = {
    "temperature": (25.0, 0.8, 15.0, 35.0, "C"),
    "humidity": (50.0, 2.0, 30.0, 70.0, "%"),
    "vibration": (2.0, 0.2, 0.0, 4.0, "mm/s"),
}


def read_all(rng=random, fault_chance=0.02):
    """Return one reading per device and sensor, with occasional faults."""
    readings = []
    for device in DEVICES:
        for sensor, (normal, spread, low, high, unit) in SENSORS.items():
            value = rng.gauss(normal, spread)
            if rng.random() < fault_chance:
                value += (high - low) * 0.6
            readings.append({"device": device, "sensor": sensor,
                             "value": round(value, 2), "unit": unit})
    return readings
