#!/usr/bin/python
# -*- coding=utf-8 -*-
import unittest
import pyarabic.number as nb
import pyarabic.numberordinal as nord

from fixtures.number_ordinal_cases import  *
class NumberTestCase(unittest.TestCase):
    """Tests for `number.py`."""
    def setUp(self):
        pass

    def compare(self,gender, number, words, message=None, expected_match=True, case=1):
        feminine = True if gender == 'feminine'else False

        output = nord.number2ordinal(number, feminine, case)
        n2t = nb.number2text(number)

        self.assertEqual(output==words,expected_match,
                              f"{message} -{gender}: {number} → {output!r}, expected {words!r}  n2t:[{n2t!r}]")

    def check_set(self, test_data_groups, case=1):
        for group in test_data_groups:
            test_data = test_data_groups[group]
            for gender, number, words, message, expected in test_data:
                with self.subTest(gender=gender,
                                  number=number):
                    self.compare(gender, number,words, group, expected, case)
    # @unittest.skip("skipping test")
    def test_gender_unvocalized_marfou3(self):
        samples_groups = TestData_GROUPS
        self.check_set(samples_groups)
    # @unittest.skip("skipping test")
    def test_gender_unvocalized_mansoub(self):
        samples_groups = TestData_mansoub_GROUPS
        self.check_set(samples_groups, case=2)


    def test_number2ordinal(self):
        self.assertEqual(nb.number2ordinal(25), "الخامس والعشرون")

    def test_number2ordinal_mcolley(self):

        test_data = [
            (1, False, "الأول", CORRECT),
            (1, False, "الحادي", INCORRECT),
            ("1", False, "الأول", CORRECT),
            (1, True, "الأولى", CORRECT),
            (1, True, "الحادية", INCORRECT),
            (11, True, "الحادية عشرة", CORRECT),
            (11, True, "الحادية عشر", INCORRECT),
            (12, True, "الثانية عشر", INCORRECT),
            (12, True, "الثانية عشرة", CORRECT),
            (19, True, "التاسعة عشر",  INCORRECT),
            (19, True, "التاسعة عشرة",  CORRECT),
            (101, False, "المئة والحادي", INCORRECT),
            (101, False, "المئة والأول", CORRECT),
            (101, True, "المئة والأولى", CORRECT),
            (25, False, "الخامس والعشرون", CORRECT),
        ]
        for number, feminin, expected, is_correct in test_data:
            with self.subTest(number=number, feminin=feminin):
                result = nb.number2ordinal(number, feminin)
                self.assertEqual(result == expected, is_correct,
                                 f"Test string input: {number} → {result!r}, expected {expected!r}")
    def test_number2ordinal_mcolley_string(self):
        test_data = [
            ("1", False, "الأول", CORRECT),
            ("1", True, "الأولى", CORRECT),
            ("1", True, "الحادية", INCORRECT),
            ("11", True, "الحادية عشرة", CORRECT),
            ("11", True, "الحادية عشر", INCORRECT),
            ("12", True, "الثانية عشر", INCORRECT),
            ("12", True, "الثانية عشرة", CORRECT),
            ("19", True, "التاسعة عشر",  INCORRECT),
            ("19", True, "التاسعة عشرة",  CORRECT),
            ("101", False, "المئة والحادي", INCORRECT),
            ("101a", False, "المئة والأول", INCORRECT),
            ("101", True, "المئة والأولى", CORRECT),
            ("25", False, "الخامس والعشرون", CORRECT),
        ]

        for number, feminin, expected, is_correct in test_data:
            with self.subTest(number=number, feminin=feminin):
                result = nb.number2ordinal(number, feminin)
                self.assertEqual(result == expected, is_correct,
                                 f"Test string input: {number} → {result!r}, expected {expected!r}")

if __name__ == '__main__':
    unittest.main()


