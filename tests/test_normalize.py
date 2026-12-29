#!/usr/bin/python
# -*- coding=utf-8 -*-
import unittest
from pyarabic import normalize


class NormalizeTestCase(unittest.TestCase):
    """Tests for `normalize.py`."""

    def test_strip_quranic_marks(self):
        """Test strip_quranic_marks removes Quranic marks and keeps harakat"""
        self.assertEqual(normalize.strip_quranic_marks(u"أَمْرِهِۦ"), u"أَمْرِهِ")        # small Yeh
        self.assertEqual(normalize.strip_quranic_marks(u"أَنَّهُۥ"), u"أَنَّهُ")          # small Waw
        self.assertEqual(normalize.strip_quranic_marks(u"عِبَادِهِۦٓ"), u"عِبَادِهِ")    # Maddah above
        self.assertEqual(normalize.strip_quranic_marks(u"أَنَا۠"), u"أَنَا")            # small high zero
        self.assertEqual(normalize.strip_quranic_marks(u"لِلَّهِ۝۞۩"), u"لِلَّهِ")       # ayah, hizb, sajdah

    def test_strip_quranic_marks_sajdah_overline(self):
        """Test strip_quranic_marks removes the overline over the words of a sajdah verse"""
        # 96:19 in the Quran Academy text, where وَٱسۡجُدۡ is overlined
        text = u"كَلَّا لَا تُطِعۡهُ وَ\u0305ٱ\u0305سۡ\u0305جُ\u0305دۡ\u0305 وَٱقۡتَرِب"
        self.assertEqual(normalize.strip_quranic_marks(text), u"كَلَّا لَا تُطِعهُ وَاسجُد وَاقتَرِب")

    def test_strip_quranic_marks_keeps_standard_text(self):
        """Test strip_quranic_marks does not change standard text"""
        for text in [u"القرآن الكريم آية آمنوا",  # Alef Madda as a letter
                     u"الْقُرْآنُ",
                     u"عَلَىٰ هٰذا الرَّحْمٰنُ",     # Small Alef alone
                     u"سألَ",
                     u""]:
            self.assertEqual(normalize.strip_quranic_marks(text), text)

    def test_strip_quranic_marks_alef_wasla(self):
        """Test strip_quranic_marks turns Alef Wasla into Alef"""
        self.assertEqual(normalize.strip_quranic_marks(u"بِٱلرُّوحِ"), u"بِالرُّوحِ")

    def test_strip_quranic_marks_small_alef_maddah(self):
        """Test strip_quranic_marks turns Small Alef with Maddah into Alef"""
        self.assertEqual(normalize.strip_quranic_marks(u"ٱلْمَلَٰٓئِكَةَ"), u"الْمَلَائِكَةَ")

    def test_strip_quranic_marks_madd_alef(self):
        """Test strip_quranic_marks turns the madd Alef into Alef"""
        self.assertEqual(normalize.strip_quranic_marks(u"يَشَآءُ"), u"يَشَاءُ")        # before a Hamza
        self.assertEqual(normalize.strip_quranic_marks(u"لَآ إِلَّآ"), u"لَا إِلَّا")    # end of a word

    def test_strip_quranic_marks_silent_alef(self):
        """Test strip_quranic_marks removes the Sukun on a silent Alef"""
        self.assertEqual(normalize.strip_quranic_marks(u"أَنذِرُوٓاْ"), u"أَنذِرُوا")

    def test_strip_quranic_marks_verse(self):
        """Test strip_quranic_marks on the Uthmani verse of issue #60"""
        text = (u"يُنَزِّلُ ٱلْمَلَٰٓئِكَةَ بِٱلرُّوحِ مِنْ أَمْرِهِۦ عَلَىٰ مَن يَشَآءُ "
                u"مِنْ عِبَادِهِۦٓ أَنْ أَنذِرُوٓاْ أَنَّهُۥ لَآ إِلَٰهَ إِلَّآ أَنَا۠ فَٱتَّقُونِ")
        expected = (u"يُنَزِّلُ الْمَلَائِكَةَ بِالرُّوحِ مِنْ أَمْرِهِ عَلَىٰ مَن يَشَاءُ "
                    u"مِنْ عِبَادِهِ أَنْ أَنذِرُوا أَنَّهُ لَا إِلَٰهَ إِلَّا أَنَا فَاتَّقُونِ")
        self.assertEqual(normalize.strip_quranic_marks(text), expected)

    def test_strip_quranic_marks_standalone_signs(self):
        """Test strip_quranic_marks removes a sign written as a word with one space"""
        cases = [
            (u"فَسَبِّحْ بِحَمْدِ رَبِّكَ وَٱسْتَغْفِرْهُ ۚ إِنَّهُۥ كَانَ تَوَّابًۢا",   # waqf sign
             u"فَسَبِّحْ بِحَمْدِ رَبِّكَ وَاسْتَغْفِرْهُ إِنَّهُ كَانَ تَوَّابًا"),
            (u"كَلَّا لَا تُطِعْهُ وَٱسْجُدْ وَٱقْتَرِب ۩",                       # sajdah sign
             u"كَلَّا لَا تُطِعْهُ وَاسْجُدْ وَاقْتَرِب"),
            (u"۞ وَٱلْعَصْرِ", u"وَالْعَصْرِ"),                                 # at the start of a line
        ]
        for text, expected in cases:
            self.assertEqual(normalize.strip_quranic_marks(text), expected)

    def test_strip_quranic_marks_tatweel_carrier(self):
        """Test strip_quranic_marks removes a tatweel that carries a Small Alef or a small letter"""
        cases = [
            (u"ٱلْحَمْدُ لِلَّهِ رَبِّ ٱلْعَـٰلَمِينَ", u"الْحَمْدُ لِلَّهِ رَبِّ الْعَٰلَمِينَ"),   # Small Alef
            (u"وَٱلصَّـٰٓفَّـٰتِ صَفًّا", u"وَالصَّافَّٰتِ صَفًّا"),                    # Small Alef with Maddah
            (u"ٱلنَّبِيِّـۧنَ", u"النَّبِيِّنَ"),                                    # small high Yeh
        ]
        for text, expected in cases:
            self.assertEqual(normalize.strip_quranic_marks(text), expected)
        for text in [u"شَيْـًٔا",           # tatweel carrying a Hamza
                     u"الـلـغـة"]:          # tatweel in standard text
            self.assertEqual(normalize.strip_quranic_marks(text), text)

    def test_strip_decoration(self):
        """Test strip_decoration on decorated text"""
        for text in [u"الہلہغہة الہعہربيہة",      # Heh Goal as a fake tatweel
                     u"ال͠ل͠غ͠ة ال͠ع͠رب͠ي͠ة",          # combining double tilde
                     u"ال̲ل̲غ̲ة ال̲ع̲ر̲ب̲ي̲ة",          # combining low line
                     u"الـلـغـة الـعـربـيـة"]:     # tatweel
            self.assertEqual(normalize.strip_decoration(text), u"اللغة العربية")

    def test_strip_decoration_keeps_letters(self):
        """Test strip_decoration keeps plain letters"""
        self.assertEqual(normalize.strip_decoration(u"اللغة العربية"), u"اللغة العربية")

    def test_strip_decoration_harakat(self):
        """Test strip_decoration removes harakat and Small Alef, keeps combining Hamza"""
        self.assertEqual(normalize.strip_decoration(u"الہٰلہٰغة الہٰعربٰٰيٰة"), u"اللغة العربية")
        self.assertEqual(normalize.strip_decoration(u"عٍحٍ قٌ"), u"عح ق")
        decomposed_alef_hamza = u"\u0627\u0654"   # أ in decomposed (NFD) form
        self.assertEqual(normalize.strip_decoration(decomposed_alef_hamza), decomposed_alef_hamza)

    def test_strip_emoji(self):
        """Test strip_emoji on emoji, skin tones, sequences and flags"""
        cases = [
            (u"مرحبا🇧🇭🇸🇦", u"مرحبا"),                        # flags
            (u"عائلة👨‍👩‍👧‍👦 ومهندس👩🏽‍💻", u"عائلة ومهندس"),   # joined sequences
            (u"وتأكيد👍🏾✨", u"وتأكيد"),                        # skin tone
            (u"ساعة⌚ منبه⏰", u"ساعة منبه"),                 # outside the symbol blocks
            (u"مرحبا👋🏽 بكم❤️", u"مرحبا بكم"),                 # with U+FE0F
        ]
        for text, expected in cases:
            self.assertEqual(normalize.strip_emoji(text), expected)

    def test_strip_emoji_keeps_text(self):
        """Test strip_emoji keeps text, symbols and a zero width joiner in Arabic text"""
        for text in [u"اللغة العربية 123 ،؟",
                     u"حقوق © 2024 ™ ← سهم",    # text symbols without U+FE0F
                     u"❶ ➤ ★ ✓ ♪ ❨نص❩",          # symbols that are not emoji
                     u"وسم #عربي و *مهم*",
                     u"ه\u200dـ",                 # zero width joiner in Arabic text
                     u"  نص\n"]:
            self.assertEqual(normalize.strip_emoji(text), text)

    def test_strip_emoji_keycaps_and_text_symbols(self):
        """Test strip_emoji on keycaps and text symbols shown as emoji"""
        cases = [
            (u"تنبيه#️⃣", u"تنبيه"),                  # keycaps
            (u"رقم1️⃣", u"رقم"),
            (u"تشغيل▶️", u"تشغيل"),                  # text symbols with U+FE0F
            (u"حقوق©️™️", u"حقوق"),
            (u"رأس🙂‍↔ يهتز", u"رأس يهتز"),          # text symbol in a sequence
        ]
        for text, expected in cases:
            self.assertEqual(normalize.strip_emoji(text), expected)

    def test_strip_emoji_spaces(self):
        """Test strip_emoji removes the space that separated an emoji"""
        cases = [
            (u"مرحبا 🇧🇭🇸🇦", u"مرحبا"),
            (u"عائلة 👨‍👩‍👧‍👦 ومهندس 👩🏽‍💻", u"عائلة ومهندس"),
            (u"تنبيه #️⃣ وتأكيد 👍🏾✨", u"تنبيه وتأكيد"),
            (u"👋 مرحبا", u"مرحبا"),                    # at the start of the text
            (u"سطر أول 👋\n👋 سطر ثان", u"سطر أول\nسطر ثان"),
        ]
        for text, expected in cases:
            self.assertEqual(normalize.strip_emoji(text), expected)

    def test_normalize_searchtext(self):
        """Test that ALEF MAKSURA becomes YEH, as the docstring states"""
        self.assertEqual(
            normalize.normalize_searchtext(u"أستشتري دمـــى آلية لأبنائك قبل الإغلاق"),
            u"استشتري دمي اليه لابناءك قبل الاغلاق")
        self.assertEqual(normalize.normalize_searchtext(u"على مدرسة"), u"علي مدرسه")


if __name__ == '__main__':
    unittest.main()
