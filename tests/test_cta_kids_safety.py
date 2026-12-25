import ast
import unittest
from pathlib import Path


CTA_SOURCE = Path(__file__).resolve().parents[1] / "pipeline" / "cta.py"


class KidsCtaSafetyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tree = ast.parse(CTA_SOURCE.read_text(encoding="utf-8"))

    def test_topic_bubble_has_an_explicit_kids_guard(self):
        topic = next(
            node for node in self.tree.body
            if isinstance(node, ast.FunctionDef) and node.name == "_topic_bubble"
        )
        guard = topic.body[0]
        self.assertIsInstance(guard, ast.If)
        self.assertIsInstance(guard.test, ast.BoolOp)
        self.assertIsInstance(guard.test.op, ast.Or)
        self.assertTrue(
            any(isinstance(value, ast.Name) and value.id == "kids"
                for value in guard.test.values)
        )
        self.assertIsInstance(guard.body[0], ast.Return)

    def test_every_end_card_style_forwards_the_kids_flag(self):
        calls = [
            node for node in ast.walk(self.tree)
            if isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id == "_topic_bubble"
        ]
        self.assertEqual(len(calls), 2)
        for call in calls:
            self.assertTrue(
                any(keyword.arg == "kids" for keyword in call.keywords),
                "_topic_bubble must receive the kids flag from every end-card style",
            )

    def test_legacy_card_suppresses_inline_comment_prompt_for_kids(self):
        legacy_card = next(
            node for node in self.tree.body
            if isinstance(node, ast.FunctionDef) and node.name == "end_card"
        )
        prompt_guard = next(
            node for node in legacy_card.body
            if isinstance(node, ast.If)
            and isinstance(node.test, ast.BoolOp)
            and isinstance(node.test.op, ast.And)
            and any(isinstance(value, ast.Name) and value.id == "kids"
                    for value in node.test.values)
        )
        self.assertTrue(
            any(isinstance(value, ast.UnaryOp)
                and isinstance(value.op, ast.Not)
                and isinstance(value.operand, ast.Name)
                and value.operand.id == "kids"
                for value in prompt_guard.test.values)
        )


if __name__ == "__main__":
    unittest.main()
