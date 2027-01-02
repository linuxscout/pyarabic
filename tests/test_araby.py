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
                
    def test_shaddalike_first_letter(self):
        """The first letters are compared, and no letter is left over"""
        self.assertFalse(ar.shaddalike(u"مدّ", u"شدَّ"))
        self.assertFalse(ar.shaddalike(u"دّ", u"شدَّ"))
        self.assertFalse(ar.shaddalike(u"شدّ", u"دَّ"))
        self.assertTrue(ar.shaddalike(u"مدرّس", u"مُدَرِّس"))
        self.assertTrue(ar.shaddalike(u"معلّم", u"مُّعَلِّم"))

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

    def test_reduce_tashkeel_first_word(self):
        """A word is reduced in the same way at the start of the text and after a space"""
        self.assertEqual(ar.reduce_tashkeel(u"وَلَدٌ"), u"ولدٌ")
        self.assertEqual(ar.reduce_tashkeel(u"يَكْتُبُ وَلَدٌ يَكْتُبُ"), u"يكتُبُ ولدٌ يكتُبُ")
        # the fatha of a Yeh inside the word is kept
        self.assertEqual(ar.reduce_tashkeel(u"بَيَدِ"), u"بيَدِ")
        
        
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
        
    def test_fix_spaces_keeps_numbers(self):
        """fix_spaces must not split numbers and times"""
        for text in (u"السعر 3.14 دولار", u"الساعة 12:30 ظهرا", u"نحو 1,000 كتاب",
                     u"النسبة \u0663.\u0665"):
            self.assertEqual(ar.fix_spaces(text), text)
        self.assertEqual(ar.fix_spaces(u"عام 2020 .ثم 5,ثم"), u"عام 2020. ثم 5, ثم")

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

    def test_sentence_tokenize_marks(self):
        """The Arabic semicolon and the exclamation mark end a sentence as the other marks do"""
        self.assertEqual(ar.sentence_tokenize(u"اجتهد؛ تنجح! أليس كذلك؟ بلى."),
                         [u"اجتهد؛", u"تنجح!", u"أليس كذلك؟", u"بلى."])

    def test_sentence_tokenize_without_clauses(self):
        """Commas, colons and semicolons stay inside the sentence"""
        text = (u"افتتحت الجامعة مكتبة جديدة، وحضر الطلاب. قال المدير: المكتبة مفتوحة! "
                u"هل تفتح يوم الجمعة؟ لا أعرف... اجتهد؛ تنجح.\n\nشكرا")
        sentences = [u"افتتحت الجامعة مكتبة جديدة، وحضر الطلاب.", u"قال المدير: المكتبة مفتوحة!",
                     u"هل تفتح يوم الجمعة؟", u"لا أعرف...", u"اجتهد؛ تنجح.", u"شكرا"]
        self.assertEqual(ar.sentence_tokenize(text, split_clauses=False), sentences)
        self.assertEqual(ar.sentence_tokenize(u"one, two; three: four. five", split_clauses=False),
                         [u"one, two; three: four.", u"five"])

    def test_sentence_tokenize_trailing_space(self):
        """White space at the end of the text does not add an empty sentence"""
        for end in (u" ", u"\n", u" \n"):
            self.assertEqual(ar.sentence_tokenize(u"العربية لغة جميلة. والبلاد بعيدة." + end),
                             [u"العربية لغة جميلة.", u"والبلاد بعيدة."])

    def test_is_arabicword_unicode_variants(self):
        """Words with alef wasla, superscript alef, or NFD-decomposed hamza/madda are still Arabic words"""
        import unicodedata
        for word in (u"ٱللَّهِ", u"الرَّحْمَٰنِ", unicodedata.normalize("NFD", u"أحمد"),
                     unicodedata.normalize("NFD", u"آمن"), unicodedata.normalize("NFD", u"إسلام")):
            self.assertTrue(ar.is_arabicword(word), word)
            self.assertTrue(ar.is_arabicstring(word), word)

    def test_is_arabicword_lam_alef_ligatures(self):
        """The four Lam Alef ligatures are accepted"""
        for ligature in ar.LIGUATURES:
            word = u"ا" + ligature + u"سلام"
            self.assertTrue(ar.is_arabicword(word), word)
            self.assertTrue(ar.is_arabicstring(word), word)

    def test_is_arabicword_marks_after_alef_maksura(self):
        for marks in (ar.FATHATAN, ar.SMALL_ALEF, ar.SMALL_ALEF + ar.MADDA_ABOVE):
            word = u"\u0639\u0644" + ar.ALEF_MAKSURA + marks  # ain, lam
            self.assertTrue(ar.is_arabicword(word), word)
        # a letter after Alef Maksura is still an error
        word = u"\u0639\u0644" + ar.ALEF_MAKSURA + ar.FATHATAN + ar.ALEF
        self.assertFalse(ar.is_arabicword(word), word)

    def test_is_arabicword_letter_after_teh_marbuta(self):
        """Teh Marbuta must be at the end of the word, harakat may follow it"""
        for word in (u"مدرسةب", u"مدرسةَب", u"مدرسةبن", u"مدرسةَبن"):
            self.assertFalse(ar.is_arabicword(word), word)
        for word in (u"مدرسة", u"مَدْرَسَةٌ", u"مَدْرَسَةِ", u"مدرسةً"):
            self.assertTrue(ar.is_arabicword(word), word)

    def test_is_arabicword_still_rejects_other_scripts(self):
        for word in (u"abc", u"كتابb", u"١٢٣x"):
            self.assertFalse(ar.is_arabicword(word), word)

    def test_is_punctuation(self):
        """Arabic and Latin punctuation marks, alone or in a run, as tokenize() gives them"""
        for text in (u"؟", u"،", u"؛", u"«", u"»", u"٪", u"۔", u"٫", u"٬", u"؍", u"؞", u"٭",
                     u"﴾", u"﴿", u"…", u".", u",", u"!", u"?", u":", u"%", u"(", u")",
                     u'"', u"'", u"-", u"—", u"_", u"@", u"#", u"“", u"”", u"¿",
                     u"؟!", u"...", u":«", u"»؟", u"!!(", u".\n", u"، ", u"؟\n!", u" \n؟\t"):
            self.assertTrue(ar.is_punctuation(text), text)

    def test_is_punctuation_unicode_categories(self):
        """A mark of each Unicode punctuation category, and the ASCII marks against the ASCII symbols"""
        for char, category in ((u"_", "Pc"), (u"-", "Pd"), (u"(", "Ps"), (u")", "Pe"),
                               (u"«", "Pi"), (u"»", "Pf"), (u"؟", "Po")):
            self.assertEqual(unicodedata.category(char), category, char)
            self.assertTrue(ar.is_punctuation(char), char)
        for char in u"!\"#%&'()*,-./:;?@[\\]_{}":
            self.assertTrue(ar.is_punctuation(char), char)
        for char in u"$+<=>^`|~":
            self.assertFalse(ar.is_punctuation(char), char)

    def test_is_punctuation_other_characters(self):
        """Letters, digits, harakat, tatweel, white space and symbols are not punctuation marks"""
        for text in (u"", u" ", u"\n", u"\t", u"كلمة", u"a", u"٥", u"5", ar.TATWEEL, ar.FATHA, ar.SHADDA,
                     u"٥٠٪", u"؟a", u"“hello”", u"@#$+=", u"@سارة", u"#وسم", u"١٢٫٥",
                     u"﷼", u"©", u"\U0001F600"):
            self.assertFalse(ar.is_punctuation(text), text)

    def test_is_punctuation_tokenize(self):
        """is_punctuation() drops the punctuation tokens of tokenize(), and keeps a number with its marks"""
        text = u"قال: «مرحبا»؟ نعم!! (حقا) ١٢٫٥ ..."
        self.assertEqual(ar.tokenize(text, conditions=lambda token: not ar.is_punctuation(token)),
                         [u"قال", u"مرحبا", u"نعم", u"حقا", u"١٢٫٥"])

if __name__ == '__main__':
    unittest.main()
