
import unittest
from itertools import product
from pyarabic.arnumericword import (
    AbstractNumericWord,
    ArDigitWord,
    ArThousandsWord,
    GENDER_ML,
    GENDER_FM,
    CASE_RF3,
    CASE_NSB,
    CASE_JR,
)
from pyarabic.number_const import NumberTag

TEST_CASE_LEMMA = [(0,0,  False, 1, ''),
(0,0,  True, 2, ''),
(0,0,  False, 2, ''),
(0,1,  True, 1, ''),
(0,1,  False, 1, ''),
(0,1,  True, 2, ''),
(0,1,  False, 2, ''),
(0,2,  True, 1, ''),
(0,2,  False, 1, ''),
(0,2,  True, 2, ''),
(0,2,  False, 2, ''),
(1,0,  True, 1, 'وَاحِدٌ'),
(1,0,  False, 1, 'وَاحِدٌ'),
(1,0,  True, 2, 'وَاحِدٌ'),
(1,0,  False, 2, 'وَاحِدٌ'),
(1,1,  True, 1, 'عَشَرٌ'),
(1,1,  False, 1, 'عَشَرٌ'),
(1,1,  True, 2, 'عَشَرٌ'),
(1,1,  False, 2, 'عَشَرٌ'),
(1,2,  True, 1, 'مِئَةٌ'),
(1,2,  False, 1, 'مِئَةٌ'),
(1,2,  True, 2, 'مِئَةٌ'),
(1,2,  False, 2, 'مِئَةٌ'),
(2,0,  True, 1, 'اِثْنَانِ'),
(2,0,  False, 1, 'اِثْنَانِ'),
(2,0,  True, 2, 'اِثْنَانِ'),
(2,0,  False, 2, 'اِثْنَانِ'),
(2,1,  True, 1, 'عِشْرُونَ'),
(2,1,  False, 1, 'عِشْرُونَ'),
(2,1,  True, 2, 'عِشْرُونَ'),
(2,1,  False, 2, 'عِشْرُونَ'),
(2,2,  True, 1, 'مِئَتَانِ'),
(2,2,  False, 1, 'مِئَتَانِ'),
(2,2,  True, 2, 'مِئَتَانِ'),
(2,2,  False, 2, 'مِئَتَانِ'),
(3,0,  True, 1, 'ثَلَاثٌ'),
(3,0,  False, 1, 'ثَلَاثٌ'),
(3,0,  True, 2, 'ثَلَاثٌ'),
(3,0,  False, 2, 'ثَلَاثٌ'),
(3,1,  True, 1, 'ثَلَاثُونَ'),
(3,1,  False, 1, 'ثَلَاثُونَ'),
(3,1,  True, 2, 'ثَلَاثُونَ'),
(3,1,  False, 2, 'ثَلَاثُونَ'),
(3,2,  True, 1, 'ثَلَاثُمِئَةٍ'),
(3,2,  False, 1, 'ثَلَاثُمِئَةٍ'),
(3,2,  True, 2, 'ثَلَاثُمِئَةٍ'),
(3,2,  False, 2, 'ثَلَاثُمِئَةٍ'),
(8,0,  True, 1, 'ثَمَانٌ'),
(8,0,  False, 1, 'ثَمَانٌ'),
(8,0,  True, 2, 'ثَمَانٌ'),
(8,0,  False, 2, 'ثَمَانٌ'),
(8,1,  True, 1, 'ثَمَانُونَ'),
(8,1,  False, 1, 'ثَمَانُونَ'),
(8,1,  True, 2, 'ثَمَانُونَ'),
(8,1,  False, 2, 'ثَمَانُونَ'),
(8,2,  True, 1, 'ثَمَانُمِئَةٍ'),
(8,2,  False, 1, 'ثَمَانُمِئَةٍ'),
(8,2,  True, 2, 'ثَمَانُمِئَةٍ'),
(8,2,  False, 2, 'ثَمَانُمِئَةٍ'),
]
TEST_CASE_THOUSANDS_LEMMA = [(0,0,  True, 1, ''),
(0,0,  False, 1, ''),
(0,0,  True, 2, ''),
(0,0,  False, 2, ''),
(0,1,  True, 1, 'أَلْفٌ'),
(0,1,  False, 1, 'أَلْفٌ'),
(0,1,  True, 2, 'أَلْفٌ'),
(0,1,  False, 2, 'أَلْفٌ'),
(0,2,  True, 1, 'مِلْيُونٌ'),
(0,2,  False, 1, 'مِلْيُونٌ'),
(0,2,  True, 2, 'مِلْيُونٌ'),
(0,2,  False, 2, 'مِلْيُونٌ'),
(0,3,  True, 1, 'مِلْيَارٌ'),
(0,3,  False, 1, 'مِلْيَارٌ'),
(0,3,  True, 2, 'مِلْيَارٌ'),
(0,3,  False, 2, 'مِلْيَارٌ'),
(0,4,  True, 1, 'تِرِيلْيُونٌ'),
(0,4,  False, 1, 'تِرِيلْيُونٌ'),
(0,4,  True, 2, 'تِرِيلْيُونٌ'),
(0,4,  False, 2, 'تِرِيلْيُونٌ'),
(1,0,  True, 1, ''),
(1,0,  False, 1, ''),
(1,0,  True, 2, ''),
(1,0,  False, 2, ''),
(1,1,  True, 1, 'أَلْفٌ'),
(1,1,  False, 1, 'أَلْفٌ'),
(1,1,  True, 2, 'أَلْفٌ'),
(1,1,  False, 2, 'أَلْفٌ'),
(1,2,  True, 1, 'مِلْيُونٌ'),
(1,2,  False, 1, 'مِلْيُونٌ'),
(1,2,  True, 2, 'مِلْيُونٌ'),
(1,2,  False, 2, 'مِلْيُونٌ'),
(1,3,  True, 1, 'مِلْيَارٌ'),
(1,3,  False, 1, 'مِلْيَارٌ'),
(1,3,  True, 2, 'مِلْيَارٌ'),
(1,3,  False, 2, 'مِلْيَارٌ'),
(1,4,  True, 1, 'تِرِيلْيُونٌ'),
(1,4,  False, 1, 'تِرِيلْيُونٌ'),
(1,4,  True, 2, 'تِرِيلْيُونٌ'),
(1,4,  False, 2, 'تِرِيلْيُونٌ'),
(2,0,  True, 1, ''),
(2,0,  False, 1, ''),
(2,0,  True, 2, ''),
(2,0,  False, 2, ''),
(2,1,  True, 1, 'أَلْفٌ'),
(2,1,  False, 1, 'أَلْفٌ'),
(2,1,  True, 2, 'أَلْفٌ'),
(2,1,  False, 2, 'أَلْفٌ'),
(2,2,  True, 1, 'مِلْيُونٌ'),
(2,2,  False, 1, 'مِلْيُونٌ'),
(2,2,  True, 2, 'مِلْيُونٌ'),
(2,2,  False, 2, 'مِلْيُونٌ'),
(2,3,  True, 1, 'مِلْيَارٌ'),
(2,3,  False, 1, 'مِلْيَارٌ'),
(2,3,  True, 2, 'مِلْيَارٌ'),
(2,3,  False, 2, 'مِلْيَارٌ'),
(2,4,  True, 1, 'تِرِيلْيُونٌ'),
(2,4,  False, 1, 'تِرِيلْيُونٌ'),
(2,4,  True, 2, 'تِرِيلْيُونٌ'),
(2,4,  False, 2, 'تِرِيلْيُونٌ'),
(3,0,  True, 1, ''),
(3,0,  False, 1, ''),
(3,0,  True, 2, ''),
(3,0,  False, 2, ''),
(3,1,  True, 1, 'أَلْفٌ'),
(3,1,  False, 1, 'أَلْفٌ'),
(3,1,  True, 2, 'أَلْفٌ'),
(3,1,  False, 2, 'أَلْفٌ'),
(3,2,  True, 1, 'مِلْيُونٌ'),
(3,2,  False, 1, 'مِلْيُونٌ'),
(3,2,  True, 2, 'مِلْيُونٌ'),
(3,2,  False, 2, 'مِلْيُونٌ'),
(3,3,  True, 1, 'مِلْيَارٌ'),
(3,3,  False, 1, 'مِلْيَارٌ'),
(3,3,  True, 2, 'مِلْيَارٌ'),
(3,3,  False, 2, 'مِلْيَارٌ'),
(3,4,  True, 1, 'تِرِيلْيُونٌ'),
(3,4,  False, 1, 'تِرِيلْيُونٌ'),
(3,4,  True, 2, 'تِرِيلْيُونٌ'),
(3,4,  False, 2, 'تِرِيلْيُونٌ'),
(8,0,  True, 1, ''),
(8,0,  False, 1, ''),
(8,0,  True, 2, ''),
(8,0,  False, 2, ''),
(8,1,  True, 1, 'أَلْفٌ'),
(8,1,  False, 1, 'أَلْفٌ'),
(8,1,  True, 2, 'أَلْفٌ'),
(8,1,  False, 2, 'أَلْفٌ'),
(8,2,  True, 1, 'مِلْيُونٌ'),
(8,2,  False, 1, 'مِلْيُونٌ'),
(8,2,  True, 2, 'مِلْيُونٌ'),
(8,2,  False, 2, 'مِلْيُونٌ'),
(8,3,  True, 1, 'مِلْيَارٌ'),
(8,3,  False, 1, 'مِلْيَارٌ'),
(8,3,  True, 2, 'مِلْيَارٌ'),
(8,3,  False, 2, 'مِلْيَارٌ'),
(8,4,  True, 1, 'تِرِيلْيُونٌ'),
(8,4,  False, 1, 'تِرِيلْيُونٌ'),
(8,4,  True, 2, 'تِرِيلْيُونٌ'),
(8,4,  False, 2, 'تِرِيلْيُونٌ'),

]
class TestAbstractNumericWord(unittest.TestCase):
    """Test the common properties of numeric words."""

    def setUp(self):
        # Minimal concrete implementation for testing the abstract class.
        class TestWord(AbstractNumericWord):
            def inflect(self):
                pass

        self.word = TestWord()

    def test_initialization(self):
        self.assertEqual(self.word.gender, GENDER_ML)
        self.assertEqual(self.word.inflection, CASE_RF3)
        self.assertEqual(self.word.number_tag, 0)
        self.assertFalse(self.word.is_vocalized)
        self.assertFalse(self.word.attached)
        self.assertEqual(self.word.lemma, "")
        self.assertEqual(self.word.word, "")
        self.assertEqual(self.word.vocalized, "")

    # Gender

    def test_gender_setters(self):
        self.word.set_masculine()
        self.assertTrue(self.word.is_masculine)
        self.assertFalse(self.word.is_feminine)

        self.word.set_feminine()
        self.assertTrue(self.word.is_feminine)
        self.assertFalse(self.word.is_masculine)

    def test_gender_property(self):
        for gender in (GENDER_ML, GENDER_FM):
            with self.subTest(gender=gender):
                self.word.gender = gender
                self.assertEqual(self.word.gender, gender)

    def test_invalid_gender(self):
        for value in (0, 3, "masculine", None):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    self.word.gender = value

    # Inflection

    def test_inflection_setters(self):
        cases = [
            (self.word.set_marfou3, CASE_RF3, "is_marfou3"),
            (self.word.set_mansoub, CASE_NSB, "is_mansoub"),
            (self.word.set_majrour, CASE_JR, "is_majrour"),
        ]

        for setter, expected, property_name in cases:
            with self.subTest(inflection=expected):
                setter()
                self.assertEqual(self.word.inflection, expected)
                self.assertTrue(getattr(self.word, property_name))

    def test_inflection_property(self):
        for value in (CASE_RF3, CASE_NSB, CASE_JR):
            with self.subTest(value=value):
                self.word.inflection = value
                self.assertEqual(self.word.inflection, value)

    def test_invalid_inflection(self):
        for value in (0, 4, "marfou3", None):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    self.word.inflection = value

    # Number tag

    def test_number_setters(self):
        cases = [
            (self.word.set_singular, NumberTag.SINGULAR, "is_singular"),
            (self.word.set_dual, NumberTag.DUAL, "is_dual"),
            (self.word.set_plural, NumberTag.PLURAL, "is_plural"),
        ]

        for setter, expected, property_name in cases:
            with self.subTest(number=expected):
                setter()
                self.assertEqual(self.word.number_tag, expected)
                self.assertTrue(getattr(self.word, property_name))

    def test_invalid_number_tag(self):
        for value in (-1, 4, "plural", None):
            with self.subTest(value=value):
                with self.assertRaises((ValueError, TypeError)):
                    self.word.number_tag = value

    # Boolean attributes

    def test_is_vocalized(self):
        self.word.is_vocalized = True
        self.assertTrue(self.word.is_vocalized)

        self.word.is_vocalized = False
        self.assertFalse(self.word.is_vocalized)

    def test_invalid_is_vocalized(self):
        for value in (0, 1, "True", None):
            with self.subTest(value=value):
                with self.assertRaises(TypeError):
                    self.word.is_vocalized = value

    def test_attached(self):
        self.word.attached = True
        self.assertTrue(self.word.attached)

        self.word.attached = False
        self.assertFalse(self.word.attached)

    def test_invalid_attached(self):
        for value in (0, 1, "True", None):
            with self.subTest(value=value):
                with self.assertRaises(TypeError):
                    self.word.attached = value

    # Text attributes

    def test_text_attributes(self):
        self.word.lemma = "ثلاثة"
        self.word.word = "ثلاثة"
        self.word.vocalized = "ثَلَاثَةٌ"

        self.assertEqual(self.word.lemma, "ثلاثة")
        self.assertEqual(self.word.word, "ثلاثة")
        self.assertEqual(self.word.vocalized, "ثَلَاثَةٌ")

    def test_invalid_text_attributes(self):
        for attribute in ("lemma", "word", "vocalized"):
            with self.subTest(attribute=attribute):
                with self.assertRaises(TypeError):
                    setattr(self.word, attribute, 123)

    # String representation

    def test_str_unvocalized(self):
        self.word.word = "ثلاثة"
        self.word.vocalized = "ثَلَاثَةٌ"
        self.word.is_vocalized = False

        self.assertEqual(str(self.word), "ثلاثة")

    def test_str_vocalized(self):
        self.word.word = "ثلاثة"
        self.word.vocalized = "ثَلَاثَةٌ"
        self.word.is_vocalized = True

        self.assertEqual(str(self.word), "ثَلَاثَةٌ")


