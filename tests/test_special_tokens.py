"""Special tokens kept whole by tokenize() and tokenize_with_location():
URLs, ASCII email addresses, @mentions and #hashtags."""
import re
import time
import unittest

import pyarabic.araby as araby


def tokenize(text, **options):
    """tokenize() with special tokens kept whole"""
    options.setdefault("preserve_special_tokens", True)
    return araby.tokenize(text, **options)


def is_fast(function, text, seconds=5):
    """True if function(text) takes less than the given seconds"""
    start = time.perf_counter()
    function(text)
    return time.perf_counter() - start < seconds


class TokenizeUrlTestCase(unittest.TestCase):

    def test_url_is_one_token(self):
        for url in ["https://example.com/ar/news?id=5",
                    "http://example.com",
                    "www.aljazeera.net",
                    "https://ar.wikipedia.org/wiki/مصر",
                    "https://example.com/a?q=مصر&x=1",
                    "https://x.com/page#top",
                    "https://example.com/path#",
                    "https://example.com/path&"]:
            with self.subTest(url=url):
                self.assertEqual(tokenize("زرت %s اليوم" % url), ["زرت", url, "اليوم"])

    def test_url_parentheses(self):
        # kept in pairs, with one level of nesting
        for url in ["https://en.wikipedia.org/wiki/Foo_(bar)",
                    "https://example.com/path_(test)",
                    "https://example.com/a_(b_(c))"]:
            with self.subTest(url=url):
                self.assertEqual(tokenize("(%s)" % url), ["(", url, ")"])
        self.assertEqual(tokenize("https://example.com/a)b("),
                         ["https://example.com/a", ")", "b", "("])

    def test_url_end_punctuation(self):
        # trailing punctuation is treated as sentence punctuation
        for text, tokens in [("زوروا https://example.com.", ["زوروا", "https://example.com", "."]),
                             ("https://example.com/path?", ["https://example.com/path", "?"]),
                             ("https://example.com/path!", ["https://example.com/path", "!"]),
                             ("(انظر https://example.com/a) وكذلك www.aljazeera.net، ثم",
                              ["(", "انظر", "https://example.com/a", ")", "وكذلك",
                               "www.aljazeera.net", "،", "ثم"])]:
            with self.subTest(text=text):
                self.assertEqual(tokenize(text), tokens)

    def test_url_end_characters(self):
        # characters that cannot be in a URL end it, even without a space
        for text, tokens in [("<https://example.com>", ["<", "https://example.com", ">"]),
                             ("«https://example.com»", ["«", "https://example.com", "»"]),
                             ("https://example.com،وزرت", ["https://example.com", "،", "وزرت"]),
                             ("https://example.com؟", ["https://example.com", "؟"]),
                             ("https://example.com…", ["https://example.com", "…"]),
                             ("https://example.com),وكذلك", ["https://example.com", "),", "وكذلك"])]:
            with self.subTest(text=text):
                self.assertEqual(tokenize(text), tokens)

    def test_url_start(self):
        # not inside an ASCII word, but an attached Arabic word stays apart
        for text, tokens in [("abcwww.example.com", ["abcwww", ".", "example", ".", "com"]),
                             ("abchttps://example.com", ["abchttps", "://", "example", ".", "com"]),
                             ("a_www.example.com", ["a_www", ".", "example", ".", "com"]),
                             ("a_https://x.com", ["a_https", "://", "x", ".", "com"]),
                             ("زرتhttps://x.com", ["زرت", "https://x.com"])]:
            with self.subTest(text=text):
                self.assertEqual(tokenize(text), tokens)

    def test_not_a_url(self):
        for text in ["https://", "www.", "https:// example"]:
            with self.subTest(text=text):
                self.assertIsNone(re.search(araby.URL_PATTERN, text))

    def test_no_url_after_at(self):
        # after an @, a URL would be the domain of an email or the name of a mention
        for text in ["@https://x.com", "@www.x.com"]:
            with self.subTest(text=text):
                self.assertIsNone(re.search(araby.URL_PATTERN, text))

    def test_url_combining_marks(self):
        # harakat and the superscript alef stay in a URL; a Quranic sign ends it,
        # as it ends a word
        self.assertEqual(tokenize("https://x.com/الصَّلوٰة"), ["https://x.com/الصَّلوٰة"])
        self.assertEqual(tokenize("https://x.com/قال\u06d6"), ["https://x.com/قال", "\u06d6"])
        self.assertEqual(tokenize("قال\u06d6"), ["قال", "\u06d6"])

    def test_url_ambiguity(self):
        # URLs may contain Arabic letters, so an Arabic word attached after a URL
        # is taken into it
        self.assertEqual(tokenize("https://example.comوزرت"), ["https://example.comوزرت"])

    def test_url_regex_limit_nesting_depth(self):
        # a limit of the regex, not a design choice: one level of nesting only
        self.assertEqual(tokenize("https://example.com/a_(b_(c_(d)))"),
                         ["https://example.com/a_", "(", "b_", "(", "c_", "(", "d", ")))"])

    def test_preserve_special_tokens_false(self):
        self.assertEqual(araby.tokenize("زرت https://example.com/ar.", preserve_special_tokens=False),
                         ["زرت", "https", "://", "example", ".", "com", "/", "ar", "."])

    def test_conditions_and_morphs(self):
        # the URL reaches the conditions as one token
        self.assertEqual(tokenize("زُرْتُ https://example.com اليومَ",
                                  conditions=lambda tok: not tok.startswith("http"),
                                  morphs=araby.strip_tashkeel),
                         ["زرت", "اليوم"])

    def test_long_input_is_fast(self):
        for text in ["https://" + "." * 100000,
                     "https://a" + "(" * 100000,
                     "https://a" + "(a" * 50000]:
            with self.subTest(text=text[:12]):
                self.assertTrue(is_fast(tokenize, text))

