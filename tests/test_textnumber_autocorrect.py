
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

MASCULINE = GENDER_ML
FEMININE = GENDER_FM
CASE_MARFOU3 = CASE_RF3
CASE_MANSOUB = CASE_NSB
CASE_MAJROUR = CASE_JR

TEST_CASES = [
    # Masculine
    {
        "text": "ثلاث الاف وخمسمئة وسبع وعشرين",
        "gender": MASCULINE,
        "inflection": CASE_MARFOU3,
        "with_counted_name": True,
        "correction": "ثلاثة آلاف وخمسمئة وسبعة وعشرون",
        "iscorrect":True,
    },
    {
        "text": "اثنا عشر الفً وثلاثمئة وخمس واربعون",
        "gender": MASCULINE,
        "inflection": CASE_MANSOUB,
        "with_counted_name": True,
        "correction": "اثني عشر ألفا وثلاثمئة وخمسة وأربعين",
        "iscorrect":True,
    },
    {
        "text": "مليون ومئتا الف وثلاث الاف واربعمئة وخمس وستون",
        "gender": MASCULINE,
        "inflection": CASE_MAJROUR,
        "with_counted_name": True,
        "correction": "مليون ومئتين وثلاثة آلاف وأربعمئة وخمسة وستين",
        "iscorrect":True,
    },

    # Feminine
    {
        "text": "ثلاثة مليون وخمسمئة الف وسبع الاف وتسعمئة واثنان",
        "gender": FEMININE,
        "inflection": CASE_MARFOU3,
        "with_counted_name": False,
        "correction": "ثلاثة ملايين وخمسمئة وسبعة آلاف وتسعمئة واثنتان",
        "iscorrect":True,
    },
    {
        "text": "مئة واثنان عشر الف وخمسمئة وثلاث",
        "gender": FEMININE,
        "inflection": CASE_MANSOUB,
        "with_counted_name": True,
        "correction": "مئة واثني عشر ألفا وخمسمئة وثلاث",
        "iscorrect":True,
    },
    {
        "text": "مليار ومئتان وخمسة وثلاثون مليونًا وأربعمئة ألف وسبعة",
        "gender": FEMININE,
        "inflection": CASE_MAJROUR,
        "with_counted_name": True,
        "correction": "مليار ومئتين وخمسة وثلاثين مليونا وأربعمئة ألف وسبع",
        "iscorrect":True,
    },
]

class TestNumberFunctionsuAutoCorrect(unittest.TestCase):

    def setUp(self):
        self.test_cases = TEST_CASES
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