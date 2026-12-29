#!/usr/bin/python
# -*- coding=utf-8 -*-
import unicodedata
import unittest
from pyarabic import normalize


class NormalizeTestCase(unittest.TestCase):
    """Tests for `normalize.py`."""

    def test_normalize_searchtext(self):
        """Test that ALEF MAKSURA becomes YEH, as the docstring states"""
        self.assertEqual(
            normalize.normalize_searchtext(u"أستشتري دمـــى آلية لأبنائك قبل الإغلاق"),
            u"استشتري دمي اليه لابناءك قبل الاغلاق")
        self.assertEqual(normalize.normalize_searchtext(u"على مدرسة"), u"علي مدرسه")

    def test_reduce_repeated_letters(self):
        """Test reduce_repeated_letters on elongated words and laughter"""
        cases = [
            ("هههههههه", "ههه"),
            ("واااااو", "واااو"),
            ("جمييييييل", "جميييل"),
            ("لااااا", "لااا"),
            ("ممتااااز", "ممتاااز"),
            ("حلووو", "حلووو"),                       # a run of 3 is kept
            ("قال: ههههههه، جمييييل!", "قال: ههه، جميييل!"),
            ("ه" * 100000, "ههه"),
        ]
        for text, expected in cases:
            self.assertEqual(normalize.reduce_repeated_letters(text), expected)

    def test_reduce_repeated_letters_max_repeat(self):
        """Test reduce_repeated_letters with another max_repeat"""
        cases = [
            ("هههههههه", 2, "هه"),
            ("واااااو", 2, "وااو"),
            ("جمييييييل", 2, "جمييل"),
            ("لااااا", 2, "لاا"),
            ("ممتااااز", 2, "ممتااز"),
            ("مممننن", 2, "ممنن"),                    # each run on its own
            ("هههه", 10, "هههه"),                     # a run shorter than max_repeat
        ]
        for text, max_repeat, expected in cases:
            self.assertEqual(normalize.reduce_repeated_letters(text, max_repeat=max_repeat),
                             expected)

    def test_reduce_repeated_letters_sentences(self):
        """Test reduce_repeated_letters on informal sentences"""
        cases = [
            ("آآآآه يا ليل", "آآآه يا ليل", "آآه يا ليل"),
            ("ياااا ليل", "يااا ليل", "ياا ليل"),
            ("حبييييبتي", "حبيييبتي", "حبييبتي"),
            ("سلاااام", "سلااام", "سلاام"),
            ("ممممم", "ممم", "مم"),
            ("يااااا سَلااااممم", "يااا سَلاااممم", "ياا سَلاامم"),
            ("حلووووووو مررررة", "حلووو مرررة", "حلوو مررة"),
            ("لااااااا بجد؟", "لااا بجد؟", "لاا بجد؟"),
            ("مُممممممم مش عارف", "مُممم مش عارف", "مُمم مش عارف"),
            ("إزااااي كدههههه", "إزاااي كدههه", "إزااي كدهه"),
            ("جميللللللل جداً", "جميللل جداً", "جميلل جداً"),
        ]
        for text, expected_3, expected_2 in cases:
            with self.subTest(text=text):
                self.assertEqual(normalize.reduce_repeated_letters(text), expected_3)
                self.assertEqual(normalize.reduce_repeated_letters(text, max_repeat=2), expected_2)

    def test_reduce_repeated_letters_keeps_other_characters(self):
        """Test reduce_repeated_letters keeps what is not an Arabic letter"""
        for text in ["", "جمــــيل", "!!!!!!", "؟؟؟؟", "😂😂😂😂", "coooool www.x.com III",
                     "١١١١١ 11111"]:
            self.assertEqual(normalize.reduce_repeated_letters(text, max_repeat=2), text)
        # tatweel hides a repeat: strip it first
        self.assertEqual(normalize.reduce_repeated_letters("جمييــيييل"), "جمييــيييل")
        text = normalize.strip_tatweel("جمييــيييل")
        self.assertEqual(normalize.reduce_repeated_letters(text), "جميييل")

    def test_reduce_repeated_letters_keeps_marks_in_place(self):
        """Test reduce_repeated_letters never moves a mark to another letter"""
        cases = [
            ("ممممممَ", 3, "ممممَ"),           # five plain Meem, then Meem with Fatha
            ("ممممَ", 2, "مممَ"),              # three plain Meem, then Meem with Fatha
            ("مممممۡ", 3, "ممممۡ"),            # four plain Meem, then a Quranic sukun
            ("مممم\u0360", 2, "ممم\u0360"),    # a combining mark of another script
        ]
        for text, max_repeat, expected in cases:
            self.assertEqual(normalize.reduce_repeated_letters(text, max_repeat=max_repeat),
                             expected)

    def test_reduce_repeated_letters_mark_boundaries(self):
        """Test the first and last code point of each range of marks"""
        marks = ["\u0610", "\u061a", "\u064b", "\u065f", "\u0670", "\u06d6", "\u06dc",
                 "\u06df", "\u06e4", "\u06e7", "\u06e8", "\u06ea", "\u06ed", "\u0898",
                 "\u089f", "\u08ca", "\u08e1", "\u08e3", "\u08ff", "\U00010efd",
                 "\U00010eff", "\u0300", "\u036f", "\u1ab0", "\u1aff", "\u1dc0", "\u1dff",
                 "\u20d0", "\u20ff", "\ufe20", "\ufe2f"]
        for mark in marks:
            with self.subTest(mark="U+%04X" % ord(mark)):
                # the mark stays on the last Meem, which is not part of the run
                self.assertEqual(normalize.reduce_repeated_letters("مممم" + mark, max_repeat=2),
                                 "ممم" + mark)
        # not marks: tatweel, end of ayah, small Waw, Arabic comma
        for char in ["\u0640", "\u06dd", "\u06e5", "\u060c"]:
            with self.subTest(char="U+%04X" % ord(char)):
                self.assertEqual(normalize.reduce_repeated_letters("مممم" + char, max_repeat=2),
                                 "مم" + char)


    def test_reduce_repeated_letters_max_repeat_below_2(self):
        """Test reduce_repeated_letters rejects a max_repeat below 2"""
        for max_repeat in (1, 0, -1):
            with self.assertRaises(ValueError):
                normalize.reduce_repeated_letters("ههه", max_repeat=max_repeat)
        with self.assertRaises(ValueError):
            normalize.reduce_repeated_letters("", max_repeat=1)

    def test_reduce_repeated_letters_keeps_words(self):
        """Test reduce_repeated_letters keeps words with the same letter twice"""
        for word in ["الله", "الليل", "مما", "إنني"]:
            self.assertEqual(normalize.reduce_repeated_letters(word, max_repeat=2), word)


    def test_reduce_repeated_letters_max_repeat_not_an_integer(self):
        """Test reduce_repeated_letters rejects a max_repeat that is not an integer"""
        for max_repeat in (2.5, 2.0, "2", None):
            for text in ("هههه", "abc"):
                with self.subTest(max_repeat=max_repeat, text=text):
                    with self.assertRaises(TypeError):
                        normalize.reduce_repeated_letters(text, max_repeat=max_repeat)
        # True and False are integers below 2
        for max_repeat in (True, False):
            with self.assertRaises(ValueError):
                normalize.reduce_repeated_letters("هههه", max_repeat=max_repeat)


    def test_reduce_repeated_letters_harakat(self):
        """Test reduce_repeated_letters on letters with marks"""
        cases = [
            ("يَيَيَيَيَ", 2, "يَيَ"),
            ("يَيَيَيَيَ", 3, "يَيَيَ"),
            ("حُلووووو", 2, "حُلوو"),
            ("مُممم", 2, "مُمم"),                  # the first Meem, with a Damma, is not a repeat
            ("مَّمَّمَّ", 2, "مَّمَّ"),                # a unit with two marks
            ("مَمَمَمُمُمُ", 2, "مَمَمُمُ"),
            ("مَمَمَمَّ", 2, "مَمَمَّ"),          # the last Meem, with a shadda, is not a repeat
            ("ووُوُوُو", 2, "ووُوُو"),          # a plain Waw is not a repeat of a Waw with Damma
            ("مُحَمَّد", 2, "مُحَمَّد"),
            ("مُمٌمًمَمَمٌ", 2, "مُمٌمًمَمَمٌ"),    # different harakat
            ("\u0627\u0653" * 4 + "ه", 3, "\u0627\u0653" * 3 + "ه"),   # alef and Maddah above
            ("هَ" * 100000, 3, "هَهَهَ"),
        ]
        for text, max_repeat, expected in cases:
            with self.subTest(text=text[:12]):
                self.assertEqual(normalize.reduce_repeated_letters(text, max_repeat=max_repeat),
                                 expected)
        # different harakat hide a repeat: strip them first
        text = normalize.strip_tashkeel("مُمٌمًمَمَمٌ")
        self.assertEqual(normalize.reduce_repeated_letters(text), "ممم")

    def test_reduce_repeated_letters_mark_order(self):
        """Test reduce_repeated_letters compares units code point by code point"""
        shadda_fatha, fatha_shadda = "\u0645\u0651\u064e", "\u0645\u064e\u0651"
        mixed = (shadda_fatha + fatha_shadda) * 2
        self.assertEqual(normalize.reduce_repeated_letters(mixed, max_repeat=2), mixed)
        # NFC puts the marks in one order
        self.assertEqual(normalize.reduce_repeated_letters(unicodedata.normalize("NFC", mixed),
                                                    max_repeat=2), fatha_shadda * 2)



if __name__ == '__main__':
    unittest.main()
