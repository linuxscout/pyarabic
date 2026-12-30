"""Special tokens kept whole by tokenize() and tokenize_with_location():
URLs, ASCII email addresses, @mentions, #hashtags and numeric expressions."""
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

def locate(text, **options):
    """tokenize_with_location() with special tokens kept whole"""
    options.setdefault("preserve_special_tokens", True)
    return araby.tokenize_with_location(text, **options)


def words(tokens):
    """The tokens of tokenize() without its punctuation tokens"""
    return [tok for tok in tokens if not araby.TOKEN_PATTERN.fullmatch(tok)]


class TokenizeWithLocationTestCase(unittest.TestCase):

    def test_special_tokens_with_location(self):
        text = "زرت https://example.com وراسلني a.b@x.org"
        self.assertEqual(locate(text), [
            {"token": "زرت", "start": 0, "end": 3},
            {"token": "https://example.com", "start": 4, "end": 23},
            {"token": "وراسلني", "start": 24, "end": 31},
            {"token": "a.b@x.org", "start": 32, "end": 41}])

    def test_mixed_text(self):
        text = "شكرا @ahmad_1، و#وسم في (https://x.com/a). راسلني a.b@x.org!"
        self.assertEqual([tok["token"] for tok in locate(text)],
                         ["شكرا", "@ahmad_1", "و", "#وسم", "في", "https://x.com/a",
                          "راسلني", "a.b@x.org"])

    def test_word_attached_before_url(self):
        self.assertEqual([tok["token"] for tok in locate("زرتhttps://x.com")],
                         ["زرت", "https://x.com"])

    def test_preserve_special_tokens_false(self):
        self.assertEqual([tok["token"] for tok in
                          locate("زرت https://example.com", preserve_special_tokens=False)],
                         ["زرت", "https", "example", "com"])

    def test_empty_and_punctuation_only(self):
        for text, tokens in [("", []), ("...", ["..."]), ("؟!،", ["؟!،"])]:
            with self.subTest(text=text):
                self.assertEqual(tokenize(text), tokens)
                self.assertEqual(locate(text), [])

    def test_adjacent_special_tokens(self):
        for text, tokens in [("https://a.com https://b.com", ["https://a.com", "https://b.com"]),
                             ("@a @b #ج #د", ["@a", "@b", "#ج", "#د"]),
                             ("a@x.com,b@y.com", ["a@x.com", ",", "b@y.com"]),
                             ("#وسم#آخر", ["#وسم", "#آخر"])]:
            with self.subTest(text=text):
                self.assertEqual(tokenize(text), tokens)
                self.assertEqual([tok["token"] for tok in locate(text)], words(tokens))

    def test_same_words_as_tokenize(self):
        # tokenize() also keeps punctuation tokens, tokenize_with_location()
        # drops them; the spans are in order, do not overlap and match the text
        for text in ["Hello world",
                     "العربية لغة جميلة.",
                     "حدثنا ابن أبي عامر، قال: رايت مناما",
                     "مُحَمَّدٌ رَسُولُ اللَّهِ",
                     "ا\u0653دم، ا\u0654مل",
                     "it's don't",
                     "tab\there\nnew  line",
                     "زوروا https://example.com/ar",
                     "زرت https://example.com.",
                     "https://example.com/Foo_(bar)",
                     "info@example.com.",
                     "عليinfo@example.com",
                     "@ahmad #اللغة",
                     "شكرا @ahmad_1، و#وسم في (https://x.com/a). راسلني a.b@x.org!",
                     "زرتhttps://x.com عليinfo@example.com",
                     "C# a#b &#1234; #1 ##python بال#لغة",
                     "12,500.75ريال و١٢٫٥ وَ١٢٫٥ ١٢٫٥َكلمة 3.14. 1..2 ٣٬٠٠٠ (12,500) १२.५",
                     "الموعد 12:30 يوم ١٢/٥/٢٠٢٦ [2:255] السعر:12,500.75",
                     "1//2 12:30م 2026-12-28 ...12,500 https://x.com/a?t=12:30&d=1/2",
                     "abc1/2 1/2abc ١2/٣ 1.5.२ १२.5/3 السعر:1/2",
                     "#قُلْ\u06da @قال\u06d6 https://x.com/قال\u06d6",
                     "a@x.com,b@y.com",
                     "...",
                     ""]:
            for preserve in (True, False):
                with self.subTest(text=text, preserve_special_tokens=preserve):
                    located = locate(text, preserve_special_tokens=preserve)
                    self.assertEqual(words(tokenize(text, preserve_special_tokens=preserve)),
                                     [tok["token"] for tok in located])
                    previous_end = 0
                    for tok in located:
                        self.assertLessEqual(previous_end, tok["start"])
                        self.assertLess(tok["start"], tok["end"])
                        self.assertLessEqual(tok["end"], len(text))
                        self.assertEqual(text[tok["start"]:tok["end"]], tok["token"])
                        previous_end = tok["end"]