class TokenizeEmailTestCase(unittest.TestCase):

    def test_email_is_one_token(self):
        for text, tokens in [
                ("info@example.com", ["info@example.com"]),
                ("علي info@example.com", ["علي", "info@example.com"]),
                ("Email me at user@example.com.", ["Email", "me", "at", "user@example.com", "."]),
                ("راسلني: a.b+news@mail.example.co.uk.",
                 ["راسلني", ":", "a.b+news@mail.example.co.uk", "."]),
                ("first_last@example.com", ["first_last@example.com"]),
                ("o'brien@example.com", ["o'brien@example.com"]),
                ("a/b=c@example.com", ["a/b=c@example.com"])]:
            with self.subTest(text=text):
                self.assertEqual(tokenize(text), tokens)

    def test_quotes_around_email(self):
        self.assertEqual(tokenize("راسلني على 'info@example.com'"),
                         ["راسلني", "على", "'", "info@example.com", "'"])
        self.assertEqual(tokenize('كتب "info@example.com"'),
                         ["كتب", '"', "info@example.com", '"'])

    def test_arabic_word_attached_to_email(self):
        # an Arabic word attached before or after an email is split off as its
        # own token
        self.assertEqual(tokenize("عليinfo@example.com"), ["علي", "info@example.com"])
        self.assertEqual(tokenize("user@example.comكلمة"), ["user@example.com", "كلمة"])

    def test_not_an_email(self):
        for text in ["ali@mail",                # no dot after the @
                     ".info@example.com",       # leading dot
                     "last.@example.com",       # trailing dot
                     "info..test@example.com",  # double dot
                     "user@-example.com",       # label starts with a hyphen
                     "user@example-.com",       # label ends with a hyphen
                     "علي@x.com",               # not ASCII
                     "user@مثال.com"]:          # not ASCII
            with self.subTest(text=text):
                self.assertIsNone(re.search(araby.EMAIL_PATTERN, text))

    def test_email_length_limits(self):
        # at most 64 characters before the @, and 63 per domain label;
        # an overlong address is not recognized, not even in part
        self.assertIsNotNone(re.fullmatch(araby.EMAIL_PATTERN, "a" * 64 + "@x.com"))
        self.assertIsNone(re.search(araby.EMAIL_PATTERN, "a" * 65 + "@x.com"))
        self.assertIsNotNone(re.fullmatch(araby.EMAIL_PATTERN, "a@" + "b" * 63 + ".com"))
        self.assertIsNone(re.search(araby.EMAIL_PATTERN, "a@" + "b" * 64 + ".com"))

    def test_long_input_is_fast(self):
        for text in ["a." * 50000,
                     "a" * 100000 + "@x.com",
                     "a" + ".a" * 50000 + "@x.com",
                     "a'" * 50000 + "@x.com",
                     "a@" + "b." * 50000]:
            with self.subTest(text=text[:12]):
                self.assertTrue(is_fast(tokenize, text))

