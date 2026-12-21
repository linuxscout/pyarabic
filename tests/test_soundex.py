#!/usr/bin/python
# -*- coding=utf-8 -*-
import unittest
import pyarabic.soundex as soundex

class SoundexTestCase(unittest.TestCase):
    """Tests for `number.py`."""

    def test_soundex(self):
        self.assertEqual(soundex.soundex("عدي",4),"A300")

    def test_soundex_hamza_and_alef_forms(self):
        self.assertEqual(soundex.soundex("أحمد", 4), "A530")
        self.assertEqual(soundex.soundex("إبراهيم", 4), "A165")
        self.assertEqual(soundex.soundex("آدم", 4), "A350")

    def test_soundex_empty_string(self):
        self.assertEqual(soundex.soundex("", 4), "")



if __name__ == '__main__':
    unittest.main()
