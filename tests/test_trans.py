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
import pyarabic.trans as trans

class ArabyTestCase(unittest.TestCase):
    """Tests for `trans.py`."""

    def test_empty_sampa_input(self):
        self.assertEqual(trans.tim2sampa(u""), u"")
        self.assertEqual(trans.convert(u"", "tim", "sampa"), u"")
        self.assertEqual(trans.convert(u"", "utf8", "sampa"), u"")

    def test_convert_identity_and_unknown_source(self):
        # Identity conversions return the text unchanged
        self.assertEqual(trans.convert(u"abc", "utf", "utf"), u"abc")
        self.assertEqual(trans.convert(u"abc", "tim", "tim"), u"abc")
        self.assertEqual(trans.convert(u"abc", "sampa", "sampa"), u"abc")
        self.assertEqual(trans.convert(u"abc", "latin", "latin"), u"abc")
        # No conversion is defined from these sources: the text is
        # returned unchanged (as for unknown target codes), not None
        self.assertEqual(trans.convert(u"abc", "sampa", "utf"), u"abc")
        self.assertEqual(trans.convert(u"abc", "unknown", "utf"), u"abc")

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
