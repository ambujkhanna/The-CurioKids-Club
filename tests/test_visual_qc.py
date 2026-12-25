import unittest
from unittest.mock import patch
from visual_qc import frame_delta, frame_stats, inspect_video, near_edge_text_boxes, parse_frame_rate, sample_times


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


    @staticmethod
    def _media(audio_present=True):
        return {
            "duration_seconds": 4.0, "width": 1080, "height": 1920,
            "fps": 24.0, "video_codec": "h264",
            "audio_present": audio_present, "audio_codec": "aac" if audio_present else None,
            "format": "mov,mp4,m4a,3gp,3g2,mj2",
        }

    @patch("visual_qc.decode_sample")
    @patch("visual_qc.probe_media")
    def test_inspect_video_passes_valid_media(self, probe, decode):
        probe.return_value = self._media()
        decode.side_effect = [bytes([32]) * (64 * 36), bytes([128]) * (64 * 36)]
        report = inspect_video("sample.mp4", sample_interval=2.0)
        self.assertEqual(report["status"], "pass")
        self.assertEqual(report["sampled_frame_count"], 2)

    @patch("visual_qc.decode_sample", return_value=bytes([64]) * (64 * 36))
    @patch("visual_qc.probe_media")
    def test_inspect_video_fails_when_audio_is_missing(self, probe, _decode):
        probe.return_value = self._media(audio_present=False)
        report = inspect_video("sample.mp4", sample_interval=2.0)
        self.assertEqual(report["status"], "fail")
        self.assertIn("audio stream is missing", report["errors"])

    @patch("visual_qc.decode_sample")
    @patch("visual_qc.probe_media")
    def test_inspect_video_warns_on_near_black_samples(self, probe, decode):
        probe.return_value = self._media()
        decode.side_effect = [bytes([0]) * (64 * 36), bytes([128]) * (64 * 36)]
        report = inspect_video("sample.mp4", sample_interval=2.0)
        self.assertEqual(report["status"], "warning")
        self.assertTrue(any("nearly black" in warning for warning in report["warnings"]))

    @patch("visual_qc.decode_sample", return_value=bytes([64]) * (64 * 36))
    @patch("visual_qc.probe_media")
    def test_inspect_video_warns_on_unexpected_dimensions(self, probe, _decode):
        probe.return_value = self._media()
        report = inspect_video("sample.mp4", sample_interval=2.0, expected_size=(1920, 1080))
        self.assertEqual(report["status"], "warning")
        self.assertTrue(any("expected 1920x1080" in warning for warning in report["warnings"]))


    def test_near_edge_text_boxes_flags_bottom_edge_text(self):
        tsv = (
            "level\\tpage_num\\tblock_num\\tpar_num\\tline_num\\tword_num\\tleft\\ttop\\twidth\\theight\\tconf\\ttext\\n"
            "5\\t1\\t1\\t1\\t1\\t1\\t200\\t1050\\t90\\t30\\t92.0\\tcaption\\n"
        )
        boxes = near_edge_text_boxes(tsv, 960, 1080, margin_ratio=0.02)
        self.assertEqual(len(boxes), 1)
        self.assertEqual(boxes[0]["text"], "caption")

    def test_near_edge_text_boxes_ignores_safe_area_text(self):
        tsv = (
            "level\\tpage_num\\tblock_num\\tpar_num\\tline_num\\tword_num\\tleft\\ttop\\twidth\\theight\\tconf\\ttext\\n"
            "5\\t1\\t1\\t1\\t1\\t1\\t200\\t500\\t90\\t30\\t92.0\\tcaption\\n"
        )
        self.assertEqual(near_edge_text_boxes(tsv, 960, 1080, margin_ratio=0.02), [])

    @patch("visual_qc.run_tesseract", return_value=(
        "level\\tpage_num\\tblock_num\\tpar_num\\tline_num\\tword_num\\tleft\\ttop\\twidth\\theight\\tconf\\ttext\\n"
        "5\\t1\\t1\\t1\\t1\\t1\\t200\\t1050\\t90\\t30\\t92.0\\tcaption\\n"
    ))
    @patch("visual_qc.decode_ocr_sample", return_value=b"png")
    @patch("visual_qc.decode_sample", return_value=bytes([64]) * (64 * 36))
    @patch("visual_qc.probe_media")
    def test_inspect_video_ocr_warns_on_near_edge_text(self, probe, _decode, _png, _ocr):
        probe.return_value = self._media()
        report = inspect_video("sample.mp4", sample_interval=5.0, ocr=True)
        self.assertEqual(report["status"], "warning")
        self.assertTrue(any("near-edge text" in warning for warning in report["warnings"]))
        self.assertIn("near_edge_text_boxes", report["samples"][0])


if __name__ == "__main__":
    unittest.main()
