"""Tests for Word Ladder core."""
import os
import random
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

import word_ladder as core


class TestCore(unittest.TestCase):
    def test_config_default(self):
        self.assertEqual(core.config("bad"), core.config("normal"))

    def test_word_set_default(self):
        self.assertEqual(core.word_set("bad"), core.word_set("normal"))

    def test_differs_by_one(self):
        self.assertTrue(core.differs_by_one("cold", "cord"))
        self.assertFalse(core.differs_by_one("cold", "card"))
        self.assertFalse(core.differs_by_one("cold", "cold"))
        self.assertFalse(core.differs_by_one("cold", "stone"))

    def test_valid_step(self):
        words = core.word_set("easy")
        self.assertTrue(core.valid_step("cold", "cord", words))
        self.assertFalse(core.valid_step("cold", "warm", words))
        self.assertFalse(core.valid_step("cold", "xxxx", words))

    def test_choose_puzzle(self):
        self.assertIn(core.choose_puzzle("easy", random.Random(0)), core.PUZZLES["easy"])

    def test_neighbors(self):
        self.assertEqual(core.neighbors("cold", core.word_set("easy")), ["bold", "cord"])

    def test_shortest_path(self):
        path = core.shortest_path("cold", "warm", core.word_set("easy"))
        self.assertEqual(path, ["cold", "cord", "card", "ward", "warm"])

    def test_shortest_path_none(self):
        self.assertIsNone(core.shortest_path("cold", "xxxx", core.word_set("easy")))

    def test_score_for(self):
        self.assertEqual(core.score_for("easy", 2, 5), 85)
        self.assertEqual(core.score_for("normal", 2, 5), 170)
        self.assertEqual(core.score_for("easy", 2, 5, False), 0)


if __name__ == "__main__":
    unittest.main()
