import unittest
from visual_qc import edge_text_boxes, frame_delta, frame_stats, parse_frame_rate, ocr_sample_times, parse_ocr_tsv, sample_times


class VisualQCTests(unittest.TestCase):
    def test_frame_rate_parser_handles_valid_and_invalid_values(self):
        self.assertEqual(parse_frame_rate("24/1"), 24.0)
        self.assertEqual(parse_frame_rate("30000/1001"), 30000 / 1001)
        self.assertEqual(parse_frame_rate("0/0"), 0.0)
        self.assertEqual(parse_frame_rate("N/A"), 0.0)

    def test_ocr_tsv_parser_keeps_confident_words(self):
        tsv = (
            "level\tpage_num\tblock_num\tpar_num\tline_num\tword_num\tleft\ttop\twidth\theight\tconf\ttext\n"
            "5\t1\t1\t1\t1\t1\t10\t50\t100\t30\t95.0\tCaption\n"
            "5\t1\t1\t1\t1\t2\t100\t200\t80\t25\t12.0\tnoise\n"
            "5\t1\t1\t1\t1\t3\t473\t0\t32\t45\t95.0\t4\n"
        )
        words = parse_ocr_tsv(tsv)
        self.assertEqual([word["text"] for word in words], ["Caption"])

    def test_ocr_sampling_skips_opening_transition_and_is_lower_frequency(self):
        self.assertEqual(ocr_sample_times(20.0, 8.0), [2.0, 10.0, 18.0, 18.5])
        self.assertEqual(ocr_sample_times(1.0, 8.0), [0.5])
        self.assertEqual(ocr_sample_times(0.0, 8.0), [])
        self.assertEqual(ocr_sample_times(20.0, 0.0), [])

    def test_ocr_safe_area_flags_text_near_edges(self):
        words = [
            {"text": "clipped", "left": 10, "top": 100, "width": 100, "height": 30},
            {"text": "safe", "left": 100, "top": 200, "width": 80, "height": 25},
        ]
        edge = edge_text_boxes(words, 1080, 1920, safe_margin=0.03)
        self.assertEqual([word["text"] for word in edge], ["clipped"])

    def test_sample_times_are_bounded_and_inside_duration(self):
        self.assertEqual(sample_times(5.0, 2.0), [0.25, 2.25, 4.0])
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

    def test_ocr_frame_extraction_uses_accurate_post_input_seek(self):
        from unittest.mock import patch, Mock
        from visual_qc import ocr_sample

        tsv = (
            "level\\tpage_num\\tblock_num\\tpar_num\\tline_num\\tword_num\\tleft\\ttop\\twidth\\theight\\tconf\\ttext\\n"
        )
        with patch("visual_qc.subprocess.run", side_effect=[
            Mock(stdout=b""),
            Mock(stdout=tsv),
        ]) as run:
            ocr_sample("sample.mp4", 16.0, 1080, 1920)

        command = run.call_args_list[0].args[0]
        self.assertLess(command.index("-i"), command.index("-ss"))


if __name__ == "__main__":
    unittest.main()