class TokenizeNumberTestCase(unittest.TestCase):

    def test_number_is_one_token(self):
        for number in ["12,500.75", "1,000,000", "0.5", "12,50,000", "1,2,3", "3.14.15",
                       "١٢٫٥", "٣٬٠٠٠", "١٢٬٥٠٠٫٧٥", "۱۲٫۵", "1٫٥"]:
            with self.subTest(number=number):
                self.assertEqual(tokenize("السعر %s ريال" % number), ["السعر", number, "ريال"])

    def test_number_end_punctuation(self):
        # a separator needs a digit on both sides
        for text, tokens in [("pi 3.14.", ["pi", "3.14", "."]),
                             ("رقم 5.", ["رقم", "5", "."]),
                             ("3,", ["3", ","]),
                             ("سعره ١٢٫٥، ثم", ["سعره", "١٢٫٥", "،", "ثم"]),
                             ("(12,500)", ["(", "12,500", ")"]),
                             ("1,,2", ["1", ",,", "2"]),
                             ("1..2", ["1", "..", "2"])]:
            with self.subTest(text=text):
                self.assertEqual(tokenize(text), tokens)

    def test_number_with_attached_letters(self):
        # a number with a letter attached is left as it was, not cut short
        for text, tokens in [("v2.0", ["v2", ".", "0"]),
                             ("1.5k", ["1", ".", "5k"]),
                             ("a1,000", ["a1", ",", "000"]),
                             ("1,000a", ["1", ",", "000a"]),
                             ("و١٢٫٥", ["و١٢", "٫", "٥"]),
                             ("12,500ريال", ["12", ",", "500ريال"]),
                             ("12,500.75ريال", ["12", ",", "500", ".", "75ريال"])]:
            with self.subTest(text=text):
                self.assertEqual(tokenize(text), tokens)

    def test_number_with_attached_harakat_unchanged(self):
        # a haraka is not matched by \w, but it is part of the word attached
        for text, tokens in [("وَ١٢٫٥", ["وَ١٢", "٫", "٥"]),
                             ("١٢٫٥َكلمة", ["١٢", "٫", "٥َكلمة"])]:
            with self.subTest(text=text):
                self.assertEqual(tokenize(text), tokens)
                self.assertEqual(tokenize(text), tokenize(text, preserve_special_tokens=False))

    def test_number_without_separator_unchanged(self):
        for text in ["5", "2026", "٢٠٢٦", "و5", "mp3", "5k"]:
            with self.subTest(text=text):
                self.assertEqual(tokenize(text), [text])

    def test_other_digit_systems_unchanged(self):
        # only ASCII, Arabic-Indic and Persian digits
        for text, tokens in [("१२.५", ["१२", ".", "५"]),
                             ("１２.５", ["１２", ".", "５"])]:
            with self.subTest(text=text):
                self.assertEqual(tokenize(text), tokens)

    def test_not_part_of_a_number(self):
        # signs, percent signs, the hyphen and the Arabic comma
        for text, tokens in [("-5", ["-", "5"]),
                             ("+20", ["+", "20"]),
                             ("50%", ["50", "%"]),
                             ("٥٠٪", ["٥٠", "٪"]),
                             ("2026-12-28", ["2026", "-", "12", "-", "28"]),
                             ("١،٢،٣", ["١", "،", "٢", "،", "٣"])]:
            with self.subTest(text=text):
                self.assertEqual(tokenize(text), tokens)

    def test_number_next_to_other_digits(self):
        # a digit of any system counts at the boundaries, so no part of a
        # longer number is taken
        for text, tokens in [("1.5.२", ["1", ".", "5", ".", "२"]),
                             ("1,000.५", ["1", ",", "000", ".", "५"]),
                             ("२.1.5", ["२", ".", "1", ".", "5"])]:
            with self.subTest(text=text):
                self.assertEqual(tokenize(text), tokens)

    def test_number_start(self):
        # a number may follow a word and a separator, but does not start in the
        # middle of another number or after two separators in a row
        for text, tokens in [("انتهى.1,500 زائر", ["انتهى", ".", "1,500", "زائر"]),
                             ("1.5,000", ["1.5,000"]),
                             ("1..2,3", ["1", "..", "2", ",", "3"]),
                             ("1,,2.5", ["1", ",,", "2", ".", "5"]),
                             ("...12,500", ["...", "12", ",", "500"])]:
            with self.subTest(text=text):
                self.assertEqual(tokenize(text), tokens)

    def test_number_in_other_special_tokens(self):
        for text, tokens in [("https://x.com/1.5", ["https://x.com/1.5"]),
                             ("a1.5@x.com", ["a1.5@x.com"]),
                             ("#12,500", ["#", "12,500"])]:
            with self.subTest(text=text):
                self.assertEqual(tokenize(text), tokens)

    def test_number_with_location(self):
        self.assertEqual(locate("السعر 12,500.75 ريال"), [
            {"token": "السعر", "start": 0, "end": 5},
            {"token": "12,500.75", "start": 6, "end": 15},
            {"token": "ريال", "start": 16, "end": 20}])

    def test_long_input_is_fast(self):
        for text in ["1," * 50000,
                     "1" * 100000 + ".",
                     ".1" * 50000,
                     "1,1" * 33333 + "a",
                     "1,1" * 33333 + "\u064e"]:
            with self.subTest(text=text[:12]):
                self.assertTrue(is_fast(tokenize, text))

