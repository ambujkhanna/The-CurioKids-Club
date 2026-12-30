import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "pipeline"))
from caption_layout import caption_chunks


def measure(text):
    return sum(10 if char == " " else 18 for char in text)


class CaptionLayoutTests(unittest.TestCase):
    def test_splits_long_three_word_phrase_by_measured_width(self):
        words = [["HOW", 0, 0.2], ["PHOTOSYNTHESIS", 0.2, 0.7], ["WORKS", 0.7, 1.0]]
        chunks = caption_chunks(words, measure, max_width=340)
        self.assertEqual([[w[0] for w in chunk] for chunk in chunks], [["HOW", "PHOTOSYNTHESIS"], ["WORKS"]])

    def test_keeps_punctuation_as_a_caption_boundary(self):
        words = [["HELLO,", 0, 0.2], ["FRIEND", 0.2, 0.4], ["HOW", 0.4, 0.6], ["ARE", 0.6, 0.8], ["YOU?", 0.8, 1.0]]
        chunks = caption_chunks(words, measure, max_width=1000)
        self.assertEqual([[w[0] for w in chunk] for chunk in chunks], [["HELLO,"], ["FRIEND", "HOW", "ARE"], ["YOU?"]])

    def test_preserves_all_words_and_caps_chunk_size(self):
        words = [[f"W{i}", i, i + 0.1] for i in range(8)]
        chunks = caption_chunks(words, measure, max_width=1000, max_words=3)
        self.assertEqual([w[0] for chunk in chunks for w in chunk], [w[0] for w in words])
        self.assertTrue(all(len(chunk) <= 3 for chunk in chunks))

    def test_curio_kids_joined_brand_word_is_measured_as_one_token(self):
        words = [["CurioKids", 0, 0.4], ["CLUB", 0.4, 0.6]]
        chunks = caption_chunks(words, measure, max_width=500)
        self.assertEqual([[w[0] for w in chunk] for chunk in chunks], [["CurioKids", "CLUB"]])


if __name__ == "__main__":
    unittest.main()
