#!/usr/bin/python
# -*- coding=utf-8 -*-
from __future__ import (
    absolute_import,
    print_function,
    unicode_literals,
    division,
    )
import unittest
import unicodedata
import sys
sys.path.append('../pyarabic')
import pyarabic.araby as ar

class ArabyTestCase(unittest.TestCase):
    """Tests for `araby.py`."""

    def test_strip_tashkeel(self):
        """Test stripped tashkeel for العربية?"""
        word = u"الْعَرَبِيَّةُ"
        word_nm = u'العربية'
        self.assertEqual(ar.strip_tashkeel(word), word_nm)
        self.assertNotEqual(ar.strip_tashkeel(word), word)
    def test_strip_harakat(self):
        """Test stripped tashkeel for العربية?"""
        word = u"الْعَرَبِيَّةُ"
        word_nm = u'العربيّة'
        self.assertEqual(ar.strip_harakat(word), word_nm)
        self.assertNotEqual(ar.strip_harakat(word), word)

    def test_strip_quranic_marks(self):
        """Test strip_quranic_marks removes Quranic marks and keeps harakat"""
        self.assertEqual(ar.strip_quranic_marks(u"أَمْرِهِۦ"), u"أَمْرِهِ")        # small Yeh
        self.assertEqual(ar.strip_quranic_marks(u"أَنَّهُۥ"), u"أَنَّهُ")          # small Waw
        self.assertEqual(ar.strip_quranic_marks(u"عِبَادِهِۦٓ"), u"عِبَادِهِ")    # Maddah above
        self.assertEqual(ar.strip_quranic_marks(u"أَنَا۠"), u"أَنَا")            # small high zero
        self.assertEqual(ar.strip_quranic_marks(u"لِلَّهِ۝۞۩"), u"لِلَّهِ")       # ayah, hizb, sajdah

    def test_strip_quranic_marks_sajdah_overline(self):
        """Test strip_quranic_marks removes the overline over the words of a sajdah verse"""
        # 96:19 in the Quran Academy text, where وَٱسۡجُدۡ is overlined
        text = u"كَلَّا لَا تُطِعۡهُ وَ\u0305ٱ\u0305سۡ\u0305جُ\u0305دۡ\u0305 وَٱقۡتَرِب"
        self.assertEqual(ar.strip_quranic_marks(text), u"كَلَّا لَا تُطِعهُ وَاسجُد وَاقتَرِب")

    def test_strip_quranic_marks_keeps_standard_text(self):
        """Test strip_quranic_marks does not change standard text"""
        for text in [u"القرآن الكريم آية آمنوا",  # Alef Madda as a letter
                     u"الْقُرْآنُ",
                     u"عَلَىٰ هٰذا الرَّحْمٰنُ",     # Small Alef alone
                     u"سألَ",
                     u""]:
            self.assertEqual(ar.strip_quranic_marks(text), text)

    def test_strip_quranic_marks_alef_wasla(self):
        """Test strip_quranic_marks turns Alef Wasla into Alef"""
        self.assertEqual(ar.strip_quranic_marks(u"بِٱلرُّوحِ"), u"بِالرُّوحِ")

    def test_strip_quranic_marks_small_alef_maddah(self):
        """Test strip_quranic_marks turns Small Alef with Maddah into Alef"""
        self.assertEqual(ar.strip_quranic_marks(u"ٱلْمَلَٰٓئِكَةَ"), u"الْمَلَائِكَةَ")

    def test_strip_quranic_marks_madd_alef(self):
        """Test strip_quranic_marks turns the madd Alef into Alef"""
        self.assertEqual(ar.strip_quranic_marks(u"يَشَآءُ"), u"يَشَاءُ")        # before a Hamza
        self.assertEqual(ar.strip_quranic_marks(u"لَآ إِلَّآ"), u"لَا إِلَّا")    # end of a word

    def test_strip_quranic_marks_silent_alef(self):
        """Test strip_quranic_marks removes the Sukun on a silent Alef"""
        self.assertEqual(ar.strip_quranic_marks(u"أَنذِرُوٓاْ"), u"أَنذِرُوا")

    def test_strip_quranic_marks_verse(self):
        """Test strip_quranic_marks on the Uthmani verse of issue #60"""
        text = (u"يُنَزِّلُ ٱلْمَلَٰٓئِكَةَ بِٱلرُّوحِ مِنْ أَمْرِهِۦ عَلَىٰ مَن يَشَآءُ "
                u"مِنْ عِبَادِهِۦٓ أَنْ أَنذِرُوٓاْ أَنَّهُۥ لَآ إِلَٰهَ إِلَّآ أَنَا۠ فَٱتَّقُونِ")
        expected = (u"يُنَزِّلُ الْمَلَائِكَةَ بِالرُّوحِ مِنْ أَمْرِهِ عَلَىٰ مَن يَشَاءُ "
                    u"مِنْ عِبَادِهِ أَنْ أَنذِرُوا أَنَّهُ لَا إِلَٰهَ إِلَّا أَنَا فَاتَّقُونِ")
        self.assertEqual(ar.strip_quranic_marks(text), expected)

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
            self.assertEqual(ar.strip_quranic_marks(text), expected)

    def test_strip_quranic_marks_tatweel_carrier(self):
        """Test strip_quranic_marks removes a tatweel that carries a Small Alef or a small letter"""
        cases = [
            (u"ٱلْحَمْدُ لِلَّهِ رَبِّ ٱلْعَـٰلَمِينَ", u"الْحَمْدُ لِلَّهِ رَبِّ الْعَٰلَمِينَ"),   # Small Alef
            (u"وَٱلصَّـٰٓفَّـٰتِ صَفًّا", u"وَالصَّافَّٰتِ صَفًّا"),                    # Small Alef with Maddah
            (u"ٱلنَّبِيِّـۧنَ", u"النَّبِيِّنَ"),                                    # small high Yeh
        ]
        for text, expected in cases:
            self.assertEqual(ar.strip_quranic_marks(text), expected)
        for text in [u"شَيْـًٔا",           # tatweel carrying a Hamza
                     u"الـلـغـة"]:          # tatweel in standard text
            self.assertEqual(ar.strip_quranic_marks(text), text)

    def test_strip_decoration(self):
        """Test strip_decoration on decorated text"""
        for text in [u"الہلہغہة الہعہربيہة",      # Heh Goal as a fake tatweel
                     u"ال͠ل͠غ͠ة ال͠ع͠رب͠ي͠ة",          # combining double tilde
                     u"ال̲ل̲غ̲ة ال̲ع̲ر̲ب̲ي̲ة",          # combining low line
                     u"الـلـغـة الـعـربـيـة"]:     # tatweel
            self.assertEqual(ar.strip_decoration(text), u"اللغة العربية")

    def test_strip_decoration_keeps_letters(self):
        """Test strip_decoration keeps plain letters"""
        self.assertEqual(ar.strip_decoration(u"اللغة العربية"), u"اللغة العربية")

    def test_strip_decoration_harakat(self):
        """Test strip_decoration removes harakat and Small Alef, keeps combining Hamza"""
        self.assertEqual(ar.strip_decoration(u"الہٰلہٰغة الہٰعربٰٰيٰة"), u"اللغة العربية")
        self.assertEqual(ar.strip_decoration(u"عٍحٍ قٌ"), u"عح ق")
        decomposed_alef_hamza = u"\u0627\u0654"   # أ in decomposed (NFD) form
        self.assertEqual(ar.strip_decoration(decomposed_alef_hamza), decomposed_alef_hamza)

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
            self.assertEqual(ar.strip_emoji(text), expected)

    def test_strip_emoji_keeps_text(self):
        """Test strip_emoji keeps text, symbols and a zero width joiner in Arabic text"""
        for text in [u"اللغة العربية 123 ،؟",
                     u"حقوق © 2024 ™ ← سهم",    # text symbols without U+FE0F
                     u"❶ ➤ ★ ✓ ♪ ❨نص❩",          # symbols that are not emoji
                     u"وسم #عربي و *مهم*",
                     u"ه\u200dـ",                 # zero width joiner in Arabic text
                     u"  نص\n"]:
            self.assertEqual(ar.strip_emoji(text), text)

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
            self.assertEqual(ar.strip_emoji(text), expected)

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
            self.assertEqual(ar.strip_emoji(text), expected)
        
    def test_waznlike(self):
        """Test if wazn like?"""
        word = u"ضارب"
        wazn = u"فَاعِل"
        self.assertTrue(ar.waznlike(word, wazn))

    def test_shaddalike(self):
        """Test if shadda  like?"""
        word1 = u"ردّ"
        word2=u"ردَّ"
        self.assertTrue(ar.shaddalike(word1, word2))
                
    def test_joint(self):
        """Test Join function ?"""
        letters = u"العربية"
        marks = u'\u064e\u0652\u064e\u064e\u064e\u064e\u064f'
        self.assertEqual(ar.joint(letters, marks), u"اَلْعَرَبَيَةُ")
    def test_seperate(self):
        """Test Separate function ?"""
        letters = u"العربية"
        marks = u'\u064e\u0652\u064e\u064e\u064e\u064e\u064f'
        word = u"اَلْعَرَبَيَةُ"
        l, m= ar.separate(word)
        
        self.assertEqual(ar.joint(l,m), word)
        self.assertEqual(ar.separate(ar.joint(letters,marks)), (letters,marks))

    def test_separate_vowel_before_shadda(self):
        """Test that Unicode NFC order keeps the vowel of the shadda"""
        for haraka in (ar.FATHA, ar.FATHATAN):
            shadda_first = u"مد" + ar.SHADDA + haraka
            nfc = unicodedata.normalize("NFC", shadda_first)
            self.assertEqual(ar.separate(nfc), ar.separate(shadda_first))
            self.assertIn(haraka, ar.joint(*ar.separate(nfc)))
    
    def test_vocalized_similarity(self):
        """Test vocalized_similarity function ?"""
        word1 = u"ضَربٌ"
        word2 = u"ضَرْبٌ"
        self.assertTrue(ar.vocalizedlike(word1, word2))
        self.assertNotEqual(ar.vocalized_similarity(word1, word2), -2)
        self.assertTrue(ar.vocalized_similarity(word1, word2))

    def test_vocalized_similarity_extra_letters(self):
        """Test that extra leading letters are differences"""
        for word1, word2 in ((u"مكتب", u"كتب"), (u"", u"كتب")):
            self.assertFalse(ar.vocalizedlike(word1, word2))
            self.assertFalse(ar.vocalizedlike(word2, word1))
        self.assertEqual(ar.vocalized_similarity(u"مكتب", u"كتب"), -1)
        self.assertEqual(ar.vocalized_similarity(u"كاتب", u"كتب"), -1)
        # leftover harakat are not differences
        self.assertTrue(ar.vocalizedlike(ar.FATHA, u""))

    def test_vocalized_similarity_extra_letters_2(self):
        """Test that extra leading letters are differences"""
        test_cases = [
            (u"مَكتَبٌ", u"مَكْتَب", True, True),
            (u"مَكتَب", u"مَكْتَبٌ", True, True),
            (u"ثَلاثَة", u"ثَلَاثَةٌ", True, True),
            (u"يَكتُب", u"يَكْتُبُ", True, True),
            (u"كتّب", u"كتب", True, True),
            (u"السرّ", u"السر", True, True),
            (u"السر", u"السّر", True, True),
            (u"السرُّ", u"السر", True, True),
            (u"السرُّ", u"السّر", True, True),
            (u"مَكتِبٌ", u"مَكْتَب", False, False),
            (u"مكتب", u"كتب", False, False),
            (u"مكتب", u"اكتب", False, False),
            (u"مكتب", u"كتبا", False, False),
            (u"مَفْعَلٌ", u"مَكْتَب", False, False),
            (u"مَكْتَب", u"كَتْبَ", False, False),
            (u"يَكْتُبُون", u"يَكْتُبُ", False, False),
        ]
        for word1, word2, correct, similarity in test_cases :
            with self.subTest(word1=word1, word2=word2, similarity=similarity):
                self.assertEqual(ar.vocalizedlike(word1, word2),correct,
                                 f"{word1} == {word2}")
                self.assertEqual(ar.vocalized_similarity(word1, word2) > -1, correct,
                                 f"Similirity('{word1}', '{word2}')={similarity}")
    def test_vocalizedlike(self):
        """Test vocalizedlike function ?"""
        word1 = u"ضَربٌ"
        word2 = u"ضَرْبٌ"
        self.assertTrue(ar.vocalizedlike(word1, word2))
        
    def test_normalize_hamza(self):
        """Test normalize_hamzafunction ?"""
        text1 = u"جاء سؤال الأئمة عن الإسلام آجلا"
        text2 = u'جاء سءال الءءمة عن الءسلام ءءجلا'
        self.assertEqual(ar.normalize_hamza(text1), text2)
        text1 = u"جاء سؤال الأئمة عن الإسلام آجلا"
        text3 = u"جاء سوال الايمة عن الاسلام اجلا"
        self.assertEqual(ar.normalize_hamza(text1, method="tasheel"), text3)
        
    def test_normalize_alefat(self):
        """Test normalize_alefat ?"""
        text1 = u"بِٱلْهُدَىٰ"
        text2 = u"بِالْهُدَا"
        self.assertEqual(ar.normalize_alef(text1), text2)
        
    def test_reduce_tashkeel(self):
        """Test reduce_tashkeel function ?"""
        word1 = u"يُتَسََلَّمْنَ"
        word2 = u"يُتسلّمن"
        self.assertEqual(ar.reduce_tashkeel(word1), word2, msg=u"%s :"%ar.reduce_tashkeel(word1))
        
        
    def test_tokenize(self):
        """Test  tokenize function ?"""
        text1 = u"العربية: لغة جميلة."
        wordlist = [u'العربية',u":", u"لغة", u"جميلة", u"."]
        self.assertEqual(ar.tokenize(text1), wordlist)
        
    def test_fix_spaces(self):
        """Test  fix spaces function ?"""
        text1 = u"كل فرد في الأمة مجند لمعركة المصير: الفلاح في حقله، والعامل في مصنعه، والطالب في معهده، والموظف في ديوانه..."
        text2 = u"كل فرد في الأمة مجند لمعركة المصير: الفلاح في حقله، والعامل في مصنعه، والطالب في معهده، والموظف في ديوانه..."
        self.assertEqual(ar.fix_spaces(text1), text2)
        
    def test_autocorrect(self):
        """Test  auto correct"""
        word1 = u"مُُضاعَفة"
        word2 = u"مُضاعَفة"
        self.assertEqual(ar.autocorrect(word1), word2)
        text1 = u"حَرَكَة مُُضاعَفة َسابقة  قبل شَّدة سابقاً"
        text2 = u"حَرَكَة مُضاعَفة سابقة  قبل شّدة سابقًا"
        self.assertEqual(ar.autocorrect(text1), text2)
        # more than 32 corrections in one call, used to stop after 32
        # because re.UNICODE was passed as the count arg instead of flags
        long1 = u" ".join([u"سابقاً"] * 40)
        long2 = u" ".join([u"سابقًا"] * 40)
        self.assertEqual(ar.autocorrect(long1), long2)

    def test_spellit(self):
        """Test  spellit"""
        word1 = u"مُضاّعَفة"
        word2 = u"ميم, ضمة, ضاد, ألف, شدة, عين, فتحة, فاء, تاء مربوطة"
        word3 = u"ARABIC LETTER MEEM, ARABIC DAMMA, ARABIC LETTER DAD, ARABIC LETTER ALEF, ARABIC SHADDA, ARABIC LETTER AIN, ARABIC FATHA, ARABIC LETTER FEH, ARABIC LETTER TEH MARBUTA"
        self.assertEqual(ar.spellit(word1), word2)
        self.assertEqual(ar.spellit(word1, "unicode"), word3)

    def test_sentence_tokenize(self):
        """Test  sentence tokenize function ?"""
        text1 = u"العربية لغة جميلة. والبلاد بعيدة، والشوق زائد"
        sentences =['العربية لغة جميلة.', 'والبلاد بعيدة،', 'والشوق زائد']
        self.assertEqual(ar.sentence_tokenize(text1), sentences)
        # more than 32 boundaries, the tail used to come back as one unsplit blob
        long_text = u" ".join([u"جملة رقم."] * 40)
        self.assertEqual(len(ar.sentence_tokenize(long_text)), 40)
        # every punctuation mark before the space stays in its sentence
        text2 = u"انتظر... ثم عاد.\n\nوصل"
        sentences2 = [u"انتظر...", u"ثم عاد.", u"وصل"]
        self.assertEqual(ar.sentence_tokenize(text2), sentences2)

    def test_is_arabicword_unicode_variants(self):
        """Words with alef wasla, superscript alef, or NFD-decomposed hamza/madda are still Arabic words"""
        import unicodedata
        for word in (u"ٱللَّهِ", u"الرَّحْمَٰنِ", unicodedata.normalize("NFD", u"أحمد"),
                     unicodedata.normalize("NFD", u"آمن"), unicodedata.normalize("NFD", u"إسلام")):
            self.assertTrue(ar.is_arabicword(word), word)
            self.assertTrue(ar.is_arabicstring(word), word)

    def test_is_arabicword_marks_after_alef_maksura(self):
        for marks in (ar.FATHATAN, ar.SMALL_ALEF, ar.SMALL_ALEF + ar.MADDA_ABOVE):
            word = u"\u0639\u0644" + ar.ALEF_MAKSURA + marks  # ain, lam
            self.assertTrue(ar.is_arabicword(word), word)
        # a letter after Alef Maksura is still an error
        word = u"\u0639\u0644" + ar.ALEF_MAKSURA + ar.FATHATAN + ar.ALEF
        self.assertFalse(ar.is_arabicword(word), word)

    def test_is_arabicword_still_rejects_other_scripts(self):
        for word in (u"abc", u"كتابb", u"١٢٣x"):
            self.assertFalse(ar.is_arabicword(word), word)

if __name__ == '__main__':
    unittest.main()
