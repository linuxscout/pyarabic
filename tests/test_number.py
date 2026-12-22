#!/usr/bin/python
# -*- coding=utf-8 -*-
import unittest
import sys
import pyarabic.number as nb

class NumberTestCase(unittest.TestCase):
    """Tests for `number.py`."""

    def test_int2_str(self):
        an = nb.ArNumbers()
        self.assertEqual(an.int2str('125'), u"مئة و خمسة و عشرون")

    def test_int2_str_feminine(self):
        """The default is a masculine counted object, set_feminine(2) a feminine one."""
        masculine = nb.ArNumbers()
        self.assertEqual(masculine.get_feminine(), 1)
        self.assertEqual(masculine.int2str('3'), u"ثلاثة")
        self.assertEqual(masculine.int2str('10'), u"عشرة")
        self.assertEqual(masculine.int2str('13'), u"ثلاثة عشر")
        self.assertEqual(masculine.int2str('3000'), u"ثلاثة آلاف")

        feminine = nb.ArNumbers()
        feminine.set_feminine(2)
        self.assertEqual(feminine.int2str('3'), u"ثلاث")
        self.assertEqual(feminine.int2str('10'), u"عشر")
        self.assertEqual(feminine.int2str('13'), u"ثلاث عشرة")
        self.assertEqual(feminine.int2str('3000'), u"ثلاث آلاف")

    def test_int2_str_eleven_and_twelve_unchanged(self):
        """11 and 12 were already correct and must not move with the swap."""
        masculine = nb.ArNumbers()
        self.assertEqual(masculine.int2str('11'), u"أحد عشر")
        self.assertEqual(masculine.int2str('12'), u"إثنا عشر")
        feminine = nb.ArNumbers()
        feminine.set_feminine(2)
        self.assertEqual(feminine.int2str('11'), u"إحدى عشرة")
        self.assertEqual(feminine.int2str('12'), u"إثنتا عشرة")

    def test_number2text(self):
        self.assertEqual(nb.number2text('125'), u"مئة و خمسة و عشرون")
        self.assertEqual(nb.number2text(125), u"مئة و خمسة و عشرون")
        self.assertEqual(nb.number2text(125.5), u"مئة و خمسة و عشرون فاصلة خمسة")
        self.assertEqual(nb.number2text("125..5"), u"صفر")
        self.assertEqual(nb.number2ordinal(125), u"المئة والخامس والعشرون")
if __name__ == '__main__':
    unittest.main()
