#!/usr/bin/python
# -*- coding=utf-8 -*-
from __future__ import unicode_literals

import unittest
import unicodedata

import pyarabic.araby as ar
from pyarabic.unshape import glyphs_to_letters, unshaping_text, unshaping_word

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


class UnshapingTestCase(unittest.TestCase):
    """ unshaping_* take glyphs in visual order, as in text copied from
    programs that do not support Arabic, and return letters in logical order """

    def test_unshaping_text_lines(self):
        """ unshaping_text unshapes each line, without adding an empty first line """
        text = ("\uFEE2\uFEDC\uFEF4\uFEE0\uFECB \uFEE1\uFEFC\uFEB4\uFEDF\uFE8D\n"   # السلام عليكم
                "\uFE8E\uFE92\uFEA3\uFEAE\uFEE3")                                    # مرحبا
        self.assertEqual(unshaping_text(text), "السلام عليكم\nمرحبا")
        self.assertEqual(unshaping_text(""), "")

    def test_unshaping_numbers(self):
        """ numbers and Latin words are written from left to right in visual order too """
        year = "2026 \uFEE1\uFE8E\uFECB"   # عام 2026
        self.assertEqual(unshaping_text(year), "عام 2026")
        for word in ("2026", "\u0662\u0660\u0662\u0666", "3.14", "12:30", "1,250.75", "PDF"):
            self.assertEqual(unshaping_word(word), word)
        # attached to a letter or to punctuation
        self.assertEqual(unshaping_word("15\uFE8F"), "ب15")
        self.assertEqual(unshaping_word(".2026"), "2026.")

    def test_unshaping_word_forms_a(self):
        """ unshaping_word converts glyphs that are not in its table, like the
        ligature U+FDF2 (Allah), as glyphs_to_letters does """
        self.assertEqual(unshaping_word("\uFDF2"), "الله")
        line = "\uFDF2 \uFEFB\uFE87 \uFEEA\uFEDF\uFE87 \uFEFB"   # لا إله إلا الله
        self.assertEqual(unshaping_text(line), "لا إله إلا الله")
        for code in list(range(0xFB50, 0xFE00)) + list(range(0xFE70, 0xFF00)):
            self.assertEqual(unshaping_word(unichr(code)), glyphs_to_letters(unichr(code)), hex(code))


if __name__ == '__main__':
    unittest.main()
