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


if __name__ == '__main__':
    unittest.main()
