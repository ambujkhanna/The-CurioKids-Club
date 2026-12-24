import datetime as dt
import unittest

from pipeline import daily


class PublishScheduleTests(unittest.TestCase):
    def test_all_languages_share_the_fixed_window(self):
        for language in ("en", "hi", "es"):
            self.assertEqual(daily.window(language), "03:00-03:05")

    def test_publish_slot_is_exactly_0300_ist(self):
        now = dt.datetime(2026, 12, 16, 21, 10, tzinfo=daily.IST)
        target_day = dt.date(2026, 12, 17)
        slot = daily.next_slot(now=now, window=daily.window("en"), day=target_day)
        self.assertEqual(slot, dt.datetime(2026, 12, 17, 3, 0, tzinfo=daily.IST))

    def test_missed_daily_slot_rolls_to_next_day(self):
        now = dt.datetime(2026, 12, 16, 3, 10, tzinfo=daily.IST)
        slot = daily.next_slot(now=now, window=daily.window("hi"))
        self.assertEqual(slot, dt.datetime(2026, 12, 17, 3, 0, tzinfo=daily.IST))


if __name__ == "__main__":
    unittest.main()
