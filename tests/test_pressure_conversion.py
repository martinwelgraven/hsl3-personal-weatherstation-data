import unittest

from src.hsl3_personal_weatherstation_data.hsl3_14649_personal_weatherstation_data import LogicModule


class Debug:
    def log(self, message):
        pass


class Framework:
    def __init__(self):
        self.debug = Debug()
        self.set_output = lambda *args: None

    def create_debug_section(self):
        return self.debug


class PressureConversionTest(unittest.TestCase):
    def test_inhg_to_bar(self):
        framework = Framework()
        module = LogicModule(framework)
        module.input_values = [None, 1, 1, 1, 1, 0]

        self.assertEqual(module._kpa_to_bar("30.245"), "1.0242")

    def test_inhg_to_hpa(self):
        framework = Framework()
        module = LogicModule(framework)
        module.input_values = [None, 1, 1, 0, 1, 0]

        self.assertEqual(module._kpa_to_bar("30.245"), "1024.21")


if __name__ == "__main__":
    unittest.main()
