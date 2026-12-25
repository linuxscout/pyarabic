#!/usr/bin/python
# -*- coding=utf-8 -*-
import unittest
import pyarabic.number as nb
import pyarabic.number_const as nbconst
from pyarabic.number_const import GenderTag, InflectionTag
from itertools import product
from pyarabic.numberhelper import ArNumbersHelper


NUMERIC = "number"

CASE_MARFOU3 = "مرفوع"
UNVOCALIZED = "unvocalized"
VOCALIZED = "vocalized"
CORRECT = True
INCORRECT = False

class NumberTestCase(unittest.TestCase):
    """Tests for `number.py`."""
    def setUp(self):
        self.masculine = nb.ArNumbers()
        self.feminine = nb.ArNumbers()
        self.feminine.set_feminine()
        self.numberhlpr = ArNumbersHelper()

    def compare(self,gender, number, words, tags={}, expected_match=True):
        converter = self.feminine if gender == 'feminine'else self.masculine
        inflection = tags.get('inflection',InflectionTag.MARFOU3)
        if inflection == InflectionTag.MARFOU3:
            inflection = 1
        elif inflection == InflectionTag.MANSOUB:
            inflection = 2
        else:
            inflection = 3
        converter.set_format(inflection)

        output = converter.int2str(number)
        self.assertEqual(output==words,expected_match,
                              f"{tags} -{gender}: {number} → {output!r}, expected {words!r}")

    def check_set(self, test_data_groups):
        for group in test_data_groups:
            test_data = test_data_groups[group]
            for gender, number, words, message, expected in test_data:
                with self.subTest(gender=gender,
                                  number=number):
                    self.compare(gender, number,words, group, expected)
    def test_get_word_by_tags(self):
        numbers = list(range(1,10))
        genders = [ GenderTag.MASCULINE,GenderTag.FEMININE]
        inflections = [InflectionTag.MARFOU3, InflectionTag.MANSOUB, InflectionTag.MAJROUR]
        attacheds = [True, False]
        vocalizeds = [True, False]
        combinitions = list(product(numbers, genders, inflections, attacheds, vocalizeds))
        # for combination in combinitions[:20]:
        for combination in combinitions:
            word = self.numberhlpr._get_unit_word_by_tags(*self._flat_combination(combination))
            print(combination, word)
    def _flat_combination(self, combination):
        args = [combination[0],
                     {"attached": combination[3],
                            "inflection": combination[2],
                            "gender": combination[1]
                      },
                    combination[4]
                    ]
        return args
    def test_get_word_by_tags_unvocalized_not_attached(self):
        """
        Test generated units by tags,
        only unovcalized and not attached
        """
        numbers = list(range(1,10))
        genders = [ GenderTag.MASCULINE,GenderTag.FEMININE]
        # inflections = [InflectionTag.MARFOU3, InflectionTag.MANSOUB, InflectionTag.MAJROUR]
        inflections = [InflectionTag.MARFOU3]
        attacheds = [False]
        vocalizeds = [False]
        combinitions = list(product(numbers, genders, inflections, attacheds, vocalizeds))

        # print all cases
        print("***********Marfou3 ")
        for combination in combinitions:
            args = self._flat_combination(combination)
            word = self.numberhlpr._get_unit_word_by_tags(*args)
            print(combination, word)
        # test if equal
        for number, gender, inflection, attached, vocalized in combinitions:
            tags = {"vocalized":vocalized,
                    "attached":attached,
                    "inflection":inflection,
                    "gender":gender}
            word = self.numberhlpr._get_unit_word_by_tags(number, tags, vocalized)
            expected = True

            if 3<= number<= 9:
                gender = GenderTag.FEMININE if gender == GenderTag.MASCULINE else GenderTag.MASCULINE

            with self.subTest(gender=gender,
                              number=number):
                self.compare(gender, str(number),word, tags, expected)
            # print(combination, word)

    def test_get_word_by_tags_unvocalized_not_attached_mansoub(self):
        """
        Test generated units by tags,
        only unovcalized and not attached
        """
        numbers = list(range(1,10))
        genders = [ GenderTag.MASCULINE,GenderTag.FEMININE]
        # inflections = [InflectionTag.MARFOU3, InflectionTag.MANSOUB, InflectionTag.MAJROUR]
        inflections = [InflectionTag.MANSOUB]
        attacheds = [False]
        vocalizeds = [False]
        combinitions = list(product(numbers, genders, inflections, attacheds, vocalizeds))

        # print all cases
        print("***********Mansoub ")
        for combination in combinitions:
            word = self.numberhlpr._get_unit_word_by_tags(*self._flat_combination(combination))
            print(combination, word)
        # test if equal
        for number, gender, inflection, attached, vocalized in combinitions:
            tags = {"vocalized":vocalized,
                    "attached":attached,
                    "inflection":inflection,
                    "gender":gender}
            word = self.numberhlpr._get_unit_word_by_tags(number, tags, vocalized)
            expected = True
            if 3<= number<= 9:
                gender = GenderTag.FEMININE if gender == GenderTag.MASCULINE else GenderTag.MASCULINE

            with self.subTest(gender=gender,
                              number=number):
                self.compare(gender, str(number),word, tags, expected)
            # print(combination, word)

    def test_get_word_by_tags_unvocalized_not_attached_majrour(self):
        """
        Test generated units by tags,
        only unovcalized and not attached
        """
        numbers = list(range(1,10))
        genders = [ GenderTag.MASCULINE,GenderTag.FEMININE]
        # inflections = [InflectionTag.MARFOU3, InflectionTag.MANSOUB, InflectionTag.MAJROUR]
        inflections = [InflectionTag.MAJROUR]
        attacheds = [False]
        vocalizeds = [False]
        combinitions = list(product(numbers, genders, inflections, attacheds, vocalizeds))

        # print all cases
        print("***********Majrour ")
        for combination in combinitions:
            word = self.numberhlpr._get_unit_word_by_tags(*self._flat_combination(combination))
            print(combination, word)
        # test if equal
        for number, gender, inflection, attached, vocalized in combinitions:
            tags = {"vocalized":vocalized,
                    "attached":attached,
                    "inflection":inflection,
                    "gender":gender}
            word = self.numberhlpr._get_unit_word_by_tags(number, tags, vocalized)
            expected = True

            if 3<= number<= 9:
                gender = GenderTag.FEMININE if gender == GenderTag.MASCULINE else GenderTag.MASCULINE

            with self.subTest(gender=gender,
                              number=number):
                self.compare(gender, str(number),word, tags, expected)
            # print(combination, word)

    def test_get_tens_word_by_tags(self):
        numbers = [x*10 for x in range(1,10)]
        genders = [ GenderTag.MASCULINE,GenderTag.FEMININE]
        inflections = [InflectionTag.MARFOU3, InflectionTag.MANSOUB, InflectionTag.MAJROUR]
        attacheds = [True, False]
        vocalizeds = [True, False]
        combinitions = list(product(numbers, genders, inflections, attacheds, vocalizeds))
        # for combination in combinitions[:20]:
        print("***********Tens ")
        for combination in combinitions:
            word = self.numberhlpr._get_tens_word_by_tags(*self._flat_combination(combination))
            print(combination, word)

    def test_get_tens_word_by_tags_unvocalized_not_attached(self):
        """
        Test generated units by tags,
        only unovcalized and not attached
        """
        numbers = [x*10 for x in range(1,10)]
        genders = [ GenderTag.MASCULINE,GenderTag.FEMININE]
        inflections = [InflectionTag.MARFOU3]
        attacheds = [False]
        vocalizeds = [False]
        combinitions = list(product(numbers, genders, inflections, attacheds, vocalizeds))
        # for combination in combinitions[:20]:
        print("***********Tens ")
        for combination in combinitions:
            word = self.numberhlpr._get_tens_word_by_tags(*self._flat_combination(combination))
            print(combination, word)
        # test if equal
        for number, gender, inflection, attached, vocalized in combinitions:
            tags = {"vocalized":vocalized,
                    "attached":attached,
                    "inflection":inflection,
                    "gender":gender}
            word = self.numberhlpr._get_tens_word_by_tags(number, tags, vocalized)
            expected = True
            if number == 10:
                gender = GenderTag.FEMININE if gender == GenderTag.MASCULINE else GenderTag.MASCULINE
            tags = {"vocalized":vocalized,
                    "attached":attached,
                    "inflection":inflection}
            with self.subTest(gender=gender,
                              number=number):
                self.compare(gender, str(number),word, tags, expected)
            # print(combination, word)
    def test_get_hundreds_word_by_tags(self):
        numbers = [x*100 for x in range(1,10)]
        genders = [ GenderTag.MASCULINE,GenderTag.FEMININE]
        inflections = [InflectionTag.MARFOU3, InflectionTag.MANSOUB, InflectionTag.MAJROUR]
        attacheds = [True, False]
        vocalizeds = [True, False]
        combinitions = list(product(numbers, genders, inflections, attacheds, vocalizeds))
        # for combination in combinitions[:20]:
        print("***********Hundreds ")
        for combination in combinitions:
            word = self.numberhlpr._get_hundreds_word_by_tags(*self._flat_combination(combination))
            print(combination, word)


    def test_get_hundreds_word_by_tags_unvocalized_not_attached(self):
        """
        Test generated units by tags,
        only unovcalized and not attached
        """
        numbers = [x*100 for x in range(1,10)]
        genders = [ GenderTag.MASCULINE,GenderTag.FEMININE]
        inflections = [InflectionTag.MARFOU3]
        attacheds = [False]
        vocalizeds = [False]
        combinitions = list(product(numbers, genders, inflections, attacheds, vocalizeds))
        # for combination in combinitions[:20]:
        print("***********Tens ")
        for combination in combinitions:
            word = self.numberhlpr._get_hundreds_word_by_tags(*self._flat_combination(combination))
            print(combination, word)
        # test if equal
        for number, gender, inflection, attached, vocalized in combinitions:
            tags = {"vocalized":vocalized,
                    "attached":attached,
                    "inflection":inflection,
                    "gender":gender}
            word = self.numberhlpr._get_hundreds_word_by_tags(number, tags, vocalized)
            expected = True
            # if number == 10:
            #     gender = GenderTag.FEMININE if gender == GenderTag.MASCULINE else GenderTag.MASCULINE
            tags = {"vocalized":vocalized,
                    "attached":attached,
                    "inflection":inflection}
            with self.subTest(gender=gender,
                              number=number):
                self.compare(gender, str(number),word, tags, expected)

    def test_get_thausands_word_by_tags(self):
        numbers = [1000**x for x in range(1,5)]
        genders = [ GenderTag.MASCULINE,GenderTag.FEMININE]
        inflections = [InflectionTag.MARFOU3, InflectionTag.MANSOUB, InflectionTag.MAJROUR]
        attacheds = [True, False]
        vocalizeds = [True, False]
        number_tags = [1, 2,3]
        combinitions = list(product(numbers, genders, inflections, attacheds, vocalizeds, number_tags))
        # for combination in combinitions[:20]:
        print("***********Thausands ")
        for combination in combinitions:
            word = self.numberhlpr._get_thausands_multiples_word_by_tags(*self._flat_combination(combination))
            print(combination, word)



    def test_get_thausands_word_by_tags_unvocalized_not_attached(self):
        """
        Test generated units by tags,
        only unovcalized and not attached
        """
        numbers = [1000**x for x in range(1,5)]
        genders = [ GenderTag.MASCULINE,GenderTag.FEMININE]
        inflections = [InflectionTag.MARFOU3]
        attacheds = [False]
        vocalizeds = [False]
        number_tags = [1, 2,3]
        combinitions = list(product(numbers, genders, inflections, attacheds, vocalizeds, number_tags))
        # for combination in combinitions[:20]:
        print("***********Thausands ")
        for combination in combinitions:
            word = self.numberhlpr._get_thausands_multiples_word_by_tags(*self._flat_combination(combination))
            print(combination, word)
        # test if equal
        for number, gender, inflection, attached, vocalized, number_tag in combinitions:
            tags = {"vocalized":vocalized,
                    "attached":attached,
                    "inflection":inflection,
                    "gender":gender,
                    "number_tag":number_tag}
            word = self.numberhlpr._get_thausands_multiples_word_by_tags(number, tags, vocalized)
            expected = True
            # if number == 10:
            #     gender = GenderTag.FEMININE if gender == GenderTag.MASCULINE else GenderTag.MASCULINE
            tags = {"vocalized":vocalized,
                    "attached":attached,
                    "inflection":inflection}
            if number_tag == 3:
                word = "ثلاثة"+" "+word
            with self.subTest(gender=gender,
                              number=number):
                self.compare(gender, str(number*number_tag),word, tags, expected)
if __name__ == '__main__':
    unittest.main()
