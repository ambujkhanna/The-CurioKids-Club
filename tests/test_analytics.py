import datetime as dt
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "pipeline"))
import analytics


class AnalyticsTests(unittest.TestCase):
    def test_default_period_is_28_days_ending_three_days_ago(self):
        start, end = analytics.default_period(dt.date(2026, 11, 10))
        self.assertEqual(end, dt.date(2026, 11, 7))
        self.assertEqual((end - start).days, 27)

    def test_reversed_period_is_rejected(self):
        with self.assertRaises(ValueError):
            analytics.validate_period("2026-11-08", "2026-11-07")

    def test_report_rows_are_normalized(self):
        response = {
            "columnHeaders": [
                {"name": "video"}, {"name": "views"}, {"name": "engagedViews"},
                {"name": "averageViewPercentage"}, {"name": "likes"},
            ],
            "rows": [["abc123", 120, 80, 67.5, 9], ["", 3, 2, 50, 1]],
        }
        rows = analytics.parse_report_rows(response)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["video_id"], "abc123")
        self.assertEqual(rows[0]["views"], 120)
        self.assertEqual(rows[0]["engaged_views"], 80)
        self.assertEqual(rows[0]["average_view_percentage"], 67.5)
        self.assertEqual(rows[0]["likes"], 9)

    def test_snapshot_is_persisted_and_exports_are_created(self):
        import sqlite3
        import tempfile
        from pathlib import Path

        row = {
            "video_id": "video123", "views": 100, "engaged_views": 70,
            "estimated_minutes_watched": 12.5, "average_view_duration": 7.5,
            "average_view_percentage": 62.0, "likes": 8, "comments": 1,
            "shares": 2, "subscribers_gained": 1, "subscribers_lost": 0,
        }
        metadata = {"video123": {
            "episode_id": "ep001", "title": "Test episode", "content_type": "short",
            "language": "default", "video_url": "https://youtu.be/video123",
        }}
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            db = sqlite3.connect(root / "analytics.sqlite3")
            try:
                analytics.initialise_db(db)
                analytics.store_snapshot(db, "test-channel", "2026-10-01", "2026-10-28", [row], metadata)
                saved = db.execute("SELECT title, views FROM video_snapshots").fetchone()
                self.assertEqual(saved, ("Test episode", 100))
                csv_path, md_path = analytics.export_outputs(
                    db, root / "reports", "test-channel", "2026-10-01", "2026-10-28"
                )
                self.assertTrue(csv_path.exists())
                self.assertTrue(md_path.exists())
                self.assertIn("Test episode", md_path.read_text(encoding="utf-8"))
            finally:
                db.close()


    def test_retention_query_is_scoped_to_one_video(self):
        class Request:
            def __init__(self, kwargs): self.kwargs = kwargs
            def execute(self):
                return {"columnHeaders":[{"name":"elapsedVideoTimeRatio"},{"name":"audienceWatchRatio"}],
                        "rows":[[0.0,1.0],[0.5,0.62]]}
        class Reports:
            def query(self, **kwargs):
                self.kwargs = kwargs
                return Request(kwargs)
        class Service:
            def __init__(self): self._reports = Reports()
            def reports(self): return self._reports
        service = Service()
        rows = analytics.fetch_retention(service, "2026-10-01", "2026-10-28",
                                         [{"video_id":"abc123","views":100}], limit=1)
        self.assertEqual(len(rows["abc123"]), 2)
        self.assertEqual(service._reports.kwargs["filters"], "video==abc123")
        self.assertEqual(service._reports.kwargs["dimensions"], "elapsedVideoTimeRatio")
        self.assertEqual(service._reports.kwargs["metrics"], "audienceWatchRatio,relativeRetentionPerformance")


    def test_daily_reports_split_playback_subscribers_and_uniques(self):
        from unittest.mock import patch
        calls = []
        def fake_query(service, start, end, dimensions, metrics, **kwargs):
            calls.append(metrics)
            return [{"day": "2026-10-01", metrics.split(",")[0]: 7}]
        with patch.object(analytics, "query_rows", side_effect=fake_query):
            playback = analytics.fetch_daily_trends(object(), "2026-10-01", "2026-10-28")
            subs = analytics.fetch_daily_subscriptions(object(), "2026-10-01", "2026-10-28")
            uniques = analytics.fetch_daily_unique_viewers(object(), "2026-10-01", "2026-10-28")
        self.assertEqual(len(playback), 1)
        self.assertEqual(subs[0]["subscribersGained"], 7)
        self.assertEqual(uniques[0]["uniques"], 7)
        self.assertEqual(len(calls), 3)
        self.assertNotIn("uniques", calls[0])
        self.assertNotIn("subscribersGained", calls[0])


    def test_detailed_reports_write_machine_and_human_readable_files(self):
        import tempfile
        from pathlib import Path
        class Request:
            def __init__(self, kwargs): self.kwargs = kwargs
            def execute(self):
                dims = self.kwargs["dimensions"].split(",")
                headers = [{"name": d} for d in dims] + [{"name":"views"},{"name":"engagedViews"},
                    {"name":"estimatedMinutesWatched"},{"name":"averageViewDuration"},
                    {"name":"averageViewPercentage"},{"name":"likes"},{"name":"comments"},
                    {"name":"shares"},{"name":"subscribersGained"},{"name":"subscribersLost"},
                    {"name":"uniques"},{"name":"audienceWatchRatio"},{"name":"relativeRetentionPerformance"},
                    {"name":"startedWatching"},{"name":"stoppedWatching"},{"name":"totalSegmentImpressions"}]
                row = ["2026-10-01" if d == "day" else ("SHORTS" if d == "creatorContentType" else
                       ("SUBSCRIBED" if d == "subscribedStatus" else 0.0)) for d in dims]
                row += [100,70,12.5,7.5,62.0,8,1,2,1,0,80,1.0,0.7,1,0,100]
                return {"columnHeaders":headers,"rows":[row]}
        class Reports:
            def query(self, **kwargs): return Request(kwargs)
        class Service:
            def reports(self): return Reports()
        with tempfile.TemporaryDirectory() as folder:
            paths = analytics.write_detailed_reports(Service(), "2026-10-01", "2026-10-28",
                [{"video_id":"abc123","title":"Test Short","views":100}], Path(folder), retention_limit=1)
            self.assertTrue(all(p.exists() for p in paths))
            report = Path(folder, "detailed_analytics.md").read_text(encoding="utf-8")
            self.assertIn("Daily channel trends", report)
            self.assertIn("Audience-retention curves", report)
            self.assertIn("Shorts feed 'viewed vs. swiped away'", report)


    def test_main_imports_studio_exports_when_directory_is_configured(self):
        import tempfile
        from pathlib import Path
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as folder:
            with patch.object(analytics, "analytics_service", return_value=object()), \
                 patch.object(analytics, "fetch_video_report", return_value=[]), \
                 patch.object(analytics, "metadata_from_state", return_value={}), \
                 patch.object(analytics, "audience_report", return_value=Path(folder, "audience.md")), \
                 patch.object(analytics, "write_detailed_reports", return_value=[]), \
                 patch("studio_exports.import_studio_exports", return_value={"files":["shorts.csv"],"warnings":[]}) as importer:
                result = analytics.main([
                    "--start-date", "2026-10-01", "--end-date", "2026-10-28",
                    "--output-dir", folder, "--studio-export-dir", folder,
                ])
            self.assertEqual(result, 0)
            importer.assert_called_once_with(Path(folder), Path(folder))


    def test_main_invokes_detailed_reports_and_honours_retention_limit(self):
        import tempfile
        from pathlib import Path
        from unittest.mock import patch

        row = {
            "video_id": "video123", "views": 100, "engaged_views": 70,
            "estimated_minutes_watched": 12.5, "average_view_duration": 7.5,
            "average_view_percentage": 62.0, "likes": 8, "comments": 1,
            "shares": 2, "subscribers_gained": 1, "subscribers_lost": 0,
        }
        with tempfile.TemporaryDirectory() as folder:
            with patch.object(analytics, "analytics_service", return_value=object()), \
                 patch.object(analytics, "fetch_video_report", return_value=[row]), \
                 patch.object(analytics, "metadata_from_state", return_value={"video123": {"title": "Mapped test title", "language": "es"}}), \
                 patch.object(analytics, "audience_report", return_value=Path(folder, "audience_countries.md")), \
                 patch.object(analytics, "write_detailed_reports", return_value=[Path(folder, "detailed_analytics.md")]) as detailed:
                result = analytics.main([
                    "--start-date", "2026-10-01", "--end-date", "2026-10-28",
                    "--output-dir", folder, "--retention-limit", "3",
                ])
            self.assertEqual(result, 0)
            detailed.assert_called_once()
            self.assertEqual(detailed.call_args.kwargs["retention_limit"], 3)
            self.assertEqual(detailed.call_args.args[3][0]["title"], "Mapped test title")
            self.assertEqual(detailed.call_args.args[3][0]["language"], "es")


if __name__ == "__main__":
    unittest.main()
