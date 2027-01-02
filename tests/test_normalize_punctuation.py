"""normalize_punctuation(): the Latin marks , ; ? after Arabic text are
replaced with the Arabic marks ، ؛ ؟"""
import time
import unittest

from pyarabic.normalize import normalize_punctuation


def is_fast(function, text, seconds=5):
    """True if function(text) takes less than the given seconds"""
    start = time.perf_counter()
    function(text)
    return time.perf_counter() - start < seconds


class NormalizePunctuationTestCase(unittest.TestCase):

    def check(self, cases):
        for text, expected in cases:
            with self.subTest(text=text):
                self.assertEqual(normalize_punctuation(text), expected)

    def test_after_arabic_letter(self):
        self.check([("ماذا?", "ماذا؟"),
                    ("نعم, لا; ربما", "نعم، لا؛ ربما"),
                    ("نعم,لا", "نعم،لا"),
                    ("مرحبا, Hello", "مرحبا، Hello")])

    def test_after_harakat_and_tatweel(self):
        self.check([("كَتَبَ, وقرأ", "كَتَبَ، وقرأ"),
                    ("جدًّا?", "جدًّا؟"),
                    ("جميـــل,", "جميـــل،"),
                    # a Quranic mark, as a haraka, goes with its letter
                    ("قال\u06d6,", "قال\u06d6،")])

    def test_other_arabic_script_letters(self):
        # Persian, Pashto and Uyghur letters and presentation forms are
        # letters of the Arabic script
        self.check([("چرا?", "چرا؟"),
                    ("فارسی,", "فارسی،"),
                    ("پښتو,", "پښتو،"),
                    ("ئۇيغۇرچە,", "ئۇيغۇرچە،"),
                    ("ﻻ,", "ﻻ،")])

    def test_spaces_are_kept(self):
        # a space before the mark is skipped, and kept
        self.check([("هل أنت بخير ?", "هل أنت بخير ؟"),
                    ("نعم , لا", "نعم ، لا"),
                    ("هل أنت بخير\n?", "هل أنت بخير\n؟"),
                    # the right-to-left mark is skipped too
                    ("نعم\u200f,", "نعم\u200f،")])

    def test_after_closing_bracket_or_quote(self):
        self.check([("«نعم», قال", "«نعم»، قال"),
                    ("(حقا)?", "(حقا)؟"),
                    ('قال "نعم"; ثم', 'قال "نعم"؛ ثم'),
                    ("هل قرأت «الأيام», لطه حسين?", "هل قرأت «الأيام»، لطه حسين؟")])

    def test_run_of_marks(self):
        self.check([("ماذا??", "ماذا؟؟"),
                    ("حقا?!", "حقا؟!"),
                    ("حقا!?", "حقا!؟"),
                    ("ماذا...?", "ماذا...؟")])

    def test_latin_text_is_kept(self):
        self.check([("Hello, world?", "Hello, world?"),
                    ("قال: Hello, world; bye?", "قال: Hello, world; bye?"),
                    ('"Hello", قال', '"Hello", قال'),
                    # a mark after a Latin word in brackets is kept
                    ("الذكاء الاصطناعي (AI), وهو", "الذكاء الاصطناعي (AI), وهو"),
                    # a haraka after a Latin letter goes with it
                    ("a\u064e,", "a\u064e,")])

    def test_numbers_are_kept(self):
        self.check([("1,000", "1,000"),
                    ("3,5", "3,5"),
                    ("١,٠٠٠", "١,٠٠٠"),
                    ("٣,٥", "٣,٥"),
                    ("العدد 1,000 كبير", "العدد 1,000 كبير"),
                    ("في ١٢,٥ دقيقة", "في ١٢,٥ دقيقة"),
                    ("العدد١,٢", "العدد١,٢"),
                    # a mark after a digit is kept, as it may be in a number
                    ("عددهم ٣, وأسماؤهم", "عددهم ٣, وأسماؤهم"),
                    ("1,000,000", "1,000,000"),
                    ("١٢٣,٤٥٦", "١٢٣,٤٥٦"),
                    ("العدد 3.14, ثم", "العدد 3.14, ثم"),
                    # ? and ; after a digit are kept too
                    ("كم عمرك? ٣?", "كم عمرك؟ ٣?"),
                    ("كم عمرك ٣;", "كم عمرك ٣;")])

    def test_symbols_and_entities_are_kept(self):
        self.check([("نعم &amp; لا", "نعم &amp; لا"),
                    ("الرمز &#1604; هنا", "الرمز &#1604; هنا"),
                    ("النسبة ٥٠٪, تقريبا", "النسبة ٥٠٪, تقريبا"),
                    ("جميل 😀, شكرا", "جميل 😀, شكرا"),
                    ("النسبة 50%, ثم", "النسبة 50%, ثم"),
                    ("السعر 50$, تقريبا", "السعر 50$, تقريبا")])

    def test_urls_and_emails_are_kept(self):
        self.check([("زر https://x.com/?a=1,2 الآن", "زر https://x.com/?a=1,2 الآن"),
                    ("زوروا https://ar.wikipedia.org/wiki/مصر?a=1;b=2",
                     "زوروا https://ar.wikipedia.org/wiki/مصر?a=1;b=2"),
                    ("زوروا www.example.com/بحث?q=مصر",
                     "زوروا www.example.com/بحث?q=مصر"),
                    # a mark right after a URL or an email address is kept
                    ("زوروا https://ar.wikipedia.org/wiki/مصر, ثم",
                     "زوروا https://ar.wikipedia.org/wiki/مصر, ثم"),
                    ("راسلوا ali@example.com, شكرا", "راسلوا ali@example.com, شكرا"),
                    ("راجع https://example.com?", "راجع https://example.com?"),
                    ("راجع https://example.com/?q=test?", "راجع https://example.com/?q=test?"),
                    ("راسل me@example.com?", "راسل me@example.com?"),
                    ("زوروا https://example.com/مصر\u200f?", "زوروا https://example.com/مصر\u200f?"),
                    # the text after it is checked as usual
                    ("زوروا https://x.com ثم اكتبوا لنا, شكرا",
                     "زوروا https://x.com ثم اكتبوا لنا، شكرا")])

    def test_mentions_and_hashtags(self):
        # they are checked by their last letter, as words
        self.check([("شكرا @سارة, وصلت", "شكرا @سارة، وصلت"),
                    ("أخبار #مصر?", "أخبار #مصر؟"),
                    ("@ali, مرحبا", "@ali, مرحبا")])

    def test_start_of_text(self):
        self.check([(",نعم", ",نعم"),
                    ("? نعم", "? نعم")])

    def test_other_marks_are_kept(self):
        self.check([("نعم. لا! ربما: حقا", "نعم. لا! ربما: حقا"),
                    ("نعم، لا؛ ربما؟", "نعم، لا؛ ربما؟"),
                    ("النسبة 50% و١٢٫٥ و1٬000", "النسبة 50% و١٢٫٥ و1٬000")])

    def test_empty_text(self):
        self.assertEqual(normalize_punctuation(""), "")
        self.assertIsNone(normalize_punctuation(None))

    def test_mark_with_no_word_of_its_own(self):
        # it follows the last word before it, across the end of a sentence
        self.check([("مرحبا! ?", "مرحبا! ؟"),
                    ("مرحبا.\n?", "مرحبا.\n؟"),
                    ("Hello! ?", "Hello! ?")])

    def test_latin_word_at_end_of_arabic_sentence(self):
        # the mark follows the Latin word before it
        self.check([("هل تعرف ChatGPT?", "هل تعرف ChatGPT?"),
                    ("ما رأيك في «Python»?", "ما رأيك في «Python»?"),
                    ("Hello, هل أنت بخير?", "Hello, هل أنت بخير؟")])

    def test_idempotent(self):
        text = "هل قرأت «الأيام», لطه حسين? نعم; Hello, world 1,000"
        once = normalize_punctuation(text)
        self.assertEqual(normalize_punctuation(once), once)

    def test_long_input_is_fast(self):
        for text in [". " * 100000 + ",",
                     "ب" * 100000 + "?" * 100000,
                     "https://x.com/" + "a," * 100000]:
            with self.subTest(length=len(text)):
                self.assertTrue(is_fast(normalize_punctuation, text))


