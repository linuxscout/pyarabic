#!/usr/bin/python
# -*- coding=utf-8 -*-
import unittest
import pyarabic.number as nb

from fixtures.number_cases import  *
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
