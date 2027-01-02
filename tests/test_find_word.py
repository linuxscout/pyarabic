"""find_word(): find a word in a text while ignoring harakat, tatweel,
Hamza forms and Quranic marks, with its position in the original text."""
import time
import unittest

from pyarabic.normalize import find_word

BASMALA = u"بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ"


def found(text, word, **options):
    """The matches of word in text, as they are written in text"""
    return [text[start:end] for start, end in find_word(text, word, **options)]


def is_fast(function, *args, seconds=5):
    """True if function(*args) takes less than the given seconds"""
    start = time.perf_counter()
    function(*args)
    return time.perf_counter() - start < seconds


class FindWordTestCase(unittest.TestCase):

    def test_positions_in_original_text(self):
        self.assertEqual(find_word(BASMALA, u"الله"), [(7, 14)])
        self.assertEqual(find_word(BASMALA, u"الرحيم"), [(28, 38)])
        self.assertEqual(found(BASMALA, u"الرحمن"), [u"ٱلرَّحْمَٰنِ"])

    def test_harakat_and_shadda(self):
        self.assertEqual(found(u"الْعَرَبِيَّةُ لُغَةٌ", u"العربية"), [u"الْعَرَبِيَّةُ"])

    def test_vocalized_word(self):
        self.assertEqual(found(BASMALA, u"ٱلرَّحْمَٰنِ"), [u"ٱلرَّحْمَٰنِ"])
        self.assertEqual(found(u"العربية لغة", u"الْعَرَبِيَّةُ"), [u"العربية"])
        # other harakat on the same letters
        self.assertEqual(found(u"كَتَبَ كُتُبٌ", u"كُتِبَ"), [u"كَتَبَ", u"كُتُبٌ"])

    def test_alef_wasla(self):
        self.assertEqual(found(u"وَٱتَّقُوا۟ ٱللَّهَ", u"الله"), [u"ٱللَّهَ"])
        self.assertEqual(found(u"اتقوا الله", u"ٱللَّهَ"), [u"الله"])

    def test_hamza_forms(self):
        text = u"أحمد إحمد آحمد احمد"
        for word in [u"أحمد", u"إحمد", u"آحمد", u"احمد"]:
            with self.subTest(word=word):
                self.assertEqual(found(text, word), text.split())

    def test_small_alef_matches_alef_or_nothing(self):
        # an Alef in the standard spelling
        self.assertEqual(found(u"ذَٰلِكَ ٱلْكِتَٰبُ", u"الكتاب"), [u"ٱلْكِتَٰبُ"])
        self.assertEqual(found(u"رَبِّ ٱلْعَٰلَمِينَ", u"العالمين"), [u"ٱلْعَٰلَمِينَ"])
        self.assertEqual(found(u"ٱلْمَلَٰٓئِكَةَ", u"الملائكة"), [u"ٱلْمَلَٰٓئِكَةَ"])
        # no Alef in the standard spelling
        self.assertEqual(found(u"ذَٰلِكَ ٱلْكِتَٰبُ", u"ذلك"), [u"ذَٰلِكَ"])
        self.assertEqual(found(u"هَٰذَا", u"هذا"), [u"هَٰذَا"])
        self.assertEqual(found(u"عَلَىٰ هُدًى", u"على"), [u"عَلَىٰ"])
        # a Small Alef in the word matches the same way
        self.assertEqual(found(u"الرحمن الرحمان", u"ٱلرَّحْمَٰنِ"), [u"الرحمن", u"الرحمان"])
        # an Alef in the word needs one in the text
        self.assertEqual(found(u"الرحمن", u"الرحمان"), [])
        # several in one word
        self.assertEqual(found(u"ٱلسَّمَٰوَٰتِ", u"السماوات"), [u"ٱلسَّمَٰوَٰتِ"])
        self.assertEqual(found(u"ٱلسَّمَٰوَٰتِ", u"السموات"), [u"ٱلسَّمَٰوَٰتِ"])
        # an Alef of the text is never left out
        self.assertEqual(found(u"الرحمان", u"الرحمن"), [])
        self.assertEqual(found(u"قال", u"قل"), [])

    def test_quranic_marks(self):
        # small Waw and small Yeh
        self.assertEqual(found(u"وَلَمْ يَكُن لَّهُۥ كُفُوًا", u"له"), [u"لَّهُۥ"])
        self.assertEqual(found(u"وَلَمْ يَكُن لَّهُۥ كُفُوًا", u"لهو"), [])
        self.assertEqual(found(u"مِنْ أَمْرِهِۦ", u"أمره"), [u"أَمْرِهِۦ"])
        # a waqf sign inside a phrase, and the Sukun of the Quran Academy text
        self.assertEqual(found(u"ذَٰلِكَ ٱلْكِتَٰبُ لَا رَيْبَ ۛ فِيهِ ۛ هُدًى", u"ريب فيه"),
                         [u"رَيْبَ ۛ فِيهِ"])
        self.assertEqual(found(u"وَٱسۡجُدۡ وَٱقۡتَرِب", u"واسجد"), [u"وَٱسۡجُدۡ"])

    def test_tatweel(self):
        self.assertEqual(found(u"اللغة العـــــربية", u"العربية"), [u"العـــــربية"])
        self.assertEqual(found(u"اللغة العربية", u"العـربية"), [u"العربية"])
        # after the last letter
        self.assertEqual(found(u"العربيـــ لغة", u"العربي"), [u"العربيـــ"])

    def test_teh_marbuta_and_alef_maksura(self):
        self.assertEqual(found(u"على علي", u"على"), [u"على", u"علي"])
        self.assertEqual(found(u"مدرسة مدرسه", u"مدرسة"), [u"مدرسة", u"مدرسه"])

    def test_lam_alef_ligature(self):
        self.assertEqual(find_word(u"\uFEFB إله إلا الله", u"لا"), [(0, 1)])
        self.assertEqual(found(u"لا إله", u"\uFEFB"), [u"لا"])
        self.assertEqual(find_word(u"\uFEF7", u"لأ"), [(0, 1)])
        # a match that ends inside the ligature keeps it whole
        self.assertEqual(find_word(u"\uFEFB", u"ل", whole_word=False), [(0, 1)])

    def test_span_keeps_marks_of_last_letter(self):
        self.assertEqual(found(u"رَبِّ", u"رب"), [u"رَبِّ"])
        self.assertEqual(found(u"بِسْمِ ٱللَّهِ", u"بسم"), [u"بِسْمِ"])
        self.assertEqual(found(u"عِبَادِهِۦٓ أَنْ", u"عباده"), [u"عِبَادِهِۦٓ"])
        # but not a pause sign after them
        self.assertEqual(found(u"ٱللَّهِۖ وَ", u"الله"), [u"ٱللَّهِ"])
        self.assertEqual(found(u"وَٱللَّهُۚ", u"والله"), [u"وَٱللَّهُ"])
        self.assertEqual(found(u"ٱلرَّحِيمِ\u06dd", u"الرحيم"), [u"ٱلرَّحِيمِ"])

    def test_multiple_matches(self):
        text = u"قَالَ ٱللَّهُ وَقَالَ اللهُ ثُمَّ ٱللَّهِ"
        self.assertEqual(found(text, u"الله"), [u"ٱللَّهُ", u"اللهُ", u"ٱللَّهِ"])
        self.assertEqual(find_word(text, u"الله"), [(6, 13), (22, 27), (34, 41)])

    def test_phrase(self):
        self.assertEqual(found(BASMALA, u"بسم الله"), [u"بِسْمِ ٱللَّهِ"])
        self.assertEqual(found(u"بسم  \nالله", u"بسم الله"), [u"بسم  \nالله"])
        self.assertEqual(found(u"بسم\tالله", u"بسم الله"), [u"بسم\tالله"])
        self.assertEqual(found(u"بسم الله", u" بسم  الله "), [u"بسم الله"])
        # punctuation is not a space
        self.assertEqual(find_word(u"بسم، الله", u"بسم الله"), [])
        self.assertEqual(find_word(u"بسمالله", u"بسم الله"), [])

    def test_whole_word(self):
        text = u"وَٱللَّهُ ٱللَّهُمَّ بِٱللَّهِ ٱللَّهِ"
        self.assertEqual(found(text, u"الله"), [u"ٱللَّهِ"])
        # inside other words: the match starts after the prefix, and ends
        # after the marks of its last letter
        self.assertEqual(found(text, u"الله", whole_word=False),
                         [u"ٱللَّهُ", u"ٱللَّهُ", u"ٱللَّهِ", u"ٱللَّهِ"])

    def test_word_boundaries(self):
        for text in [u"الله،", u"(الله)", u"«الله»", u"الله."]:
            with self.subTest(text=text):
                self.assertEqual(found(text, u"الله"), [u"الله"])
        # a letter, a digit or an underscore next to the word is part of it
        for text in [u"والله", u"اللهم", u"الله1", u"الله٣", u"اللهa", u"الله_", u"_الله"]:
            with self.subTest(text=text):
                self.assertEqual(find_word(text, u"الله"), [])
        # a placeholder is one word
        self.assertEqual(find_word(u"_URL_ URL", u"URL"), [(6, 9)])

    def test_regex_characters(self):
        # the word is searched as it is written
        self.assertEqual(found(u"a+b aab", u"a+b"), [u"a+b"])
        self.assertEqual(found(u"a.b axb", u"a.b"), [u"a.b"])
        self.assertEqual(found(u"[x] x", u"[x]"), [u"[x]"])

    def test_no_match(self):
        self.assertEqual(find_word(BASMALA, u"الكتاب"), [])
        self.assertEqual(find_word(BASMALA, u"اسم"), [])

    def test_empty(self):
        self.assertEqual(find_word(BASMALA, u""), [])
        self.assertEqual(find_word(u"", u"الله"), [])
        # a word with no letters
        self.assertEqual(find_word(BASMALA, u"\u064e\u0651"), [])
        self.assertEqual(find_word(BASMALA, u"\u0670"), [])
        self.assertEqual(find_word(BASMALA, u"  "), [])
        self.assertEqual(find_word(BASMALA, u"ـ"), [])
        self.assertEqual(find_word(BASMALA, u"ـــ \u0651 \u06d6"), [])

    def test_long_text_is_fast(self):
        # about the length of the Quran
        text = BASMALA * (700000 // len(BASMALA))
        self.assertTrue(is_fast(find_word, text, u"الله"))
        self.assertTrue(is_fast(find_word, text, u"الله", False))
        # no match, and near misses on one repeated letter
        self.assertTrue(is_fast(find_word, text[:100000], u"الكتاب"))
        self.assertTrue(is_fast(find_word, u"ا" * 100000, u"اااااااااااب"))
        self.assertEqual(len(find_word(text, u"الرحمن")), 700000 // len(BASMALA))


if __name__ == '__main__':
    unittest.main()
