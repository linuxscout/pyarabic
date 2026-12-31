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


class DetectNamedTestCase(unittest.TestCase):
    """Tests for `named.detect_named`."""

    def test_nisba_after_a_name(self):
        """A word such as الشامي is part of the name before it"""
        words = [u"قال", u"خالد", u"بن", u"رافع", u"الشامي", u"ذلك"]
        self.assertEqual(named.detect_named(words), ["O", "NB", "NI", "NI", "NI", "O"])

    def test_nisba_without_a_name(self):
        """Without a name before it, the word is not tagged, as in detect_named_position()"""
        for words in ([u"جلس", u"على", u"الكرسي"], [u"الكرسي", u"جديد"]):
            self.assertEqual(named.detect_named(words), ["O"] * len(words))
            self.assertEqual(named.detect_named_position(words), [])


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


class PlaceNounsTestCase(unittest.TestCase):
    """Tests for `propernouns.PLACE_NOUNS` and `named.is_place_noun`."""

    def test_place_nouns_loaded(self):
        """The place names of TEXT2 are loaded"""
        self.assertGreater(len(propernouns.PLACE_NOUNS), 5000)

    def test_place_labels(self):
        """A place has one label per type, in the order TEXT2 gives them"""
        places = propernouns.PLACE_NOUNS
        self.assertEqual(places[u"الأردن"], (u"country",))
        self.assertEqual(places[u"الكويت"], (u"country", u"capital"))
        self.assertEqual(places[u"طرابلس"], (u"capital", u"region"))
        self.assertEqual(places[u"آسيا"], (u"continent",))
        self.assertEqual(places[u"يونيسيف"], (u"organization",))
        labels = set(label for labels in places.values() for label in labels)
        self.assertEqual(labels, {u"country", u"capital", u"city", u"region",
                                  u"sea", u"river", u"ocean", u"continent",
                                  u"organization"})

    def test_header_and_person_removed(self):
        """TEXT2 has no header line, and السيسي is a person, in TEXT"""
        self.assertNotIn(u"العلم", propernouns.PLACE_NOUNS)
        self.assertNotIn(u"السيسي", propernouns.PLACE_NOUNS)
        self.assertTrue(named.is_proper_noun(u"السيسي"))

    def test_places_are_not_proper_nouns(self):
        """Places are kept apart, so extract_named() does not change"""
        self.assertFalse(named.is_proper_noun(u"الأردن"))
        self.assertEqual(named.extract_named(u"سافر محمد إلى الأردن"),
                         [u"محمد"])

    def test_place_names_cleaned(self):
        """TEXT2 has one clean name per line: spaces instead of "-",
        no alternatives, no marks, and no name twice"""
        places = propernouns.PLACE_NOUNS
        self.assertEqual(places[u"الأبيض المتوسط"], (u"sea",))
        self.assertEqual(places[u"الدار البيضاء"], (u"city",))
        self.assertNotIn(u"الدار-البيضاء", places)
        self.assertEqual(places[u"المجر"], (u"country",))
        self.assertEqual(places[u"هنغاريا"], (u"country",))
        self.assertEqual(places[u"كوبنهاجن"], (u"capital",))
        self.assertEqual(places[u"لاو"], (u"city", u"country"))  # two lines merged
        self.assertEqual(places[u"زائير"], (u"country", u"city"))
        self.assertEqual(places[u"الكونغو الديمقراطية"], (u"country",))
        self.assertIn(u"يونسكو", places)
        self.assertIn(u"فرغانة", places)
        self.assertIn(u"قناة", places)
        for name in places:
            self.assertFalse(set(name) & set(u"-/?\u200e\u200f"), name)
            self.assertEqual(name, name.strip())
        lines = [line for line in propernouns.TEXT2.split(u"\n") if line.strip()]
        self.assertEqual(len(lines), len(places))

    def test_is_place_noun(self):
        """is_place_noun() finds place names only"""
        self.assertTrue(named.is_place_noun(u"الأردن"))
        self.assertTrue(named.is_place_noun(u"القاهرة"))
        self.assertFalse(named.is_place_noun(u"محمد"))
        self.assertFalse(named.is_place_noun(u"كتاب"))


if __name__ == '__main__':
    unittest.main()
