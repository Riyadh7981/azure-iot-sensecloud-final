import importlib.util
import pathlib
import unittest

FUNCTION_FILE = pathlib.Path(__file__).parents[1] / "processTelemetry" / "__init__.py"
SPEC = importlib.util.spec_from_file_location("process_telemetry", FUNCTION_FILE)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class HumidexScenarioS10Tests(unittest.TestCase):
    def test_official_vector_comfort(self):
        self.assertEqual(MODULE.calculate_humidex(30, 35), 32.68)
        self.assertEqual(MODULE.humidex_status(32.68), "COMFORT")

    def test_official_vector_cold(self):
        self.assertEqual(MODULE.calculate_humidex(24, 30), 23.41)
        self.assertEqual(MODULE.humidex_status(23.41), "COLD")

    def test_status_boundaries(self):
        self.assertEqual(MODULE.humidex_status(29.99), "COLD")
        self.assertEqual(MODULE.humidex_status(30.00), "COMFORT")
        self.assertEqual(MODULE.humidex_status(41.99), "COMFORT")
        self.assertEqual(MODULE.humidex_status(42.00), "HEAT STRESS")


if __name__ == "__main__":
    unittest.main()
