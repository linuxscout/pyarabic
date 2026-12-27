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
import pyarabic.named as named
import pyarabic.propernouns as propernouns


class ProperNounsTestCase(unittest.TestCase):
    """Tests for `propernouns.py` and `named.is_proper_noun`."""

    def test_proper_nouns_loaded(self):
        """The proper nouns list is parsed from its data, not left empty"""
        self.assertGreater(len(propernouns.PROPER_NOUNS), 7000)

    def test_single_word_name(self):
        """A one-word name is found with its label"""
        self.assertTrue(named.is_proper_noun(u"محمد"))
        self.assertEqual(propernouns.PROPER_NOUNS[u"محمد"], u"nom")

    def test_multi_word_name(self):
        """A name that contains spaces is kept whole, the label is the last field"""
        self.assertTrue(named.is_proper_noun(u"أبا زيد"))
        self.assertEqual(propernouns.PROPER_NOUNS[u"أبا زينب الحجازي"], u"konia")

    def test_names_have_no_surrounding_whitespace(self):
        """The separator between a name and its label is not kept in the name"""
        for name in propernouns.PROPER_NOUNS:
            self.assertEqual(name, name.strip())

    def test_common_word_is_not_proper_noun(self):
        """A word that is not in the list is not a proper noun"""
        self.assertFalse(named.is_proper_noun(u"كتاب"))


class NamedDetectionTestCase(unittest.TestCase):
    """Tests for named entity detection in `named.py`."""

    def test_extract_named_with_nasab(self):
        """Names chained with بن are extracted whole"""
        text = u"قال خالد بن رافع  حدثني أحمد بن عنبر عن خاله"
        self.assertEqual(named.extract_named(text),
                         [u"خالد بن رافع", u"أحمد بن عنبر"])

    def test_detect_named_position_with_nasab(self):
        """Positions of names chained with بن"""
        text = u"قال خالد بن رافع  حدثني أحمد بن عنبر عن خاله"
        wordlist = araby.tokenize(text)
        self.assertEqual(named.detect_named_position(wordlist),
                         [(1, 3), (5, 7)])

    def test_extract_standalone_proper_noun(self):
        """A proper noun from the list is found without بن or أبو"""
        self.assertEqual(named.extract_named(u"ذهب محمد إلى السوق"),
                         [u"محمد"])

    def test_extract_standalone_names(self):
        """A standalone name and a name followed by a nisba"""
        self.assertEqual(named.extract_named(u"حدثنا تميم عن الحسن البصري"),
                         [u"تميم", u"الحسن البصري"])


if __name__ == '__main__':
    unittest.main()
