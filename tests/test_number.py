#!/usr/bin/python
# -*- coding=utf-8 -*-
import unittest
import pyarabic.number as nb
TestData = [
    ("masculine", '3', u"ثلاثة", "", True),
    ("masculine", '10', u"عشرة", "", True),
    ("masculine", '13', u"ثلاثة عشر", "", True),
    # ("masculine",'25'), u"خمسة و عشرون", "", True),
    ("masculine", '3000', u"ثلاثة آلاف", "", True),

    ("feminine", '3', u"ثلاث", "", True),
    ("feminine", '10', u"عشر", "", True),
    ("feminine", '13', u"ثلاث عشرة", "", True),
    ("feminine", '25', u"خمس و عشرون", "", True),
    ("feminine", '3000', u"ثلاثة آلاف", "", True),
    # ("feminine",'3000'), u"ثلاثة آلاف", "", True),
    # ("feminine",'3000000'), u"ثلاثة ملايين", "", True),
    # ("feminine",'3000000000'), u"ثلاثة ملايير", "", True),

    # 11 and 12 were already correct and must not move with the swap.
    ("masculine", '11', u"أحد عشر", "", True),
    ("masculine", '12', u"اثنا عشر", "", True),
    ("feminine", '11', u"إحدى عشرة", "", True),
    ("feminine", '12', u"اثنتا عشرة", "", True),

    # 13 and 19 were already correct and must not move with the swap.
    ("masculine", '13', u"ثلاثة عشر", "", True),
    ("masculine", '19', u"تسعة عشر", "", True),
    # thaousands
    ("masculine", '13000', u"ثلاثة عشر ألف", "", True),
    ("masculine", '19000', u"تسعة عشر ألف", "", True),
    # millions
    ("masculine", '13000000', u"ثلاثة عشر مليون", "", True),
    ("masculine", '19000000', u"تسعة عشر مليون", "", True),
    # billions
    ("masculine", '13000000000', u"ثلاثة عشر مليار", "", True),
    ("masculine", '19000000000', u"تسعة عشر مليار", "", True),

    ("feminine", '13', u"ثلاث عشرة", "", True),
    ("feminine", '19', u"تسع عشرة", "", True),
    # thaousands
    ("feminine", '13000', u"ثلاثة عشر ألف", "", True),
    ("feminine", '19000', u"تسعة عشر ألف", "", True),
    # millions
    ("feminine", '13000000', u"ثلاثة عشر مليون", "", True),
    ("feminine", '19000000', u"تسعة عشر مليون", "", True),
    # billions
    ("feminine", '13000000000', u"ثلاثة عشر مليار", "", True),
    ("feminine", '19000000000', u"تسعة عشر مليار", "", True),

    # 13 and 19 were already correct and must not move with the swap.
    ("masculine", '23', u"ثلاثة و عشرون", "", True),
    ("masculine", '99', u"تسعة و تسعون", "", True),
    # thaousands
    ("masculine", '23000', u"ثلاثة و عشرون ألف", "", True),
    ("masculine", '99000', u"تسعة و تسعون ألف", "", True),
    # thaousands
    ("masculine", '23025', u"ثلاثة و عشرون ألف وخمسة و عشرون", "", True),
    ("masculine", '99067', u"تسعة و تسعون ألف و سبعة و ستون", "", True),
    # millions
    ("masculine", '23000000', u"ثلاثة و عشرون مليون", "", True),
    ("masculine", '99000000', u"تسعة و تسعون مليون", "", True),
    # billions
    ("masculine", '23000000000', u"ثلاثة و عشرون مليار", "", True),
    ("masculine", '99000000000', u"تسعة و تسعون مليار", "", True),

    ("feminine", '23', u"ثلاث و عشرون", "", True),
    ("feminine", '99', u"تسع و تسعون", "", True),
    # thaousands
    ("feminine", '23000', u"ثلاثة و عشرون ألف", "", True),
    ("feminine", '99000', u"تسعة و تسعون ألف", "", True),
    ("feminine", '23025', u"ثلاثة و عشرون ألف وخمس و عشرون", "", True),
    ("feminine", '99067', u"تسعة و تسعون ألف و سبع و ستون", "", True),
    # millions
    ("feminine", '23000000', u"ثلاثة و عشرون مليون", "", True),
    ("feminine", '99000000', u"تسعة و تسعون مليون", "", True),
    # billions
    ("feminine", '23000000000', u"ثلاثة و عشرون مليار", "", True),
    ("feminine", '99000000000', u"تسعة و تسعون مليار", "", True),
]
class NumberTestCase(unittest.TestCase):
    """Tests for `number.py`."""
    def setUp(self):
        self.masculine = nb.ArNumbers()
        self.feminine = nb.ArNumbers()
        self.feminine.set_feminine()
        self.test_data = TestData

    def compare(self,gender, number, words, message=None, expected_match=True):
        converter = self.feminine if gender == 'feminine'else self.masculine
        output = converter.int2str(number)
        self.assertEqual(output==words,expected_match,
                             message or f"{gender}: {number} → {output!r}, expected {words!r}")

    def test_set(self):
        for gender, number, words, message, expected in self.test_data:
            with self.subTest(gender=gender,
                              number=number):
                self.compare(gender, number,words, message, expected)

    def test_int2_str(self):
        an = nb.ArNumbers()
        self.assertEqual(an.int2str('125'), u"مئة و خمسة و عشرون")
    def test_int2_str_feminine(self):
        """The default is a masculine counted object, set_feminine(2) a feminine one."""
        self.compare("masculine",'3', u"ثلاثة")
        self.compare("masculine",'10', u"عشرة")
        self.compare("masculine",'13', u"ثلاثة عشر")
        self.compare("masculine",'25', u"خمسة و عشرون")
        self.compare("masculine",'3000', u"ثلاثة آلاف")

        self.compare("feminine",'3', u"ثلاث")
        self.compare("feminine",'10', u"عشر")
        self.compare("feminine",'13', u"ثلاث عشرة")
        self.compare("feminine",'25', u"خمس و عشرون")
        self.compare("feminine",'3000', u"ثلاثة آلاف")
        self.compare("feminine",'3000', u"ثلاثة آلاف")
        self.compare("feminine",'3000000', u"ثلاثة ملايين")
        self.compare("feminine",'3000000000', u"ثلاثة مليارات")

    def test_int2_str_eleven_and_twelve_unchanged(self):
        """11 and 12 were already correct and must not move with the swap."""
        self.compare("masculine",'11', u"أحد عشر")
        self.compare("masculine",'12', u"اثنا عشر")
        self.compare("feminine",'11', u"إحدى عشرة")
        self.compare("feminine",'12', u"اثنتا عشرة")


    # @unittest.skip("Not implemented yet")
    def test_int2_str_13_19_changed(self):
        """13 and 19 were already correct and must not move with the swap."""
        self.compare("masculine",'13', u"ثلاثة عشر")
        self.compare("masculine",'19', u"تسعة عشر")
        # thaousands
        self.compare("masculine",'13000', u"ثلاثة عشر ألف")
        self.compare("masculine",'19000', u"تسعة عشر ألف")
        # millions
        self.compare("masculine",'13000000', u"ثلاثة عشر مليون")
        self.compare("masculine",'19000000', u"تسعة عشر مليون")
        # billions
        self.compare("masculine",'13000000000', u"ثلاثة عشر مليار")
        self.compare("masculine",'19000000000', u"تسعة عشر مليار")

        self.compare("feminine",'13', u"ثلاث عشرة")
        self.compare("feminine",'19', u"تسع عشرة")
        # thaousands
        self.compare("feminine",'13000', u"ثلاثة عشر ألف")
        self.compare("feminine",'19000', u"تسعة عشر ألف")
        # millions
        self.compare("feminine",'13000000', u"ثلاثة عشر مليون")
        self.compare("feminine",'19000000', u"تسعة عشر مليون")
        # billions
        self.compare("feminine",'13000000000', u"ثلاثة عشر مليار")
        self.compare("feminine",'19000000000', u"تسعة عشر مليار")

    # @unittest.skip("Not implemented yet")
    def test_int2_str_21_99_changed(self):
        """13 and 19 were already correct and must not move with the swap."""
        self.compare("masculine",'23', u"ثلاثة و عشرون")
        self.compare("masculine",'99', u"تسعة و تسعون")
        # thaousands
        self.compare("masculine",'23000', u"ثلاثة و عشرون ألف")
        self.compare("masculine",'99000', u"تسعة و تسعون ألف")
        # millions
        self.compare("masculine",'23000000', u"ثلاثة و عشرون مليون")
        self.compare("masculine",'99000000', u"تسعة و تسعون مليون")
        # billions
        self.compare("masculine",'23000000000', u"ثلاثة و عشرون مليار")
        self.compare("masculine",'99000000000', u"تسعة و تسعون مليار")

        self.compare("feminine",'23', u"ثلاث و عشرون")
        self.compare("feminine",'99', u"تسع و تسعون")
        # thaousands
        self.compare("feminine",'23000', u"ثلاثة و عشرون ألف")
        self.compare("feminine",'99000', u"تسعة و تسعون ألف")
        # millions
        self.compare("feminine",'23000000', u"ثلاثة و عشرون مليون")
        self.compare("feminine",'99000000', u"تسعة و تسعون مليون")
        # billions
        self.compare("feminine",'23000000000', u"ثلاثة و عشرون مليار")
        self.compare("feminine",'99000000000', u"تسعة و تسعون مليار")

    def test_number2text(self):
        self.assertEqual(nb.number2text('125'), u"مئة و خمسة و عشرون")
        self.assertEqual(nb.number2text(125), u"مئة و خمسة و عشرون")
        self.assertEqual(nb.number2text(125.5), u"مئة و خمسة و عشرون فاصلة خمسة")
        self.assertEqual(nb.number2text("125..5"), u"صفر")
        self.assertEqual(nb.number2ordinal(125), u"المئة والخامس والعشرون")
if __name__ == '__main__':
    unittest.main()
