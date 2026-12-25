import unittest
from visual_qc import frame_delta, frame_stats, parse_frame_rate, sample_times


class VisualQCTests(unittest.TestCase):
    def test_frame_rate_parser_handles_valid_and_invalid_values(self):
        self.assertEqual(parse_frame_rate("24/1"), 24.0)
        self.assertEqual(parse_frame_rate("30000/1001"), 30000 / 1001)
        self.assertEqual(parse_frame_rate("0/0"), 0.0)
        self.assertEqual(parse_frame_rate("N/A"), 0.0)

    def test_sample_times_are_bounded_and_inside_duration(self):
        self.assertEqual(sample_times(5.0, 2.0), [0.25, 2.25, 4.25])
        self.assertTrue(all(0 <= value < 5.0 for value in sample_times(5.0, 2.0)))

    def test_sample_times_reject_invalid_inputs(self):
        self.assertEqual(sample_times(0, 1), [])
        self.assertEqual(sample_times(10, 0), [])

    def test_capped_sampling_still_covers_the_full_video(self):
        values = sample_times(1000.0, 1.0)
        self.assertEqual(len(values), 120)
        self.assertGreater(values[-1], 990.0)

    def test_frame_stats_detect_near_black_image(self):
        stats = frame_stats(bytes([0, 4, 8, 12]))
        self.assertEqual(stats["mean_luma"], 6.0)
        self.assertEqual(stats["near_black_ratio"], 1.0)
        self.assertEqual(stats["std_luma"], 4.47)

    def test_frame_stats_distinguish_visible_image(self):
        stats = frame_stats(bytes([20, 80, 140, 200]))
        self.assertEqual(stats["near_black_ratio"], 0.0)
        self.assertGreater(stats["std_luma"], 60)

    def test_frame_delta_is_zero_for_identical_samples(self):
        self.assertEqual(frame_delta(b"\x10\x20", b"\x10\x20"), 0)

    def test_frame_delta_rejects_mismatched_samples(self):
        with self.assertRaises(ValueError):
            frame_delta(b"\x10", b"\x10\x20")


if __name__ == "__main__":
    unittest.main()
