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


class ReadLexiconTestCase(unittest.TestCase):
    """Tests for `propernouns._read_lexicon`."""

    def test_read_lexicon(self):
        """The label is the last word, the lexeme can have spaces, and
        comments and lines without a label are skipped"""
        text = u"\n".join([
            u"محمد    nom",
            u"أبا زيد  konia",
            u"# كتاب  nom",
            u"",
            u"وحيد",
        ])
        self.assertEqual(propernouns._read_lexicon(text),
                         {u"محمد": u"nom", u"أبا زيد": u"konia"})


class NameCluesTestCase(unittest.TestCase):
    """Tests for `propernouns.NAME_CLUES`."""

    def test_name_clues_loaded(self):
        """The phrases of TEXT1 are loaded with their labels"""
        self.assertEqual(propernouns.NAME_CLUES[u"اسمه"], u"Ma3rouf")
        self.assertEqual(propernouns.NAME_CLUES[u"رضي الله عنه"], u"Tardhia")
        self.assertEqual(propernouns.NAME_CLUES[u"نبي الله"], u"rasoul")
        self.assertEqual(set(propernouns.NAME_CLUES.values()),
                         {u"Ma3rouf", u"Tardhia", u"rasoul"})

    def test_name_clues_are_not_proper_nouns(self):
        """Clue words such as هو are not added to the proper nouns"""
        self.assertIn(u"هو", propernouns.NAME_CLUES)
        self.assertFalse(named.is_proper_noun(u"هو"))


if __name__ == '__main__':
    unittest.main()
