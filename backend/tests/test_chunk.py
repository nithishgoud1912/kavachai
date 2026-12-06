"""Regression tests for bounded, forward-moving text windows."""
import unittest

from app.ingestion.chunk import chunk_pages


class ChunkPagesTests(unittest.TestCase):
    def test_does_not_repeat_tail(self):
        chunks = chunk_pages([{"page": 1, "text": "abcdefghij"}], 6, 2)
        self.assertEqual([chunk["text"] for chunk in chunks], ["abcdef", "efghij"])

    def test_break_too_near_start_cannot_stall(self):
        chunks = chunk_pages([{"page": 1, "text": "a bcdEF"}], 5, 3)
        self.assertEqual([chunk["text"] for chunk in chunks], ["a bcd", "bcdEF"])

    def test_invalid_parameters_fail_instead_of_looping(self):
        for size, overlap in [(0, 0), (8, -1), (8, 8), (8, 9)]:
            with self.subTest(size=size, overlap=overlap):
                with self.assertRaises(ValueError):
                    chunk_pages([], size, overlap)
