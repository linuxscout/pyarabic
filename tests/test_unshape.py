#!/usr/bin/python
# -*- coding=utf-8 -*-
from __future__ import unicode_literals

import unittest
import unicodedata

import pyarabic.araby as ar
from pyarabic.unshape import glyphs_to_letters, unshaping_word

try:
    unichr
except NameError:  # Python 3
    unichr = chr


class GlyphsToLettersTestCase(unittest.TestCase):

    def test_issue_64_words(self):
        """ Words from issue #64 become standard Arabic words """
        words = {
            "اﻟﻤﺴﺌﻮﻟﻴﺔ": "المسئولية",
            "ﻣﺴﺎﻣﻌﻬﻢ": "مسامعهم",
            "ﻓﻜﻠﻨﺎ": "فكلنا",
            "ﻣﺒﺎدراﺗﻨﺎ": "مبادراتنا",
            "ﻓﻬﻢ": "فهم",
            "اﻟﻤﻨﻈﻮﻣﺔ": "المنظومة",
        }
        for glyphs, letters in words.items():
            self.assertEqual(glyphs_to_letters(glyphs), letters)
            self.assertTrue(ar.is_arabicword(glyphs_to_letters(glyphs)))

    def test_ligatures(self):
        """ Lam-alef and word ligatures expand to letters """
        self.assertEqual(glyphs_to_letters("ﻻ"), "لا")
        self.assertEqual(glyphs_to_letters("ﻷ"), "لأ")
        self.assertEqual(glyphs_to_letters("ﷲ"), "الله")

    def test_presentation_forms_a(self):
        """ Forms-A glyphs (Persian and Urdu letters) are converted too """
        self.assertEqual(glyphs_to_letters("ﮐ"), "ک")
        self.assertEqual(glyphs_to_letters("ﮊ"), "ژ")

    def test_harakat_forms(self):
        """ Isolated harakat glyphs stay on their letter (no space added) """
        vocalized = "\ufee3\ufe76\ufeae\ufe7e\ufea3\ufe76\ufe91\ufe70\ufe8e"
        self.assertEqual(glyphs_to_letters(vocalized), "مَرْحَبًا")
        self.assertEqual(glyphs_to_letters("\ufc60"), "\u064e\u0651")
        self.assertEqual(glyphs_to_letters("\ufe77"), "\u0640\u064e")

    def test_order_kept(self):
        """ The text order is kept (no reversal) """
        text = "ﻣﺴﺎﻣﻌﻬﻢ ﻓﻬﻢ"
        self.assertEqual(glyphs_to_letters(text), "مسامعهم فهم")

    def test_other_text_unchanged(self):
        """ Standard letters, Latin ligatures and fullwidth text stay as they are """
        text = "العربية ﬁle Ａ 123 مَرْحَبًا"
        self.assertEqual(glyphs_to_letters(text), text)
        self.assertEqual(glyphs_to_letters(""), "")

    def test_every_glyph_converted(self):
        """ No glyph from either presentation forms block remains """
        for code in list(range(0xFB50, 0xFE00)) + list(range(0xFE70, 0xFF00)):
            char = unichr(code)
            if unicodedata.normalize("NFKC", char) == char:
                continue  # unassigned or no compatibility mapping
            result = glyphs_to_letters(char)
            self.assertTrue(all(not (0xFB50 <= ord(c) <= 0xFDFF or 0xFE70 <= ord(c) <= 0xFEFF)
                                for c in result), hex(code))


class UnshapingWordTestCase(unittest.TestCase):

    def test_lam_alef(self):
        """ Isolated and final lam-alef ligatures expand to letters """
        # words in display order, as written by a renderer without bidi support
        self.assertEqual(unshaping_word("\ufea9\ufefb\ufeed\ufe83"), "أولاد")
        self.assertEqual(unshaping_word("\ufee1\ufefc\ufeb3"), "سلام")
        self.assertEqual(unshaping_word("\ufee5\ufef5\ufe8d"), "الآن")

    def test_every_letter_form(self):
        """ Every Arabic letter form is replaced by its standard letters """
        for code in range(0xFE80, 0xFEFD):
            char = unichr(code)
            self.assertEqual(unshaping_word(char),
                             unicodedata.normalize("NFKC", char), hex(code))


if __name__ == '__main__':
    unittest.main()