class TestArDigitWord(unittest.TestCase):
    """Test digit-specific properties."""

    def setUp(self):
        self.digit = ArDigitWord(digit=3)

    def test_digit_initialization(self):
        self.assertEqual(self.digit.digit, 3)

    def test_digit_values(self):
        for value in range(10):
            with self.subTest(digit=value):
                self.digit.digit = value
                self.assertEqual(self.digit.digit, value)

    def test_invalid_digit(self):
        for value in (-1, 10, 1.5, "3", True):
            with self.subTest(value=value):
                with self.assertRaises((ValueError, TypeError)):
                    self.digit.digit = value

    def test_ten_power(self):
        self.digit.ten_power = 2
        self.assertEqual(self.digit.ten_power, 2)

    def test_invalid_ten_power(self):
        for value in (1.5, "2", True):
            with self.subTest(value=value):
                with self.assertRaises(TypeError):
                    self.digit.ten_power = value
    @unittest.skip("Used to generate test cases")
    def test_generate_test_case_lemma(self):
        """Used to generate test case lemma."""
        numbers = [0,1,2,3,8]
        ten_powers = [0,1,2]
        genders = [GENDER_ML,GENDER_FM ]
        vocalizeds = [True, False]
        combinitions = list(product(numbers, ten_powers, genders, vocalizeds))
        for digit, ten_power, gender, is_vocalized in combinitions:
            dword = ArDigitWord(
                digit=digit,
                ten_power=ten_power,
                gender=gender,
                is_vocalized=is_vocalized,
            )
            print(f"({dword.digit},{dword.ten_power},  {is_vocalized}, {gender}, '{dword.lemma}'), ")

    def test_get_lemma(self):
        test_cases = TEST_CASE_LEMMA

        combinitions = test_cases
        for (digit, ten_power, is_vocalized, gender,  lemma) in combinitions:
            dword = ArDigitWord(
                digit=digit,
                ten_power= ten_power,
                gender=gender,
                is_vocalized=is_vocalized,
            )
            self.assertEqual(dword.lemma, lemma, f"A ({dword.digit},{dword.ten_power},'{dword.lemma}', {is_vocalized}, {gender}),")

    # @unittest.skip("skip test")
    def test_generate_test_cases_inflect(self):
        numbers = [0,1,2,3,8]
        ten_powers = [0,1,2]
        genders = [GENDER_ML,GENDER_FM ]
        inflections = [CASE_RF3, CASE_NSB, CASE_JR]
        attacheds = [True, False]
        vocalizeds = [True]
        combinitions = list(product(numbers, ten_powers, genders, inflections, attacheds, vocalizeds))
        for digit, ten_power, gender, inflection, attached,is_vocalized in combinitions:
            dword = ArDigitWord(
                digit=digit,
                ten_power=ten_power,
                gender=gender,
                inflection=inflection,
                is_vocalized=is_vocalized,
            )
            infl = dword.inflect()
            # print("X",infl)
            # print(f"B {dword.digit*10**dword.ten_power}: {dword.vocalized}")
            d= dword
            gender = dword.nbhelper.map_gender(d.gender)
            inflection = dword.nbhelper.map_inflection(dword.inflection)
            attached = "مضاف" if attached else ""
            word = d.vocalized if is_vocalized else dword.word
            print(f"({d.digit*10**d.ten_power}, '{gender}', '{inflection}', '{attached}', '{word}', True),")



