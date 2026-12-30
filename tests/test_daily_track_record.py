import unittest

import daily


class DailyTrackRecordTests(unittest.TestCase):
    def test_english_uses_legacy_top_level_upload_record(self):
        record = {"status": "uploaded", "video_id": "english-id"}
        self.assertEqual(daily.track_record(record, "en"), record)

    def test_hindi_uses_its_nested_upload_record(self):
        record = {"status": "uploaded", "video_id": "english-id",
                  "hi": {"status": "uploaded", "video_id": "hindi-id"}}
        self.assertEqual(daily.track_record(record, "hi"), record["hi"])

    def test_spanish_uses_its_nested_upload_record_even_when_english_exists(self):
        record = {"status": "uploaded", "video_id": "english-id",
                  "es": {"status": "ready", "video_id": None}}
        self.assertEqual(daily.track_record(record, "es"), record["es"])
        self.assertNotEqual(daily.track_record(record, "es").get("status"), "uploaded")

    def test_missing_language_record_is_empty_not_english_record(self):
        record = {"status": "uploaded", "video_id": "english-id"}
        self.assertEqual(daily.track_record(record, "es"), {})


if __name__ == "__main__":
    unittest.main()
