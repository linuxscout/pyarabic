#!/usr/bin/python
# -*- coding: UTF-8 -*-
"""
Arabic unshape letters
Allow to convert standard text to forms in programs which doesn't support arabic letters rendering
@author: Taha Zerrouki
@contact: taha dot zerrouki at gmail dot com
@copyright: Arabtechies,  Arabeyes,   Taha Zerrouki
@license: GPL
@date:2017/02/14
@version: 0.3
"""
from __future__ import unicode_literals    # at top of module
import re
import unicodedata

# Numbers and Latin words are written from left to right in Arabic text too, so
# they are not reversed. The separators of a number have a digit on both sides.
_DIGIT = u'0-9\u0660-\u0669\u06f0-\u06f9'
LEFT_TO_RIGHT_PATTERN = re.compile(u'([%sA-Za-z]+(?:[.,:/\u066b\u066c][%s]+)*)' % (_DIGIT, _DIGIT))

UNSHAPING_TABLE = {
    u'\uFEA1':u'\u062D',
    u'\uFEA3':u'\u062D',
    u'\uFEA4':u'\u062D',
    u'\uFEA2':u'\u062D',
    u'\uFEA5':u'\u062E',
    u'\uFEA7':u'\u062E',
    u'\uFEA8':u'\u062E',
    u'\uFEA6':u'\u062E',
    u'\uFEA9':u'\u062F',
    u'\uFEAA':u'\u062F',
    u'\uFE95':u'\u062A',
    u'\uFE97':u'\u062A',
    u'\uFE98':u'\u062A',
    u'\uFE96':u'\u062A',
    u'\uFE99':u'\u062B',
    u'\uFE9B':u'\u062B',
    u'\uFE9C':u'\u062B',
    u'\uFE9A':u'\u062B',
    u'\uFE9D':u'\u062C',
    u'\uFE9F':u'\u062C',
    u'\uFEA0':u'\u062C',
    u'\uFE9E':u'\u062C',
    u'\uFEC5':u'\u0638',
    u'\uFEC7':u'\u0638',
    u'\uFEC8':u'\u0638',
    u'\uFEC6':u'\u0638',
    u'\uFEE9':u'\u0647',
    u'\uFEEB':u'\u0647',
    u'\uFEEC':u'\u0647',
    u'\uFEEA':u'\u0647',
    u'\uFEAB':u'\u0630',
    u'\uFEAC':u'\u0630',
    u'\uFED9':u'\u0643',
    u'\uFEDB':u'\u0643',
    u'\uFEDC':u'\u0643',
    u'\uFEDA':u'\u0643',
    u'\uFEC1':u'\u0637',
    u'\uFEC3':u'\u0637',
    u'\uFEC4':u'\u0637',
    u'\uFEC2':u'\u0637',
    u'\uFEE5':u'\u0646',
    u'\uFEE7':u'\u0646',
    u'\uFEE8':u'\u0646',
    u'\uFEE6':u'\u0646',
    u'\uFEB5':u'\u0634',
    u'\uFEB7':u'\u0634',
    u'\uFEB8':u'\u0634',
    u'\uFEB6':u'\u0634',
    u'\uFEDD':u'\u0644',
    u'\uFEDF':u'\u0644',
    u'\uFEE0':u'\u0644',
    u'\uFEDE':u'\u0644',
    u'\uFEE1':u'\u0645',
    u'\uFEE3':u'\u0645',
    u'\uFEE4':u'\u0645',
    u'\uFEE2':u'\u0645',
    u'\uFED5':u'\u0642',
    u'\uFED7':u'\u0642',
    u'\uFED8':u'\u0642',
    u'\uFED6':u'\u0642',
    u'\uFECD':u'\u063A',
    u'\uFECF':u'\u063A',
    u'\uFED0':u'\u063A',
    u'\uFECE':u'\u063A',
    u'\u0640':u'\u0640',
    u'\uFEBD':u'\u0636',
    u'\uFEBF':u'\u0636',
    u'\uFEC0':u'\u0636',
    u'\uFEBE':u'\u0636',
    u'\uFED1':u'\u0641',
    u'\uFED3':u'\u0641',
    u'\uFED4':u'\u0641',
    u'\uFED2':u'\u0641',
    u'\uFEB9':u'\u0635',
    u'\uFEBB':u'\u0635',
    u'\uFEBC':u'\u0635',
    u'\uFEBA':u'\u0635',
    u'\uFEED':u'\u0648',
    u'\uFEEE':u'\u0648',
    u'\uFEEF':u'\u0649',
    u'\uFEF0':u'\u0649',
    u'\uFE85':u'\u0624',
    u'\uFE86':u'\u0624',
    u'\uFE87':u'\u0625',
    u'\uFE88':u'\u0625',
    u'\uFE89':u'\u0626',
    u'\uFE8B':u'\u0626',
    u'\uFE8C':u'\u0626',
    u'\uFE8A':u'\u0626',
    u'\uFE8D':u'\u0627',
    u'\uFE8E':u'\u0627',
    u'\uFEB1':u'\u0633',
    u'\uFEB3':u'\u0633',
    u'\uFEB4':u'\u0633',
    u'\uFEB2':u'\u0633',
    u'\uFE80':u'\u0621',
    u'\uFE81':u'\u0622',
    u'\uFE82':u'\u0622',
    u'\uFE83':u'\u0623',
    u'\uFE84':u'\u0623',
    u'\uFEF1':u'\u064A',
    u'\uFEF3':u'\u064A',
    u'\uFEF4':u'\u064A',
    u'\uFEF2':u'\u064A',
    u'\uFEAD':u'\u0631',
    u'\uFEAE':u'\u0631',
    u'\uFE8F':u'\u0628',
    u'\uFE91':u'\u0628',
    u'\uFE92':u'\u0628',
    u'\uFE90':u'\u0628',
    u'\uFE93':u'\u0629',
    u'\uFE94':u'\u0629',
    u'\uFEC9':u'\u0639',
    u'\uFECB':u'\u0639',
    u'\uFECC':u'\u0639',
    u'\uFECA':u'\u0639',
    u'\uFEAF':u'\u0632',
    u'\uFEB0':u'\u0632',
    u'\uFEF5':u'\u0644\u0622',#LAM_ALEF_MADDA_ABOVE
    u'\uFEF6':u'\u0644\u0622',#LAM_ALEF_MADDA_ABOVE final form
    u'\uFEF7':u'\u0644\u0623',#LAM_ALEF_HAMZA_ABOVE
    u'\uFEF8':u'\u0644\u0623',#LAM_ALEF_HAMZA_ABOVE final form
    u'\uFEF9':u'\u0644\u0625',#LAM_ALEF_HAMZA_BELOW
    u'\uFEFA':u'\u0644\u0625',#LAM_ALEF_HAMZA_BELOW final form
    u'\uFEFB':u'\u0644\u0627',# LAM ALEF isolated form
    u'\uFEFC':u'\u0644\u0627',# LAM ALEF

}
def unshaping_text(text):
    """ Unshape a text

    Example:
        >>> TEXTS = u'فليتك تحلو والحيـاة مريرة   وليتك ترضى والانـــام غضاب '
        >>> print(unshaping_text(TEXTS))
        باضغ ماـــنالاو ىضرت كتيلو ةريرم ةاـيحلاو ولحت كتيلف

    @param text: input text
    @type text: unicode
    @return: unshaped text
    @rtype: unicode
    """
    return "\n".join(unshaping_line(line) for line in text.splitlines())


