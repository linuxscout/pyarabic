
import unittest
import random

from pyarabic import araby, number_const
from pyarabic.arnumbers import ArNumbers, GENDER_FM
from pyarabic.number import (
    number2text,
    text2number,
    detect_number_phrases_position,
    extract_number_phrases,
    extract_number_context,
    detect_numbers,
    vocalize_number,
    pre_tashkeel_number,
)

TEST_CASES = [
    {
        "text": "مليونان وألفان واثنا عشر",
        "tokens": ["مليونان", "وألفان", "واثنا", "عشر"],
        "phrases": ["مليونان وألفان واثنا عشر"],
        "positions":[(0,3)],
        "tags":['DB', 'DI', 'DI', 'DI'],
        "tashkeel":"مِلْيُونَانِ وَألْفَانِ وَاِثْنَا عَشَرَ",
        "number":[2002012,],
        "context": [("","مليونان وألفان واثنا عشر",'')],

    },
    {
        "text": "جاء مليونان وألفان واثنا عشر",
        "tokens": ["جاء", "مليونان", "وألفان", "واثنا", "عشر"],
        "phrases": ["مليونان وألفان واثنا عشر"],
        "positions": [(1, 4)],
        "tags":['O', 'DB', 'DI', 'DI', 'DI'],
        "tashkeel":"جاء مِلْيُونَانِ وَألْفَانِ وَاِثْنَا عَشَرَ",
        "number": [2002012,],
        "context": [("جاء", "مليونان وألفان واثنا عشر", '')],
    },
    {
        "text": "وجدت خمسمئة وثلاث وعشرين دينارا",
        "tokens": ["وجدت", "خمسمئة", "وثلاث", "وعشرين", "دينارا"],
        "phrases": ["خمسمئة وثلاث وعشرين"],
        "positions": [(1, 3)],
        "tags": ['O', 'DB', 'DI', 'DI', 'O'],
        "tashkeel": "وَجدت خَمْسمِئَة وَثَلاث وَعِشْرِينَ دينارا",
        "number": [523,],
        "context": [('وجدت', 'خمسمئة وثلاث وعشرين', 'دينارا')],

    },
    {
        "text": "خمسمئة وثلاث وعشرون دينارا",
        "tokens": ["خمسمئة", "وثلاث", "وعشرون", "دينارا"],
        "phrases": ["خمسمئة وثلاث وعشرون"],
        "positions": [(0,2)],
        "tags": ['DB', 'DI', 'DI', 'O'],
        "tashkeel": "خَمْسُمِئَةٍ وَثَلاثٌ وَعِشْرُونَ دينارا",
        "number": [523,],
        "context": [('', 'خمسمئة وثلاث وعشرون', 'دينارا')],
    },
    {
        "text": "وجدت خمسمئة وثلاثة وعشرين دينارا فاشتريت ثلاثة عشر دفترا",
        "tokens": [
            "وجدت", "خمسمئة", "وثلاثة", "وعشرين", "دينارا",
            "فاشتريت", "ثلاثة", "عشر", "دفترا"
        ],
        "phrases": [
            "خمسمئة وثلاثة وعشرين",
            "ثلاثة عشر",
        ],
        "positions": [(1, 3), (6,7)],
        "tags": ['O', 'DB', 'DI', 'DI', 'O', 'O','DB', 'DI', 'O'],
        "tashkeel":"وَجدت خَمْسمِئَة وَثَلاثَة وَعِشْرِينَ دينارا فَاشتريت ثَلاثَةَ عَشَرَ دفترا",
        "number": [523,13],
        "context": [('وجدت', 'خمسمئة وثلاثة وعشرين', 'دينارا'),
                    ('فاشتريت', 'ثلاثة عشر', 'دفترا')
                    ],
    },
    {
        "text": "لم أجد شيئا",
        "tokens": ["لم", "أجد", "شيئا"],
        "phrases": [],
        "positions": [],
        "tags": ["O", "O", "O"],
        # "tashkeel":"لم أجد شيئا",
        "number":[0,],
        "context": [],
    },
    {
        "text": "من ثلاثمئة وخمسين بلدا",
        "tokens": ["من", "ثلاثمئة", "وخمسين", "بلدا"],
        "phrases": ["ثلاثمئة وخمسين"],
        "positions": [(1, 2)],
         "tags": ["O","DB","DI","O"],
        "number": [350, ],
         # "tashkeel":"من ثَلَاثمِئَة وَخَمْسِينَ بلدا",
        "context": [("من", "ثلاثمئة وخمسين", "بلدا")],
    },
    {
        "text": "من أربعمئة وخمسين بلدا",
        "tokens": ["من", "أربعمئة", "وخمسين", "بلدا"],
        "phrases": ["أربعمئة وخمسين"],
        "positions": [(1, 2)],
        "tags": ["O","DB","DI","O"],
        "number": [450, ],
        "context": [("من", "أربعمئة وخمسين", "بلدا")],
        # "tashkeel":"من أَرْبَعمِئَة وَخَمْسِينَ بلدا",

    },
    {
        "text": "السلام عليكم 2014",
        "tokens": ["السلام", "عليكم", "2014"],
        "phrases": ["2014"],
        "positions": [(2,2)],
        "tags": ["O","O","DB"],
        "tashkeel":"السلام عليكم 2014",
        "number": [0,],
        "context": [('عليكم', '2014', '')],
    },
]




