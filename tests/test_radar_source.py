"""Regression checks for the shared topic-radar module syntax and exclusions."""
import ast
import unittest
from pathlib import Path


class RadarSourceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        source = Path(__file__).resolve().parents[1] / "pipeline" / "radar.py"
        cls.tree = ast.parse(source.read_text(encoding="utf-8"), filename=str(source))

    def test_off_channel_exclusion_terms_are_valid_and_preserved(self):
        assignment = next(
            node
            for node in ast.walk(self.tree)
            if isinstance(node, ast.Assign)
            and any(isinstance(target, ast.Name) and target.id == "OFF_CHANNEL"
                    for target in node.targets)
        )
        call = assignment.value
        self.assertIsInstance(call, ast.Call)
        self.assertEqual(getattr(call.func, "id", None), "set")
        split_call = call.args[0]
        self.assertIsInstance(split_call, ast.Call)
        self.assertEqual(getattr(split_call.func, "attr", None), "split")
        terms = set(ast.literal_eval(split_call.func.value).split())
        self.assertTrue({"gold", "price", "pricing", "crypto", "election"} <= terms)
        self.assertNotIn("commodities", terms - {"commodities"})


if __name__ == "__main__":
    unittest.main()
