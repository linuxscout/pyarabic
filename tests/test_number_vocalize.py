
import unittest
import random

from pyarabic import araby
from pyarabic.number import (
    number2text,
    text2number,
    vocalize_number,
    ArNumbers
)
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
    (MASCULINE, '1', u"وَاحِدٌ", "", CORRECT),
    (MASCULINE, '2', u"اِثْنَانِ", "", CORRECT),
    (MASCULINE, '3', u"ثَلَاثَةٌ", "", CORRECT),
    (MASCULINE, '10', u"عَشَرَةٌ", "", CORRECT),

    (FEMININE, '1', u"وَاحِدَةٌ", "", CORRECT),
    (FEMININE, '2', u"اِثْنَتَانِ", "", CORRECT),
    (FEMININE, '3', u"ثَلَاثٌ", "", CORRECT),
    (FEMININE, '10', u"عَشْرٌ", "", CORRECT),

],
"G11-12":[
    # 11 and 12 were already correct and must not move with the swap.
    (MASCULINE, '11', u"أَحَدَ عَشَرَ", "", CORRECT),
    (MASCULINE, '12', u"اِثْنَا عَشَرَ", "", CORRECT),
    (FEMININE, '11', u"إِحْدَى عَشْرَةَ", "", CORRECT),
    (FEMININE, '12', u"اِثْنَتَا عَشْرَةَ", "", CORRECT),
],
"G13-99":[
    (MASCULINE, '13', u"ثَلَاثَةَ عَشَرَ", "", CORRECT),
    (FEMININE, '13', u"ثَلَاثَ عَشْرَةَ", "", CORRECT),
    (MASCULINE, '19', u"تِسْعَةَ عَشَرَ", "", CORRECT),
    (FEMININE, '19', u"تِسْعَ عَشْرَةَ", "", CORRECT),
    (MASCULINE, '21', u"وَاحِدٌ وَعِشْرُونَ", "", CORRECT),
    (FEMININE, '21', u"إِحْدَى وَعِشْرُونَ", "", CORRECT),
    (MASCULINE, '22', u"اِثْنَانِ وَعِشْرُونَ", "", CORRECT),
    (FEMININE, '22', u"اِثْنَتَانِ وَعِشْرُونَ", "", CORRECT),
    (MASCULINE,'25', u"خَمْسَةٌ وَعِشْرُونَ", "", CORRECT),
    (FEMININE, '25', u"خَمْسٌ وَعِشْرُونَ", "", CORRECT),
    (FEMININE, '23', u"ثَلَاثٌ وَعِشْرُونَ", "", CORRECT),
    (FEMININE, '99', u"تِسْعٌ وَتِسْعُونَ", "", CORRECT),
],
"tens":[
    (FEMININE, '30', u"ثَلَاثُونَ", "", CORRECT),
    (MASCULINE, '90', u"تِسْعُونَ", "", CORRECT),
],
 "hundreds": [
      (MASCULINE, '101', u"مِئَةٌ وَوَاحِدٌ", "", CORRECT),
      (MASCULINE, '102', u"مِئَةٌ وَاثْنَانِ", "", CORRECT),
      (FEMININE, '101', u"مِئَةٌ وَوَاحِدَةٌ", "", CORRECT),
      (FEMININE, '102', u"مِئَةٌ وَاثْنَتَانِ", "", CORRECT),
      (FEMININE, '300', u"ثَلَاثُمِئَةٍ", "", CORRECT),
    (MASCULINE, '900', u"تِسْعُمِئَةٍ", "", CORRECT),
    (MASCULINE, '200', u"مِئَتَانِ", "", CORRECT),
  ],
    "thousands": [
    (MASCULINE, '1000', u"أَلْفٌ", "", CORRECT),
    (MASCULINE, '2000', u"أَلْفَانِ", "", CORRECT),
    (MASCULINE, '3000', u"ثَلَاثَةُ آلَافٍ", "", CORRECT),
    (FEMININE,'3000', u"ثَلَاثُ آلَافٍ", "", INCORRECT),
    # thaousands
    (MASCULINE, '13000', u"ثَلَاثَةَ عَشَرَ أَلْفًا", "", CORRECT),
    (MASCULINE, '19000', u"تِسْعَةَ عَشَرَ أَلْفًا", "", CORRECT),
    (FEMININE, '13000', u"ثَلَاثَةَ عَشَرَ أَلْفًا", "", CORRECT),
    (FEMININE, '19000', u"تِسْعَةَ عَشَرَ أَلْفًا", "", CORRECT),
    # thaousands
    (MASCULINE, '23000', u"ثَلَاثَةٌ وَعِشْرُونَ أَلْفًا", "", CORRECT),
    (MASCULINE, '99000', u"تِسْعَةٌ وَتِسْعُونَ أَلْفًا", "", CORRECT),
        (FEMININE, '23000', u"ثَلَاثَةٌ وَعِشْرُونَ أَلْفًا", "", CORRECT),
    (FEMININE, '99000', u"تِسْعَةٌ وَتِسْعُونَ أَلْفًا", "", CORRECT),
    (FEMININE, '100000', u"مِئَةُ أَلْفٍ", "", CORRECT),
    (FEMININE, '200000', u"مِئَتَا أَلْفٍ", "", CORRECT),
    (FEMININE, '250000', u"مِئَتَانِ وَخَمْسُونَ أَلْفًا", "", CORRECT),
    (FEMININE, '150000', u"مِئَةٌ وَخَمْسُونَ أَلْفًا", "", CORRECT),
        (FEMININE, '300000', u"ثَلَاثُمِئَةِ أَلْفٍ", "", CORRECT),
    # thaousands
    (MASCULINE, '23025', u"ثَلَاثَةٌ وَعِشْرُونَ أَلْفًا وَخَمْسَةٌ وَعِشْرُونَ", "", CORRECT),
    (MASCULINE, '99067', u"تِسْعَةٌ وَتِسْعُونَ أَلْفًا وَسَبْعَةٌ وَسِتُّونَ", "", CORRECT),
    (FEMININE, '23025', u"ثَلَاثَةٌ وَعِشْرُونَ أَلْفًا وَخَمْسٌ وَعِشْرُونَ", "", CORRECT),
    (FEMININE, '99067', u"تِسْعَةٌ وَتِسْعُونَ أَلْفًا وَسَبْعٌ وَسِتُّونَ", "", CORRECT),
    ],
    "millions": [
    (FEMININE,'1000000', u"مِلْيُونٌ", "", CORRECT),
    (FEMININE,'2000000', u"مِلْيُونَانِ", "", CORRECT),
    (FEMININE,'3000000', u"ثَلَاثَةُ مَلَايِينَ", "", CORRECT),
    # millions
    (MASCULINE, '13000000', u"ثَلَاثَةَ عَشَرَ مِلْيُونًا", "", CORRECT),
    (MASCULINE, '19000000', u"تِسْعَةَ عَشَرَ مِلْيُونًا", "", CORRECT),
    (FEMININE, '13000000', u"ثَلَاثَةَ عَشَرَ مِلْيُونًا", "", CORRECT),
    (FEMININE, '19000000', u"تِسْعَةَ عَشَرَ مِلْيُونًا", "", CORRECT),
    (FEMININE, '13000000', u"ثَلَاثَ عَشْرَةَ مِلْيُونًا", "", INCORRECT),
    (FEMININE, '19000000', u"تِسْعَ عَشْرَةَ مِلْيُونًا", "", INCORRECT),
    # millions
    (MASCULINE, '23000000', u"ثَلَاثَةٌ وَعِشْرُونَ مِلْيُونًا", "", CORRECT),
    (MASCULINE, '99000000', u"تِسْعَةٌ وَتِسْعُونَ مِلْيُونًا", "", CORRECT),
    (FEMININE, '23000000', u"ثَلَاثَةٌ وَعِشْرُونَ مِلْيُونًا", "", CORRECT),
    (FEMININE, '99000000', u"تِسْعَةٌ وَتِسْعُونَ مِلْيُونًا", "", CORRECT),
    (FEMININE, '100000000', u"مِئَةُ مِلْيُونٍ", "", CORRECT),
    (FEMININE, '200000000', u"مِئَتَا مِلْيُونٍ", "", CORRECT),
    (FEMININE, '300000000', u"ثَلَاثُمِئَةِ مِلْيُونٍ", "", CORRECT),
    ],
    "billions": [
    # billions
    (MASCULINE, '1000000000', u"مِلْيَارٌ", "", CORRECT),
    (MASCULINE, '2000000000', u"مِلْيَارَانِ", "", CORRECT),
    (MASCULINE, '13000000000', u"ثَلَاثَةَ عَشَرَ مِلْيَارًا", "", CORRECT),
    (MASCULINE, '19000000000', u"تِسْعَةَ عَشَرَ مِلْيَارًا", "", CORRECT),
    (FEMININE, '13000000000', u"ثَلَاثَةَ عَشَرَ مِلْيَارًا", "", CORRECT),
    (FEMININE, '19000000000', u"تِسْعَةَ عَشَرَ مِلْيَارًا", "", CORRECT),
    (FEMININE, '13000000000', u"ثَلَاثَ عَشْرَةَ مِلْيَارًا", "", INCORRECT),
    (FEMININE, '19000000000', u"تِسْعَ عَشْرَةَ مِلْيَارًا", "", INCORRECT),
    (MASCULINE, '23000000000', u"ثَلَاثَةٌ وَعِشْرُونَ مِلْيَارًا", "", CORRECT),
    (MASCULINE, '99000000000', u"تِسْعَةٌ وَتِسْعُونَ مِلْيَارًا", "", CORRECT),
    (FEMININE, '23000000000', u"ثَلَاثَةٌ وَعِشْرُونَ مِلْيَارًا", "", CORRECT),
    (FEMININE, '99000000000', u"تِسْعَةٌ وَتِسْعُونَ مِلْيَارًا", "", CORRECT),
    (FEMININE, '100000000000', u"مِئَةُ مِلْيَارٍ", "", CORRECT),
    (FEMININE, '200000000000', u"مِئَتَا مِلْيَارٍ", "", CORRECT),
    (FEMININE, '300000000000', u"ثَلَاثُمِئَةِ مِلْيَارٍ", "", CORRECT),
    ],
}

