import ast
import unittest
from pathlib import Path
from unittest.mock import Mock

from pipeline import cta


class KidsCtaSafetyTests(unittest.TestCase):
    def test_topic_bubble_is_a_noop_for_kids(self):
        canvas = Mock()

        cta._topic_bubble(canvas, None, 540, 900, 4.0, kids=True)

        canvas.assert_not_called()
        self.assertEqual(canvas.method_calls, [])

    def test_all_end_card_styles_forward_kids_flag(self):
        source = Path(cta.__file__).read_text(encoding="utf-8")
        tree = ast.parse(source)
        calls = [
            node for node in ast.walk(tree)
            if isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id == "_topic_bubble"
        ]

        self.assertEqual(len(calls), 3)
        for call in calls:
            self.assertTrue(
                any(keyword.arg == "kids" for keyword in call.keywords),
                "_topic_bubble must receive the kids flag from every end-card style",
            )


if __name__ == "__main__":
    unittest.main()
