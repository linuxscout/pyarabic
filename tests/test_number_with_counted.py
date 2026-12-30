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
    (MASCULINE, '1', "<EMPTY>", "", CORRECT),
    (MASCULINE, '2', "<EMPTY>", "", CORRECT),
    (MASCULINE, '3', u"ثلاثة", "", CORRECT),
    (MASCULINE, '10', u"عشرة", "", CORRECT),

    (FEMININE, '1',"<EMPTY>", "", CORRECT),
    (FEMININE, '2', "<EMPTY>", "", CORRECT),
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
      (MASCULINE, '101', u"مئة و<REPEAT>", "", CORRECT),
      (MASCULINE, '102', u"مئة و<REPEAT>", "", CORRECT),
      (FEMININE, '101', u"مئة و<REPEAT>", "", CORRECT),
      (FEMININE, '102', u"مئة و<REPEAT>", "", CORRECT),
      (FEMININE, '300', u"ثلاثمئة", "", CORRECT),
    (MASCULINE, '900', u"تسعمئة", "", CORRECT),
    (MASCULINE, '200', u"مئتا", "", CORRECT),
  ],
    "thousands": [
    (MASCULINE, '1000', u"ألف", "", CORRECT),
    (MASCULINE, '2000', u"ألفا", "", CORRECT),
    (MASCULINE, '3000', u"ثلاثة آلاف", "", CORRECT),
    (FEMININE,'3000', u"ثلاث آلاف", "", INCORRECT),
   # thaousands
    (MASCULINE, '13000', u"ثلاثة عشر ألف", "", CORRECT),
    (MASCULINE, '19000', u"تسعة عشر ألف", "", CORRECT),
    (FEMININE, '13000', u"ثلاثة عشر ألف", "", CORRECT),
    (FEMININE, '19000', u"تسعة عشر ألف", "", CORRECT),
    # thaousands
    (MASCULINE, '23000', u"ثلاثة وعشرون ألف", "", CORRECT),
    (MASCULINE, '99000', u"تسعة وتسعون ألف", "", CORRECT),
        (FEMININE, '23000', u"ثلاثة وعشرون ألف", "", CORRECT),
    (FEMININE, '99000', u"تسعة وتسعون ألف", "", CORRECT),
    (FEMININE, '100000', u"مئة ألف", "", CORRECT),
    (FEMININE, '200000', u"مئتا ألف", "", CORRECT),
    (FEMININE, '250000', u"مئتان وخمسون ألف", "", CORRECT),
     (FEMININE, '150000', u"مئة وخمسون ألف", "", CORRECT),
        (FEMININE, '300000', u"ثلاثمئة ألف", "", CORRECT),
    # thaousands
    (MASCULINE, '23025', u"ثلاثة وعشرون ألفا وخمسة وعشرون", "", CORRECT),
    (MASCULINE, '99067', u"تسعة وتسعون ألفا وسبعة وستون", "", CORRECT),
    (FEMININE, '23025', u"ثلاثة وعشرون ألفا وخمس وعشرون", "", CORRECT),
    (FEMININE, '99067', u"تسعة وتسعون ألفا وسبع وستون", "", CORRECT),
    ],
    "millions": [
    (FEMININE,'1000000', u"مليون", "", CORRECT),
    (FEMININE,'2000000', u"مليونا", "", CORRECT),
    (FEMININE,'3000000', u"ثلاثة ملايين", "", CORRECT),
    # millions
    (MASCULINE, '13000000', u"ثلاثة عشر مليون", "", CORRECT),
    (MASCULINE, '19000000', u"تسعة عشر مليون", "", CORRECT),
    (FEMININE, '13000000', u"ثلاثة عشر مليون", "", CORRECT),
    (FEMININE, '19000000', u"تسعة عشر مليون", "", CORRECT),
    (FEMININE, '13000000', u"ثلاث عشرة مليون", "", INCORRECT),
    (FEMININE, '19000000', u"تسع عشرة مليون", "", INCORRECT),
    # millions
    (MASCULINE, '23000000', u"ثلاثة وعشرون مليون", "", CORRECT),
    (MASCULINE, '99000000', u"تسعة وتسعون مليون", "", CORRECT),
    (FEMININE, '23000000', u"ثلاثة وعشرون مليون", "", CORRECT),
    (FEMININE, '99000000', u"تسعة وتسعون مليون", "", CORRECT),
    (FEMININE, '100000000', u"مئة مليون", "", CORRECT),
    (FEMININE, '200000000', u"مئتا مليون", "", CORRECT),
    (FEMININE, '300000000', u"ثلاثمئة مليون", "", CORRECT),
    ],
    "billions": [
    # billions
    (MASCULINE, '1000000000', u"مليار", "", CORRECT),
    (MASCULINE, '2000000000', u"مليارا", "", CORRECT),
    (MASCULINE, '13000000000', u"ثلاثة عشر مليار", "", CORRECT),
    (MASCULINE, '19000000000', u"تسعة عشر مليار", "", CORRECT),
    (FEMININE, '13000000000', u"ثلاثة عشر مليار", "", CORRECT),
    (FEMININE, '19000000000', u"تسعة عشر مليار", "", CORRECT),
    (FEMININE, '13000000000', u"ثلاث عشرة مليار", "", INCORRECT),
    (FEMININE, '19000000000', u"تسع عشرة مليار", "", INCORRECT),
    (MASCULINE, '23000000000', u"ثلاثة وعشرون مليار", "", CORRECT),
    (MASCULINE, '99000000000', u"تسعة وتسعون مليار", "", CORRECT),
    (FEMININE, '23000000000', u"ثلاثة وعشرون مليار", "", CORRECT),
    (FEMININE, '99000000000', u"تسعة وتسعون مليار", "", CORRECT),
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
    (MASCULINE, '200', u"مئتي", "", CORRECT),
  ],
    "thousands": [
    (MASCULINE, '1000', u"ألف", "", CORRECT),
    (MASCULINE, '2000', u"ألفي", "", CORRECT),
    (MASCULINE, '3000', u"ثلاثة آلاف", "", CORRECT),
    (FEMININE,'3000', u"ثلاث آلاف", "", INCORRECT),
   # thaousands
    (MASCULINE, '13000', u"ثلاثة عشر ألف", "", CORRECT),
    (MASCULINE, '19000', u"تسعة عشر ألف", "", CORRECT),
    (FEMININE, '13000', u"ثلاثة عشر ألف", "", CORRECT),
    (FEMININE, '19000', u"تسعة عشر ألف", "", CORRECT),
    # thaousands
    (MASCULINE, '23000', u"ثلاثة وعشرين ألف", "", CORRECT),
    (MASCULINE, '99000', u"تسعة وتسعين ألف", "", CORRECT),
        (FEMININE, '23000', u"ثلاثة وعشرين ألف", "", CORRECT),
    (FEMININE, '99000', u"تسعة وتسعين ألف", "", CORRECT),
    (FEMININE, '100000', u"مئة ألف", "", CORRECT),
    (FEMININE, '200000', u"مئتي ألف", "", CORRECT),
    (FEMININE, '250000', u"مئتين وخمسين ألف", "", CORRECT),
     (FEMININE, '150000', u"مئة وخمسين ألف", "", CORRECT),
        (FEMININE, '300000', u"ثلاثمئة ألف", "", CORRECT),
    # thaousands
    (MASCULINE, '23025', u"ثلاثة وعشرين ألفا وخمسة وعشرين", "", CORRECT),
    (MASCULINE, '99067', u"تسعة وتسعين ألفا وسبعة وستين", "", CORRECT),
    (FEMININE, '23025', u"ثلاثة وعشرين ألفا وخمسا وعشرين", "", CORRECT),
    (FEMININE, '99067', u"تسعة وتسعين ألفا وسبعا وستين", "", CORRECT),
        (MASCULINE, '103000', 'مئة وثلاثة آلاف', "", CORRECT),
        (MASCULINE, '110000', 'مئة وعشرة آلاف', "", CORRECT),
        (MASCULINE, '101000', 'مئة ألف وألف', "", CORRECT),
        (MASCULINE, '102000', 'مئة ألف وألفي', "", CORRECT),
    ],
    "millions": [
    (FEMININE,'1000000', u"مليون", "", CORRECT),
    (FEMININE,'2000000', u"مليوني", "", CORRECT),
    (FEMININE,'3000000', u"ثلاثة ملايين", "", CORRECT),
    # millions
    (MASCULINE, '13000000', u"ثلاثة عشر مليون", "", CORRECT),
    (MASCULINE, '19000000', u"تسعة عشر مليون", "", CORRECT),
    (FEMININE, '13000000', u"ثلاثة عشر مليون", "", CORRECT),
    (FEMININE, '19000000', u"تسعة عشر مليون", "", CORRECT),
    (FEMININE, '13000000', u"ثلاث عشرة مليون", "", INCORRECT),
    (FEMININE, '19000000', u"تسع عشرة مليون", "", INCORRECT),
    # millions
    (MASCULINE, '23000000', u"ثلاثة وعشرين مليون", "", CORRECT),
    (MASCULINE, '99000000', u"تسعة وتسعين مليون", "", CORRECT),
    (FEMININE, '23000000', u"ثلاثة وعشرين مليون", "", CORRECT),
    (FEMININE, '99000000', u"تسعة وتسعين مليون", "", CORRECT),
    (FEMININE, '100000000', u"مئة مليون", "", CORRECT),
    (FEMININE, '200000000', u"مئتي مليون", "", CORRECT),
    (FEMININE, '300000000', u"ثلاثمئة مليون", "", CORRECT),
    (MASCULINE, '103000000', 'مئة وثلاثة ملايين', "", CORRECT),
    ],
    "billions": [
    # billions
    (MASCULINE, '1000000000', u"مليار", "", CORRECT),
    (MASCULINE, '2000000000', u"ملياري", "", CORRECT),
    (MASCULINE, '13000000000', u"ثلاثة عشر مليار", "", CORRECT),
    (MASCULINE, '19000000000', u"تسعة عشر مليار", "", CORRECT),
    (FEMININE, '13000000000', u"ثلاثة عشر مليار", "", CORRECT),
    (FEMININE, '19000000000', u"تسعة عشر مليار", "", CORRECT),
    (FEMININE, '13000000000', u"ثلاث عشرة مليار", "", INCORRECT),
    (FEMININE, '19000000000', u"تسع عشرة مليار", "", INCORRECT),
    (MASCULINE, '23000000000', u"ثلاثة وعشرين مليار", "", CORRECT),
    (MASCULINE, '99000000000', u"تسعة وتسعين مليار", "", CORRECT),
    (FEMININE, '23000000000', u"ثلاثة وعشرين مليار", "", CORRECT),
    (FEMININE, '99000000000', u"تسعة وتسعين مليار", "", CORRECT),
    (FEMININE, '100000000000', u"مئة مليار", "", CORRECT),
    (FEMININE, '200000000000', u"مئتي مليار", "", CORRECT),
    (FEMININE, '300000000000', u"ثلاثمئة مليار", "", CORRECT),
    ],
}
TestData_majrour_GROUPS = {
    "Singular":[
    (MASCULINE, '1', "<EMPTY>", "", CORRECT),
    (MASCULINE, '2', "<EMPTY>", "", CORRECT),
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
      (MASCULINE, '101', u"مئة و<REPEAT>", "", CORRECT),
      (MASCULINE, '102', u"مئة و<REPEAT>", "", CORRECT),
      (FEMININE, '101', u"مئة و<REPEAT>", "", CORRECT),
      (FEMININE, '102', u"مئة و<REPEAT>", "", CORRECT),
    (FEMININE, '300', u"ثلاثمئة", "", CORRECT),
    (MASCULINE, '900', u"تسعمئة", "", CORRECT),
    (MASCULINE, '200', u"مئتين", "", CORRECT),
  ],
    "thousands": [
    (MASCULINE, '1000', u"ألف", "", CORRECT),
    (MASCULINE, '2000', u"ألفي", "", CORRECT),
    (MASCULINE, '3000', u"ثلاثة آلاف", "", CORRECT),
    (FEMININE,'3000', u"ثلاث آلاف", "", INCORRECT),
   # thaousands
    (MASCULINE, '13000', u"ثلاثة عشر ألف", "", CORRECT),
    (MASCULINE, '19000', u"تسعة عشر ألف", "", CORRECT),
    (FEMININE, '13000', u"ثلاثة عشر ألف", "", CORRECT),
    (FEMININE, '19000', u"تسعة عشر ألف", "", CORRECT),
    # thaousands
    (MASCULINE, '23000', u"ثلاثة وعشرين ألف", "", CORRECT),
    (MASCULINE, '99000', u"تسعة وتسعين ألف", "", CORRECT),
        (FEMININE, '23000', u"ثلاثة وعشرين ألف", "", CORRECT),
    (FEMININE, '99000', u"تسعة وتسعين ألف", "", CORRECT),
    (FEMININE, '100000', u"مئة ألف", "", CORRECT),
    (FEMININE, '200000', u"مئتي ألف", "", CORRECT),
    (FEMININE, '250000', u"مئتين وخمسين ألف", "", CORRECT),
     (FEMININE, '150000', u"مئة وخمسين ألف", "", CORRECT),
        (FEMININE, '300000', u"ثلاثمئة ألف", "", CORRECT),
    # thaousands
    (MASCULINE, '23025', u"ثلاثة وعشرين ألفا وخمسة وعشرين", "", CORRECT),
    (MASCULINE, '99067', u"تسعة وتسعين ألفا وسبعة وستين", "", CORRECT),
    (FEMININE, '23025', u"ثلاثة وعشرين ألفا وخمس وعشرين", "", CORRECT),
    (FEMININE, '99067', u"تسعة وتسعين ألفا وسبع وستين", "", CORRECT),
        (MASCULINE, '103000', 'مئة وثلاثة آلاف', "", CORRECT),
        (MASCULINE, '110000', 'مئة وعشرة آلاف', "", CORRECT),
        (MASCULINE, '101000', 'مئة ألف وألف', "", CORRECT),
        (MASCULINE, '102000', 'مئة ألف وألفي', "", CORRECT),
    ],
    "millions": [
    (FEMININE,'1000000', u"مليون", "", CORRECT),
    (FEMININE,'2000000', u"مليوني", "", CORRECT),
    (FEMININE,'3000000', u"ثلاثة ملايين", "", CORRECT),
    # millions
    (MASCULINE, '13000000', u"ثلاثة عشر مليون", "", CORRECT),
    (MASCULINE, '19000000', u"تسعة عشر مليون", "", CORRECT),
    (FEMININE, '13000000', u"ثلاثة عشر مليون", "", CORRECT),
    (FEMININE, '19000000', u"تسعة عشر مليون", "", CORRECT),
    (FEMININE, '13000000', u"ثلاث عشرة مليون", "", INCORRECT),
    (FEMININE, '19000000', u"تسع عشرة مليون", "", INCORRECT),
    # millions
    (MASCULINE, '23000000', u"ثلاثة وعشرين مليون", "", CORRECT),
    (MASCULINE, '99000000', u"تسعة وتسعين مليون", "", CORRECT),
    (FEMININE, '23000000', u"ثلاثة وعشرين مليون", "", CORRECT),
    (FEMININE, '99000000', u"تسعة وتسعين مليون", "", CORRECT),
    (FEMININE, '100000000', u"مئة مليون", "", CORRECT),
    (FEMININE, '200000000', u"مئتي مليون", "", CORRECT),
    (FEMININE, '300000000', u"ثلاثمئة مليون", "", CORRECT),
    (MASCULINE, '103000000', 'مئة وثلاثة ملايين', "", CORRECT),
    ],
    "billions": [
    # billions
    (MASCULINE, '1000000000', u"مليار", "", CORRECT),
    (MASCULINE, '2000000000', u"ملياري", "", CORRECT),
    (MASCULINE, '13000000000', u"ثلاثة عشر مليار", "", CORRECT),
    (MASCULINE, '19000000000', u"تسعة عشر مليار", "", CORRECT),
    (FEMININE, '13000000000', u"ثلاثة عشر مليار", "", CORRECT),
    (FEMININE, '19000000000', u"تسعة عشر مليار", "", CORRECT),
    (FEMININE, '13000000000', u"ثلاث عشرة مليار", "", INCORRECT),
    (FEMININE, '19000000000', u"تسع عشرة مليار", "", INCORRECT),
    (MASCULINE, '23000000000', u"ثلاثة وعشرين مليار", "", CORRECT),
    (MASCULINE, '99000000000', u"تسعة وتسعين مليار", "", CORRECT),
    (FEMININE, '23000000000', u"ثلاثة وعشرين مليار", "", CORRECT),
    (FEMININE, '99000000000', u"تسعة وتسعين مليار", "", CORRECT),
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
        self.masculine.enable_counted_noun()
        self.feminine.enable_counted_noun()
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
    # @unittest.skip("skipping this test")
    def test_gender_unvocalized_marfou3(self):
        self.feminine.set_marfou3()
        self.masculine.set_marfou3()
        samples_groups = TestData_GROUPS
        self.check_set(samples_groups)

    @unittest.skip("skipping this test")
    def test_gender_unvocalized_mansoub(self):
        self.feminine.set_mansoub()
        self.masculine.set_mansoub()
        samples_groups = TestData_mansoub_GROUPS
        self.check_set(samples_groups)

    @unittest.skip("skipping this test")
    def test_gender_unvocalized_majrour(self):
        self.feminine.set_majrour()
        self.masculine.set_majrour()
        samples_groups = TestData_majrour_GROUPS
        self.check_set(samples_groups)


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


    def test_int2_attached(self):
        """The default is a masculine counted object, set_feminine(2) a feminine one."""
        self.compare("masculine",'13000', u"ثلاثة عشر ألف")
        self.compare("feminine",'25013', u"خمسة وعشرون ألفا وثلاث عشرة")

    def test_disable_counted_noun(self):
        """disable_counted_noun() turns enable_counted_noun() off"""
        self.masculine.disable_counted_noun()
        self.assertFalse(self.masculine.has_counted_noun())
        self.assertEqual(self.masculine.int2str('2'), u"اثنان")

if __name__ == '__main__':
    unittest.main()