class TokenizeMentionTestCase(unittest.TestCase):

    def test_mention_is_one_token(self):
        self.assertEqual(tokenize("شكرا @ahmad_1، على المساعدة"),
                         ["شكرا", "@ahmad_1", "،", "على", "المساعدة"])
        self.assertEqual(tokenize("تابعني @username."), ["تابعني", "@username", "."])

    def test_mention_with_harakat(self):
        self.assertEqual(tokenize("شكرا @مُحَمَّد"), ["شكرا", "@مُحَمَّد"])

    def test_mention_after_arabic_letter(self):
        self.assertEqual(tokenize("و@sara"), ["و", "@sara"])

    def test_not_a_mention(self):
        self.assertEqual(tokenize("ali@mail"), ["ali", "@", "mail"])

    def test_mention_combining_marks(self):
        # a Quranic sign ends a mention, as it ends a word; alef wasla is a letter
        self.assertEqual(tokenize("@قال\u06d6"), ["@قال", "\u06d6"])
        self.assertEqual(tokenize("@وَٱللَّهُ"), ["@وَٱللَّهُ"])

    def test_mention_known_limit(self):
        # "علي@x.com" is not an ASCII email address, so "@x" is taken as a mention
        self.assertEqual(tokenize("علي@x.com"), ["علي", "@x", ".", "com"])

    def test_long_input_is_fast(self):
        self.assertTrue(is_fast(tokenize, "@" + "\u064f" * 100000))

class TokenizeHashtagTestCase(unittest.TestCase):

    def test_hashtag_is_one_token(self):
        for tag in ["#السلام_عليكم", "#كأس_العالم_2022", "#عام_٢٠٢٢",
                    "#مصرُ_أُمُّ_الدنيا", "#a1"]:
            with self.subTest(tag=tag):
                self.assertEqual(tokenize("مبروك %s للجميع" % tag), ["مبروك", tag, "للجميع"])

    def test_hashtag_after_arabic_letters(self):
        for text, tokens in [("و#وسم", ["و", "#وسم"]),
                             ("بال#لغة", ["بال", "#لغة"])]:
            with self.subTest(text=text):
                self.assertEqual(tokenize(text), tokens)

    def test_hashtag_combining_marks(self):
        # the superscript alef stays in a hashtag; a Quranic sign ends it, as it
        # ends a word
        self.assertEqual(tokenize("#الصلوٰة"), ["#الصلوٰة"])
        self.assertEqual(tokenize("#قُلْ\u06da"), ["#قُلْ", "\u06da"])

    def test_not_a_hashtag(self):
        for text, tokens in [("C#", ["C", "#"]),
                             ("a#b", ["a", "#", "b"]),
                             ("&#1234;", ["&#", "1234", ";"]),
                             ("##python", ["##", "python"]),
                             ("a@b.com#وسم", ["a@b.com", "#", "وسم"])]:
            with self.subTest(text=text):
                self.assertEqual(tokenize(text), tokens)

    def test_hashtag_needs_a_letter(self):
        for text, tokens in [("رقم #1", ["رقم", "#", "1"]),
                             ("#123", ["#", "123"]),
                             ("#2022", ["#", "2022"]),
                             ("#٢٠٢٢", ["#", "٢٠٢٢"]),
                             ("#_", ["#", "_"])]:
            with self.subTest(text=text):
                self.assertEqual(tokenize(text), tokens)

    def test_mixed_special_tokens(self):
        for text, tokens in [("https://x.com، a@b.com #وسم @ali",
                              ["https://x.com", "،", "a@b.com", "#وسم", "@ali"]),
                             ("(https://x.com)@ali", ["(", "https://x.com", ")", "@ali"]),
                             # , @ # and Arabic letters are all valid in a URL
                             ("https://x.com,a@b.com#وسم", ["https://x.com,a@b.com#وسم"])]:
            with self.subTest(text=text):
                self.assertEqual(tokenize(text), tokens)

    def test_samples(self):
        for text, tokens in [
                ("Visit https://example.com.", ["Visit", "https://example.com", "."]),
                ("Email me at user@example.com!", ["Email", "me", "at", "user@example.com", "!"]),
                ("تابعني @username", ["تابعني", "@username"]),
                ("استخدم #تعلم_البرمجة", ["استخدم", "#تعلم_البرمجة"]),
                ("زوروا www.example.com،", ["زوروا", "www.example.com", "،"]),
                ("test@example.com and https://example.com",
                 ["test@example.com", "and", "https://example.com"]),
                ("رابط الموقع https://example.com/مرحبا",
                 ["رابط", "الموقع", "https://example.com/مرحبا"])]:
            with self.subTest(text=text):
                self.assertEqual(tokenize(text), tokens)

    def test_long_input_is_fast(self):
        self.assertTrue(is_fast(tokenize, "#" + "1" * 100000))

if __name__ == "__main__":
    unittest.main()