class TokenizeNumericExpressionTestCase(unittest.TestCase):
    """Dates, times, fractions, ratios and references: digits joined by : or /"""

    def test_expression_is_one_token(self):
        for expression in ["12:30", "9:05", "12:30:45", "١٢:٣٠", "12/5/2026", "١٢/٥/٢٠٢٦",
                           "2026/12/28", "5/6", "٣/٤", "2:255", "3:1"]:
            with self.subTest(expression=expression):
                self.assertEqual(tokenize("قبل %s بعد" % expression), ["قبل", expression, "بعد"])

    def test_expression_end_punctuation(self):
        for text, tokens in [("[2:255]", ["[", "2:255", "]"]),
                             ("الساعة 12:30.", ["الساعة", "12:30", "."]),
                             ("12:30:", ["12:30", ":"]),
                             ("1/2/", ["1/2", "/"]),
                             ("12:", ["12", ":"]),
                             (":30", [":", "30"])]:
            with self.subTest(text=text):
                self.assertEqual(tokenize(text), tokens)

    def test_malformed_separators(self):
        # a separator needs a digit on both sides
        for text, tokens in [("1//2", ["1", "//", "2"]),
                             ("12::30", ["12", "::", "30"]),
                             ("1/:2", ["1", "/:", "2"]),
                             ("1:/2", ["1", ":/", "2"]),
                             ("12 : 30", ["12", ":", "30"]),
                             ("12/ 5", ["12", "/", "5"]),
                             ("1//2/3", ["1", "//", "2", "/", "3"]),
                             ("12:30//5", ["12:30", "//", "5"])]:
            with self.subTest(text=text):
                self.assertEqual(tokenize(text), tokens)

    def test_no_start_after_two_separators_or_inside_a_number(self):
        # every pair of separators, and every separator after a digit
        separators = [".", ",", ":", "/", "\u066b", "\u066c"]
        for first in separators:
            for second in separators:
                text = first + second + "2/3"
                with self.subTest(text=text):
                    self.assertEqual(tokenize(text), [first + second, "2", "/", "3"])
            text = "a1" + first + "2/3"
            with self.subTest(text=text):
                self.assertEqual(tokenize(text), ["a1", first, "2", "/", "3"])

    def test_mixed_separators(self):
        # separators and digit systems may be mixed: the tokenizer does not
        # interpret the expression
        for expression in ["12:30/2026", "1,234/5", "١٢٫٥/٣", "12:30.5", "1/2,3", "١2/٣"]:
            with self.subTest(expression=expression):
                self.assertEqual(tokenize(expression), [expression])

    def test_expression_after_a_label(self):
        for text, tokens in [("السعر:12,500.75", ["السعر", ":", "12,500.75"]),
                             ("التاريخ:12/5/2026", ["التاريخ", ":", "12/5/2026"]),
                             ("الوقت:12:30", ["الوقت", ":", "12:30"]),
                             ("السعر:1/2", ["السعر", ":", "1/2"]),
                             ("x/1.5", ["x", "/", "1.5"])]:
            with self.subTest(text=text):
                self.assertEqual(tokenize(text), tokens)

    def test_expression_with_attached_letters(self):
        # an expression attached to a word character or a haraka is split as
        # before; a Quranic sign is not a haraka and ends it, as it ends a word
        for text, tokens in [("12:30م", ["12", ":", "30م"]),
                             ("١٤٤٧/٦/٨هـ", ["١٤٤٧", "/", "٦", "/", "٨هـ"]),
                             ("البقرة:255", ["البقرة", ":", "255"]),
                             ("ج2/30", ["ج2", "/", "30"]),
                             ("abc1/2", ["abc1", "/", "2"]),
                             ("1/2abc", ["1", "/", "2abc"]),
                             ("1/2\u064e", ["1", "/", "2\u064e"]),
                             ("1.5\u06d6", ["1.5", "\u06d6"])]:
            with self.subTest(text=text):
                self.assertEqual(tokenize(text), tokens)

    def test_expression_next_to_other_digits(self):
        # a digit of any system counts at the boundaries
        for text, tokens in [("१२.5", ["१२", ".", "5"]),
                             ("१२.5/3", ["१२", ".", "5", "/", "3"]),
                             ("1/2.३", ["1", "/", "2", ".", "३"])]:
            with self.subTest(text=text):
                self.assertEqual(tokenize(text), tokens)

    def test_hyphen_is_not_a_separator(self):
        for text, tokens in [("2026-12-28", ["2026", "-", "12", "-", "28"]),
                             ("10-20", ["10", "-", "20"]),
                             ("012-345-6789", ["012", "-", "345", "-", "6789"])]:
            with self.subTest(text=text):
                self.assertEqual(tokenize(text), tokens)

    def test_urls_unchanged(self):
        # URLs are matched first, so numeric expressions in them do not change them
        for text, tokens in [("https://x.com/12/5", ["https://x.com/12/5"]),
                             ("https://x.com/2026/12/28/news", ["https://x.com/2026/12/28/news"]),
                             ("https://x.com/a?t=12:30&d=1/2", ["https://x.com/a?t=12:30&d=1/2"]),
                             ("https://x.com:8080/1/2", ["https://x.com:8080/1/2"]),
                             ("http://1.2.3.4/a", ["http://1.2.3.4/a"]),
                             ("www.x.com/12/5.", ["www.x.com/12/5", "."]),
                             ("(https://x.com/12/5)", ["(", "https://x.com/12/5", ")"]),
                             ("https://x.com/12/5،", ["https://x.com/12/5", "،"]),
                             ("زرت https://x.com/1.5/2 اليوم",
                              ["زرت", "https://x.com/1.5/2", "اليوم"])]:
            with self.subTest(text=text):
                self.assertEqual(tokenize(text), tokens)

    def test_expression_with_location(self):
        self.assertEqual(locate("الموعد 12:30 يوم ١٢/٥/٢٠٢٦"), [
            {"token": "الموعد", "start": 0, "end": 6},
            {"token": "12:30", "start": 7, "end": 12},
            {"token": "يوم", "start": 13, "end": 16},
            {"token": "١٢/٥/٢٠٢٦", "start": 17, "end": 26}])

    def test_long_input_is_fast(self):
        for text in ["1:" * 50000,
                     "1/1" * 33333 + "a",
                     ":/" * 50000,
                     "1" + "/1" * 50000 + "\u064e",
                     "./1" * 33333]:
            with self.subTest(text=text[:12]):
                self.assertTrue(is_fast(tokenize, text))

class DefaultTestCase(unittest.TestCase):

    def test_special_tokens_preserved_by_default(self):
        text = "زرت https://example.com وراسلني a.b@x.org"
        self.assertEqual(araby.tokenize(text),
                         ["زرت", "https://example.com", "وراسلني", "a.b@x.org"])
        self.assertEqual([tok["token"] for tok in araby.tokenize_with_location(text)],
                         ["زرت", "https://example.com", "وراسلني", "a.b@x.org"])

    def test_is_arabicrange_drops_special_tokens(self):
        # the behavior change: a special token is not made of Arabic letters only
        text = "أحب #مصر و @محمد"
        self.assertEqual(araby.tokenize(text, conditions=araby.is_arabicrange), ["أحب", "و"])
        self.assertEqual(araby.tokenize(text, conditions=araby.is_arabicrange,
                                        preserve_special_tokens=False),
                         ["أحب", "مصر", "و", "محمد"])

if __name__ == "__main__":
    unittest.main()
