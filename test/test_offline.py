import importlib.util
from pathlib import Path
import sys
from types import ModuleType
import unittest
from unittest.mock import Mock, patch
import xml.etree.ElementTree as ET


ROOT = Path(__file__).resolve().parents[1]


class ProjectConfigTests(unittest.TestCase):
    def test_voice_defaults_keep_network_services_local_or_disabled(self):
        config = ET.parse(ROOT / "voiceconfig.xml")
        properties = {p.attrib["name"]: p.attrib["value"]
                      for p in config.findall("./properties/property")}

        self.assertEqual(properties["LUTHost"], "127.0.0.1")
        self.assertEqual(properties["ODRHost"], "127.0.0.1")
        self.assertEqual(properties["useHTTPServer"], "false")
        self.assertEqual(properties["sendUDPBroadcast"], "false")

    def test_mock_responses_are_readable(self):
        fixture = ET.parse(ROOT / "test" / "data" / "test1.xml")
        self.assertEqual(fixture.getroot().tag, "testData")
        self.assertTrue(fixture.findall("./responseQueue/response/record"))


class SimulatorRunnerTests(unittest.TestCase):
    def setUp(self):
        spec = importlib.util.spec_from_file_location("simulator_runner", ROOT / "test.py")
        self.runner = importlib.util.module_from_spec(spec)
        self.catalyst = ModuleType("mock_catalyst")
        self.catalyst.environment_properties = {}
        self.catalyst.EndOfApplication = type("EndOfApplication", (Exception,), {})
        self.application = ModuleType("main")
        self.application.main = Mock()
        self.modules = {"mock_catalyst": self.catalyst, "main": self.application}
        with patch.dict(sys.modules, dict.fromkeys(self.modules)):
            spec.loader.exec_module(self.runner)

    def test_runner_sets_generic_ids_before_startup(self):
        def start():
            self.assertEqual(self.catalyst.environment_properties, {
                "Device.Id": "simulator",
                "Operator.Id": "test-operator",
            })

        self.application.main.side_effect = start
        with patch.dict(sys.modules, self.modules):
            self.runner.run()

        self.application.main.assert_called_once_with()

    def test_runner_handles_normal_simulator_exit(self):
        self.application.main.side_effect = self.catalyst.EndOfApplication
        with patch.dict(sys.modules, self.modules), patch("builtins.print") as output:
            self.runner.run()

        output.assert_called_once_with("Application ended")

    def test_runner_does_not_hide_unexpected_errors(self):
        self.application.main.side_effect = RuntimeError("unexpected failure")
        with patch.dict(sys.modules, self.modules):
            with self.assertRaisesRegex(RuntimeError, "unexpected failure"):
                self.runner.run()
