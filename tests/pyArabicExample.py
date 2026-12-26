import unittest
from pyarabic import araby


class TestArabicCharacters(unittest.TestCase):

    def test_arabic_range(self):
        """Test character properties over Arabic range."""

        for char in araby.arabicrange():
            with self.subTest(char=char):
                # All characters should have a Unicode name
                self.assertIsInstance(araby.name(char), str)

                # Test classification functions return booleans
                predicates = [
                    araby.is_sukun,
                    araby.is_haraka,
                    araby.is_shadda,
                    araby.is_tatweel,
                    araby.is_tashkeel,
                    araby.is_tanwin,
                    araby.is_shortharaka,
                    araby.is_ligature,
                    araby.is_hamza,
                    araby.is_alef,
                    araby.is_yehlike,
                    araby.is_wawlike,
                    araby.is_teh,
                    araby.is_small,
                    araby.is_weak,
                    araby.is_moon,
                    araby.is_sun,
                ]

                for predicate in predicates:
                    self.assertIsInstance(
                        predicate(char), bool,
                        msg=f"{predicate.__name__}: {char}"
                    )

                self.assertIsInstance(araby.order(char), int)


class TestArabicWords(unittest.TestCase):

    def setUp(self):
        self.word_list = [
            "الْعَرَيِيّةُ",
            "العربية",
            "الْعَرَيِيّةُ الفصحى",
            "غير مشكول",
            "Taha",
            "سئل لأنه يؤم الإمام",
        ]

    def test_is_vocalized(self):
        cases = [
            ("الْعَرَيِيّةُ", True),
            ("العربية", False),
            ("غير مشكول", False),
            ("Taha", False),
        ]

        for word, expected in cases:
            with self.subTest(word=word):
                self.assertEqual(
                    araby.is_vocalized(word), expected
                )

    def test_is_vocalizedtext(self):
        cases = [
            ("الْعَرَيِيّةُ", True),
            ("العربية", False),
            ("غير مشكول", False),
            ("Taha", False),
        ]

        for word, expected in cases:
            with self.subTest(word=word):
                self.assertEqual(
                    araby.is_vocalizedtext(word), expected
                )

    def test_is_arabicword(self):
        cases = [
            ("الْعَرَيِيّةُ", True),
            ("العربية", True),
            ("الْعَرَيِيّةُ الفصحى", False),
            ("غير مشكول", False),
            ("Taha", False),
            ("سئل", True),
        ]

        for word, expected in cases:
            with self.subTest(word=word):
                self.assertEqual(
                    araby.is_arabicword(word), expected
                )

    def test_strip_harakat(self):
        cases = [
            ("الْعَرَيِيّةُ", "الْعَرَيِيّة"),
            ("العربية", "العربية"),
            ("غير مشكول", "غير مشكول"),
        ]

        for word, expected in cases:
            with self.subTest(word=word):
                self.assertEqual(
                    araby.strip_harakat(word), expected
                )

    def test_strip_tashkeel(self):
        cases = [
            ("الْعَرَيِيّةُ", "العَرَيِيّة"),
            ("العربية", "العربية"),
            ("غير مشكول", "غير مشكول"),
        ]

        for word, expected in cases:
            with self.subTest(word=word):
                self.assertEqual(
                    araby.strip_tashkeel(word), expected
                )

    def test_strip_tatweel(self):
        cases = [
            ("العـربية", "العربية"),
            ("العربية", "العربية"),
        ]

        for word, expected in cases:
            with self.subTest(word=word):
                self.assertEqual(
                    araby.strip_tatweel(word), expected
                )

    def test_normalize_ligature(self):
        cases = [
            ("ﻻ", "لا"),
            ("العربية", "العربية"),
        ]

        for word, expected in cases:
            with self.subTest(word=word):
                self.assertEqual(
                    araby.normalize_ligature(word), expected
                )

    def test_normalize_hamza(self):
        cases = [
            ("أحمد", "ءحمد"),
            ("إيمان", "ءيمان"),
            ("العربية", "العربية"),
        ]

        for word, expected in cases:
            with self.subTest(word=word):
                self.assertEqual(
                    araby.normalize_hamza(word), expected
                )


class TestVocalizedLike(unittest.TestCase):

    def test_vocalizedlike(self):
        cases = [
            ("العربية", "العرَبية", True),
            ("الْعَرَيِيّةُ", "العربية", True),
            ("أحمد", "محمد", False),
        ]

        for word1, word2, expected in cases:
            with self.subTest(word1=word1, word2=word2):
                self.assertEqual(
                    araby.vocalizedlike(word1, word2),
                    expected
                )


if __name__ == "__main__":
    unittest.main()
