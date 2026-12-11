import unittest

from analytics import Analyzer


def reading(value):
    return {"device": "D", "sensor": "temperature", "value": value, "unit": "C"}


class TestProject(unittest.TestCase):
    def test_critical_limit(self):
        self.assertEqual(Analyzer().analyze(reading(50))["status"], "CRITICAL")

    def test_anomaly_warning(self):
        analyzer = Analyzer()
        for i in range(20):
            analyzer.analyze(reading(25 + (i % 2) * 0.2))
        self.assertEqual(analyzer.analyze(reading(30))["status"], "WARNING")

    def test_normal(self):
        self.assertEqual(Analyzer().analyze(reading(25))["status"], "OK")


if __name__ == "__main__":
    unittest.main()
