#!/usr/bin/python
# -*- coding=utf-8 -*-
from __future__ import (
    absolute_import,
    print_function,
    unicode_literals,
    division,
    )
import unittest
import sys
sys.path.append('../pyarabic')
import pyarabic.araby as araby
import pyarabic.trans as trans

class ArabyTestCase(unittest.TestCase):
    """Tests for `trans.py`."""

    def test_empty_sampa_input(self):
        self.assertEqual(trans.tim2sampa(u""), u"")
        self.assertEqual(trans.convert(u"", "tim", "sampa"), u"")
        self.assertEqual(trans.convert(u"", "utf8", "sampa"), u"")

    def test_shadda_at_word_boundaries(self):
        self.assertEqual(trans.convertShadda(u"~~b"), u"b")
        self.assertEqual(trans.convertShadda(u"~b"), u"b")
        self.assertEqual(trans.convertShadda(u"b~"), u"bb")

    def test_vowel_written_before_shadda(self):
        self.assertEqual(trans.convertShadda(u"rabi~"), u"rabbi")
        # Unicode normalization (NFC) puts the fatha before the shadda
        word = (u"\u0645\u064f\u062d\u064e"  # meem damma, hah fatha
                u"\u0645\u064e\u0651\u062f")  # meem fatha shadda, dal
        self.assertEqual(trans.convert(word, "arabic", "sampa"), u"muxammad")

    def test_encode_tashkeel(self):
        """Test  encode/decode tashkeel"""
        word1 = u"هَارِبًا"
        letters = u"هاربا" 
        encoded_marks = u"a0iA0"
        self.assertEqual(trans.encode_tashkeel(word1), (letters, encoded_marks))
        self.assertEqual(trans.decode_tashkeel(letters, encoded_marks), word1)
        
        encoded_marks = 40610
        self.assertEqual(trans.encode_tashkeel(word1, "decimal"), (letters, encoded_marks))
        self.assertEqual(trans.decode_tashkeel(letters, encoded_marks, "decimal"), word1)

    def test_normalize_digits(self):
        nd_text = u'۰۱۲۳۴۵۶۷۸۹ ٠١٢٣٤٥٦٧٨٩ 123456789 نص'
        self.assertEqual(trans.normalize_digits(nd_text, source='all', out='east'), '٠١٢٣٤٥٦٧٨٩ ٠١٢٣٤٥٦٧٨٩ ١٢٣٤٥٦٧٨٩ نص') 
        self.assertEqual(trans.normalize_digits(nd_text, source='all', out='west'), '0123456789 0123456789 123456789 نص') 
        self.assertEqual(trans.normalize_digits(nd_text, source='all', out='persian'), '۰۱۲۳۴۵۶۷۸۹ ۰۱۲۳۴۵۶۷۸۹ ۱۲۳۴۵۶۷۸۹ نص') 
   
        self.assertEqual(trans.normalize_digits(nd_text, source='east', out='east'), '۰۱۲۳۴۵۶۷۸۹ ٠١٢٣٤٥٦٧٨٩ 123456789 نص') 
        self.assertEqual(trans.normalize_digits(nd_text, source='east', out='west'), '۰۱۲۳۴۵۶۷۸۹ 0123456789 123456789 نص') 
        self.assertEqual(trans.normalize_digits(nd_text, source='east', out='persian'), '۰۱۲۳۴۵۶۷۸۹ ۰۱۲۳۴۵۶۷۸۹ 123456789 نص') 

        self.assertEqual(trans.normalize_digits(nd_text, source='west', out='east'), '۰۱۲۳۴۵۶۷۸۹ ٠١٢٣٤٥٦٧٨٩ ١٢٣٤٥٦٧٨٩ نص') 
        self.assertEqual(trans.normalize_digits(nd_text, source='west', out='west'), '۰۱۲۳۴۵۶۷۸۹ ٠١٢٣٤٥٦٧٨٩ 123456789 نص') 
        self.assertEqual(trans.normalize_digits(nd_text, source='west', out='persian'), '۰۱۲۳۴۵۶۷۸۹ ٠١٢٣٤٥٦٧٨٩ ۱۲۳۴۵۶۷۸۹ نص') 

        self.assertEqual(trans.normalize_digits(nd_text, source='persian', out='east'), '٠١٢٣٤٥٦٧٨٩ ٠١٢٣٤٥٦٧٨٩ 123456789 نص') 
        self.assertEqual(trans.normalize_digits(nd_text, source='persian', out='west'), '0123456789 ٠١٢٣٤٥٦٧٨٩ 123456789 نص') 
        self.assertEqual(trans.normalize_digits(nd_text, source='persian', out='persian'), '۰۱۲۳۴۵۶۷۸۹ ٠١٢٣٤٥٦٧٨٩ 123456789 نص') 

    def test_normalize_digits_fullwidth(self):
        """Full-width digits are converted with source='all' or source='fullwidth'"""
        text = u'\uff11\uff12.\uff15 ١٢ 12 ۱۲'
        self.assertEqual(trans.normalize_digits(text, source='all', out='west'), u'12.5 12 12 12')
        self.assertEqual(trans.normalize_digits(text, source='all', out='east'), u'١٢.٥ ١٢ ١٢ ١٢')
        self.assertEqual(trans.normalize_digits(text, source='all', out='persian'), u'۱۲.۵ ۱۲ ۱۲ ۱۲')
        self.assertEqual(trans.normalize_digits(text, source='fullwidth', out='east'), u'١٢.٥ ١٢ 12 ۱۲')
        self.assertEqual(trans.normalize_digits(text, source='east', out='west'), u'\uff11\uff12.\uff15 12 12 ۱۲')
        self.assertEqual(trans.normalize_digits(u'\uff10\uff11\uff12\uff13\uff14\uff15\uff16\uff17\uff18\uff19'),
                         u'0123456789')

    def test_normalize_digits_mixed_systems(self):
        """With source='all', the digits of every system end in the same one"""
        text = u'\uff11\u0662\u0663\u06f4 \uff11\u06f2 \uff11\u0662'   # full-width, Arabic-Indic, Persian
        self.assertEqual(trans.normalize_digits(text, source='all', out='west'), u'1234 12 12')
        self.assertEqual(trans.normalize_digits(text, source='all', out='east'),
                         u'\u0661\u0662\u0663\u0664 \u0661\u0662 \u0661\u0662')
        self.assertEqual(trans.normalize_digits(text, source='all', out='persian'),
                         u'\u06f1\u06f2\u06f3\u06f4 \u06f1\u06f2 \u06f1\u06f2')

    def test_normalize_digits_fullwidth_alone(self):
        """source='fullwidth' keeps the other digits, and only digits change"""
        self.assertEqual(trans.normalize_digits(u'\uff11 \u0661 \u06f1 1', source='fullwidth', out='west'),
                         u'1 \u0661 \u06f1 1')
        self.assertEqual(trans.normalize_digits(u'السعر \uff11\uff12.\uff15 دينار'), u'السعر 12.5 دينار')
        # full-width punctuation and letters are kept: U+FF0E FULLWIDTH FULL STOP
        self.assertEqual(trans.normalize_digits(u'\uff11\uff12\uff0e\uff15'), u'12\uff0e5')
        self.assertEqual(trans.normalize_digits(u'\uff21\uff22\uff11'), u'\uff21\uff221')

    def test_normalize_digits_fullwidth_not_an_output(self):
        """Full-width digits are a source only"""
        with self.assertRaises(AssertionError):
            trans.normalize_digits(u'12', source='all', out='fullwidth')

    def test_normalize_digits_fullwidth_tokenize(self):
        """A number in full-width digits is one token once its digits are normalized"""
        text = u'السعر \uff11\uff12.\uff15 دينار'
        self.assertEqual(araby.tokenize(trans.normalize_digits(text)), [u'السعر', u'12.5', u'دينار'])

    def test_alef_wasla(self):
        """Alef Wasla has a Buckwalter letter, and is silent in SAMPA"""
        text = u"ٱلْكِتَٰبُ"
        self.assertEqual(trans.utf82tim(text), u"{lokita`bu")
        self.assertEqual(trans.convert(text, "utf8", "sampa"), u"lkitaa:bu")
        self.assertEqual(trans.utf82latin(u"ٱلكتاب"), trans.utf82latin(u"الكتاب"))
        # a plain Alef is still written A
        self.assertEqual(trans.utf82tim(u"الكتاب"), u"AlktAb")

    def test_segment_language(self,):
        """ test segment language"""
        text =u"""السلام عليكم how are you, لم اسمع أخبارك منذ مدة, where are you going"""
        
        result = [(u'arabic', u'السلام عليكم'), (u'latin', u' how are you, '), (u'arabic', u'لم اسمع أخبارك منذ مدة'), (u'latin', u', where are you going')]
        self.assertEqual(trans.segment_language(text), result) 

        text =u"""Salam السلام عليكم how are you, لم اسمع أخبارك منذ مدة, where are you going"""
        result = [(u'latin', u'Salam '), (u'arabic', u'السلام عليكم'), (u'latin', u' how are you, '), (u'arabic', u'لم اسمع أخبارك منذ مدة'), (u'latin', u', where are you going')]
        self.assertEqual(trans.segment_language(text), result) 

if __name__ == '__main__':
    unittest.main()