class TestNumberFunctions(unittest.TestCase):

    def setUp(self):
        self.test_cases = TEST_CASES

    def test_tokenization(self):
        for case in self.test_cases:
            with self.subTest(text=case["text"]):
                actual = araby.tokenize(case["text"])
                expected = case["tokens"]

                self.assertEqual(actual, expected, f"'{case['text']}'")

    def test_extract_number_phrases(self):
        for case in self.test_cases:
            if "phrases" not in case:
                continue
            with self.subTest(text=case["text"]):
                actual = extract_number_phrases(case["text"])
                expected = case["phrases"]

                self.assertEqual(actual, expected)


    def test_detect_number_phrases_position(self):
        for case in self.test_cases:
            if "positions" not in case:
                continue
            with self.subTest(text=case["text"]):
                words = araby.tokenize(case["text"])

                actual = detect_number_phrases_position(words)
                expected = case["positions"]

                self.assertEqual(actual, expected)


    def test_detect_numbers(self):
        for case in self.test_cases:
            if "tags" not in case:
                continue

            with self.subTest(text=case["text"]):
                words = araby.tokenize(case["text"])

                actual = detect_numbers(words)
                expected = case["tags"]

                self.assertEqual(actual, expected)

    def test_detect_written_numbers(self):
        """The words which number2text() writes are found as one phrase"""
        numbers = [1, 2, 8, 21, 31, 101, 121, 200, 1021, 200000, 1200001, 11000000, 20000000, 3201882, 200000000000]
        for number in numbers:
            for converter in (ArNumbers(), ArNumbers(gender=GENDER_FM)):
                for case in (1, 2):
                    converter.set_format(case)
                    phrase = converter.int2str(str(number))
                    with self.subTest(phrase=phrase):
                        words = araby.tokenize("قال " + phrase + " فقط")
                        size = len(words) - 2
                        self.assertEqual(detect_number_phrases_position(words), [(1, size)])
                        self.assertEqual(detect_numbers(words), ["O", "DB"] + ["DI"] * (size - 1) + ["O"])

    def test_detect_one_without_a_number(self):
        """أحد and إحدى alone are not numbers"""
        for text in ("لم يأت أحد", "جاء أحد وقال ذلك", "إحدى المدن"):
            words = araby.tokenize(text)
            self.assertEqual(detect_number_phrases_position(words), [])
            self.assertEqual(detect_numbers(words), ["O"] * len(words))

    def test_vocalize_number(self):
        for case in self.test_cases:
            if "tashkeel" not in case:
                continue

            with self.subTest(text=case["text"]):
                words = araby.tokenize(case["text"])

                voc_words = vocalize_number(words)
                actual = " ".join(voc_words)
                expected = case["tashkeel"]

                self.assertEqual(actual, expected)

    def test_pre_tashkeel_number_last_phrase(self):
        """The case is given by the word before the phrase, also at the end of the text"""
        words = ["إلى", "مئة", "وثلاثة"]
        self.assertEqual(pre_tashkeel_number(words + ["رجال"]), ["إلى", "مِئَةٍ", "وَثَلاثَةِ", "رجال"])
        self.assertEqual(pre_tashkeel_number(words), ["إلى", "مِئَةٍ", "وَثَلاثَةِ"])
        # it is not the case of an earlier phrase
        text = "إلى مئة وثلاثة رجال كان مئة وثلاثة"
        self.assertEqual(pre_tashkeel_number(text.split())[-2:], ["مِئَةٌ", "وَثَلاثَةُ"])

    def test_text2number(self):
        for case in self.test_cases:
            if "number" not in case:
                continue
            for phrase, expected in zip(case["phrases"], case["number"]):
                with self.subTest(text=phrase):
                    actual = text2number(phrase)
                    self.assertEqual(actual, expected)

    def test_vocalize_number_single_word_prefix(self):
        """The prefix of a single word is kept, and vocalized as in a longer phrase"""
        self.assertEqual(vocalize_number(["وسبعة"]), ["وَسَبْعَة"])
        self.assertEqual(vocalize_number(["بخمسة"]), ["بِخَمْسَة"])
        self.assertEqual(vocalize_number(["سبعة"]), ["سَبْعَة"])
        self.assertEqual(pre_tashkeel_number(["خمسة", "رجال", "وسبعة", "أطفال"]),
                         ["خَمْسَة", "رجال", "وَسَبْعَة", "أطفال"])

    def test_vocalize_number_without_vocalized_form(self):
        """A spelling that has no vocalized form is kept as it is"""
        self.assertEqual(pre_tashkeel_number(["معي", "الف", "دينار"]), ["معي", "الف", "دينار"])
        for word in number_const.NUMBER_WORDS:
            self.assertEqual([araby.strip_tashkeel(w) for w in vocalize_number([word])], [word])

    def test_vocalize_number_keeps_the_words(self):
        """Only harakat are added, in each case"""
        for tag in ("", "مرفوع", "منصوب", "مجرور"):
            for words in (["ثلاثة", "آلاف", "وخمسة"], ["واحدة", "وثلاثون"], ["أربع", "وخمسين"]):
                actual = [araby.strip_tashkeel(word) for word in vocalize_number(words, tag)]
                self.assertEqual(actual, words, tag)

    def test_extract_number_context(self):
        for case in self.test_cases:
            if "context" not in case:
                continue
            with self.subTest(text=case["text"]):
                actual = extract_number_context(case["text"])
                expected = case["context"]
                self.assertEqual(actual, expected)


    def test_text2number_random(self):
        min_value = 0
        max_value = 10**14
        length = 100
        nlist  = [
        random.randint(min_value, max_value)
        for _ in range(length)
            ]

        for n in nlist:
            with self.subTest(text=n):
                expected = n
                nstr = number2text(n)
                actual = text2number(nstr)
                self.assertEqual(actual, expected, f"'{n}': {nstr}")
if __name__ == "__main__":
    unittest.main()