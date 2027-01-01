
import unittest
import random

from pyarabic import araby
from pyarabic.number import (
    number2text,
    text2number,
    vocalize_number,
    ArNumbers
)
from fixtures.number_vocalize_cases import *

# @unittest.skip("skip test")
class TestNumberVocalizeFunctions(unittest.TestCase):

    def setUp(self):
        self.converter_fem = ArNumbers()
        self.converter_fem.set_feminine()
        self.converter_fem.enable_vocalization()
        self.converter_male = ArNumbers()
        self.converter_male.enable_vocalization()
        self.test_data = TestData_GROUPS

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

    @unittest.skip("skip test")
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

    def test_disable_vocalization(self):
        """disable_vocalization() turns enable_vocalization() off"""
        self.converter_male.disable_vocalization()
        self.assertEqual(self.converter_male.int2str('3'), u"ثلاثة")

if __name__ == "__main__":
    unittest.main()