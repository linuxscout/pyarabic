"""strip_punctuation() in normalize: the punctuation marks of is_punctuation()
are removed, Arabic or Latin, but not the separators inside numbers, nor
symbols, harakat, tatweel or new lines."""
import sys
import time
import unicodedata
import unittest

import pyarabic.araby as araby
from pyarabic.normalize import (strip_punctuation, replace_urls, replace_emails,
                                replace_mentions, replace_hashtags)


def is_fast(function, text, seconds=5):
    """True if function(text) takes less than the given seconds"""
    start = time.perf_counter()
    function(text)
    return time.perf_counter() - start < seconds


class StripPunctuationTestCase(unittest.TestCase):

    def check(self, cases):
        for text, stripped in cases:
            with self.subTest(text=text):
                self.assertEqual(strip_punctuation(text), stripped)

    def test_arabic_marks(self):
        self.check([("مرحبا، كيف حالك؟", "مرحبا كيف حالك"),
                    ("أولا؛ ثانيا", "أولا ثانيا"),
                    ("قال: «مرحبا»", "قال مرحبا"),
                    ("﴿الحمد لله﴾", "الحمد لله"),
                    ("انتهى۔", "انتهى"),
                    ("نعم… ربما", "نعم ربما")])

    def test_latin_marks(self):
        self.check([("Hello, world! (yes)", "Hello world yes"),
                    ('He said "hi".', "He said hi"),
                    ("Wait... what?!", "Wait what"),
                    ("[a] {b} c; d", "a b c d")])

    def test_mark_between_words(self):
        # replaced with a space, so the words are not joined
        self.check([("قال:«مرحبا»", "قال مرحبا"),
                    ("القاهرة-الإسكندرية", "القاهرة الإسكندرية"),
                    ("و/أو", "و أو"),
                    ("مرحبا،كيف", "مرحبا كيف")])

    def test_latin_words(self):
        # apostrophes and hyphens inside words are marks too
        self.check([("don't", "don t"),
                    ("don't-stop", "don t stop"),
                    ("e-mail", "e mail"),
                    ("a_b", "a b")])

    def test_spaces(self):
        # no double space, and no space at the start or the end
        self.check([("قال : مرحبا .", "قال مرحبا"),
                    ("« مرحبا »", "مرحبا"),
                    ("مرحبا !  كيف", "مرحبا كيف"),
                    ("مرحبا\t،\tكيف", "مرحبا\tكيف"),
                    (":مرحبا:", "مرحبا"),
                    ("مرحبا،،", "مرحبا"),
                    ("قال:  «مرحبا»", "قال مرحبا"),
                    # spaces away from marks are kept, at the start too
                    ("  مرحبا!!!  ", "  مرحبا"),
                    ("مرحبا - - كيف", "مرحبا كيف")])

    def test_other_spaces_kept(self):
        # spaces away from marks are not changed
        for text in ["مرحبا  كيف", " مرحبا ", "مرحبا\tكيف", "  "]:
            with self.subTest(text=text):
                self.assertEqual(strip_punctuation(text), text)

    def test_new_lines(self):
        self.check([("مرحبا،\nكيف حالك؟\n", "مرحبا\nكيف حالك\n"),
                    ("- أول\n- ثاني", "أول\nثاني"),
                    ("مرحبا .\r\nكيف", "مرحبا\r\nكيف"),
                    ("أ،\n\nب", "أ\n\nب"),
                    ("...\n", "\n")])

    def test_number_separators(self):
        # a separator between two digits is kept, so numbers do not change
        for number in ["١٢٫٥", "١٬٠٠٠", "3.14", "1,000", "12,500.75", "۱۲٫۵",
                       "1٫5", "12:30", "١٢/٥/٢٠٢٦", "3/4", "2:255"]:
            with self.subTest(number=number):
                self.assertEqual(strip_punctuation("العدد %s." % number),
                                 "العدد %s" % number)

    def test_separator_not_between_digits(self):
        self.check([("3.14.", "3.14"),
                    ("1, 2, 3", "1 2 3"),
                    ("(3.14)", "3.14"),
                    ("1..2", "1 2"),
                    ("12.", "12"),
                    (".12", "12"),
                    ("12..", "12"),
                    # a hyphen is not a separator
                    ("2026-12-28", "2026 12 28"),
                    ("السعر:12,500.75ريال", "السعر 12,500.75ريال"),
                    ("العدد ٣، والثاني ٤.", "العدد ٣ والثاني ٤"),
                    # digits of other systems, as in tokenize()
                    ("१२.५", "१२ ५")])

    def test_percent_after_number(self):
        # a percent sign right after a digit is part of the number
        self.check([("خصم ٥٠٪!", "خصم ٥٠٪"),
                    ("50% off.", "50% off"),
                    ("نسبة ٣٫٥٪، ثم", "نسبة ٣٫٥٪ ثم"),
                    ("۲۵٪", "۲۵٪"),
                    ("نسبة ٥‰ و٣؉", "نسبة ٥‰ و٣؉"),
                    # not after a digit
                    ("نسبة ٥٠ ٪", "نسبة ٥٠"),
                    ("٪ وحدها", "وحدها"),
                    ("%50", "50"),
                    ("a%b", "a b")])

    def test_minus_before_number(self):
        # a hyphen-minus before a digit, at the start of a word, is a minus sign
        self.check([("الحرارة -5.", "الحرارة -5"),
                    ("-3.5", "-3.5"),
                    ("(-١٢٫٥)", "-١٢٫٥"),
                    ("بين -5 و -3", "بين -5 و -3"),
                    ("مُدَرِّس -5", "مُدَرِّس -5"),
                    ("كِتَابٌ -٣", "كِتَابٌ -٣"),
                    # not after a letter or a digit, with or without harakat
                    ("1-5", "1 5"),
                    ("2026-12-28", "2026 12 28"),
                    ("ص-5", "ص 5"),
                    ("مُدَرِّس-5", "مُدَرِّس 5"),
                    ("مَ-5", "مَ 5"),
                    ("كِتَابٌ-٣", "كِتَابٌ ٣"),
                    ("مُدَرِّسٌ-5", "مُدَرِّسٌ 5"),
                    ("عَدَدْ-٧", "عَدَدْ ٧"),
                    ("- 5", "5")])

    def test_symbols_kept(self):
        for text in ["$5 + 3 = 8 < 9 > 1", "^ ` | ~", "★ ✓ ©", "۞ ۩"]:
            with self.subTest(text=text):
                self.assertEqual(strip_punctuation(text), text)

    def test_harakat_kept(self):
        self.check([("قَالَ: «مَرْحَبًا»", "قَالَ مَرْحَبًا"),
                    ("مُحَمَّدٌ، وَعَلِيٌّ.", "مُحَمَّدٌ وَعَلِيٌّ"),
                    ("ٱلْحَمْدُ ۚ لِلَّهِ", "ٱلْحَمْدُ ۚ لِلَّهِ")])

    def test_tatweel_kept(self):
        self.check([("مرحبـــا!", "مرحبـــا"),
                    ("ـ،ـ", "ـ ـ")])

    def test_urls_emails_mentions_hashtags(self):
        # they lose their marks too
        self.check([("زوروا https://example.com/a?b=1 اليوم", "زوروا https example com a b=1 اليوم"),
                    ("راسلني على ali@example.com", "راسلني على ali example com"),
                    ("شكرا @سارة و#مصر", "شكرا سارة و مصر")])

    def test_replace_first(self):
        # replace them first to keep them; the placeholders lose their underscores
        text = "راسلوا @سارة على sara@example.com أو زوروا https://example.com. #مصر"
        text = replace_hashtags(replace_mentions(replace_emails(replace_urls(text))))
        self.assertEqual(strip_punctuation(text), "راسلوا MENTION على EMAIL أو زوروا URL HASHTAG")

    def test_empty_and_unchanged(self):
        for text in ["", "مرحبا بكم", "العدد ١٢٫٥", "line one\nline two"]:
            with self.subTest(text=text):
                self.assertEqual(strip_punctuation(text), text)

    def test_only_marks(self):
        self.check([("!!!", ""),
                    ("« »", ""),
                    ("؟", "")])

    def test_same_marks_as_is_punctuation(self):
        # a punctuation mark of is_punctuation() is removed; a symbol or a
        # combining mark, such as a haraka, is kept
        wrong = []
        for code in range(sys.maxunicode + 1):
            char = chr(code)
            if unicodedata.category(char)[0] not in "PSM":
                continue
            expected = "a b" if araby.is_punctuation(char) else "a%sb" % char
            if strip_punctuation("a%sb" % char) != expected:
                wrong.append("U+%04X" % code)
        self.assertEqual(wrong, [])

    def test_long_text_is_fast(self):
        self.assertTrue(is_fast(strip_punctuation, "قال: «مرحبا»، " * 20000))
        self.assertTrue(is_fast(strip_punctuation, " " * 100000 + "!"))
        self.assertTrue(is_fast(strip_punctuation, "!" * 100000))


if __name__ == "__main__":
    unittest.main()
