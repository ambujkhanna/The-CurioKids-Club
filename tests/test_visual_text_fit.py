import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "pipeline"))
from text_fit import wrap_fit


def measure(text, size):
    return len(text) * size * 0.55


class VisualTextFitTests(unittest.TestCase):
    def test_long_sentence_wraps_without_exceeding_safe_width(self):
        source = "The magnetic field changes and creates electric current"
        size, rows = wrap_fit(source, measure, 360, 42, min_size=18, max_lines=3)
        self.assertLessEqual(len(rows), 3)
        self.assertTrue(all(measure(row, size) <= 360 for row in rows))
        self.assertEqual(" ".join(rows), source)

    def test_unbroken_long_token_is_split_instead_of_clipped(self):
        source = "ELECTROMAGNETICINDUCTION"
        size, rows = wrap_fit(source, measure, 90, 36, min_size=18, max_lines=1)
        self.assertGreater(len(rows), 1)
        self.assertTrue(all(measure(row, size) <= 90 for row in rows))
        self.assertEqual("".join(rows), source)

    def test_short_text_keeps_preferred_large_type(self):
        size, rows = wrap_fit("LIGHTNING", measure, 300, 48, min_size=20)
        self.assertEqual(size, 48)
        self.assertEqual(rows, ["LIGHTNING"])

    def test_long_scene_title_fits_single_line_before_clipping(self):
        source = "HOW A GENERATOR MAKES ELECTRICITY"
        size, rows = wrap_fit(source, measure, 760, 44, min_size=28, max_lines=2)
        self.assertLess(size, 44)
        self.assertLessEqual(len(rows), 2)
        self.assertTrue(all(measure(row, size) <= 760 for row in rows))
        self.assertEqual(" ".join(rows), source)


if __name__ == "__main__":
    unittest.main()