class NormalizePunctuationToLatinTestCase(unittest.TestCase):

    def test_to_latin(self):
        for text, expected in [("هل قرأت «الأيام»، لطه حسين؟", "هل قرأت «الأيام», لطه حسين?"),
                               ("نعم، لا؛ ربما؟", "نعم, لا; ربما?"),
                               # wherever they are
                               ("Hello، world؟", "Hello, world?"),
                               ("١،٢", "١,٢"),
                               # the other marks and the number separators are kept
                               ("نعم. لا! ١٢٫٥ و١٬٠٠٠ و٥٠٪", "نعم. لا! ١٢٫٥ و١٬٠٠٠ و٥٠٪"),
                               ("Hello, world?", "Hello, world?"),
                               # in Arabic text too: the text around them is not looked at
                               ("نعم؛ بالتأكيد.", "نعم; بالتأكيد.")]:
            with self.subTest(text=text):
                self.assertEqual(normalize_punctuation(text, to="latin"), expected)

    def test_round_trip(self):
        text = "هل قرأت «الأيام», لطه حسين? نعم; ماذا?!"
        self.assertEqual(normalize_punctuation(normalize_punctuation(text), to="latin"), text)

    def test_default_is_arabic(self):
        text = "ماذا, قلت?"
        self.assertEqual(normalize_punctuation(text, to="arabic"), normalize_punctuation(text))

    def test_empty_text(self):
        self.assertEqual(normalize_punctuation("", to="latin"), "")
        self.assertIsNone(normalize_punctuation(None, to="latin"))

    def test_unknown_direction(self):
        for to in ["english", "Latin", "", None]:
            with self.subTest(to=to):
                with self.assertRaises(ValueError):
                    normalize_punctuation("ماذا?", to=to)


if __name__ == "__main__":
    unittest.main()
