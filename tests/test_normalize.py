#!/usr/bin/python
# -*- coding=utf-8 -*-
import unicodedata
import itertools
import re
import unittest
from pyarabic import araby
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

    def test_strip_quranic_marks_unicode_14(self):
        """Test strip_quranic_marks removes the additions for Quranic orthographies of Unicode 14"""
        self.assertEqual(normalize.strip_quranic_marks(u"بِسْمِ\u08CC"), u"بِسْمِ")      # small high word sah
        self.assertEqual(normalize.strip_quranic_marks(u"ٱللَّهِ\u089C"), u"اللَّهِ")    # madda waajib
        for code in itertools.chain(range(0x0898, 0x08A0), range(0x08C9, 0x08D3)):
            self.assertEqual(normalize.strip_quranic_marks(u"كَلِمَةٌ" + chr(code)), u"كَلِمَةٌ", hex(code))

    def test_strip_quranic_marks_open_tanween(self):
        """Test strip_quranic_marks writes the open tanween as the usual tanween"""
        self.assertEqual(normalize.strip_quranic_marks(u"كِتَٰب\u08F1"), u"كِتَٰبٌ")
        self.assertEqual(normalize.strip_quranic_marks(u"سَمِيع\u08F0ا"), u"سَمِيعًا")
        self.assertEqual(normalize.strip_quranic_marks(u"عَلِيم\u08F2"), u"عَلِيمٍ")

    def test_strip_quranic_marks_keeps_other_vowel_signs(self):
        """Test strip_quranic_marks keeps the vowel and tone signs of Arwi, Rohingya and African languages"""
        for code in itertools.chain(range(0x08E3, 0x08F0), range(0x08F4, 0x08F8),
                                    (0x08F9, 0x08FA, 0x08FC, 0x08FD, 0x08FE, 0x08FF)):
            text = u"ب" + chr(code)
            self.assertEqual(normalize.strip_quranic_marks(text), text, hex(code))

    def test_strip_quranic_marks_arrowhead_damma(self):
        """Test strip_quranic_marks writes the arrowheads of African Quranic texts as damma and dammatan"""
        self.assertEqual(normalize.strip_quranic_marks(u"يَقُول\u08F8"), u"يَقُولُ")
        self.assertEqual(normalize.strip_quranic_marks(u"كِتَاب\u08FB"), u"كِتَابٌ")

    def test_strip_quranic_marks_sajdah_overline(self):
        """Test strip_quranic_marks removes the overline over the words of a sajdah verse"""
        # 96:19 in the Quran Academy text, where وَٱسۡجُدۡ is overlined
        text = u"كَلَّا لَا تُطِعۡهُ وَ\u0305ٱ\u0305سۡ\u0305جُ\u0305دۡ\u0305 وَٱقۡتَرِب"
        self.assertEqual(normalize.strip_quranic_marks(text), u"كَلَّا لَا تُطِعهُ وَاسجُد وَاقتَرِب")

    def test_strip_quranic_marks_keeps_standard_text(self):
        """Test strip_quranic_marks does not change standard text"""
        for text in [u"القرآن الكريم آية آمنوا",  # Alef Madda as a letter
                     u"الْقُرْآنُ",
                     u"كِتَابٌ مُبِينٌ سَمِيعًا عَلِيمٍ",  # tanween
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

    def test_replace_urls(self):
        """Test replace_urls on links, with the punctuation around them"""
        cases = [
            (u"زوروا https://ar.wikipedia.org/wiki/مصر اليوم", u"زوروا _URL_ اليوم"),
            (u"الموقع: www.example.com.", u"الموقع: _URL_."),
            (u"الرابط (https://en.wikipedia.org/wiki/Foo_(bar))", u"الرابط (_URL_)"),
            (u"http://a.com و https://b.com/?q=1&r=2", u"_URL_ و _URL_"),
            (u"https://example.com/user@example.com", u"_URL_"),
        ]
        for text, expected in cases:
            self.assertEqual(normalize.replace_urls(text), expected)

    def test_replace_urls_attached_word(self):
        """Test replace_urls separates the placeholder from an attached word"""
        cases = [
            (u"زرتhttps://x.com اليوم", u"زرت _URL_ اليوم"),
            (u"زرتُhttps://x.com", u"زرتُ _URL_"),            # harakat
            (u"https://x.com اليوم", u"_URL_ اليوم"),         # at the start
            (u"زرت https://x.com", u"زرت _URL_"),            # after a space
            (u"الموقع:https://x.com", u"الموقع:_URL_"),       # after punctuation
            (u"(https://x.com)", u"(_URL_)"),
            (u"١٢٫٥https://x.com", u"١٢٫٥ _URL_"),            # after a number
            (u"زرتhttps://x.com https://x.com", u"زرت _URL_ _URL_"),   # the same URL again
            (u"ك" * 150 + u"https://x.com", u"ك" * 150 + u" _URL_"),   # a long word
            (u"ك" * 1001 + u"https://x.com", u"ك" * 1001 + u" _URL_"),  # past 1,000
        ]
        for text, expected in cases:
            self.assertEqual(normalize.replace_urls(text), expected)

    def test_replace_urls_repl(self):
        """Test replace_urls with another placeholder, or none"""
        text = u"زوروا https://example.com اليوم"
        self.assertEqual(normalize.replace_urls(text, repl=u"رابط"), u"زوروا رابط اليوم")
        self.assertEqual(normalize.replace_urls(text, repl=u""), u"زوروا  اليوم")
        self.assertEqual(normalize.replace_urls(u"زرتhttps://x.com", repl=u""), u"زرت")
        self.assertEqual(normalize.replace_urls(u"زرتhttps://x.com", repl=u"[رابط]"), u"زرت[رابط]")
        # no space keeps ( and ) apart in tokenize(), so none is added
        self.assertEqual(normalize.replace_urls(u"(https://x.com)", repl=u""), u"()")
        # a replacement that is a special token itself
        text = normalize.replace_urls(u"زرتhttps://x.com اليوم", repl=u"@admin")
        self.assertEqual(text, u"زرت@admin اليوم")
        self.assertEqual(araby.tokenize(text), [u"زرت", u"@admin", u"اليوم"])

    def test_replace_urls_without_spaces(self):
        """Test replace_urls in a long text without spaces"""
        self.assertEqual(normalize.replace_urls(u"وhttps://x.com،" * 100), u"و _URL_،" * 100)

    def test_replace_safe_boundaries(self):
        """Test tokenize() gives the same tokens on each side of a safe boundary"""
        pieces = [u"كلمة", u"a", u"1.5", u" ", u"\n", u"@سارة", u"#وسم", u"https://x.com",
                  u"a@b.com", u".", u"،", u"'", u"\u064e",
                  # combining marks that are not harakat, and joiners
                  u"\u0656", u"\u06d6", u"\u08f0", u"\u0300", u"\u200c"]
        for parts in itertools.product(pieces, repeat=3):
            text = u"".join(parts)
            tokens = araby.tokenize(text, preserve_special_tokens=True)
            for cut in normalize._safe_boundaries(text):
                with self.subTest(text=text, cut=cut):
                    self.assertEqual(araby.tokenize(text[:cut], preserve_special_tokens=True)
                                     + araby.tokenize(text[cut:], preserve_special_tokens=True),
                                     tokens)

    def test_replace_urls_keeps_other_tokens(self):
        """Test replace_urls keeps text, emails, mentions and hashtags"""
        for text in [u"", u"اللغة العربية 3.14",
                     u"راسلني على ali@example.com",
                     u"info@www.example.com",
                     u"@userhttps://example.com",
                     u"شكرا @سارة #مصر"]:
            self.assertEqual(normalize.replace_urls(text), text)

    def test_replace_urls_one_token(self):
        """Test the placeholder stays one token in tokenize()"""
        text = normalize.replace_urls(u"زوروا https://example.com اليوم")
        self.assertEqual(araby.tokenize(text), [u"زوروا", u"_URL_", u"اليوم"])

    def test_replace_emails(self):
        """Test replace_emails on addresses, with the punctuation around them"""
        cases = [
            (u"راسلني على ali@example.com اليوم", u"راسلني على _EMAIL_ اليوم"),
            (u"البريد: first.last+tag@mail.example.org.", u"البريد: _EMAIL_."),
            (u"(o'brien@example.co.uk)", u"(_EMAIL_)"),
        ]
        for text, expected in cases:
            self.assertEqual(normalize.replace_emails(text), expected)

    def test_replace_emails_attached_word(self):
        """Test replace_emails separates the placeholder from attached words"""
        cases = [
            (u"راسلواsara@example.com", u"راسلوا _EMAIL_"),
            (u"على sara@example.comاليوم", u"على _EMAIL_ اليوم"),     # after it
        ]
        for text, expected in cases:
            self.assertEqual(normalize.replace_emails(text), expected)
        self.assertEqual(normalize.replace_emails(u"راسلواsara@example.comاليوم", repl=u""),
                         u"راسلوا اليوم")

    def test_replace_emails_without_spaces(self):
        """Test replace_emails in a long text without spaces"""
        self.assertEqual(normalize.replace_emails(u'{"email":"a@b.com"},' * 60),
                         u'{"email":"_EMAIL_"},' * 60)

    def test_replace_emails_keeps_other_tokens(self):
        """Test replace_emails keeps mentions, and addresses inside URLs"""
        for text in [u"شكرا @سارة",
                     u"https://example.com/?to=ali@example.com",
                     u"https://example.com/user@example.com",
                     u"ali@localhost",
                     u"1,2%x@a.com"]:    # 1,2 is a number: there is no address
            self.assertEqual(normalize.replace_emails(text), text)

    def test_replace_mentions(self):
        """Test replace_mentions on names in Arabic, with harakat, and in Latin"""
        cases = [
            (u"شكرا @سارة على المقال", u"شكرا _MENTION_ على المقال"),
            (u"@مُحَمَّد و @ali_99", u"_MENTION_ و _MENTION_"),
        ]
        for text, expected in cases:
            self.assertEqual(normalize.replace_mentions(text), expected)

    def test_replace_mentions_attached_word(self):
        """Test replace_mentions separates the placeholder from an attached word"""
        cases = [
            (u"شكرا و@سارة", u"شكرا و _MENTION_"),
            (u"كلمةُ@سارة", u"كلمةُ _MENTION_"),            # harakat
            (u"شكرا ك@user", u"شكرا ك _MENTION_"),
            (u"@sara's", u"_MENTION_ 's"),                  # after it
            (u"شكرا.@سارة", u"شكرا._MENTION_"),             # after punctuation
            (u"@سارة#وسم", u"_MENTION_ #وسم"),              # before a hashtag
            (u"@userhttps://example.com", u"_MENTION_://example.com"),  # as in tokenize()
            (u"ك" * 150 + u"@user", u"ك" * 150 + u" _MENTION_"),        # a long word
            (u"@user'" + u"ك" * 150, u"_MENTION_ '" + u"ك" * 150),
        ]
        for text, expected in cases:
            self.assertEqual(normalize.replace_mentions(text), expected)

    def test_replace_mentions_long_text(self):
        """Test replace_mentions next to long tokens and in a text without spaces"""
        cases = [
            (u"https://x.com/" + u"a" * 1200 + u"؟@user",
             u"https://x.com/" + u"a" * 1200 + u"؟_MENTION_"),
            (u"ك" * 1001 + u"@user", u"ك" * 1001 + u" _MENTION_"),
            (u"و@سارة،" * 150, u"و _MENTION_،" * 150),
        ]
        for text, expected in cases:
            self.assertEqual(normalize.replace_mentions(text), expected)

    def test_replace_mentions_repeated(self):
        """Test replace_mentions on the same mention, attached or not"""
        cases = [
            (u"@user نص @user", u"_MENTION_ نص _MENTION_"),
            (u"و@user @user", u"و _MENTION_ _MENTION_"),
            (u"@user@user", u"_MENTION_@user"),     # the second @ is not a mention
        ]
        for text, expected in cases:
            self.assertEqual(normalize.replace_mentions(text), expected)

    def test_replace_mentions_keeps_other_tokens(self):
        """Test replace_mentions keeps emails and URLs"""
        for text in [u"ali@example.com", u"https://example.com/@user",
                     u"https://example.com/@user#tag", u"12@user"]:
            self.assertEqual(normalize.replace_mentions(text), text)

    def test_replace_hashtags(self):
        """Test replace_hashtags on Arabic and Latin hashtags"""
        cases = [
            (u"أخبار #مصر اليوم", u"أخبار _HASHTAG_ اليوم"),
            (u"#اللغة_العربية #NLP", u"_HASHTAG_ _HASHTAG_"),
            (u"تابعوا و#وسم", u"تابعوا و _HASHTAG_"),        # attached word
            (u"@#وسم", u"@ _HASHTAG_"),                      # not @_HASHTAG_
            (u"#وسم#مصر", u"_HASHTAG_ _HASHTAG_"),           # one space, not two
        ]
        for text, expected in cases:
            self.assertEqual(normalize.replace_hashtags(text), expected)

    def test_replace_hashtags_keeps_other_tokens(self):
        """Test replace_hashtags keeps numbers, C# and the # of a URL"""
        for text in [u"المركز #1", u"لغة C#", u"https://example.com/#top",
                     u"https://example.com/@user#tag"]:
            self.assertEqual(normalize.replace_hashtags(text), text)

    def test_replace_hashtags_long_neighbor(self):
        """Test replace_hashtags next to a hashtag of more than 100 characters"""
        # the harakat are part of #مصر, so the second hashtag is attached to it
        for length in [100, 1200]:
            text = u"تابعوا #مصر" + u"\u064f" * length + u"#وسم'"
            self.assertEqual(normalize.replace_hashtags(text, repl=u""), u"تابعوا '")
            self.assertEqual(normalize.replace_hashtags(text),
                             u"تابعوا _HASHTAG_ _HASHTAG_ '")

    def test_replace_each_kind(self):
        """Test each replace function changes only its own kind in one text"""
        text = u"https://example.com user@example.com @user #tag"
        cases = [
            (normalize.replace_urls, u"_URL_ user@example.com @user #tag"),
            (normalize.replace_emails, u"https://example.com _EMAIL_ @user #tag"),
            (normalize.replace_mentions, u"https://example.com user@example.com _MENTION_ #tag"),
            (normalize.replace_hashtags, u"https://example.com user@example.com @user _HASHTAG_"),
        ]
        for function, expected in cases:
            self.assertEqual(function(text), expected)

    def test_replace_keeps_token_boundaries(self):
        """Test the text tokenizes as before, with the placeholder in place of the token"""
        kinds = [
            (normalize.replace_urls, u"_URL_", araby.URL_PATTERN),
            (normalize.replace_emails, u"_EMAIL_", araby.EMAIL_PATTERN),
            (normalize.replace_mentions, u"_MENTION_", araby.MENTION_PATTERN),
            (normalize.replace_hashtags, u"_HASHTAG_", araby.HASHTAG_PATTERN),
        ]
        texts = [u"زرتhttps://x.com اليوم", u"راسلواsara@example.comاليوم",
                 u"شكرا و@سارة وكلمةُ@علي.@user", u"تابعوا و#وسم #مصر",
                 u"@sara's (https://x.com/#top) ١٢@user", u"@سارة#وسم#مصر",
                 u"@#وسم .https://x.com.", u"و@user @user@user",
                 u"ك" * 150 + u"@user", u"@user'" + u"ك" * 150, u"1,2%x@a.com",
                 u"#م" + u"\u064f" * 99 + u"#م'", u"#" + u"\u0640" * 100 + u"#م'",
                 u"https://x.com/a@b.com#t@u", u"12.5a@b.com", u"@a@b#c#د",
                 u"https://x.com).،", u"وhttps://x.comو", u"وa@b.comو", u"و@سارة،و#وسم"]
        for function, placeholder, pattern in kinds:
            for text in texts:
                with self.subTest(placeholder=placeholder, text=text):
                    expected = [placeholder if re.fullmatch(pattern, token) else token
                                for token in araby.tokenize(text, preserve_special_tokens=True)]
                    self.assertEqual(araby.tokenize(function(text), preserve_special_tokens=True),
                                     expected)

    def test_replace_chained(self):
        """Test the four replace functions one after the other"""
        text = u"راسلواsara@x.comو@سارة،و#وسم،https://x.com/#top،@علي#مصر"
        text = normalize.replace_hashtags(normalize.replace_mentions(
            normalize.replace_emails(normalize.replace_urls(text))))
        self.assertEqual(text, u"راسلوا _EMAIL_ و _MENTION_،و _HASHTAG_،_URL_،_MENTION_ _HASHTAG_")
        self.assertEqual(araby.tokenize(text),
                         [u"راسلوا", u"_EMAIL_", u"و", u"_MENTION_", u"،", u"و", u"_HASHTAG_",
                          u"،", u"_URL_", u"،", u"_MENTION_", u"_HASHTAG_"])

    def test_normalize_searchtext(self):
        """Test that ALEF MAKSURA becomes YEH, as the docstring states"""
        self.assertEqual(
            normalize.normalize_searchtext(u"أستشتري دمـــى آلية لأبنائك قبل الإغلاق"),
            u"استشتري دمي اليه لابناءك قبل الاغلاق")
        self.assertEqual(normalize.normalize_searchtext(u"على مدرسة"), u"علي مدرسه")

    def test_reduce_repeated_letters(self):
        """Test reduce_repeated_letters on elongated words and laughter"""
        cases = [
            ("هههههههه", "ههه"),
            ("واااااو", "واااو"),
            ("جمييييييل", "جميييل"),
            ("لااااا", "لااا"),
            ("ممتااااز", "ممتاااز"),
            ("حلووو", "حلووو"),                       # a run of 3 is kept
            ("قال: ههههههه، جمييييل!", "قال: ههه، جميييل!"),
            ("ه" * 100000, "ههه"),
        ]
        for text, expected in cases:
            self.assertEqual(normalize.reduce_repeated_letters(text), expected)

    def test_reduce_repeated_letters_max_repeat(self):
        """Test reduce_repeated_letters with another max_repeat"""
        cases = [
            ("هههههههه", 2, "هه"),
            ("واااااو", 2, "وااو"),
            ("جمييييييل", 2, "جمييل"),
            ("لااااا", 2, "لاا"),
            ("ممتااااز", 2, "ممتااز"),
            ("مممننن", 2, "ممنن"),                    # each run on its own
            ("هههه", 10, "هههه"),                     # a run shorter than max_repeat
        ]
        for text, max_repeat, expected in cases:
            self.assertEqual(normalize.reduce_repeated_letters(text, max_repeat=max_repeat),
                             expected)

    def test_reduce_repeated_letters_sentences(self):
        """Test reduce_repeated_letters on informal sentences"""
        cases = [
            ("آآآآه يا ليل", "آآآه يا ليل", "آآه يا ليل"),
            ("ياااا ليل", "يااا ليل", "ياا ليل"),
            ("حبييييبتي", "حبيييبتي", "حبييبتي"),
            ("سلاااام", "سلااام", "سلاام"),
            ("ممممم", "ممم", "مم"),
            ("يااااا سَلااااممم", "يااا سَلاااممم", "ياا سَلاامم"),
            ("حلووووووو مررررة", "حلووو مرررة", "حلوو مررة"),
            ("لااااااا بجد؟", "لااا بجد؟", "لاا بجد؟"),
            ("مُممممممم مش عارف", "مُممم مش عارف", "مُمم مش عارف"),
            ("إزااااي كدههههه", "إزاااي كدههه", "إزااي كدهه"),
            ("جميللللللل جداً", "جميللل جداً", "جميلل جداً"),
        ]
        for text, expected_3, expected_2 in cases:
            with self.subTest(text=text):
                self.assertEqual(normalize.reduce_repeated_letters(text), expected_3)
                self.assertEqual(normalize.reduce_repeated_letters(text, max_repeat=2), expected_2)

    def test_reduce_repeated_letters_keeps_other_characters(self):
        """Test reduce_repeated_letters keeps what is not an Arabic letter"""
        for text in ["", "جمــــيل", "!!!!!!", "؟؟؟؟", "😂😂😂😂", "coooool www.x.com III",
                     "١١١١١ 11111"]:
            self.assertEqual(normalize.reduce_repeated_letters(text, max_repeat=2), text)
        # tatweel hides a repeat: strip it first
        self.assertEqual(normalize.reduce_repeated_letters("جمييــيييل"), "جمييــيييل")
        text = normalize.strip_tatweel("جمييــيييل")
        self.assertEqual(normalize.reduce_repeated_letters(text), "جميييل")

    def test_reduce_repeated_letters_keeps_marks_in_place(self):
        """Test reduce_repeated_letters never moves a mark to another letter"""
        cases = [
            ("ممممممَ", 3, "ممممَ"),           # five plain Meem, then Meem with Fatha
            ("ممممَ", 2, "مممَ"),              # three plain Meem, then Meem with Fatha
            ("مممممۡ", 3, "ممممۡ"),            # four plain Meem, then a Quranic sukun
            ("مممم\u0360", 2, "ممم\u0360"),    # a combining mark of another script
        ]
        for text, max_repeat, expected in cases:
            self.assertEqual(normalize.reduce_repeated_letters(text, max_repeat=max_repeat),
                             expected)

    def test_reduce_repeated_letters_mark_boundaries(self):
        """Test the first and last code point of each range of marks"""
        marks = ["\u0610", "\u061a", "\u064b", "\u065f", "\u0670", "\u06d6", "\u06dc",
                 "\u06df", "\u06e4", "\u06e7", "\u06e8", "\u06ea", "\u06ed", "\u0898",
                 "\u089f", "\u08ca", "\u08e1", "\u08e3", "\u08ff", "\U00010efd",
                 "\U00010eff", "\u0300", "\u036f", "\u1ab0", "\u1aff", "\u1dc0", "\u1dff",
                 "\u20d0", "\u20ff", "\ufe20", "\ufe2f"]
        for mark in marks:
            with self.subTest(mark="U+%04X" % ord(mark)):
                # the mark stays on the last Meem, which is not part of the run
                self.assertEqual(normalize.reduce_repeated_letters("مممم" + mark, max_repeat=2),
                                 "ممم" + mark)
        # not marks: tatweel, end of ayah, small Waw, Arabic comma
        for char in ["\u0640", "\u06dd", "\u06e5", "\u060c"]:
            with self.subTest(char="U+%04X" % ord(char)):
                self.assertEqual(normalize.reduce_repeated_letters("مممم" + char, max_repeat=2),
                                 "مم" + char)


    def test_reduce_repeated_letters_max_repeat_below_2(self):
        """Test reduce_repeated_letters rejects a max_repeat below 2"""
        for max_repeat in (1, 0, -1):
            with self.assertRaises(ValueError):
                normalize.reduce_repeated_letters("ههه", max_repeat=max_repeat)
        with self.assertRaises(ValueError):
            normalize.reduce_repeated_letters("", max_repeat=1)

    def test_reduce_repeated_letters_keeps_words(self):
        """Test reduce_repeated_letters keeps words with the same letter twice"""
        for word in ["الله", "الليل", "مما", "إنني"]:
            self.assertEqual(normalize.reduce_repeated_letters(word, max_repeat=2), word)


    def test_reduce_repeated_letters_max_repeat_not_an_integer(self):
        """Test reduce_repeated_letters rejects a max_repeat that is not an integer"""
        for max_repeat in (2.5, 2.0, "2", None):
            for text in ("هههه", "abc"):
                with self.subTest(max_repeat=max_repeat, text=text):
                    with self.assertRaises(TypeError):
                        normalize.reduce_repeated_letters(text, max_repeat=max_repeat)
        # True and False are integers below 2
        for max_repeat in (True, False):
            with self.assertRaises(ValueError):
                normalize.reduce_repeated_letters("هههه", max_repeat=max_repeat)


    def test_reduce_repeated_letters_harakat(self):
        """Test reduce_repeated_letters on letters with marks"""
        cases = [
            ("يَيَيَيَيَ", 2, "يَيَ"),
            ("يَيَيَيَيَ", 3, "يَيَيَ"),
            ("حُلووووو", 2, "حُلوو"),
            ("مُممم", 2, "مُمم"),                  # the first Meem, with a Damma, is not a repeat
            ("مَّمَّمَّ", 2, "مَّمَّ"),                # a unit with two marks
            ("مَمَمَمُمُمُ", 2, "مَمَمُمُ"),
            ("مَمَمَمَّ", 2, "مَمَمَّ"),          # the last Meem, with a shadda, is not a repeat
            ("ووُوُوُو", 2, "ووُوُو"),          # a plain Waw is not a repeat of a Waw with Damma
            ("مُحَمَّد", 2, "مُحَمَّد"),
            ("مُمٌمًمَمَمٌ", 2, "مُمٌمًمَمَمٌ"),    # different harakat
            ("\u0627\u0653" * 4 + "ه", 3, "\u0627\u0653" * 3 + "ه"),   # alef and Maddah above
            ("هَ" * 100000, 3, "هَهَهَ"),
        ]
        for text, max_repeat, expected in cases:
            with self.subTest(text=text[:12]):
                self.assertEqual(normalize.reduce_repeated_letters(text, max_repeat=max_repeat),
                                 expected)
        # different harakat hide a repeat: strip them first
        text = normalize.strip_tashkeel("مُمٌمًمَمَمٌ")
        self.assertEqual(normalize.reduce_repeated_letters(text), "ممم")

    def test_reduce_repeated_letters_mark_order(self):
        """Test reduce_repeated_letters compares units code point by code point"""
        shadda_fatha, fatha_shadda = "\u0645\u0651\u064e", "\u0645\u064e\u0651"
        mixed = (shadda_fatha + fatha_shadda) * 2
        self.assertEqual(normalize.reduce_repeated_letters(mixed, max_repeat=2), mixed)
        # NFC puts the marks in one order
        self.assertEqual(normalize.reduce_repeated_letters(unicodedata.normalize("NFC", mixed),
                                                    max_repeat=2), fatha_shadda * 2)



    def test_normalize_hamza_keeps_the_alef_forms_that_are_not_hamza(self):
        """Alef Maksura and the superscript Alef are not Hamza forms"""
        self.assertEqual(normalize.normalize_hamza(u"على"), u"على")
        self.assertEqual(normalize.normalize_hamza(u"مستشفى"), u"مستشفى")
        self.assertEqual(normalize.normalize_hamza(u"هٰذا"), u"هٰذا")

    def test_normalize_hamza_still_converts_the_hamza_forms(self):
        """The forms the docstring lists still collapse"""
        self.assertEqual(
            normalize.normalize_hamza(u"أهؤلاء من أولئكُ"),
            u"اهءلاء من اولءكُ")
        self.assertEqual(normalize.normalize_hamza(u"آمن إسلام"), u"امن اسلام")

    def test_normalize_hamza_folds_alef_wasla(self):
        """Alef Wasla becomes a bare Alef, as strip_quranic_marks does"""
        self.assertEqual(normalize.normalize_hamza(u"ٱلرحمن"), u"الرحمن")
        self.assertEqual(normalize.normalize_hamza(u"ٱلْحَمْدُ"), u"الْحَمْدُ")

    def test_normalize_searchtext_drops_the_superscript_alef(self):
        """A word written with a superscript Alef matches it written without"""
        self.assertEqual(normalize.normalize_searchtext(u"هٰذا"), u"هذا")
        self.assertEqual(
            normalize.normalize_searchtext(u"الرَّحْمَٰنِ"), u"الرحمن")


if __name__ == '__main__':
    unittest.main()