def unshaping_line(line):
    """ Unshape a  line

    Example:
        >>> line = u'فليتك تحلو والحيـاة مريرة   وليتك ترضى والانـــام غضاب '
        >>> print(unshaping_line(line))
        باضغ ماـــنالاو ىضرت كتيلو ةريرم ةاـيحلاو ولحت كتيلف

    @param line: input line
    @type line: unicode
    @return: unshaped line
    @rtype: unicode
    """
    #~ unshaping_line = ""
    #~ currentword = u""
    words = line.split()
    newwordlist = []
    for word in words:
        newwordlist.append(unshaping_word(word))
    newwordlist.reverse()
    return ' '.join(newwordlist)



def unshaping_word(word):
    """ Unshape a word

    Glyphs that are not in UNSHAPING_TABLE, such as the ligature
    U+FDF2 (Allah), are replaced with their standard letters, as in
    glyphs_to_letters(). Numbers and Latin words keep their order.

    Example:
        >>> word = u'العربية'
        >>> print(unshaping_word(word))
        ةيبرعلا

    @param word: input word
    @type word: unicode
    @return: unshaped word
    @rtype: unicode
    """
    unshaped_word = ""
    # odd parts are the numbers and Latin words
    for i, part in enumerate(LEFT_TO_RIGHT_PATTERN.split(word)):
        unshaped_word = (part if i % 2 else _unshaping_letters(part)) + unshaped_word
    return unshaped_word


