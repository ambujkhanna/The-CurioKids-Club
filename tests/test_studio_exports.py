import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "pipeline"))
from studio_exports import import_studio_exports


class StudioExportImportTests(unittest.TestCase):
    def test_imports_shorts_csv_with_aliases_and_preserves_original_columns(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            incoming, output = root / "in", root / "out"
            incoming.mkdir()
            (incoming / "shorts_performance.csv").write_text(
                "Video,Shown in feed,Chose to view,Swiped away\n"
                "Test Short,1000,650,350\n", encoding="utf-8"
            )
            result = import_studio_exports(incoming, output)
            rows = result["datasets"]["shorts_viewed_vs_swiped"]["data"]
            self.assertEqual(rows[0]["shown_in_feed"], "1000")
            self.assertEqual(rows[0]["viewed"], "650")
            self.assertEqual(rows[0]["swiped_away"], "350")
            self.assertTrue((output / "studio_exports.json").exists())
            self.assertTrue((output / "studio_exports.md").exists())

    def test_imports_viewer_segments_and_heatmap(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            incoming, output = root / "in", root / "out"
            incoming.mkdir()
            (incoming / "audience_segments.csv").write_text(
                "Date,New viewers,Casual viewers,Regular viewers\n"
                "2026-12-01,20,30,10\n", encoding="utf-8"
            )
            (incoming / "audience_online_heatmap.csv").write_text(
                "Day of week,Hour,Activity score\nMonday,8,0.8\n", encoding="utf-8"
            )
            result = import_studio_exports(incoming, output)
            self.assertIn("viewer_segments", result["datasets"])
            self.assertIn("audience_online_heatmap", result["datasets"])
            row = result["datasets"]["viewer_segments"]["data"][0]
            self.assertEqual(row["new_viewers"], "20")
            self.assertEqual(row["regular_viewers"], "10")

    def test_missing_directory_is_a_warning_not_a_failure(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            result = import_studio_exports(root / "missing", root / "out")
            self.assertFalse(result["files"])
            self.assertTrue(result["warnings"])
            saved = json.loads((root / "out" / "studio_exports.json").read_text())
            self.assertEqual(saved["datasets"], {})


if __name__ == "__main__":
    unittest.main()
