
import unittest
import random

from pyarabic import araby
from pyarabic.number import (
    autocorrect_number_phrase,
    CASE_RF3, CASE_NSB, CASE_JR,
    GENDER_ML, GENDER_FM
)
from tests.test_number import CASE_MARFOU3

# Use to test autocorrection
from fixtures.textnumber_cases import *
class TestNumberFunctionsuAutoCorrect(unittest.TestCase):

    def setUp(self):
        self.test_cases = TEST_CASES_AUTOCORRECT
    def test_autocorrect_number_phrase(self):

        for case in self.test_cases:
            if "correction" not in case:
                continue
            with self.subTest(text=case["text"]):

                actual = autocorrect_number_phrase(
                        text = case["text"],
                        gender = case["gender"],
                        inflection = case["inflection"],
                        with_counted_name = case["with_counted_name"],
                    )
                expected = case["correction"]
                self.assertEqual(actual==expected, case["iscorrect"],
                                 msg=f"\n\tInput:{case['text']} \n\tOutput:{actual}\n\tExpected: {case['correction']}")

if __name__ == "__main__":
    unittest.main()