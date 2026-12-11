"""Real-time statistics and anomaly detection."""
from collections import defaultdict, deque
from statistics import mean, stdev

from sensors import SENSORS


class Analyzer:
    def __init__(self, window=30, z_limit=3.5):
        self.z_limit = z_limit
        self.history = defaultdict(lambda: deque(maxlen=window))

    def analyze(self, reading):
        """Add status, average and trend to a reading."""
        values = self.history[(reading["device"], reading["sensor"])]
        value = reading["value"]
        low, high = SENSORS[reading["sensor"]][2:4]

        status = "OK"
        if value < low or value > high:
            status = "CRITICAL"          # outside the safe limits
        elif len(values) >= 10:
            spread = stdev(values)
            if spread and abs(value - mean(values)) / spread > self.z_limit:
                status = "WARNING"       # unusual compared with recent data

        trend = "steady"
        if len(values) >= 10:
            recent = list(values)
            change = mean(recent[-5:]) - mean(recent[-10:-5])
            if abs(change) > SENSORS[reading["sensor"]][1]:
                trend = "rising" if change > 0 else "falling"

        if status == "OK":               # keep faults out of the baseline
            values.append(value)
        average = round(mean(values), 2) if values else value
        return {**reading, "status": status, "average": average, "trend": trend}