def _unshaping_letters(word):
    unshaped_word = ""
    for char in word:
        if char in UNSHAPING_TABLE.keys():
            unshaped_word = UNSHAPING_TABLE[char] + unshaped_word
        elif _is_presentation_form(char):
            # glyphs missing from the table, such as the ligature U+FDF2 (Allah)
            unshaped_word = _glyph_to_letters(char) + unshaped_word
        else:
            unshaped_word = char + unshaped_word
    return unshaped_word


# Arabic Presentation Forms-A (U+FB50-U+FDFF) and -B (U+FE70-U+FEFF)
def _is_presentation_form(char):
    code = ord(char)
    return 0xFB50 <= code <= 0xFDFF or 0xFE70 <= code <= 0xFEFF


def glyphs_to_letters(text):
    """ Convert Arabic presentation forms (glyphs) into standard letters.

    Text copied from PDF files often contains contextual glyphs
    (initial, medial, final and isolated forms, and ligatures such as
    lam-alef) instead of ordinary letters, so functions like
    is_arabicword() reject it. This function replaces each glyph with
    its standard letters and keeps the order of the text: unlike
    unshaping_word(), it does not reverse the text and it covers
    every glyph in both presentation forms blocks that has a Unicode
    compatibility mapping (glyphs without one, such as U+FDFD or the
    ornate parentheses U+FD3E/FD3F, are kept as they are). A word
    ligature such as U+FDFA expands into several words.

    Only characters inside the Arabic presentation forms blocks are
    changed; Latin ligatures (such as U+FB01) and all other text are
    left as they are. Isolated forms of harakat (such as U+FE76 FATHA
    ISOLATED FORM) become the plain mark, without the space that
    Unicode compatibility mapping puts before it.

    Example:
        >>> print(glyphs_to_letters(u'\ufee3\ufeb4\ufe8e\ufee3\ufecc\ufeec\ufee2'))
        مسامعهم

    @param text: input text
    @type text: unicode
    @return: text with standard Arabic letters
    @rtype: unicode
    """
    return u''.join(
        _glyph_to_letters(char) if _is_presentation_form(char) else char
        for char in text)


def _glyph_to_letters(char):
    letters = unicodedata.normalize('NFKC', char)
    # Isolated forms of harakat and shadda normalize to a space followed
    # by the mark (e.g. U+FE76 -> U+0020 U+064E); drop the space so the
    # mark stays on the letter before it instead of splitting the word.
    if letters[:1] == u' ' and all(unicodedata.combining(c) for c in letters[1:]):
        letters = letters[1:]
    return letters


if __name__ == '__main__':
    TEXTS = u"""فليتك تحلو والحيـاة مريرة * وليتك ترضى والانـــام غضاب
وليت الذي بيني وبينك عامر * وبيني وبين العـالمين خراب
اذا صح الود فيك فالكل هين * وكل الي فــوق التراب تراب    """
    print(unshaping_text(TEXTS))
    print("--line--")
    LINE = u'فليتك تحلو والحيـاة مريرة * وليتك ترضى والانـــام غضاب '
    print(unshaping_line(LINE))
    print("--word--")
    WORD = u'العربية'
    print(unshaping_word(WORD))


