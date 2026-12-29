#!/usr/bin/python
# -*- coding=utf-8 -*-
"""
Normalize
Utility functions used by to prepare an arabic text to search and index.
@author: Taha Zerrouki <taha_zerrouki at gmail dot com>
@author: Taha Zerrouki
@contact: taha dot zerrouki at gmail dot com
@copyright: Arabtechies, Arabeyes, Taha Zerrouki
@license: GPL
@date:2017/02/15
@version:0.3
"""
from __future__ import (
    absolute_import,
    print_function,
    unicode_literals,
    division,
)
import re
try:
    import araby as arabconst

except:
    from . import araby as arabconst

######################################################################
#{ Indivudual Functions
######################################################################

#--------------------------------------
def strip_tashkeel(text):
    """Strip vowel from a text and return a result text.
    The stripped marks are :
        - FATHA, DAMMA, KASRA
        - SUKUN
        - SHADDA
        - FATHATAN, DAMMATAN, KASRATAN, , , .
    Example:
        >>> text=u"الْعَرَبِيّةُ"
        >>> strip_tashkeel(text)
        العربية

    @param text: arabic text.
    @type text: unicode.
    @return: return a stripped text.
    @rtype: unicode.
    """
    return arabconst.strip_tashkeel(text)


#strip tatweel from a text and return a result text
#--------------------------------------
def strip_tatweel(text):
    """
    Strip tatweel from a text and return a result text.

    Example:
        >>> text=u"العـــــربية"
        >>> strip_tatweel(text)
        العربية

    @param text: arabic text.
    @type text: unicode.
    @return: return a stripped text.
    @rtype: unicode.
    """
    return arabconst.strip_tatweel(text)


#--------------------------------------
# A run of the same Arabic letter, as in an elongated word (جمييييل) or in
# laughter (ههههه). A letter and its marks form one unit, and only
# consecutive identical units are a run: يَيَيَيَ is a run, مُمٌمًمَ is not.
# A unit is never cut, so a mark is never removed or moved to another letter.
# The marks are listed explicitly, so they are the same on every Python
# version: the Arabic combining marks up to Unicode 15.1 (harakat, shadda,
# sukun, superscript alef, Maddah and hamza above and below, and Quranic
# marks), and the combining marks of other scripts that strip_decoration()
# removes, as in decorated text (ال͠ع͠رب).
_COMBINING_MARKS = (r"\u0610-\u061A\u064B-\u065F\u0670\u06D6-\u06DC\u06DF-\u06E4"
                    r"\u06E7\u06E8\u06EA-\u06ED\u0898-\u089F\u08CA-\u08E1\u08E3-\u08FF"
                    r"\U00010EFD-\U00010EFF"
                    r"\u0300-\u036F\u1AB0-\u1AFF\u1DC0-\u1DFF\u20D0-\u20FF\uFE20-\uFE2F")
REPEATED_LETTER_PATTERN = re.compile(r"([%s][%s]*)(?:\1(?![%s]))+"
                                     % (arabconst.LETTERS, _COMBINING_MARKS, _COMBINING_MARKS))


