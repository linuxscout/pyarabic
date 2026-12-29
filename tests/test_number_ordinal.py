#!/usr/bin/python
# -*- coding=utf-8 -*-
import unittest
import pyarabic.number as nb
import pyarabic.numberordinal as nord

NUMERIC = "number"
MASCULINE="masculine"
FEMININE = "feminine"
CASE_MARFOU3 = "مرفوع"
UNVOCALIZED = "unvocalized"
VOCALIZED = "vocalized"
CORRECT = True
INCORRECT = False
TestData_GROUPS = {
    "Singular":[
    (MASCULINE, '1', u"الأول", "", CORRECT),
    (MASCULINE, '2', u"الثاني", "", CORRECT),
    (MASCULINE, '3', u"الثالث", "", CORRECT),
    (MASCULINE, '10', u"العاشر", "", CORRECT),

    (FEMININE, '1', u"الأولى", "", CORRECT),
    (FEMININE, '2', u"الثانية", "", CORRECT),
    (FEMININE, '3', u"الثالثة", "", CORRECT),
    (FEMININE, '10', u"العاشرة", "", CORRECT),

],
"G11-12":[
    # 11 and 12 were already correct and must not move with the swap.
    (MASCULINE, '11', u"الحادي عشر", "", CORRECT),
    (MASCULINE, '12', u"الثاني عشر", "", CORRECT),
    (FEMININE, '11', u"الحادية عشرة", "", CORRECT),
    (FEMININE, '12', u"الثانية عشرة", "", CORRECT),
],
"G13-99":[
    (MASCULINE, '13', u"الثالث عشر", "", CORRECT),
    (FEMININE, '13', u"الثالثة عشرة", "", CORRECT),
    (MASCULINE, '19', u"التاسع عشر", "", CORRECT),
    (FEMININE, '19', u"التاسعة عشرة", "", CORRECT),
    (MASCULINE,'25', u"الخامس والعشرون", "", CORRECT),
    (FEMININE, '25', u"الخامسة والعشرون", "", CORRECT),
    (FEMININE, '23', u"الثالثة والعشرون", "", CORRECT),
    (FEMININE, '99', u"التاسعة والتسعون", "", CORRECT),
    # the waw of واحد is not a conjunction
    (MASCULINE, '21', u"الحادي والعشرون", "", CORRECT),
    (FEMININE, '21', u"الحادية والعشرون", "", CORRECT),
    (MASCULINE, '111', u"المئة والحادي عشر", "", CORRECT),
    (FEMININE, '115', u"المئة والخامسة عشرة", "", CORRECT),
],
"tens":[
    (FEMININE, '30', u"الثلاثون", "", CORRECT),
    (MASCULINE, '90', u"التسعون", "", CORRECT),
],
  "hundreds": [
    (MASCULINE, '111', u"المئة والحادي عشر", "", CORRECT),
    (FEMININE, '115', u"المئة والخامسة عشرة", "", CORRECT),
    (FEMININE, '111', u"المئة والحادية عشرة", "", CORRECT),
    (FEMININE, '211', u"المئتان والحادية عشرة", "", CORRECT),
    (MASCULINE, '900', u"التسعمئة", "", CORRECT),
    (MASCULINE, '910', u"التسعمئة والعاشر", "", CORRECT),
    (FEMININE, '910', u"التسعمئة والعاشرة", "", CORRECT),
    (MASCULINE, '200', u"المئتان", "", CORRECT),
  ],
    "thousands": [
    (MASCULINE, '1000', u"الألف", "", CORRECT),
    (MASCULINE, '2000', u"الألفان", "", CORRECT),
    (MASCULINE, '3000', u"الثلاثة آلاف", "", CORRECT),
    (FEMININE,'3000', u"الثلاثة آلاف", "", CORRECT),
    (FEMININE, '1003000', u"المليون والثلاثة آلاف", "", CORRECT),
   # thaousands
    (MASCULINE, '13000', u"الثالث عشر ألفا", "", CORRECT),
    (MASCULINE, '19000', u"التاسع عشر ألفا", "", CORRECT),
    (FEMININE, '13000', u"الثالثة عشرة ألفا", "", CORRECT),
    (FEMININE, '19000', u"التاسعة عشرة ألفا", "", CORRECT),
    # thaousands
    (MASCULINE, '23000', u"الثالث والعشرون ألفا", "", CORRECT),
    (MASCULINE, '99000', u"التاسع والتسعون ألفا", "", CORRECT),
        (FEMININE, '23000', u"الثالثة والعشرون ألفا", "", CORRECT),
    (FEMININE, '99000', u"التاسعة والتسعون ألفا", "", CORRECT),
    (FEMININE, '100000', u"المئة ألف", "", CORRECT),
    (FEMININE, '200000', u"المئتا ألف", "", CORRECT),
    (FEMININE, '250000', u"المئتان والخمسون ألفا", "", CORRECT),
     (FEMININE, '150000', u"المئة والخمسون ألفا", "", CORRECT),
        (FEMININE, '300000', u"الثلاثمئة ألف", "", CORRECT),
    # thaousands
    (MASCULINE, '23025', u"الثالث والعشرون ألفا والخامس والعشرون", "", CORRECT),
    (MASCULINE, '99067', u"التاسع والتسعون ألفا والسابع والستون", "", CORRECT),
    (FEMININE, '23025', u"الثالثة والعشرون ألفا والخامسة والعشرون", "", CORRECT),
    (FEMININE, '99067', u"التاسعة والتسعون ألفا والسابعة والستون", "", CORRECT),
    ],
    "millions": [
    (FEMININE,'1000000', u"المليون", "", CORRECT),
    (FEMININE,'2000000', u"المليونان", "", CORRECT),
    (FEMININE,'3000000', u"الثلاثة ملايين", "", CORRECT),

    # millions
    (MASCULINE, '13000000', u"الثالث عشر مليونا", "", CORRECT),
    (MASCULINE, '19000000', u"التاسع عشر مليونا", "", CORRECT),
    (FEMININE, '13000000', u"الثالثة عشرة مليونا", "", CORRECT),
    (FEMININE, '19000000', u"التاسعة عشرة مليونا", "", CORRECT),
    (FEMININE, '13000000', u"الثالثة عشر مليونا", "", INCORRECT),
    (FEMININE, '19000000', u"التاسعة عشر مليونا", "", INCORRECT),
    # millions
    (MASCULINE, '23000000', u"الثالث والعشرون مليونا", "", CORRECT),
    (MASCULINE, '99000000', u"التاسع والتسعون مليونا", "", CORRECT),
    (FEMININE, '23000000', u"الثالثة والعشرون مليونا", "", CORRECT),
    (FEMININE, '99000000', u"التاسعة والتسعون مليونا", "", CORRECT),
    (FEMININE, '100000000', u"المئة مليون", "", CORRECT),
    (FEMININE, '200000000', u"المئتا مليون", "", CORRECT),
    (FEMININE, '300000000', u"الثلاثمئة مليون", "", CORRECT),
    ],
    "billions": [
    # billions
    (MASCULINE, '1000000000', u"المليار", "", CORRECT),
    (MASCULINE, '2000000000', u"الملياران", "", CORRECT),
    (MASCULINE, '13000000000', u"الثالث عشر مليارا", "", CORRECT),
    (MASCULINE, '19000000000', u"التاسع عشر مليارا", "", CORRECT),
    (FEMININE, '13000000000', u"الثالثة عشرة مليارا", "", CORRECT),
    (FEMININE, '19000000000', u"التاسعة عشرة مليارا", "", CORRECT),
    (MASCULINE, '23000000000', u"الثالث والعشرون مليارا", "", CORRECT),
    (MASCULINE, '99000000000', u"التاسع والتسعون مليارا", "", CORRECT),
    (FEMININE, '23000000000', u"الثالثة والعشرون مليارا", "", CORRECT),
    (FEMININE, '99000000000', u"التاسعة والتسعون مليارا", "", CORRECT),
    (FEMININE, '100000000000', u"المئة مليار", "", CORRECT),
    (FEMININE, '200000000000', u"المئتا مليار", "", CORRECT),
    (FEMININE, '300000000000', u"الثلاثمئة مليار", "", CORRECT),
    ],
}
TestData_mansoub_GROUPS = {
    "Singular":[
    (MASCULINE, '1', u"الأول", "", CORRECT),
    (MASCULINE, '2', u"الثاني", "", CORRECT),
    (MASCULINE, '3', u"الثالث", "", CORRECT),
    (MASCULINE, '10', u"العاشر", "", CORRECT),

    (FEMININE, '1', u"الأولى", "", CORRECT),
    (FEMININE, '2', u"الثانية", "", CORRECT),
    (FEMININE, '3', u"الثالثة", "", CORRECT),
    (FEMININE, '10', u"العاشرة", "", CORRECT),

],
"G11-12":[
    # 11 and 12 were already correct and must not move with the swap.
    (MASCULINE, '11', u"الحادي عشر", "", CORRECT),
    (MASCULINE, '12', u"الثاني عشر", "", CORRECT),
    (FEMININE, '11', u"الحادية عشرة", "", CORRECT),
    (FEMININE, '12', u"الثانية عشرة", "", CORRECT),
],
"G13-99":[
    (MASCULINE, '13', u"الثالث عشر", "", CORRECT),
    (FEMININE, '13', u"الثالثة عشرة", "", CORRECT),
    (MASCULINE, '19', u"التاسع عشر", "", CORRECT),
    (FEMININE, '19', u"التاسعة عشرة", "", CORRECT),
    (MASCULINE,'25', u"الخامس والعشرين", "", CORRECT),
    (FEMININE, '25', u"الخامسة والعشرين", "", CORRECT),
    (FEMININE, '23', u"الثالثة والعشرين", "", CORRECT),
    (FEMININE, '99', u"التاسعة والتسعين", "", CORRECT),
],
"accusative units":[
    # واحدا and ثمانيا are accusative forms, they gave الواحدا and الثمانيا
    (MASCULINE, '21', u"الحادي والعشرين", "", CORRECT),
    (MASCULINE, '91', u"الحادي والتسعين", "", CORRECT),
    (MASCULINE, '21000', u"الحادي والعشرين ألفا", "", CORRECT),
    (FEMININE, '8', u"الثامنة", "", CORRECT),
    (FEMININE, '28', u"الثامنة والعشرين", "", CORRECT),
],
"tens":[
    (FEMININE, '30', u"الثلاثين", "", CORRECT),
    (MASCULINE, '90', u"التسعين", "", CORRECT),
],
  "hundreds": [
    (FEMININE, '300', u"الثلاثمئة", "", CORRECT),
    (MASCULINE, '900', u"التسعمئة", "", CORRECT),
    (MASCULINE, '910', u"التسعمئة والعاشر", "", CORRECT),
    (FEMININE, '910', u"التسعمئة والعاشرة", "", CORRECT),
    (MASCULINE, '200', u"المئتين", "", CORRECT),
  ],
    "thousands": [
    (MASCULINE, '1000', u"الألف", "", CORRECT),
    (MASCULINE, '2000', u"الألفين", "", CORRECT),
    (MASCULINE, '3000', u"الثلاثة آلاف", "", CORRECT),
    (FEMININE,'3000', u"الثلاثة آلاف", "", CORRECT),
    (FEMININE, '1003000', u"المليون والثلاثة آلاف", "", CORRECT),
   # thaousands
    (MASCULINE, '13000', u"الثالث عشر ألفا", "", CORRECT),
    (MASCULINE, '19000', u"التاسع عشر ألفا", "", CORRECT),
    (FEMININE, '13000', u"الثالثة عشرة ألفا", "", CORRECT),
    (FEMININE, '19000', u"التاسعة عشرة ألفا", "", CORRECT),
    # thaousands
    (MASCULINE, '23000', u"الثالث والعشرين ألفا", "", CORRECT),
    (MASCULINE, '99000', u"التاسع والتسعين ألفا", "", CORRECT),
        (FEMININE, '23000', u"الثالثة والعشرين ألفا", "", CORRECT),
    (FEMININE, '99000', u"التاسعة والتسعين ألفا", "", CORRECT),
    (FEMININE, '100000', u"المئة ألف", "", CORRECT),
    (FEMININE, '200000', u"المئتي ألف", "", CORRECT),
    (FEMININE, '250000', u"المئتين والخمسين ألفا", "", CORRECT),
     (FEMININE, '150000', u"المئة والخمسين ألفا", "", CORRECT),
        (FEMININE, '300000', u"الثلاثمئة ألف", "", CORRECT),
    # thaousands
    (MASCULINE, '23025', u"الثالث والعشرين ألفا والخامس والعشرين", "", CORRECT),
    (MASCULINE, '99067', u"التاسع والتسعين ألفا والسابع والستين", "", CORRECT),
    (FEMININE, '23025', u"الثالثة والعشرين ألفا والخامسة والعشرين", "", CORRECT),
    (FEMININE, '99067', u"التاسعة والتسعين ألفا والسابعة والستين", "", CORRECT),
    ],
"millions": [
    (FEMININE,'1000000', u"المليون", "", CORRECT),
    (FEMININE,'2000000', u"المليونين", "", CORRECT),
    (FEMININE,'3000000', u"الثلاثة ملايين", "", CORRECT),

    # millions
    (MASCULINE, '13000000', u"الثالث عشر مليونا", "", CORRECT),
    (MASCULINE, '19000000', u"التاسع عشر مليونا", "", CORRECT),
    (FEMININE, '13000000', u"الثالثة عشرة مليونا", "", CORRECT),
    (FEMININE, '19000000', u"التاسعة عشرة مليونا", "", CORRECT),
    (FEMININE, '13000000', u"الثالثة عشر مليونا", "", INCORRECT),
    (FEMININE, '19000000', u"التاسعة عشر مليونا", "", INCORRECT),
    # millions
    (MASCULINE, '23000000', u"الثالث والعشرين مليونا", "", CORRECT),
    (MASCULINE, '99000000', u"التاسع والتسعين مليونا", "", CORRECT),
    (FEMININE, '23000000', u"الثالثة والعشرين مليونا", "", CORRECT),
    (FEMININE, '99000000', u"التاسعة والتسعين مليونا", "", CORRECT),
    (FEMININE, '100000000', u"المئة مليون", "", CORRECT),
    (FEMININE, '200000000', u"المئتي مليون", "", CORRECT),
    (FEMININE, '300000000', u"الثلاثمئة مليون", "", CORRECT),
    ],
    "billions": [
    # billions
    (MASCULINE, '1000000000', u"المليار", "", CORRECT),
    (MASCULINE, '2000000000', u"المليارين", "", CORRECT),
    (MASCULINE, '13000000000', u"الثالث عشر مليارا", "", CORRECT),
    (MASCULINE, '19000000000', u"التاسع عشر مليارا", "", CORRECT),
    (FEMININE, '13000000000', u"الثالثة عشرة مليارا", "", CORRECT),
    (FEMININE, '19000000000', u"التاسعة عشرة مليارا", "", CORRECT),
    (MASCULINE, '23000000000', u"الثالث والعشرين مليارا", "", CORRECT),
    (MASCULINE, '99000000000', u"التاسع والتسعين مليارا", "", CORRECT),
    (FEMININE, '23000000000', u"الثالثة والعشرين مليارا", "", CORRECT),
    (FEMININE, '99000000000', u"التاسعة والتسعين مليارا", "", CORRECT),
    (FEMININE, '100000000000', u"المئة مليار", "", CORRECT),
    (FEMININE, '200000000000', u"المئتي مليار", "", CORRECT),
    (FEMININE, '300000000000', u"الثلاثمئة مليار", "", CORRECT),
    ],
}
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


