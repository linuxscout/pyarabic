#!/usr/bin/python
# -*- coding=utf-8 -*-
import unittest
import pyarabic.soundex as soundex

class SoundexTestCase(unittest.TestCase):
    """Tests for `number.py`."""

    def test_soundex(self):
        self.assertEqual(soundex.soundex("عدي",4),"A300")
        self.assertEqual(soundex.soundex("بسنت", 4), "B253")
        self.assertEqual(soundex.soundex("بسنة", 4), "B253")
        self.assertEqual(soundex.soundex("سلمى", 4), "S450")

    def test_soundex_hamza_and_alef_forms(self):
        self.assertEqual(soundex.soundex("أحمد", 4), "A530")
        self.assertEqual(soundex.soundex("إبراهيم", 4), "A165")
        self.assertEqual(soundex.soundex("آدم", 4), "A350")
        self.assertEqual(soundex.soundex("سماء", 4), "S500")
        self.assertEqual(soundex.soundex("سماأ", 4), "S500")

    def test_soundex_empty_string(self):
        self.assertEqual(soundex.soundex("", 4), "")

    def test_soundex_ignores_diacritics_and_tatweel(self):
        # the same word, with and without harakat, shadda or tatweel
        for plain, vocalized in [("مسك", "مِسْك"),
                                 ("قطط", "قِطَط"),
                                 ("ممتد", "مُمْتَدّ"),
                                 ("ددد", "دَدَدَ"),
                                 ("كتاب", "كـــتاب")]:
            self.assertEqual(soundex.soundex(plain, 6),
                             soundex.soundex(vocalized, 6))
        self.assertEqual(soundex.soundex("مِسْك", 4), "M200")
        self.assertEqual(soundex.soundex("\u064e\u0640", 4), "")


if __name__ == '__main__':
    unittest.main()