def reduce_repeated_letters(text, max_repeat=3):
    """
    Reduce a run of the same Arabic letter to at most max_repeat letters, as
    in elongated words and laughter in informal text such as social media.
    The elongation carries meaning (emphasis, laughter, hesitation), and this
    removes some of it.

    Only Arabic letters are reduced: tatweel, digits, punctuation, emoji and
    Latin letters are kept. A letter and its combining marks form one unit.
    Only consecutive identical units are considered repetitions, so marks
    are never removed or moved. Units are compared code point by code
    point: normalize the text first (NFC) if the order of its marks varies.
    Tatweel and different harakat hide a repeat: strip them first with
    strip_tatweel() and strip_tashkeel().

    max_repeat is an integer of at least 2, as some words have the same
    letter twice: الله, الليل, مما.

    Example:
        >>> reduce_repeated_letters("هههههههه")
        ههه
        >>> reduce_repeated_letters("جمييييييل", max_repeat=2)
        جمييل
        >>> reduce_repeated_letters("يَيَيَيَيَ", max_repeat=2)
        يَيَ

    @param text: arabic text.
    @type text: unicode.
    @param max_repeat: the most times a letter is repeated. Default 3.
    @type max_repeat: int.
    @return: return a reduced text.
    @rtype: unicode.
    @raise TypeError: if max_repeat is not an integer.
    @raise ValueError: if max_repeat is less than 2.

    """
    if not isinstance(max_repeat, int):
        raise TypeError("max_repeat must be an integer, not %r" % (max_repeat,))
    if max_repeat < 2:
        raise ValueError("max_repeat must be at least 2, not %r" % (max_repeat,))
    if not text:
        return text

    def shorten(match):
        unit = match.group(1)
        return unit * min(len(match.group()) // len(unit), max_repeat)
    return REPEATED_LETTER_PATTERN.sub(shorten, text)


#--------------------------------------
def normalize_hamza(text):
    """Normalize Hamza forms into one form, and return a result text.
    The converted letters are :
        - The converted lettersinto HAMZA are: WAW_HAMZA,YEH_HAMZA
        - The converted lettersinto ALEF are: ALEF_MADDA,
        ALEF_HAMZA_ABOVE, ALEF_HAMZA_BELOW ,HAMZA_ABOVE, HAMZA_BELOW

    Example:
        >>> text=u"أهؤلاء من أولئكُ"
        >>> normalize_hamza(text)
        اهءلاء من اولءكُ

    @param text: arabic text.
    @type text: unicode.
    @return: return a converted text.
    @rtype: unicode.
    """
    text = arabconst.ALEFAT_PATTERN.sub(arabconst.ALEF, text)
    return arabconst.HAMZAT_PATTERN.sub(arabconst.HAMZA, text)

#--------------------------------------
def normalize_lamalef(text):
    """Normalize Lam Alef ligatures into two letters (LAM and ALEF),
    and return a result text.
    Some systems present lamAlef ligature as a single letter,
    this function convert it into two letters,
    The converted letters into  LAM and ALEF are :
        - LAM_ALEF, LAM_ALEF_HAMZA_ABOVE, LAM_ALEF_HAMZA_BELOW,
         LAM_ALEF_MADDA_ABOVE

    Example:
        >>> text=u"لانها لالئ الاسلام"
        >>> normalize_lamalef(text)
        لانها لالئ الاسلام

    @param text: arabic text.
    @type text: unicode.
    @return: return a converted text.
    @rtype: unicode.
    """
    return arabconst.normalize_ligature(text)
#--------------------------------------
def normalize_spellerrors(text):
    """Normalize some spellerrors like,
    TEH_MARBUTA into HEH,ALEF_MAKSURA into YEH, and return
    a result text.
    In some context users omit the difference between TEH_MARBUTA
    and HEH, and ALEF_MAKSURA and YEh.
    The conversions are:
        - TEH_MARBUTA into HEH
        - ALEF_MAKSURA into YEH

    Example:
        >>> text=u"اشترت سلمى دمية وحلوى"
        >>> normalize_spellerrors(text)
        اشترت سلمي دميه وحلوي

    @param text: arabic text.
    @type text: unicode.
    @return: return a converted text.
    @rtype: unicode.
    """
    text = re.sub(u'[%s]' % arabconst.TEH_MARBUTA, arabconst.HEH, text)
    return re.sub(u'[%s]' % arabconst.ALEF_MAKSURA, arabconst.YEH, text)

#--------------------------------------
# Quranic marks: honorific signs, Maddah above, waqf signs and small high
# letters, small Waw and Yeh, end of ayah, rub el hizb and sajdah signs,
# the overline that some texts draw over the words of a sajdah verse
# (U+0305 COMBINING OVERLINE), and the Quranic marks of Arabic Extended-A
QURANIC_MARKS = r"[\u0305\u0610-\u061A\u0653\u06D6-\u06ED\u08D3-\u08FF]"
# A mark written as a separate word, as waqf signs are in Tanzil text, is
# removed with one space: the space after it at the start of a line, the
# space before it elsewhere.
QURANIC_MARKS_PATTERN = re.compile(r"^%s+(?: |$)| %s+(?= |$)|%s"
                                   % (QURANIC_MARKS, QURANIC_MARKS, QURANIC_MARKS),
                                   re.MULTILINE)
# Alef with Madda used as a prolongation (madd) sign in Uthmani text:
# before a Hamza, or at the end of a word
MADD_ALEF_PATTERN = re.compile(r"%s(?=[%s]|[^\u0621-\u064A]|$)"
                               % (arabconst.ALEF_MADDA, "".join(arabconst.HAMZAT)))
# Tatweel used in Uthmani text only to carry a Small Alef, a small Waw or a
# small Yeh
TATWEEL_CARRIER_PATTERN = re.compile(r"%s(?=[\u0670\u06E5-\u06E7])" % arabconst.TATWEEL)

def strip_quranic_marks(text):
    """Strip Quranic marks from a text, and convert the Uthmani spelling
    marks into standard spelling. Harakat and Shadda are kept.
    The changes are :
        - Quranic marks are removed: Maddah above, waqf signs, small high
          letters, small Waw and small Yeh, end of ayah, rub el hizb and
          sajdah signs, and the overline drawn over the words of a sajdah
          verse.
        - Alef Wasla becomes Alef: ٱ -> ا
        - Small Alef with Maddah becomes Alef: ٰٓ -> ا
        - Alef with Madda used as a prolongation sign, before a Hamza or
          at the end of a word, becomes Alef: يَشَآءُ -> يَشَاءُ
        - Sukun on Alef (silent Alef) is removed: اْ -> ا
        - Tatweel that only carries a Small Alef or a small letter is
          removed: الْعَـٰلَمِينَ -> الْعَٰلَمِينَ
    The Small Alef alone is kept, as in عَلَىٰ.
    A mark written as a separate word, such as a waqf sign, is removed
    with the space before it.
    Small Waw and small Yeh are removed even where the standard spelling
    writes a full letter: دَاوُۥدَ gives دَاوُدَ, not داوود.

    Example:
        >>> text = u"وَلَمْ يَكُن لَّهُۥ كُفُوًا أَحَدٌۢ"
        >>> strip_quranic_marks(text)
        وَلَمْ يَكُن لَّهُ كُفُوًا أَحَدٌ
        >>> text = u"فَسَبِّحْ بِحَمْدِ رَبِّكَ وَٱسْتَغْفِرْهُ ۚ إِنَّهُۥ كَانَ تَوَّابًۢا"
        >>> strip_quranic_marks(text)
        فَسَبِّحْ بِحَمْدِ رَبِّكَ وَاسْتَغْفِرْهُ إِنَّهُ كَانَ تَوَّابًا

    @param text: arabic text.
    @type text: unicode.
    @return: return a stripped text.
    @rtype: unicode.
    """
    if not text:
        return text
    text = text.replace(arabconst.ALEF_WASLA, arabconst.ALEF)
    text = TATWEEL_CARRIER_PATTERN.sub('', text)
    text = text.replace(arabconst.SMALL_ALEF + arabconst.MADDA_ABOVE, arabconst.ALEF)
    text = QURANIC_MARKS_PATTERN.sub('', text)
    text = MADD_ALEF_PATTERN.sub(arabconst.ALEF, text)
    text = text.replace(arabconst.ALEF + arabconst.SUKUN, arabconst.ALEF)
    return text

#--------------------------------------
# Decoration added to Arabic letters: Heh Goal used as a fake tatweel (and its
# presentation forms), non-Arabic combining marks, harakat, Small Alef and
# tatweel. The combining Hamza above and below (U+0654, U+0655) are kept.
DECORATION_PATTERN = re.compile(r"[\u06C1\uFBA6-\uFBA9"
                                r"\u0300-\u036F\u1AB0-\u1AFF\u1DC0-\u1DFF\u20D0-\u20FF\uFE20-\uFE2F"
                                r"\u064B-\u0653\u0656-\u065F\u0670\u0640]")

def strip_decoration(text):
    """Strip decoration added to Arabic letters, as in decorated names
    on social media. The stripped marks are :
        - Heh Goal used as a fake tatweel: الہلہغہة -> اللغة
        - Non-Arabic combining marks: ال͠ل͠غ͠ة -> اللغة
        - Harakat, Shadda and Small Alef, which decoration tools add
          freely: الہٰلہٰغة -> اللغة
        - Tatweel
    Harakat are removed too, so this function is meant for decorated
    text, not for vocalized text.
    Symbols such as hearts are not removed.

    Example:
        >>> text = u"الہلہغہة ال͠ع͠رب͠ي͠ة"
        >>> strip_decoration(text)
        اللغة العربية

    @param text: arabic text.
    @type text: unicode.
    @return: return a stripped text.
    @rtype: unicode.
    """
    if not text:
        return text
    return DECORATION_PATTERN.sub('', text)

#--------------------------------------
# Emoji, from the Unicode 18.0 emoji data (emoji-data.txt): the
# Extended_Pictographic characters, including the code points Unicode keeps
# for future emoji, the regional indicators of flags, and the skin tones.
EMOJI_CHARS = (r"\u231A\u231B\u23E9-\u23EC\u23F0\u23F3\u25FD\u25FE"
               r"\u2600-\u2604\u260E\u2611\u2614\u2615\u2618\u261D\u2620"
               r"\u2622\u2623\u2626\u262A\u262E\u262F\u2638-\u263A\u2640\u2642"
               r"\u2648-\u2653\u265F\u2660\u2663\u2665\u2666\u2668\u267B"
               r"\u267E\u267F\u2692-\u2697\u2699\u269B\u269C\u26A0\u26A1\u26A7"
               r"\u26AA\u26AB\u26B0\u26B1\u26BD\u26BE\u26C4\u26C5\u26C8"
               r"\u26CE\u26CF\u26D1\u26D3\u26D4\u26E9\u26EA\u26F0-\u26F5"
               r"\u26F7-\u26FA\u26FD\u2702\u2705\u2708-\u270D\u270F\u2712"
               r"\u2714\u2716\u271D\u2721\u2728\u2733\u2734\u2744\u2747\u274C"
               r"\u274E\u2753-\u2755\u2757\u2763\u2764\u2795-\u2797\u27A1"
               r"\u27B0\u27BF\u2B05-\u2B07\u2B1B\u2B1C\u2B50\u2B55\U0001F004"
               r"\U0001F02C-\U0001F02F\U0001F094-\U0001F09F"
               r"\U0001F0AF\U0001F0B0\U0001F0C0\U0001F0CF\U0001F0D0"
               r"\U0001F0F6-\U0001F0FF\U0001F170\U0001F171\U0001F17E\U0001F17F"
               r"\U0001F18E\U0001F191-\U0001F19A\U0001F1AF-\U0001F1FF"
               r"\U0001F201-\U0001F20F\U0001F21A\U0001F22F"
               r"\U0001F232-\U0001F23A\U0001F23C-\U0001F23F"
               r"\U0001F249-\U0001F25F\U0001F266-\U0001F321"
               r"\U0001F324-\U0001F393\U0001F396\U0001F397"
               r"\U0001F399-\U0001F39B\U0001F39E-\U0001F3F0"
               r"\U0001F3F3-\U0001F3F5\U0001F3F7-\U0001F4FD"
               r"\U0001F4FF-\U0001F53D\U0001F549-\U0001F54E"
               r"\U0001F550-\U0001F567\U0001F56F\U0001F570"
               r"\U0001F573-\U0001F57A\U0001F587\U0001F58A-\U0001F58D"
               r"\U0001F590\U0001F595\U0001F596\U0001F5A4\U0001F5A5\U0001F5A8"
               r"\U0001F5B1\U0001F5B2\U0001F5BC\U0001F5C2-\U0001F5C4"
               r"\U0001F5D1-\U0001F5D3\U0001F5DC-\U0001F5DE\U0001F5E1"
               r"\U0001F5E3\U0001F5E8\U0001F5EF\U0001F5F3\U0001F5FA-\U0001F64F"
               r"\U0001F680-\U0001F6C5\U0001F6CB-\U0001F6D2"
               r"\U0001F6D5-\U0001F6E5\U0001F6E9\U0001F6EB-\U0001F6F0"
               r"\U0001F6F3-\U0001F6FF\U0001F7DC-\U0001F7F0"
               r"\U0001F80C-\U0001F80F\U0001F848-\U0001F84F"
               r"\U0001F85A-\U0001F85F\U0001F888-\U0001F88F"
               r"\U0001F8AE\U0001F8AF\U0001F8BC-\U0001F8BF"
               r"\U0001F8C2-\U0001F8CF\U0001F8D9-\U0001F8FF"
               r"\U0001F90C-\U0001F93A\U0001F93C-\U0001F945"
               r"\U0001F947-\U0001F9FF\U0001FA58-\U0001FA5F"
               r"\U0001FA6E-\U0001FAFF\U0001FC00-\U0001FFFD")
# Extended_Pictographic characters that are text by default and outside the
# symbol blocks (copyright, trade mark, arrows, media buttons...): they are
# emoji only when followed by the variation selector U+FE0F.
EMOJI_TEXT_SYMBOLS = (r"\u00A9\u00AE\u203C\u2049\u2122\u2139\u2194-\u2199"
                      r"\u21A9\u21AA\u2328\u23CF\u23ED-\u23EF\u23F1\u23F2"
                      r"\u23F8-\u23FA\u24C2\u25AA\u25AB\u25B6\u25C0"
                      r"\u25FB\u25FC\u2934\u2935\u3030\u303D\u3297\u3299")
EMOJI_MODIFIERS = r"\uFE0E\uFE0F\U0001F3FB-\U0001F3FF\U000E0020-\U000E007F"
# One emoji: a keycap, a text symbol with U+FE0F, or an emoji with its
# modifiers. In a zero width joiner sequence, a text symbol needs no U+FE0F.
EMOJI_UNIT = (r"(?:[#*0-9]\uFE0F?\u20E3|[%s]\uFE0F|[%s][%s]*)"
              % (EMOJI_TEXT_SYMBOLS, EMOJI_CHARS, EMOJI_MODIFIERS))
EMOJI_SEQUENCE = (r"%s(?:\u200D(?:%s|[%s][%s]*))*\u200D?"
                  % (EMOJI_UNIT, EMOJI_UNIT, EMOJI_TEXT_SYMBOLS, EMOJI_MODIFIERS))
# An emoji is removed with one space: the space after it at the start of a
# line, the space before it elsewhere.
EMOJI_PATTERN = re.compile(r"^(?:%s)+ ?| ?%s" % (EMOJI_SEQUENCE, EMOJI_SEQUENCE),
                           re.MULTILINE)

def strip_emoji(text):
    """Strip emoji from a text: single emoji, emoji with a skin tone,
    joined sequences such as families, flags and keycaps.
    Symbols that are text by default, such as the copyright sign and
    arrows, are removed only when they are shown as emoji (followed by
    U+FE0F).
    Other symbols, such as ★ ✓ ➤ ❶, are kept.
    An emoji is removed with the space that separated it from the text:
    the space after it at the start of a line, the space before it
    elsewhere.

    Example:
        >>> text = u"عائلة👨‍👩‍👧‍👦 ومهندس👩🏽‍💻"
        >>> strip_emoji(text)
        عائلة ومهندس

    @param text: arabic text.
    @type text: unicode.
    @return: return a stripped text.
    @rtype: unicode.
    """
    if not text:
        return text
    return EMOJI_PATTERN.sub('', text)

######################################################################
#{ Normalize One Function
######################################################################

def normalize_searchtext(text):
    """Normalize input text and return a result text.
    Normalize a text by :
        - strip tashkeel
        - strip tatweel
        - normalize  Hamza
        - normalize Lam Alef.
        - normalize Teh Marbuta and Alef Maksura
    Example:
        >>> text=u'أستشتري دمـــى آلية لأبنائك قبل الإغلاق'
        >>> normalize_searchtext(text)
        استشتري دمي اليه لابناءك قبل الاغلاق

    @param text: arabic text.
    @type text: unicode.
    @return: return a normalized text.
    @rtype: unicode.
    """
    text = strip_tashkeel(text)
    text = strip_tatweel(text)
    text = normalize_lamalef(text)
    text = normalize_spellerrors(text)
    text = normalize_hamza(text)
    return text
