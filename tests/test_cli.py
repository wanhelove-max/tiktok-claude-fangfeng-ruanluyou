import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from ruanluyou_planner.core import build_isolation_plan, format_markdown


class TestRuanluyouPlanner(unittest.TestCase):
    def test_generates_requested_devices(self) -> None:
        plan = build_isolation_plan(devices=5, region="US")
        self.assertEqual(len(plan["devices"]), 5)
        md = format_markdown(plan)
        self.assertIn("WANHE-US-OPS-05", md)


if __name__ == "__main__":
    unittest.main()
