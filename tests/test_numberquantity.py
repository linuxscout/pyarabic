#!/usr/bin/python
# -*- coding=utf-8 -*-
import unittest
import pyarabic.number as nb
import pyarabic.numberquantity as nq

NUMERIC = "number"
MASCULINE="masculine"
FEMININE = "feminine"
CASE_MARFOU3 = "مرفوع"
UNVOCALIZED = "unvocalized"
VOCALIZED = "vocalized"
CORRECT = True
INCORRECT = False

TestData_GROUPS = {}
class NumberQuantityTestCase(unittest.TestCase):
    """Tests for `number.py`."""
    def setUp(self):
        self.converter = nq.NumberQuantity()

    def compare(self, unity, number, words, message="", expected_match=True):

        output = self.converter.number2quantity(number, unity)
        self.assertEqual(output==words,expected_match,
                              f"{message} -u:{unity}: n:{number} --→ {output!r}, expected {words!r}")

    def check_set(self, test_data_groups):
        for group in test_data_groups:
            test_data = test_data_groups[group]
            for unity, number, words, message, expected in test_data:
                with self.subTest(unity=unity,
                                  number=number):
                    self.compare(number, unity, words, group, expected)
    @unittest.skip("skipping this test")
    def test_gender_unvocalized_marfou3(self):
        self.converter.set_marfou3()
        samples_groups = TestData_GROUPS
        self.check_set(samples_groups)


    def test_unity_1(self):
        """The default is a masculine counted object, set_feminine(2) a feminine one."""
        cases = [
        ("دينار", '3', u"ثلاثة دنانير"),
        ("دينار", '10', u"عشرة دنانير"),
        ("دينار", '13', u"ثلاثة عشر دينارا"),
        ("دينار", '25', u"خمسة وعشرون دينارا"),
        ("دينار", '3000', u"ثلاثة آلاف دينار"),

        ("سنة", '1', u"سنة"),
        ("سنة", '2', u"سنتان"),
        ("سنة", '3', u"ثلاث سنوات"),
        ("سنة", '10', u"عشر سنوات"),
        ("سنة", '13', u"ثلاث عشرة سنة"),
        ("سنة", '25', u"خمس وعشرون سنة"),
        ("سنة", '3000', u"ثلاثة آلاف سنة"),
        ("سنة", '3000', u"ثلاثة آلاف سنة"),
        ("سنة", '3000000', u"ثلاثة ملايين سنة"),
        ("سنة", '3000000000', u"ثلاثة مليارات سنة"),
        ]
        for unity, number, words in cases:
            with self.subTest(unity=unity, number=number):
                self.compare(unity, number, words)


if __name__ == '__main__':
    unittest.main()