class TestArThousandsWord(unittest.TestCase):
    """Test thousand-specific properties."""

    def setUp(self):
        self.word = ArThousandsWord(
            digit=3,
            thousand_power=1
        )

    def test_digit(self):
        self.assertEqual(self.word.digit, 3)

    def test_thousand_power(self):
        self.assertEqual(self.word.thousand_power, 1)

        self.word.thousand_power = 2
        self.assertEqual(self.word.thousand_power, 2)

    def test_invalid_thousand_power(self):
        for value in (1.5, "2", True):
            with self.subTest(value=value):
                with self.assertRaises(TypeError):
                    self.word.thousand_power = value
    @unittest.skip("skip Generation")
    def test_generate_test_case_lemma(self):
        """ Used to generate test case lemma"""
        numbers = [0,1,2,3,8]
        th_powers = [0,1,2,3,4]
        genders = [GENDER_ML,GENDER_FM ]
        vocalizeds = [True, False]
        combinitions = list(product(numbers, th_powers, genders, vocalizeds))
        for digit, th_power, gender, is_vocalized in combinitions:
            dword = ArThousandsWord(
                digit=digit,
                thousand_power= th_power,
                gender=gender,
                is_vocalized=is_vocalized,
            )
            print(f"({dword.digit},{dword.thousand_power},  {is_vocalized}, {gender}, '{dword.lemma}'), ")

    def test_get_lemma(self):
        test_cases = TEST_CASE_THOUSANDS_LEMMA

        combinitions = test_cases
        for (digit, th_power, is_vocalized, gender,  lemma) in combinitions:
            dword = ArThousandsWord(
                digit=digit,
                thousand_power= th_power,
                gender=gender,
                is_vocalized=is_vocalized,
            )
            self.assertEqual(dword.lemma, lemma, f"A ({dword.digit},{dword.thousand_power},'{dword.lemma}', {is_vocalized}, {gender}),")




if __name__ == "__main__":
    unittest.main()
