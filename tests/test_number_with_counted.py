#!/usr/bin/python
# -*- coding=utf-8 -*-
import unittest
import pyarabic.number as nb

from fixtures.number_withcounted import *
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
