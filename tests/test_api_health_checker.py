import unittest
from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[1] / "src"))

from api_health_checker import ApiCheck, classify_health  # noqa: E402


class ApiHealthCheckerTest(unittest.TestCase):
    def test_critical_status(self):
        self.assertEqual(classify_health(ApiCheck("API", 503, 200, 0.01)), "critico")

    def test_healthy_api(self):
        self.assertEqual(classify_health(ApiCheck("API", 200, 150, 0.01)), "saudavel")


if __name__ == "__main__":
    unittest.main()
