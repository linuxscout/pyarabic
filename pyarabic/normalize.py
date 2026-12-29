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
