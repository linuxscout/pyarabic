#!/usr/bin/python
# -*- coding=utf-8 -*-
import unittest
import pyarabic.number as nb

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
    (MASCULINE, '1', u"واحد", "", CORRECT),
    (MASCULINE, '2', u"اثنان", "", CORRECT),
    (MASCULINE, '3', u"ثلاثة", "", CORRECT),
    (MASCULINE, '10', u"عشرة", "", CORRECT),

    (FEMININE, '1', u"واحدة", "", CORRECT),
    (FEMININE, '2', u"اثنتان", "", CORRECT),
    (FEMININE, '3', u"ثلاث", "", CORRECT),
    (FEMININE, '10', u"عشر", "", CORRECT),

],
"G11-12":[
    # 11 and 12 were already correct and must not move with the swap.
    (MASCULINE, '11', u"أحد عشر", "", CORRECT),
    (MASCULINE, '12', u"اثنا عشر", "", CORRECT),
    (FEMININE, '11', u"إحدى عشرة", "", CORRECT),
    (FEMININE, '12', u"اثنتا عشرة", "", CORRECT),
],
"G13-99":[
    (MASCULINE, '13', u"ثلاثة عشر", "", CORRECT),
    (FEMININE, '13', u"ثلاث عشرة", "", CORRECT),
    (MASCULINE, '19', u"تسعة عشر", "", CORRECT),
    (FEMININE, '19', u"تسع عشرة", "", CORRECT),
    (MASCULINE, '21', u"واحد وعشرون", "", CORRECT),
    (FEMININE, '21', u"إحدى وعشرون", "", CORRECT),
    (MASCULINE, '22', u"اثنان وعشرون", "", CORRECT),
    (FEMININE, '22', u"اثنتان وعشرون", "", CORRECT),
    (MASCULINE,'25', u"خمسة وعشرون", "", CORRECT),
    (FEMININE, '25', u"خمس وعشرون", "", CORRECT),
    (FEMININE, '23', u"ثلاث وعشرون", "", CORRECT),
    (FEMININE, '99', u"تسع وتسعون", "", CORRECT),
],
"tens":[
    (FEMININE, '30', u"ثلاثون", "", CORRECT),
    (MASCULINE, '90', u"تسعون", "", CORRECT),
],
  "hundreds": [
      (MASCULINE, '101', u"مئة وواحد", "", CORRECT),
      (MASCULINE, '102', u"مئة واثنان", "", CORRECT),
      (FEMININE, '101', u"مئة وواحدة", "", CORRECT),
      (FEMININE, '102', u"مئة واثنتان", "", CORRECT),
      (FEMININE, '300', u"ثلاثمئة", "", CORRECT),
    (MASCULINE, '900', u"تسعمئة", "", CORRECT),
    (MASCULINE, '200', u"مئتان", "", CORRECT),
  ],
    "thousands": [
    (MASCULINE, '1000', u"ألف", "", CORRECT),
    (MASCULINE, '2000', u"ألفان", "", CORRECT),
    (MASCULINE, '3000', u"ثلاثة آلاف", "", CORRECT),
    (FEMININE,'3000', u"ثلاث آلاف", "", INCORRECT),
   # thaousands
    (MASCULINE, '13000', u"ثلاثة عشر ألفا", "", CORRECT),
    (MASCULINE, '19000', u"تسعة عشر ألفا", "", CORRECT),
    (FEMININE, '13000', u"ثلاثة عشر ألفا", "", CORRECT),
    (FEMININE, '19000', u"تسعة عشر ألفا", "", CORRECT),
    # thaousands
    (MASCULINE, '23000', u"ثلاثة وعشرون ألفا", "", CORRECT),
    (MASCULINE, '99000', u"تسعة وتسعون ألفا", "", CORRECT),
        (FEMININE, '23000', u"ثلاثة وعشرون ألفا", "", CORRECT),
    (FEMININE, '99000', u"تسعة وتسعون ألفا", "", CORRECT),
    (FEMININE, '100000', u"مئة ألف", "", CORRECT),
    (FEMININE, '200000', u"مئتا ألف", "", CORRECT),
    (FEMININE, '250000', u"مئتان وخمسون ألفا", "", CORRECT),
     (FEMININE, '150000', u"مئة وخمسون ألفا", "", CORRECT),
        (FEMININE, '300000', u"ثلاثمئة ألف", "", CORRECT),
    # thaousands
    (MASCULINE, '23025', u"ثلاثة وعشرون ألفا وخمسة وعشرون", "", CORRECT),
    (MASCULINE, '99067', u"تسعة وتسعون ألفا وسبعة وستون", "", CORRECT),
    (FEMININE, '23025', u"ثلاثة وعشرون ألفا وخمس وعشرون", "", CORRECT),
    (FEMININE, '99067', u"تسعة وتسعون ألفا وسبع وستون", "", CORRECT),
    ],
    "millions": [
    (FEMININE,'1000000', u"مليون", "", CORRECT),
    (FEMININE,'2000000', u"مليونان", "", CORRECT),
    (FEMININE,'3000000', u"ثلاثة ملايين", "", CORRECT),
    # millions
    (MASCULINE, '13000000', u"ثلاثة عشر مليونا", "", CORRECT),
    (MASCULINE, '19000000', u"تسعة عشر مليونا", "", CORRECT),
    (FEMININE, '13000000', u"ثلاثة عشر مليونا", "", CORRECT),
    (FEMININE, '19000000', u"تسعة عشر مليونا", "", CORRECT),
    (FEMININE, '13000000', u"ثلاث عشرة مليونا", "", INCORRECT),
    (FEMININE, '19000000', u"تسع عشرة مليونا", "", INCORRECT),
    # millions
    (MASCULINE, '23000000', u"ثلاثة وعشرون مليونا", "", CORRECT),
    (MASCULINE, '99000000', u"تسعة وتسعون مليونا", "", CORRECT),
    (FEMININE, '23000000', u"ثلاثة وعشرون مليونا", "", CORRECT),
    (FEMININE, '99000000', u"تسعة وتسعون مليونا", "", CORRECT),
    (FEMININE, '100000000', u"مئة مليون", "", CORRECT),
    (FEMININE, '200000000', u"مئتا مليون", "", CORRECT),
    (FEMININE, '300000000', u"ثلاثمئة مليون", "", CORRECT),
    ],
    "billions": [
    # billions
    (MASCULINE, '1000000000', u"مليار", "", CORRECT),
    (MASCULINE, '2000000000', u"ملياران", "", CORRECT),
    (MASCULINE, '13000000000', u"ثلاثة عشر مليارا", "", CORRECT),
    (MASCULINE, '19000000000', u"تسعة عشر مليارا", "", CORRECT),
    (FEMININE, '13000000000', u"ثلاثة عشر مليارا", "", CORRECT),
    (FEMININE, '19000000000', u"تسعة عشر مليارا", "", CORRECT),
    (FEMININE, '13000000000', u"ثلاث عشرة مليارا", "", INCORRECT),
    (FEMININE, '19000000000', u"تسع عشرة مليارا", "", INCORRECT),
    (MASCULINE, '23000000000', u"ثلاثة وعشرون مليارا", "", CORRECT),
    (MASCULINE, '99000000000', u"تسعة وتسعون مليارا", "", CORRECT),
    (FEMININE, '23000000000', u"ثلاثة وعشرون مليارا", "", CORRECT),
    (FEMININE, '99000000000', u"تسعة وتسعون مليارا", "", CORRECT),
    (FEMININE, '100000000000', u"مئة مليار", "", CORRECT),
    (FEMININE, '200000000000', u"مئتا مليار", "", CORRECT),
    (FEMININE, '300000000000', u"ثلاثمئة مليار", "", CORRECT),
    ],
}
TestData_mansoub_GROUPS = {
    "Singular":[
    (MASCULINE, '1', u"واحدا", "", CORRECT),
    (MASCULINE, '2', u"اثنين", "", CORRECT),
    (MASCULINE, '3', u"ثلاثة", "", CORRECT),
    (MASCULINE, '10', u"عشرة", "", CORRECT),

    (FEMININE, '1', u"واحدة", "", CORRECT),
    (FEMININE, '2', u"اثنتين", "", CORRECT),
    (FEMININE, '3', u"ثلاثا", "", CORRECT),
    (FEMININE, '10', u"عشرا", "", CORRECT),

],
"G11-12":[
    # 11 and 12 were already correct and must not move with the swap.
    (MASCULINE, '11', u"أحد عشر", "", CORRECT),
    (MASCULINE, '12', u"اثني عشر", "", CORRECT),
    (FEMININE, '11', u"إحدى عشرة", "", CORRECT),
    (FEMININE, '12', u"اثنتي عشرة", "", CORRECT),
],
"G13-99":[
    (MASCULINE, '13', u"ثلاثة عشر", "", CORRECT),
    (FEMININE, '13', u"ثلاث عشرة", "", CORRECT),
    (MASCULINE, '19', u"تسعة عشر", "", CORRECT),
    (FEMININE, '19', u"تسع عشرة", "", CORRECT),
    (MASCULINE,'25', u"خمسة وعشرين", "", CORRECT),
    (MASCULINE,'21', u"واحدا وعشرين", "", CORRECT),
    (FEMININE,'21', u"إحدى وعشرين", "", CORRECT),
    (FEMININE, '25', u"خمسا وعشرين", "", CORRECT),
    (FEMININE, '23', u"ثلاثا وعشرين", "", CORRECT),
    (FEMININE, '99', u"تسعا وتسعين", "", CORRECT),
],
"tens":[
    (FEMININE, '30', u"ثلاثين", "", CORRECT),
    (MASCULINE, '90', u"تسعين", "", CORRECT),
],
  "hundreds": [
    (MASCULINE, '101', u"مئة وواحدا", "", CORRECT),
    (MASCULINE, '102', u"مئة واثنين", "", CORRECT),
    (FEMININE, '101', u"مئة وواحدة", "", CORRECT),
    (FEMININE, '102', u"مئة واثنتين", "", CORRECT),
    (FEMININE, '300', u"ثلاثمئة", "", CORRECT),
    (MASCULINE, '900', u"تسعمئة", "", CORRECT),
    (MASCULINE, '200', u"مئتين", "", CORRECT),
  ],
    "thousands": [
    (MASCULINE, '1000', u"ألف", "", CORRECT),
    (MASCULINE, '2000', u"ألفين", "", CORRECT),
    (MASCULINE, '3000', u"ثلاثة آلاف", "", CORRECT),
    (FEMININE,'3000', u"ثلاث آلاف", "", INCORRECT),
   # thaousands
    (MASCULINE, '13000', u"ثلاثة عشر ألفا", "", CORRECT),
    (MASCULINE, '19000', u"تسعة عشر ألفا", "", CORRECT),
    (FEMININE, '13000', u"ثلاثة عشر ألفا", "", CORRECT),
    (FEMININE, '19000', u"تسعة عشر ألفا", "", CORRECT),
    # thaousands
    (MASCULINE, '23000', u"ثلاثة وعشرين ألفا", "", CORRECT),
    (MASCULINE, '99000', u"تسعة وتسعين ألفا", "", CORRECT),
        (FEMININE, '23000', u"ثلاثة وعشرين ألفا", "", CORRECT),
    (FEMININE, '99000', u"تسعة وتسعين ألفا", "", CORRECT),
    (FEMININE, '100000', u"مئة ألف", "", CORRECT),
    (FEMININE, '200000', u"مئتي ألف", "", CORRECT),
    (FEMININE, '250000', u"مئتين وخمسين ألفا", "", CORRECT),
     (FEMININE, '150000', u"مئة وخمسين ألفا", "", CORRECT),
        (FEMININE, '300000', u"ثلاثمئة ألف", "", CORRECT),
    # thaousands
    (MASCULINE, '23025', u"ثلاثة وعشرين ألفا وخمسة وعشرين", "", CORRECT),
    (MASCULINE, '99067', u"تسعة وتسعين ألفا وسبعة وستين", "", CORRECT),
    (FEMININE, '23025', u"ثلاثة وعشرين ألفا وخمسا وعشرين", "", CORRECT),
    (FEMININE, '99067', u"تسعة وتسعين ألفا وسبعا وستين", "", CORRECT),
        (MASCULINE, '103000', 'مئة وثلاثة آلاف', "", CORRECT),
        (MASCULINE, '110000', 'مئة وعشرة آلاف', "", CORRECT),
        (MASCULINE, '101000', 'مئة ألف وألف', "", CORRECT),
        (MASCULINE, '102000', 'مئة ألف وألفين', "", CORRECT),
    ],
    "millions": [
    (FEMININE,'1000000', u"مليون", "", CORRECT),
    (FEMININE,'2000000', u"مليونين", "", CORRECT),
    (FEMININE,'3000000', u"ثلاثة ملايين", "", CORRECT),
    # millions
    (MASCULINE, '13000000', u"ثلاثة عشر مليونا", "", CORRECT),
    (MASCULINE, '19000000', u"تسعة عشر مليونا", "", CORRECT),
    (FEMININE, '13000000', u"ثلاثة عشر مليونا", "", CORRECT),
    (FEMININE, '19000000', u"تسعة عشر مليونا", "", CORRECT),
    (FEMININE, '13000000', u"ثلاث عشرة مليونا", "", INCORRECT),
    (FEMININE, '19000000', u"تسع عشرة مليونا", "", INCORRECT),
    # millions
    (MASCULINE, '23000000', u"ثلاثة وعشرين مليونا", "", CORRECT),
    (MASCULINE, '99000000', u"تسعة وتسعين مليونا", "", CORRECT),
    (FEMININE, '23000000', u"ثلاثة وعشرين مليونا", "", CORRECT),
    (FEMININE, '99000000', u"تسعة وتسعين مليونا", "", CORRECT),
    (FEMININE, '100000000', u"مئة مليون", "", CORRECT),
    (FEMININE, '200000000', u"مئتي مليون", "", CORRECT),
    (FEMININE, '300000000', u"ثلاثمئة مليون", "", CORRECT),
    (MASCULINE, '103000000', 'مئة وثلاثة ملايين', "", CORRECT),
    ],
    "billions": [
    # billions
    (MASCULINE, '1000000000', u"مليار", "", CORRECT),
    (MASCULINE, '2000000000', u"مليارين", "", CORRECT),
    (MASCULINE, '13000000000', u"ثلاثة عشر مليارا", "", CORRECT),
    (MASCULINE, '19000000000', u"تسعة عشر مليارا", "", CORRECT),
    (FEMININE, '13000000000', u"ثلاثة عشر مليارا", "", CORRECT),
    (FEMININE, '19000000000', u"تسعة عشر مليارا", "", CORRECT),
    (FEMININE, '13000000000', u"ثلاث عشرة مليارا", "", INCORRECT),
    (FEMININE, '19000000000', u"تسع عشرة مليارا", "", INCORRECT),
    (MASCULINE, '23000000000', u"ثلاثة وعشرين مليارا", "", CORRECT),
    (MASCULINE, '99000000000', u"تسعة وتسعين مليارا", "", CORRECT),
    (FEMININE, '23000000000', u"ثلاثة وعشرين مليارا", "", CORRECT),
    (FEMININE, '99000000000', u"تسعة وتسعين مليارا", "", CORRECT),
    (FEMININE, '100000000000', u"مئة مليار", "", CORRECT),
    (FEMININE, '200000000000', u"مئتي مليار", "", CORRECT),
    (FEMININE, '300000000000', u"ثلاثمئة مليار", "", CORRECT),
    ],
}
TestData_majrour_GROUPS = {
    "Singular":[
    (MASCULINE, '1', u"واحد", "", CORRECT),
    (MASCULINE, '2', u"اثنين", "", CORRECT),
    (MASCULINE, '3', u"ثلاثة", "", CORRECT),
    (MASCULINE, '10', u"عشرة", "", CORRECT),

    (FEMININE, '1', u"واحدة", "", CORRECT),
    (FEMININE, '2', u"اثنتين", "", CORRECT),
    (FEMININE, '3', u"ثلاث", "", CORRECT),
    (FEMININE, '10', u"عشر", "", CORRECT),

],
"G11-12":[
    # 11 and 12 were already correct and must not move with the swap.
    (MASCULINE, '11', u"أحد عشر", "", CORRECT),
    (MASCULINE, '12', u"اثني عشر", "", CORRECT),
    (FEMININE, '11', u"إحدى عشرة", "", CORRECT),
    (FEMININE, '12', u"اثنتي عشرة", "", CORRECT),
],
"G13-99":[
    (MASCULINE, '13', u"ثلاثة عشر", "", CORRECT),
    (FEMININE, '13', u"ثلاث عشرة", "", CORRECT),
    (MASCULINE, '19', u"تسعة عشر", "", CORRECT),
    (FEMININE, '19', u"تسع عشرة", "", CORRECT),
    (MASCULINE,'25', u"خمسة وعشرين", "", CORRECT),
    (MASCULINE,'21', u"واحد وعشرين", "", CORRECT),
    (FEMININE,'21', u"إحدى وعشرين", "", CORRECT),
    (FEMININE, '25', u"خمس وعشرين", "", CORRECT),
    (FEMININE, '23', u"ثلاث وعشرين", "", CORRECT),
    (FEMININE, '99', u"تسع وتسعين", "", CORRECT),
],
"tens":[
    (FEMININE, '30', u"ثلاثين", "", CORRECT),
    (MASCULINE, '90', u"تسعين", "", CORRECT),
],
  "hundreds": [
      (MASCULINE, '101', u"مئة وواحد", "", CORRECT),
      (MASCULINE, '102', u"مئة واثنين", "", CORRECT),
      (FEMININE, '101', u"مئة وواحدة", "", CORRECT),
      (FEMININE, '102', u"مئة واثنتين", "", CORRECT),
    (FEMININE, '300', u"ثلاثمئة", "", CORRECT),
    (MASCULINE, '900', u"تسعمئة", "", CORRECT),
    (MASCULINE, '200', u"مئتين", "", CORRECT),
  ],
    "thousands": [
    (MASCULINE, '1000', u"ألف", "", CORRECT),
    (MASCULINE, '2000', u"ألفين", "", CORRECT),
    (MASCULINE, '3000', u"ثلاثة آلاف", "", CORRECT),
    (FEMININE,'3000', u"ثلاث آلاف", "", INCORRECT),
   # thaousands
    (MASCULINE, '13000', u"ثلاثة عشر ألفا", "", CORRECT),
    (MASCULINE, '19000', u"تسعة عشر ألفا", "", CORRECT),
    (FEMININE, '13000', u"ثلاثة عشر ألفا", "", CORRECT),
    (FEMININE, '19000', u"تسعة عشر ألفا", "", CORRECT),
    # thaousands
    (MASCULINE, '23000', u"ثلاثة وعشرين ألفا", "", CORRECT),
    (MASCULINE, '99000', u"تسعة وتسعين ألفا", "", CORRECT),
        (FEMININE, '23000', u"ثلاثة وعشرين ألفا", "", CORRECT),
    (FEMININE, '99000', u"تسعة وتسعين ألفا", "", CORRECT),
    (FEMININE, '100000', u"مئة ألف", "", CORRECT),
    (FEMININE, '200000', u"مئتي ألف", "", CORRECT),
    (FEMININE, '250000', u"مئتين وخمسين ألفا", "", CORRECT),
     (FEMININE, '150000', u"مئة وخمسين ألفا", "", CORRECT),
        (FEMININE, '300000', u"ثلاثمئة ألف", "", CORRECT),
    # thaousands
    (MASCULINE, '23025', u"ثلاثة وعشرين ألفا وخمسة وعشرين", "", CORRECT),
    (MASCULINE, '99067', u"تسعة وتسعين ألفا وسبعة وستين", "", CORRECT),
    (FEMININE, '23025', u"ثلاثة وعشرين ألفا وخمس وعشرين", "", CORRECT),
    (FEMININE, '99067', u"تسعة وتسعين ألفا وسبع وستين", "", CORRECT),
        (MASCULINE, '103000', 'مئة وثلاثة آلاف', "", CORRECT),
        (MASCULINE, '110000', 'مئة وعشرة آلاف', "", CORRECT),
        (MASCULINE, '101000', 'مئة ألف وألف', "", CORRECT),
        (MASCULINE, '102000', 'مئة ألف وألفين', "", CORRECT),
        (MASCULINE, '201000', 'مئتي ألف وألف', "", CORRECT),
        (MASCULINE, '202000', 'مئتي ألف وألفين', "", CORRECT),
    ],
    "millions": [
    (FEMININE,'1000000', u"مليون", "", CORRECT),
    (FEMININE,'2000000', u"مليونين", "", CORRECT),
    (FEMININE,'3000000', u"ثلاثة ملايين", "", CORRECT),
    # millions
    (MASCULINE, '13000000', u"ثلاثة عشر مليونا", "", CORRECT),
    (MASCULINE, '19000000', u"تسعة عشر مليونا", "", CORRECT),
    (FEMININE, '13000000', u"ثلاثة عشر مليونا", "", CORRECT),
    (FEMININE, '19000000', u"تسعة عشر مليونا", "", CORRECT),
    (FEMININE, '13000000', u"ثلاث عشرة مليونا", "", INCORRECT),
    (FEMININE, '19000000', u"تسع عشرة مليونا", "", INCORRECT),
    # millions
    (MASCULINE, '23000000', u"ثلاثة وعشرين مليونا", "", CORRECT),
    (MASCULINE, '99000000', u"تسعة وتسعين مليونا", "", CORRECT),
    (FEMININE, '23000000', u"ثلاثة وعشرين مليونا", "", CORRECT),
    (FEMININE, '99000000', u"تسعة وتسعين مليونا", "", CORRECT),
    (FEMININE, '100000000', u"مئة مليون", "", CORRECT),
    (FEMININE, '200000000', u"مئتي مليون", "", CORRECT),
    (FEMININE, '300000000', u"ثلاثمئة مليون", "", CORRECT),
    (MASCULINE, '103000000', 'مئة وثلاثة ملايين', "", CORRECT),
    ],
    "billions": [
    # billions
    (MASCULINE, '1000000000', u"مليار", "", CORRECT),
    (MASCULINE, '2000000000', u"مليارين", "", CORRECT),
    (MASCULINE, '13000000000', u"ثلاثة عشر مليارا", "", CORRECT),
    (MASCULINE, '19000000000', u"تسعة عشر مليارا", "", CORRECT),
    (FEMININE, '13000000000', u"ثلاثة عشر مليارا", "", CORRECT),
    (FEMININE, '19000000000', u"تسعة عشر مليارا", "", CORRECT),
    (FEMININE, '13000000000', u"ثلاث عشرة مليارا", "", INCORRECT),
    (FEMININE, '19000000000', u"تسع عشرة مليارا", "", INCORRECT),
    (MASCULINE, '23000000000', u"ثلاثة وعشرين مليارا", "", CORRECT),
    (MASCULINE, '99000000000', u"تسعة وتسعين مليارا", "", CORRECT),
    (FEMININE, '23000000000', u"ثلاثة وعشرين مليارا", "", CORRECT),
    (FEMININE, '99000000000', u"تسعة وتسعين مليارا", "", CORRECT),
    (FEMININE, '100000000000', u"مئة مليار", "", CORRECT),
    (FEMININE, '200000000000', u"مئتي مليار", "", CORRECT),
    (FEMININE, '300000000000', u"ثلاثمئة مليار", "", CORRECT),
    ],
}
class NumberTestCase(unittest.TestCase):
    """Tests for `number.py`."""
    def setUp(self):
        self.masculine = nb.ArNumbers()
        self.feminine = nb.ArNumbers()
        self.feminine.set_feminine()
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

    def test_gender_unvocalized_marfou3(self):
        self.feminine.set_format(1)
        self.masculine.set_format(1)
        samples_groups = TestData_GROUPS
        self.check_set(samples_groups)

    def test_gender_unvocalized_mansoub(self):
        self.feminine.set_format(2)
        self.masculine.set_format(2)
        samples_groups = TestData_mansoub_GROUPS
        self.check_set(samples_groups)
    def test_gender_unvocalized_majrour(self):
        self.feminine.set_format(3)
        self.masculine.set_format(3)
        samples_groups = TestData_majrour_GROUPS
        self.check_set(samples_groups)

    def test_gender_unvocalized_mansoub(self):
        self.feminine.set_format(2)
        self.masculine.set_format(2)
        samples_groups = TestData_mansoub_GROUPS
        self.check_set(samples_groups)

    def test_int2_str(self):
        an = nb.ArNumbers()
        self.assertEqual(an.int2str('125'), u"مئة وخمسة وعشرون")
    def test_int2_str_number(self):
        """int2str() takes an int or a float, as number2text() does"""
        an = nb.ArNumbers()
        self.assertEqual(an.int2str(125), u"مئة وخمسة وعشرون")
        self.assertEqual(an.int2str(12.5), an.int2str('12.5'))
    def test_int2_str_feminine(self):
        """The default is a masculine counted object, set_feminine(2) a feminine one."""
        self.compare("masculine",'3', u"ثلاثة")
        self.compare("masculine",'10', u"عشرة")
        self.compare("masculine",'13', u"ثلاثة عشر")
        self.compare("masculine",'25', u"خمسة وعشرون")
        self.compare("masculine",'3000', u"ثلاثة آلاف")

        self.compare("feminine",'3', u"ثلاث")
        self.compare("feminine",'10', u"عشر")
        self.compare("feminine",'13', u"ثلاث عشرة")
        self.compare("feminine",'25', u"خمس وعشرون")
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



    def test_number2text_decimal_leading_zeros(self):
        """Leading zeros of the decimal part are part of the value, not padding."""
        self.assertEqual(nb.number2text(1.5), u"واحد فاصلة خمسة")
        self.assertEqual(nb.number2text(1.05), u"واحد فاصلة صفر خمسة")
        self.assertEqual(nb.number2text(1.005), u"واحد فاصلة صفر صفر خمسة")
        self.assertEqual(nb.number2text(0.05), u"صفر فاصلة صفر خمسة")
        self.assertEqual(nb.number2text(10.01), u"عشرة فاصلة صفر واحد")
        self.assertEqual(nb.number2text(1.0), u"واحد فاصلة صفر")
        self.assertEqual(nb.number2text(1.0050), u"واحد فاصلة صفر صفر خمسة")
        self.assertEqual(nb.number2text(1.005009), u"واحد فاصلة صفر صفر خمسة آلاف وتسعة")

    def test_number2text(self):
        self.assertEqual(nb.number2text('125'), u"مئة وخمسة وعشرون")
        self.assertEqual(nb.number2text(125), u"مئة وخمسة وعشرون")
        self.assertEqual(nb.number2text(125.5), u"مئة وخمسة وعشرون فاصلة خمسة")
        self.assertEqual(nb.number2text("125..5"), u"صفر")
        self.assertEqual(nb.number2ordinal(125), u"المئة والخامس والعشرون")

    def test_text2number_reads_int2str(self):
        numbers = (200000, 200000000, 11000000, 25000000, 11000000000,
                   11000000000000, 2000000000000)
        for feminine in (1, 2):
            for case in (1, 2):
                an = nb.ArNumbers()
                an.set_feminine(feminine)
                an.set_format(case)
                for number in numbers + tuple(range(1, 23)):
                    words = an.int2str(str(number))
                    with self.subTest(words=words):
                        self.assertEqual(nb.text2number(words), number)
    def test_number_phrases_with_prefix(self):
        # the first word of a number phrase can carry a prefix (ب، ل، ف، ك)
        text = u"اشتريت بخمسة وعشرين دينارا وبقيت لثلاثة أيام"
        wordlist = text.split()
        self.assertEqual(nb.detect_number_phrases_position(wordlist), [(1, 2), (5, 5)])
        self.assertEqual(nb.extract_number_phrases(text), [u"بخمسة وعشرين", u"لثلاثة"])
        self.assertEqual(nb.extract_number_context(text),
                         [(u"اشتريت", u"بخمسة وعشرين", u"دينارا"), (u"وبقيت", u"لثلاثة", u"أيام")])
        # a prefix is only accepted on the first word
        self.assertEqual(nb.detect_number_phrases_position([u"ثلاثة", u"بخمسة"]), [(0, 0)])

    def test_get_word_value(self):
        an = nb.ArNumbers()
        self.assertEqual(an.get_word_value('عشرون'), 20)
        self.assertEqual(an.get_word_value('اثنا'), 2)
        self.assertEqual(an.get_word_value('سعيد'), 0)

if __name__ == '__main__':
    unittest.main()
