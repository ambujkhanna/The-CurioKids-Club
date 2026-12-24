import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "pipeline"))
import reach_reporting


class ReachReportingTests(unittest.TestCase):
    def test_parse_reach_csv_uses_column_names(self):
        text = "date,channel_id,video_id,video_thumbnail_impressions,video_thumbnail_impressions_ctr\n2026-11-01,UC123,vid1,1200,0.045\n"
        rows = reach_reporting.parse_reach_csv(text)
        self.assertEqual(rows[0]["video_id"], "vid1")
        self.assertEqual(rows[0]["impressions"], 1200)
        self.assertEqual(rows[0]["impressions_ctr"], 0.045)

    def test_ctr_is_weighted_by_impressions(self):
        rows = [
            {"video_id": "vid1", "impressions": 100, "impressions_ctr": 0.10},
            {"video_id": "vid1", "impressions": 300, "impressions_ctr": 0.02},
        ]
        result = reach_reporting.summarise_reach(rows)
        self.assertEqual(result[0]["impressions"], 400)
        self.assertAlmostEqual(result[0]["impressions_ctr"], 0.04)


    def test_list_reports_follows_all_pages(self):
        class Request:
            def __init__(self, response):
                self.response = response

            def execute(self):
                return self.response

        class Reports:
            def __init__(self):
                self.calls = []

            def list(self, **kwargs):
                self.calls.append(kwargs)
                if len(self.calls) == 1:
                    return Request({"reports": [{"id": "r1"}], "nextPageToken": "next"})
                return Request({"reports": [{"id": "r2"}]})

        class Jobs:
            def __init__(self):
                self.report_api = Reports()

            def reports(self):
                return self.report_api

        class Service:
            def __init__(self):
                self.job_api = Jobs()

            def jobs(self):
                return self.job_api

        service = Service()
        rows = reach_reporting.list_reports(service, "job1", "2026-11-01T00:00:00Z", "2026-12-01T00:00:00Z")

        self.assertEqual([row["id"] for row in rows], ["r1", "r2"])
        self.assertEqual(len(service.job_api.report_api.calls), 2)
        self.assertNotIn("pageToken", service.job_api.report_api.calls[0])
        self.assertEqual(service.job_api.report_api.calls[1]["pageToken"], "next")


    def test_find_or_create_job_follows_job_pages_without_forcing_page_size(self):
        class Request:
            def __init__(self, response):
                self.response = response

            def execute(self):
                return self.response

        class Jobs:
            def __init__(self):
                self.calls = []

            def list(self, **kwargs):
                self.calls.append(kwargs)
                if len(self.calls) == 1:
                    return Request({"jobs": [{"id": "other", "reportTypeId": "other"}], "nextPageToken": "next"})
                return Request({"jobs": [{"id": "reach-job", "reportTypeId": reach_reporting.REPORT_TYPE}]})

        class Service:
            def __init__(self):
                self.job_api = Jobs()

            def jobs(self):
                return self.job_api

        service = Service()
        job = reach_reporting.find_or_create_job(service)

        self.assertEqual(job["id"], "reach-job")
        self.assertEqual(service.job_api.calls, [{}, {"pageToken": "next"}])


if __name__ == "__main__":
    unittest.main()
