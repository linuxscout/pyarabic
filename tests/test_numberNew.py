#!/usr/bin/python
# -*- coding=utf-8 -*-
import unittest
import pyarabic.arnumericword as arw

from fixtures.number_new_cases import  *


# @unittest.skip("skip test")
class NumberTestCase(unittest.TestCase):
    """Tests for `number.py`."""
    def setUp(self):
        self.masculine = arw.ModifiedArNumbers()
        self.feminine = arw.ModifiedArNumbers()
        self.feminine.set_feminine()
        self.feminine.disable_counted_noun()
        self.masculine.disable_counted_noun()
        self.test_data = TestData_GROUPS

    def compare(self,gender, number, words, message=None, expected_match=True):
        converter = self.feminine if gender == 'feminine'else self.masculine
        output = converter.int2str(number)
        self.assertEqual(output==words,expected_match,
                              f"{message} -{gender}: {number} → {output!r}, expected {words!r}")

    def check_set(self, test_data_groups):
        for group in test_data_groups:
            test_data = test_data_groups[group]
            for gender, number, words, message, expected in test_data:
                with self.subTest(gender=gender,
                                  number=number):
                    self.compare(gender, number,words, group, expected)
    # @unittest.skip("Skip test")
    def test_gender_unvocalized_marfou3(self):
        self.feminine.set_format(1)
        self.masculine.set_format(1)
        samples_groups = TestData_GROUPS
        self.check_set(samples_groups)

    # @unittest.skip("Skip test")
    def test_gender_unvocalized_mansoub(self):
        self.feminine.set_mansoub()
        self.masculine.set_mansoub()
        samples_groups = TestData_mansoub_GROUPS
        self.check_set(samples_groups)

    # @unittest.skip("Skip test")
    def test_gender_unvocalized_majrour(self):
        self.feminine.set_format(3)
        self.masculine.set_format(3)
        samples_groups = TestData_majrour_GROUPS
        self.check_set(samples_groups)



    def test_modified_number2text(self):
        """11 and 12 were already correct and must not move with the swap."""
        converter = arw.ModifiedArNumbers()
        converter.enable_vocalization()
        test_small_case = TEST_CASE_SMALL
        numbers = [0,1,2,3,10,11,12,16,20,21,22,25,95,100,101,102,103,110,111,112,118,
                   100000,300000,
                   102000, 202000, 1985,
                   13000]
        # for n in numbers:
        #     nword = converter.int2str(str(n))
        #     print(f"({n}, '{nword}')")
        for n, expected in test_small_case:
            nword = converter.int2str(str(n))
            self.assertEqual(nword, expected,
                             f"{n} - expected {expected}: output {nword}")




if __name__ == '__main__':
    unittest.main()
