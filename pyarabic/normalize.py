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
