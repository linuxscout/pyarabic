#!/usr/bin/python
# -*- coding=utf-8 -*-
import unittest

import pyarabic.araby as araby
from pyarabic.kalima import Kalima


class KalimaTestCase(unittest.TestCase):
    """Tests for `kalima.py`."""

    def test_create(self):
        """A word is given vocalized, or as letters and marks"""
        word = Kalima("سَلامٌ")
        self.assertEqual(word.letters, "سلام")
        self.assertEqual(word.get_marks(), araby.FATHA + araby.TATWEEL * 2 + araby.DAMMATAN)
        self.assertEqual(word.get_vocalized(), "سَلامٌ")
        self.assertEqual(Kalima(word.letters, word.marks).word, "سَلامٌ")

    def test_display(self):
        word = Kalima("سَلامٌ")
        self.assertEqual(str(word), "سَلامٌ")
        self.assertEqual(repr(word), "(%s, %s)" % (word.letters, word.marks))

    def test_equality(self):
        """Words are equal if they have the same letters and the same marks"""
        word = Kalima("سَلام")
        self.assertTrue(word == Kalima("سَلام"))
        self.assertFalse(word != Kalima("سَلام"))
        for other in ("سِلام", "سَلاح", "كتاب"):
            self.assertFalse(word == Kalima(other), other)
            self.assertTrue(word != Kalima(other), other)

    def test_partial_vocalization(self):
        """>= and <= accept a mark that is missing in one of the words"""
        word = Kalima("سَلام")
        for other, similar in (("سلامٌ", True), ("سِلام", False), ("كتاب", False)):
            self.assertEqual(word >= Kalima(other), similar, other)
            self.assertEqual(word <= Kalima(other), similar, other)

    def test_letters(self):
        word = Kalima("سَلامٌ")
        self.assertEqual(len(word), 4)
        self.assertEqual(word[0], "س")
        self.assertEqual(word[1:3], "لا")
        self.assertEqual("".join(word), "سلام")
        self.assertEqual(word.letter(3), "م")
        self.assertIsNone(word.letter(4))
        self.assertEqual(word.mark(3), araby.DAMMATAN)
        self.assertIsNone(word.mark(4))
        self.assertFalse(Kalima(""))
        word[0] = "ك"
        self.assertEqual(word.word, "كَلامٌ")

    def test_add(self):
        word = Kalima("وَ") + Kalima("سَلامٌ")
        self.assertEqual(word.word, "وَسَلامٌ")
        word = Kalima("وَ")
        word += Kalima("سَلامٌ")
        self.assertEqual(word.word, "وَسَلامٌ")

    def test_checks(self):
        self.assertTrue(Kalima("مسلّم").has_shadda())
        self.assertFalse(Kalima("سلام").has_shadda())
        self.assertTrue(Kalima("سَلام").is_vocalized())
        self.assertFalse(Kalima("سلام").is_vocalized())
        self.assertTrue(Kalima("سَلام").is_arabic())
        self.assertFalse(Kalima("salam").is_arabic())


if __name__ == '__main__':
    unittest.main()
