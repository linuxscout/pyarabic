#!/usr/bin/python
# -*- coding=utf-8 -*-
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


    def test_normalize_hamza_keeps_the_alef_forms_that_are_not_hamza(self):
        """Alef Maksura and the superscript Alef are not Hamza forms"""
        self.assertEqual(normalize.normalize_hamza(u"على"), u"على")
        self.assertEqual(normalize.normalize_hamza(u"مستشفى"), u"مستشفى")
        self.assertEqual(normalize.normalize_hamza(u"هٰذا"), u"هٰذا")

    def test_normalize_hamza_still_converts_the_hamza_forms(self):
        """The forms the docstring lists still collapse"""
        self.assertEqual(
            normalize.normalize_hamza(u"أهؤلاء من أولئكُ"),
            u"اهءلاء من اولءكُ")
        self.assertEqual(normalize.normalize_hamza(u"آمن إسلام"), u"امن اسلام")

    def test_normalize_hamza_folds_alef_wasla(self):
        """Alef Wasla becomes a bare Alef, as strip_quranic_marks does"""
        self.assertEqual(normalize.normalize_hamza(u"ٱلرحمن"), u"الرحمن")
        self.assertEqual(normalize.normalize_hamza(u"ٱلْحَمْدُ"), u"الْحَمْدُ")

    def test_normalize_searchtext_drops_the_superscript_alef(self):
        """A word written with a superscript Alef matches it written without"""
        self.assertEqual(normalize.normalize_searchtext(u"هٰذا"), u"هذا")
        self.assertEqual(
            normalize.normalize_searchtext(u"الرَّحْمَٰنِ"), u"الرحمن")


if __name__ == '__main__':
    unittest.main()