@unittest.skip("skip test")
class TestNumberVocalizeFunctions(unittest.TestCase):

    def setUp(self):
        self.converter_fem = ArNumbers()
        self.converter_fem.set_feminine()
        self.converter_fem.enable_vocalization()
        self.converter_male = ArNumbers()
        self.converter_male.enable_vocalization()
        self.test_data = TestData_GROUPS

    def test_vocalize_number(self):
        for case in self.test_data:
            if "tashkeel" not in case:
                continue

            with self.subTest(text=case["text"]):
                words = araby.tokenize(case["text"])

                voc_words = vocalize_number(words)
                actual = " ".join(voc_words)
                expected = case["tashkeel"]

                self.assertEqual(actual, expected)

    def compare(self,gender, number, words, message=None, expected_match=True):

        converter = self.converter_fem if gender == "feminine" else self.converter_male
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
        self.converter_fem.set_inflection(1)
        self.converter_male.set_inflection(1)
        samples_groups = TestData_GROUPS
        self.check_set(samples_groups)

    def test_text2number_random(self):
        min_value = 0
        max_value = 10**14
        length = 10
        nlist  = [
        random.randint(min_value, max_value)
        for _ in range(length)
            ]
        gender = random.choice([FEMININE,MASCULINE])
        converter = self.converter_fem if gender == "feminine" else self.converter_male
        for n in nlist:
            with self.subTest(text=n):
                expected = n
                # vocalize a number text
                nstr_voc = converter.int2str(str(n))
                # revocalize it by vocalize_number using it's string
                nstr_unvoc = araby.strip_tashkeel(nstr_voc)
                actual = "".join(vocalize_number(nstr_unvoc))
                self.assertNotEqual(actual, expected, f"'{n}' {gender}")
if __name__ == "__main__":
    unittest.main()