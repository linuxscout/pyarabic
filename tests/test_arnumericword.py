
import unittest
from itertools import product
from math import log, log10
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
from fixtures.arnumericword_cases import *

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
        for value in range(11):
            with self.subTest(digit=value):
                self.digit.digit = value
                self.assertEqual(self.digit.digit, value)

    def test_invalid_digit(self):
        for value in (-1,  1.5, "3", True):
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
        for (digit, ten_power, gender,  lemma) in combinitions:
            with self.subTest(digit=digit, th_power=ten_power, gender=gender):
                dword = ArDigitWord(
                    digit=digit,
                    ten_power= ten_power,
                    gender=gender,
                    is_vocalized=True,
                )
                self.assertEqual(dword.lemma, lemma, f"A ({dword.digit},{dword.ten_power},"
                                                     f"'{dword.lemma}', {gender}),"
                                                    )

    @unittest.skip("skip test")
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
                attached=attached
            )
            dword.inflect()
            d= dword
            gender = dword.nbhelper.map_gender(d.gender)
            inflection = dword.nbhelper.map_inflection(dword.inflection)
            attached = "مضاف" if attached else ""
            word = d.vocalized if is_vocalized else dword.word
            print(f"({d.digit*10**d.ten_power}, '{gender}', '{inflection}', '{attached}', '{word}', True),")
    def separate(self, number):
        if 100 <= number <= 999:
            digit = number // 100
            ten_power = 2
        elif 10 <= number <= 99:
            digit = number // 10
            ten_power = 1
        else:
            digit = number % 10
            ten_power = 0
        return digit, ten_power

    def test_inflect(self):
        test_cases = TEST_CASE_INLFECTION_NUMBERS

        for number, gender, inflection, attached, vocalized_word, correct in test_cases[:20]:
            # digit, ten_power = self.separate(number)
            with self.subTest(number=number, gender=gender):
                if number == 0:
                    ten_power, digit = 0,0
                else:
                    ten_power = int(log10(number))
                    digit = number // 10**ten_power
                _gender  = self.digit.nbhelper.map_gender_to_int(gender)
                _attached = True if attached == "مضاف" else False
                _inflection = self.digit.nbhelper.map_inflection_to_int(inflection)

                dword = ArDigitWord(
                    digit=digit,
                    ten_power= ten_power,
                    gender=_gender,
                    is_vocalized=True,
                    attached=_attached,
                    inflection=_inflection,
                )
                infl = dword.inflect()
                self.assertEqual(dword.vocalized, vocalized_word,
                                 f"({dword.digit*10**dword.ten_power}, '{gender}', '{inflection}', '{attached}', '{infl}'),")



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
            with self.subTest(digit=digit, th_power=th_power):
                dword = ArThousandsWord(
                    digit=digit,
                    thousand_power= th_power,
                    gender=gender,
                    is_vocalized=is_vocalized,
                )
                self.assertEqual(dword.lemma, lemma, f"A ({dword.digit},{dword.thousand_power},'{dword.lemma}', {is_vocalized}, {gender}),")

    @unittest.skip("Used only to generate test case for inflection")
    def test_generate_test_cases_inflect(self):
        """
        Used to generate test case inflection
        """
        numbers = [0,1,2,3]
        powers = [0,1,2,3,4]
        genders = [GENDER_ML,GENDER_FM ]
        inflections = [CASE_RF3, CASE_NSB, CASE_JR]
        attacheds = [True, False]
        number_tags = [NumberTag.SINGULAR, NumberTag.DUAL, NumberTag.PLURAL]

        combinitions = list(product(powers, genders, inflections, attacheds, number_tags))
        for power, gender, inflection, attached, number_tag in combinitions:

            dword = ArThousandsWord(
                digit=1,
                thousand_power=power,
                gender=gender,
                inflection=inflection,
                is_vocalized=True,
                attached=attached,
                number_tag=number_tag,
            )
            dword.inflect()
            d= dword
            gender = dword.nbhelper.map_gender(d.gender)
            inflection = dword.nbhelper.map_inflection(dword.inflection)
            number_tag = dword.nbhelper.map_number_tag(dword.number_tag)
            attached = "مضاف" if attached else ""

            print(f"({d.digit*1000**d.thousand_power}, '{gender}', '{inflection}', '{attached}', '{number_tag}', '{d.vocalized}', True),")


    def test_inflect(self):
        """
        Test thousand-specific inflection
        """
        test_cases = TEST_CASE_INLFECTION_THOUSANDS

        for number, gender, inflection, attached, number_tag, vocalized_word, correct in test_cases[:20]:
            with self.subTest(number=number, gender=gender):
                _gender  = self.word.nbhelper.map_gender_to_int(gender)
                _attached = True if attached == "مضاف" else False
                _inflection = self.word.nbhelper.map_inflection_to_int(inflection)
                _number_tag = self.word.nbhelper.map_number_tag_to_int(number_tag)
                power = log(number)/log(1000) if number > 0 else 0
                dword = ArThousandsWord(
                    thousand_power= power,
                    gender=_gender,
                    is_vocalized=True,
                    attached=_attached,
                    inflection=_inflection,
                    number_tag=_number_tag,
                )
                infl = dword.inflect()
                self.assertEqual(dword.vocalized, vocalized_word,
                                 f"({1000**dword.thousand_power}, '{gender}', '{inflection}', '{attached}', '{number_tag}', '{infl}'!={vocalized_word}),")


if __name__ == "__main__":
    unittest.main()
