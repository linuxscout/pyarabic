#!/usr/bin/python
# -*- coding=utf-8 -*-
"""
Arabic module

Features:
=========
 - Arabic letters classification
 - Text tokenization
 - Strip Harakat (all, except Shadda, tatweel, last_haraka)
 - Sperate and  join Letters and Harakat
 - Reduce tashkeel
 - Mesure tashkeel similarity (Harakats, fully or partially vocalized, similarity with a template)
 - Letters normalization (Ligatures and Hamza)

@author: Taha Zerrouki
@contact: taha dot zerrouki at gmail dot com
@copyright: Arabtechies, Arabeyes, Taha Zerrouki
@license: GPL
@date:2010/03/01
@version: 0.1
"""
from __future__ import (
    absolute_import,
    print_function,
    unicode_literals,
    division,
)
import re
import unicodedata
try:
    unichr
except NameError:
    unichr = chr
if __name__ == "__main__":
    import stack
else:
    from . import stack
    
import pyarabic.stack

# ~ import pyarabic.araby_const
COMMA = u'\u060C'
SEMICOLON = u'\u061B'
QUESTION = u'\u061F'
HAMZA = u'\u0621'
ALEF_MADDA = u'\u0622'
ALEF_HAMZA_ABOVE = u'\u0623'
WAW_HAMZA = u'\u0624'
ALEF_HAMZA_BELOW = u'\u0625'
YEH_HAMZA = u'\u0626'
ALEF = u'\u0627'
BEH = u'\u0628'
TEH_MARBUTA = u'\u0629'
TEH = u'\u062a'
THEH = u'\u062b'
JEEM = u'\u062c'
HAH = u'\u062d'
KHAH = u'\u062e'
DAL = u'\u062f'
THAL = u'\u0630'
REH = u'\u0631'
ZAIN = u'\u0632'
SEEN = u'\u0633'
SHEEN = u'\u0634'
SAD = u'\u0635'
DAD = u'\u0636'
TAH = u'\u0637'
ZAH = u'\u0638'
AIN = u'\u0639'
GHAIN = u'\u063a'
TATWEEL = u'\u0640'
FEH = u'\u0641'
QAF = u'\u0642'
KAF = u'\u0643'
LAM = u'\u0644'
MEEM = u'\u0645'
NOON = u'\u0646'
HEH = u'\u0647'
WAW = u'\u0648'
ALEF_MAKSURA = u'\u0649'
YEH = u'\u064a'
MADDA_ABOVE = u'\u0653'
HAMZA_ABOVE = u'\u0654'
HAMZA_BELOW = u'\u0655'
ZERO = u'\u0660'
ONE = u'\u0661'
TWO = u'\u0662'
THREE = u'\u0663'
FOUR = u'\u0664'
FIVE = u'\u0665'
SIX = u'\u0666'
SEVEN = u'\u0667'
EIGHT = u'\u0668'
NINE = u'\u0669'
ZERO_W = u'\u0030'
ONE_W = u'\u0031'
TWO_W = u'\u0032'
THREE_W = u'\u0033'
FOUR_W = u'\u0034'
FIVE_W = u'\u0035'
SIX_W = u'\u0036'
SEVEN_W = u'\u0037'
EIGHT_W = u'\u0038'
NINE_W = u'\u0039'
ZERO_P = u'\u06f0'
ONE_P = u'\u06f1'
TWO_P = u'\u06f2'
THREE_P = u'\u06f3'
FOUR_P = u'\u06f4'
FIVE_P = u'\u06f5'
SIX_P = u'\u06f6'
SEVEN_P = u'\u06f7'
EIGHT_P = u'\u06f8'
NINE_P = u'\u06f9'
PERCENT = u'\u066a'
DECIMAL = u'\u066b'
THOUSANDS = u'\u066c'
STAR = u'\u066d'
MINI_ALEF = u'\u0670'
ALEF_WASLA = u'\u0671'
FULL_STOP = u'\u06d4'
BYTE_ORDER_MARK = u'\ufeff'

# Diacritics
FATHATAN = u'\u064b'
DAMMATAN = u'\u064c'
KASRATAN = u'\u064d'
FATHA = u'\u064e'
DAMMA = u'\u064f'
KASRA = u'\u0650'
SHADDA = u'\u0651'
SUKUN = u'\u0652'

# Small Letters
SMALL_ALEF = u"\u0670"
SMALL_WAW = u"\u06E5"
SMALL_YEH = u"\u06E6"
# Ligatures
LAM_ALEF = u'\ufefb'
LAM_ALEF_HAMZA_ABOVE = u'\ufef7'
LAM_ALEF_HAMZA_BELOW = u'\ufef9'
LAM_ALEF_MADDA_ABOVE = u'\ufef5'
SIMPLE_LAM_ALEF = u'\u0644\u0627'
SIMPLE_LAM_ALEF_HAMZA_ABOVE = u'\u0644\u0623'
SIMPLE_LAM_ALEF_HAMZA_BELOW = u'\u0644\u0625'
SIMPLE_LAM_ALEF_MADDA_ABOVE = u'\u0644\u0622'
# groups
LETTERS = u''.join([ALEF, BEH, TEH, TEH_MARBUTA, THEH, JEEM, HAH, KHAH, \
                    DAL, THAL, REH, ZAIN, SEEN, SHEEN, SAD, DAD, TAH, ZAH, AIN, GHAIN, FEH, \
                    QAF, KAF, LAM, MEEM, NOON, HEH, WAW, ALEF_MAKSURA, YEH, HAMZA, ALEF_MADDA, \
                    ALEF_HAMZA_ABOVE, WAW_HAMZA, ALEF_HAMZA_BELOW, YEH_HAMZA, ])

NUMBERS_EAST = (ZERO, ONE, TWO, THREE, FOUR, FIVE,\
                SIX, SEVEN, EIGHT, NINE)
NUMBERS_WEST = (ZERO_W, ONE_W, TWO_W, THREE_W, FOUR_W, FIVE_W,\
                SIX_W, SEVEN_W, EIGHT_W, NINE_W)
NUMBERS_PERS = (ZERO_P, ONE_P, TWO_P, THREE_P, FOUR_P, FIVE_P,\
                SIX_P, SEVEN_P, EIGHT_P, NINE_P)


TASHKEEL = (FATHATAN, DAMMATAN, KASRATAN, FATHA, DAMMA, KASRA, \
            SUKUN, SHADDA)
HARAKAT = (FATHATAN, DAMMATAN, KASRATAN, FATHA, DAMMA, KASRA, SUKUN)

SHORTHARAKAT = (FATHA, DAMMA, KASRA, SUKUN)

TANWIN = (FATHATAN, DAMMATAN, KASRATAN)

NOT_DEF_HARAKA = TATWEEL

LIGUATURES = (LAM_ALEF, LAM_ALEF_HAMZA_ABOVE, LAM_ALEF_HAMZA_BELOW, \
              LAM_ALEF_MADDA_ABOVE,)

HAMZAT = (HAMZA, WAW_HAMZA, YEH_HAMZA, HAMZA_ABOVE, HAMZA_BELOW, \
          ALEF_HAMZA_BELOW, ALEF_HAMZA_ABOVE,)

ALEFAT = (ALEF, ALEF_MADDA, ALEF_HAMZA_ABOVE, ALEF_HAMZA_BELOW, \
          ALEF_WASLA, ALEF_MAKSURA, SMALL_ALEF,)

WEAK = (ALEF, WAW, YEH, ALEF_MAKSURA)
YEHLIKE = (YEH, YEH_HAMZA, ALEF_MAKSURA, SMALL_YEH)

WAWLIKE = (WAW, WAW_HAMZA, SMALL_WAW)
TEHLIKE = (TEH, TEH_MARBUTA)

SMALL = (SMALL_ALEF, SMALL_WAW, SMALL_YEH)

MOON = (HAMZA, ALEF_MADDA, ALEF_HAMZA_ABOVE, ALEF_HAMZA_BELOW, ALEF, \
        BEH, JEEM, HAH, KHAH, AIN, GHAIN, FEH, QAF, KAF, MEEM, HEH, WAW, YEH)

SUN = (TEH, THEH, DAL, THAL, REH, ZAIN, SEEN, SHEEN, SAD, DAD \
           , TAH, ZAH, LAM, NOON,)

ALPHABETIC_ORDER = { \
    ALEF: 1, BEH: 2, TEH: 3, TEH_MARBUTA: 3, THEH: 4, JEEM: 5,
    HAH: 6, KHAH: 7, DAL: 8, THAL: 9, REH: 10, ZAIN: 11, SEEN: 12, \
    SHEEN: 13, SAD: 14, DAD: 15, TAH: 16, ZAH: 17, AIN: 18, \
    GHAIN: 19, FEH: 20, QAF: 21, KAF: 22, LAM: 23, MEEM: 24, \
    NOON: 25, HEH: 26, WAW: 27, YEH: 28, HAMZA: 29, ALEF_MADDA: 29, \
    ALEF_HAMZA_ABOVE: 29, WAW_HAMZA: 29, ALEF_HAMZA_BELOW: 29, \
    YEH_HAMZA: 29, \
    }

NAMES = { \
    ALEF: u"ألف", \
    BEH: u"باء", \
    TEH: u'تاء', \
    TEH_MARBUTA: u'تاء مربوطة', \
    THEH: u'ثاء', \
    JEEM: u'جيم', \
    HAH: u'حاء', \
    KHAH: u'خاء', \
    DAL: u'دال', \
    THAL: u'ذال', \
    REH: u'راء', \
    ZAIN: u'زاي', \
    SEEN: u'سين', \
    SHEEN: u'شين', \
    SAD: u'صاد', \
    DAD: u'ضاد', \
    TAH: u'طاء', \
    ZAH: u'ظاء', \
    AIN: u'عين', \
    GHAIN: u'غين', \
    FEH: u'فاء', \
    QAF: u'قاف', \
    KAF: u'كاف', \
    LAM: u'لام', \
    MEEM: u'ميم', \
    NOON: u'نون', \
    HEH: u'هاء', \
    WAW: u'واو', \
    YEH: u'ياء', \
    HAMZA: u'همزة', \
    TATWEEL: u'تطويل', \
    ALEF_MADDA: u'ألف ممدودة', \
    ALEF_MAKSURA: u'ألف مقصورة', \
    ALEF_HAMZA_ABOVE: u'همزة على الألف', \
    WAW_HAMZA: u'همزة على الواو', \
    ALEF_HAMZA_BELOW: u'همزة تحت الألف', \
    YEH_HAMZA: u'همزة على الياء', \
    FATHATAN: u'فتحتان', \
    DAMMATAN: u'ضمتان', \
    KASRATAN: u'كسرتان', \
    FATHA: u'فتحة', \
    DAMMA: u'ضمة', \
    KASRA: u'كسرة', \
    SHADDA: u'شدة', \
    SUKUN: u'سكون', \
    }
HAMZAT_STRING = u"".join(HAMZAT)
HARAKAT_STRING = u"".join(HARAKAT)
TASHKEEL_STRING = u"".join(TASHKEEL)
# regular expretion

HARAKAT_PATTERN = re.compile(u"[" + u"".join(HARAKAT) + u"]", re.UNICODE)
# ~ """ pattern to strip Harakat"""
LASTHARAKA_PATTERN = \
    re.compile(u"[%s]$|[%s]" % (u"".join(HARAKAT), u''.join(TANWIN)), re.UNICODE)
# ~ """ Pattern to strip only the last haraka """
SHORTHARAKAT_PATTERN = re.compile(u"[" + u"".join(SHORTHARAKAT) + u"]",
                                  re.UNICODE)
# ~ Pattern to lookup Short Harakat(Fatha, Damma, Kasra, sukun, tanwin),
# but not shadda
TASHKEEL_PATTERN = re.compile(u"[" + u"".join(TASHKEEL) + u"]", re.UNICODE)
# ~ """ Harakat and shadda pattern  """
HAMZAT_PATTERN = re.compile(u"[" + u"".join(HAMZAT) + u"]", re.UNICODE)
# ~ """ all hamzat pattern"""
ALEFAT_PATTERN = re.compile(u"[" + u"".join(ALEFAT) + u"]", re.UNICODE)
# ~ """ all alef like letters """
LIGUATURES_PATTERN = re.compile(u"[" + u"".join(LIGUATURES) + u"]", re.UNICODE)
# ~ """ all liguatures pattern """
TOKEN_PATTERN = re.compile(r"([^\w\u0670\u064b-\u0655']+)", re.UNICODE)
# ~ """ pattern to tokenize a text"""
TOKEN_PATTERN_SPLIT = re.compile(r"([\w\u0670\u064b-\u0655']+)", re.UNICODE)
# ~ """ pattern to tokenize a text with positions"""
TOKEN_REPLACE = re.compile(u'\t|\r|\f|\v| ')

# Special tokens, kept whole by tokenize() and tokenize_with_location() with
# preserve_special_tokens=True.
# The harakat, which \w does not match. Other combining marks, such as the
# Quranic signs, end a special token as they end a word in TOKEN_PATTERN.
_MARKS = r"\u0670\u064b-\u0655"
# A URL starts with http://, https:// or www., but not right after an ASCII
# letter, a digit, _ or @ (abcwww.example.com, a_https://x.com); an attached
# Arabic word is split off as its own token (زرتhttps://x.com). It is made of
# the characters allowed in URLs and of letters in any script
# (https://ar.wikipedia.org/wiki/مصر), so a space, « » < > " ، ؛ ؟ or … ends
# it. Parentheses are kept only in pairs, with one level of nesting
# (Foo_(bar), a_(b_(c))). Trailing punctuation is treated as sentence
# punctuation: a URL does not end with . , ; : ! ? '
_URL_CHAR = r"[\w\-.~:/?#\[\]@!$&'*+,;=%" + _MARKS + "]"
_URL_END = r"[\w\-~/#@$&*+=%" + _MARKS + "]"
_URL_PARENS = r"\((?:" + _URL_CHAR + r"|\(" + _URL_CHAR + r"*\))*\)"
URL_PATTERN = (r"(?<![A-Za-z0-9_@])(?:https?://|www\.)"
               r"(?:" + _URL_CHAR + "|" + _URL_PARENS + ")*"
               r"(?:" + _URL_END + "|" + _URL_PARENS + ")")
# An ASCII email address. The part before the @ is at most 64 characters,
# made of non-empty parts separated by single dots. Its first character is an
# ASCII letter, a digit or one of _ % + -; the next ones may also be one of
# ! # $ & ' * / = ? ^ ` { | } ~ (o'brien, a/b=c), so a quote before an
# address stays apart. Domain labels are at most 63 characters and do not
# start or end with a hyphen. An address does not start right after an ASCII
# letter, a digit or one of . _ % + - so the tail of first..last@example.com
# is not taken. An Arabic word attached before or after it is split off as its
# own token (عليinfo@example.com, user@example.comكلمة).
# This recognizes addresses, it is not a full validator: the 253-character
# limit of a domain is not checked.
_EMAIL_CHAR = r"[A-Za-z0-9!#$%&'*+/=?^_`{|}~-]"
_DOMAIN_LABEL = r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?"
EMAIL_PATTERN = (r"(?<![A-Za-z0-9._%+-])(?=[A-Za-z0-9!#$%&'*+/=?^_`{|}~.-]{1,64}@)"
                 r"[A-Za-z0-9_%+-]" + _EMAIL_CHAR + r"*(?:\." + _EMAIL_CHAR + r"+)*@"
                 + _DOMAIN_LABEL + r"(?:\." + _DOMAIN_LABEL + r")+(?![A-Za-z0-9-])")
# A mention may follow an attached Arabic letter (و@sara), but not a Latin
# letter or a digit (ali@mail). Its name may carry harakat (@مُحَمَّد).
MENTION_PATTERN = r"(?<![A-Za-z0-9_@])@\w[\w" + _MARKS + "]*"
# A hashtag may follow attached Arabic letters (و#وسم, بال#لغة), but not a
# Latin letter, a digit, & or # (C#, a#b, &#1234;, ##python). It needs at
# least one letter: #1 and #2022 are numbers.
HASHTAG_PATTERN = (r"(?<![A-Za-z0-9_#&])#(?=[\w" + _MARKS + r"]*[^\W\d_])"
                   r"[\w" + _MARKS + "]+")
# A numeric expression: digits joined by separators, as in 12,500.75, ١٢٫٥,
# 12:30, ١٢/٥/٢٠٢٦, 3/4 or 2:255. The tokenizer does not interpret what it
# means. The separators are . , : / ٫ (Arabic decimal separator) and ٬
# (Arabic thousands separator), and may be mixed (12:30.5). Each needs a
# digit on both sides, so trailing punctuation stays apart (3.14. gives 3.14
# and .) and 1//2 is split. The digits are ASCII, Arabic-Indic or Persian,
# and may be mixed (1٫٥); other digit systems (१२.५) are split as before.
# An expression does not start in the middle of another one or after two
# separators in a row (1..2,3), but may follow a word and a separator
# (السعر:12,500.75). An expression attached to a word character (a letter,
# a digit, _ or tatweel) or a haraka on either side is not recognized, and
# is split as before (v2.0, 1,000a, وَ١٢٫٥, ١٢٫٥َكلمة, 12:30م). So is one
# next to a digit of another system (1.5.२, १२.5/3): a digit of any system
# counts at the boundaries, and the match does not stop before a separator
# and a digit, so no part of 12,500.75ريال is taken. A Quranic sign is not a
# haraka: it ends an expression, as it ends a word. A plain number such as
# 2026 has no separator and is already one token. Signs, percent signs and
# the hyphen (2026-12-28, 10-20) are not part of an expression.
_DIGIT = r"[0-9\u0660-\u0669\u06f0-\u06f9]"
_NUMERIC_SEP_CHARS = r".,:/\u066b\u066c"
_NUMERIC_SEP = "[" + _NUMERIC_SEP_CHARS + "]"
NUMERIC_PATTERN = (r"(?<![\w" + _MARKS + "])"
                   r"(?<![\d" + _NUMERIC_SEP_CHARS + "]" + _NUMERIC_SEP + ")"
                   + _DIGIT + "+(?:" + _NUMERIC_SEP + _DIGIT + "+)+"
                   r"(?![\w" + _MARKS + "]|" + _NUMERIC_SEP + r"\d)")
# One group around all the patterns: split() returns every group, and
# tokenize() relies on a single one. At the same position, the first pattern
# in the list wins.
SPECIAL_TOKEN_PATTERN = re.compile("(%s)" % "|".join([
    URL_PATTERN,
    EMAIL_PATTERN,
    MENTION_PATTERN,
    HASHTAG_PATTERN,
    NUMERIC_PATTERN,
]))

# Arabic string
# standard letters and marks: U+0600-U+0652, plus the combining madda/hamza marks that NFD produces
# (U+0653-U+0655), the superscript alef (U+0670) and alef wasla (U+0671)
STANDARD_RANGE = u"\u0600-\u0652\u0653-\u0655\u0670\u0671"
ARABIC_STRING = re.compile(r"([^%s%s%s%s\s\d])" \
                           % (STANDARD_RANGE, LAM_ALEF, LAM_ALEF_HAMZA_ABOVE, LAM_ALEF_MADDA_ABOVE), re.UNICODE)

#ARABIC_STRING = re.compile(r"([^\u0600-\u0652%s%s%s\s\d])" \
#                           % (LAM_ALEF, LAM_ALEF_HAMZA_ABOVE, LAM_ALEF_MADDA_ABOVE), re.UNICODE)
# Arabic range
ARABIC_RANGE = re.compile(
    u"([^\u0600-\u06ff\ufb50-\ufdff\ufe70-\ufeff\u0750-\u077f])", re.UNICODE)

# Space fixes
FIX_SPACES_PAT = re.compile(r'\s*([?؟!.,،:]+(?:\s+[?؟!.,،:]+)*)\s*', re.UNICODE)

DIACRITICS = [unichr(x) for x in range(0x0600, 0x06ff) if unicodedata.category(unichr(x)) == "Mn"]
#~ \u0610   ARABIC SIGN SALLALLAHOU ALAYHE WASSALLAM
#~ \u0611   ARABIC SIGN ALAYHE ASSALLAM
#~ \u0612   ARABIC SIGN RAHMATULLAH ALAYHE
#~ \u0613   ARABIC SIGN RADI ALLAHOU ANHU
#~ \u0614   ARABIC SIGN TAKHALLUS
#~ \u0615   ARABIC SMALL HIGH TAH
#~ \u0616   ARABIC SMALL HIGH LIGATURE ALEF WITH LAM WITH YEH
#~ \u0617   ARABIC SMALL HIGH ZAIN
#~ \u0618   ARABIC SMALL FATHA
#~ \u0619   ARABIC SMALL DAMMA
#~ \u061a   ARABIC SMALL KASRA
#~ \u064b   ARABIC FATHATAN
#~ \u064c   ARABIC DAMMATAN
#~ \u064d   ARABIC KASRATAN
#~ \u064e   ARABIC FATHA
#~ \u064f   ARABIC DAMMA
#~ \u0650   ARABIC KASRA
#~ \u0651   ARABIC SHADDA
#~ \u0652   ARABIC SUKUN
#~ \u0653   ARABIC MADDAH ABOVE
#~ \u0654   ARABIC HAMZA ABOVE
#~ \u0655   ARABIC HAMZA BELOW
#~ \u0656   ARABIC SUBSCRIPT ALEF
#~ \u0657   ARABIC INVERTED DAMMA
#~ \u0658   ARABIC MARK NOON GHUNNA
#~ \u0659   ARABIC ZWARAKAY
#~ \u065a   ARABIC VOWEL SIGN SMALL V ABOVE
#~ \u065b   ARABIC VOWEL SIGN INVERTED SMALL V ABOVE
#~ \u065c   ARABIC VOWEL SIGN DOT BELOW
#~ \u065d   ARABIC REVERSED DAMMA
#~ \u065e   ARABIC FATHA WITH TWO DOTS
#~ \u0670   ARABIC LETTER SUPERSCRIPT ALEF
#~ \u06d6   ARABIC SMALL HIGH LIGATURE SAD WITH LAM WITH ALEF MAKSURA
#~ \u06d7   ARABIC SMALL HIGH LIGATURE QAF WITH LAM WITH ALEF MAKSURA
#~ \u06d8   ARABIC SMALL HIGH MEEM INITIAL FORM
#~ \u06d9   ARABIC SMALL HIGH LAM ALEF
#~ \u06da   ARABIC SMALL HIGH JEEM
#~ \u06db   ARABIC SMALL HIGH THREE DOTS
#~ \u06dc   ARABIC SMALL HIGH SEEN
#~ \u06df   ARABIC SMALL HIGH ROUNDED ZERO
#~ \u06e0   ARABIC SMALL HIGH UPRIGHT RECTANGULAR ZERO
#~ \u06e1   ARABIC SMALL HIGH DOTLESS HEAD OF KHAH
#~ \u06e2   ARABIC SMALL HIGH MEEM ISOLATED FORM
#~ \u06e3   ARABIC SMALL LOW SEEN
#~ \u06e4   ARABIC SMALL HIGH MADDA
#~ \u06e7   ARABIC SMALL HIGH YEH
#~ \u06e8   ARABIC SMALL HIGH NOON
#~ \u06ea   ARABIC EMPTY CENTRE LOW STOP
#~ \u06eb   ARABIC EMPTY CENTRE HIGH STOP
#~ \u06ec   ARABIC ROUNDED HIGH STOP WITH FILLED CENTRE
#~ \u06ed   ARABIC SMALL LOW MEEM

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
                               % (ALEF_MADDA, "".join(HAMZAT)))
# Tatweel used in Uthmani text only to carry a Small Alef, a small Waw or a
# small Yeh
TATWEEL_CARRIER_PATTERN = re.compile(r"%s(?=[\u0670\u06E5-\u06E7])" % TATWEEL)
# Decoration added to Arabic letters: Heh Goal used as a fake tatweel (and its
# presentation forms), non-Arabic combining marks, harakat, Small Alef and
# tatweel. The combining Hamza above and below (U+0654, U+0655) are kept.
DECORATION_PATTERN = re.compile(r"[\u06C1\uFBA6-\uFBA9"
                                r"\u0300-\u036F\u1AB0-\u1AFF\u1DC0-\u1DFF\u20D0-\u20FF\uFE20-\uFE2F"
                                r"\u064B-\u0653\u0656-\u065F\u0670\u0640]")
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

################################################
# { is letter functions
################################################
def is_sukun(archar):
    """Checks if the given ``archar``Sukun Mark."""
    return archar == SUKUN


def is_shadda(archar):
    """Checks if the given ``archar`` is  Shadda Mark. """
    return archar == SHADDA


def is_tatweel(archar):
    """Checks if the given ``archar`` Tatweel letter modifier."""
    return archar == TATWEEL


def is_tanwin(archar):
    """Checks if the given ``archar`` Tanwin Marks """
    return archar in TANWIN


def is_tashkeel(archar):
    """Checks if the given ``archar`` Arabic Tashkeel Marks (
        - FATHA, DAMMA, KASRA, SUKUN,
        - SHADDA,
        - FATHATAN, DAMMATAN, KASRATAn)."""
    return archar in TASHKEEL


def is_haraka(archar):
    """Checks if the given ``archar`` Arabic Harakat Marks (FATHA, DAMMA, KASRA, SUKUN, TANWIN)."""
    return archar in HARAKAT


def is_shortharaka(archar):
    """Checks if the given ``archar``  short Harakat Marks (FATHA, DAMMA, KASRA, SUKUN)."""
    return archar in SHORTHARAKAT


def is_ligature(archar):
    """Checks for Arabic  Ligatures like LamAlef.
    (LAM_ALEF, LAM_ALEF_HAMZA_ABOVE, LAM_ALEF_HAMZA_BELOW, LAM_ALEF_MADDA_ABOVE)
    @param archar: arabic unicode char
    @type archar: unicode
    @return:
    @rtype:Boolean
    """
    return archar in LIGUATURES


def is_hamza(archar):
    """Checks for Arabic  Hamza forms.
    HAMZAT are (HAMZA, WAW_HAMZA, YEH_HAMZA, HAMZA_ABOVE, HAMZA_BELOW,
    ALEF_HAMZA_BELOW, ALEF_HAMZA_ABOVE)
    @param archar: arabic unicode char
    @type archar: unicode
    @return:
    @rtype:Boolean
    """
    return archar in HAMZAT


def is_alef(archar):
    """Checks for Arabic Alef forms.
    ALEFAT = (ALEF, ALEF_MADDA, ALEF_HAMZA_ABOVE, ALEF_HAMZA_BELOW, ALEF_WASLA, ALEF_MAKSURA)
    @param archar: arabic unicode char
    @type archar: unicode
    @return:
    @rtype:Boolean
    """
    return archar in ALEFAT


def is_yehlike(archar):
    """Checks for Arabic Yeh forms.
    Yeh forms : YEH, YEH_HAMZA, SMALL_YEH, ALEF_MAKSURA
    @param archar: arabic unicode char
    @type archar: unicode
    @return:
    @rtype:Boolean
    """
    return archar in YEHLIKE


def is_wawlike(archar):
    """Checks for Arabic Waw like forms.
    Waw forms : WAW, WAW_HAMZA, SMALL_WAW
    @param archar: arabic unicode char
    @type archar: unicode
    @return:
    @rtype:Boolean
    """
    return archar in WAWLIKE


def is_teh(archar):
    """Checks for Arabic Teh forms.
    Teh forms : TEH, TEH_MARBUTA
    @param archar: arabic unicode char
    @type archar: unicode
    @return:
    @rtype:Boolean
    """
    return archar in TEHLIKE


def is_small(archar):
    """Checks for Arabic Small letters.
    SMALL Letters : SMALL ALEF, SMALL WAW, SMALL YEH
    @param archar: arabic unicode char
    @type archar: unicode
    @return:
    @rtype:Boolean
    """
    return archar in SMALL


def is_weak(archar):
    """Checks for Arabic Weak letters.
    Weak Letters : ALEF, WAW, YEH, ALEF_MAKSURA
    @param archar: arabic unicode char
    @type archar: unicode
    @return:
    @rtype:Boolean
    """
    return archar in WEAK


def is_moon(archar):
    """Checks for Arabic Moon letters.
    Moon Letters :
    @param archar: arabic unicode char
    @type archar: unicode
    @return:
    @rtype:Boolean
    """
    return archar in MOON


def is_sun(archar):
    """Checks for Arabic Sun letters.
    Moon Letters :
    @param archar: arabic unicode char
    @type archar: unicode
    @return:
    @rtype:Boolean
    """
    return archar in SUN


#####################################
# { general  letter functions
#####################################
def order(archar):
    """return Arabic letter order between 1 and 29.
    Alef order is 1, Yeh is 28, Hamza is 29.
    Teh Marbuta has the same ordre with Teh, 3.
    @param archar: arabic unicode char
    @type archar: unicode
    @return: arabic order.
    @rtype: integer
    """
    return ALPHABETIC_ORDER.get(archar, 0)


def name(archar, default_name=u""):
    """return Arabic letter name in arabic.     Alef order is 1, Yeh is 28,
    Hamza is 29. Teh Marbuta has the same ordre with Teh, 3.
    @param archar: arabic unicode char
    @type archar: unicode
    @param default_name: arabic unicode char
    @type default_name: unicode    
    @return: arabic name.
    @rtype: unicode
    """
    return NAMES.get(archar, default_name)


def arabicrange():
    u"""return a list of arabic characteres .
    Return a list of characteres between \u060c to \u0652
    @return: list of arabic characteres.
    @rtype: unicode
    """
    mylist = []
    for i in range(0x0600, 0x00653):
        try:
            mylist.append(unichr(i))
        except NameError:
            # python 3 compatible
            mylist.append(chr(i))
        except ValueError:
            pass
    return mylist


#####################################
# { Has letter functions
#####################################
def has_shadda(word):
    """Checks if the arabic word  contains shadda.
    @param word: arabic unicode char
    @type word: unicode
    @return: if shadda exists
    @rtype:Boolean
    """
    if re.search(SHADDA, word):
        return True
    return False


#####################################
# { word and text functions
#####################################
def is_vocalized(word):
    """Checks if the arabic word is vocalized.
    the word musn't  have any spaces and pounctuations.
    @param word: arabic unicode char
    @type word: unicode
    @return: if the word is vocalized
    @rtype:Boolean
    """
    if word.isalpha():
        return False
    for char in word:
        if is_tashkeel(char):
            break
    else:
        return False
    return True


def is_vocalizedtext(text):
    """Checks if the arabic text is vocalized.
    The text can contain many words and spaces
    @param text: arabic unicode char
    @type text: unicode
    @return: if the word is vocalized
    @rtype:Boolean
    """
    return bool(re.search(HARAKAT_PATTERN, text))


def is_arabicstring(text):
    """ Checks for an  Arabic standard Unicode block characters
    An arabic string can contain spaces, digits and pounctuation.
    but only arabic standard characters, not extended arabic
    @param text: input text
    @type text: unicode
    @return: True if all charaters are in Arabic block
    @rtype: Boolean
    """
    if ARABIC_STRING.search(text):
        return False
    return True


def is_arabicrange(text):
    """ Checks for an  Arabic Unicode block characters
    @param text: input text
    @type text: unicode
    @return: True if all charaters are in Arabic block
    @rtype: Boolean
    """
    if ARABIC_RANGE.search(text):
        return False
    return True


# Longest plausible Arabic word, counted in letters only (no tashkeel, no tatweel).
# Long words with clitics such as "أفاستسقيناكموها" have 15 letters.
MAX_WORD_LENGTH = 15


def is_arabicword(word):
    """ Checks for an valid Arabic  word.
    An Arabic word not contains spaces, digits and pounctuation
    avoid some spelling error, TEH_MARBUTA must be at the end.
    A word longer than MAX_WORD_LENGTH letters is rejected; diacritics
    and tatweel are not counted, so vocalized words are not penalized.
    @param word: input word
    @type word: unicode
    @return: True if all charaters are in Arabic block
    @rtype: Boolean
    """
    if len(word) == 0:
        return False
    elif re.search(u"([^%s%s%s%s])" \
                   % (STANDARD_RANGE, LAM_ALEF, LAM_ALEF_HAMZA_ABOVE, LAM_ALEF_MADDA_ABOVE), word):
        return False
    elif len([c for c in word if c not in TASHKEEL and c != TATWEEL]) > MAX_WORD_LENGTH:
        # e.g. a sentence written without spaces
        return False
    elif is_haraka(word[0]) or word[0] in (WAW_HAMZA, YEH_HAMZA):
        return False
    #  if Teh Marbuta or Alef_Maksura not in the end
    #  harakat, the small alef and maddah may follow an Alef_Maksura
    elif re.search(u"%s(?![%s%s%s]*$)" % (ALEF_MAKSURA, TASHKEEL_STRING,
                                          SMALL_ALEF, MADDA_ABOVE), word):
        return False
    elif re.match(u"^(.)*[%s]([^%s%s%s])(.)+$" % \
                  (TEH_MARBUTA, DAMMA, KASRA, FATHA), word):
        return False
    elif re.search(SHADDA + SHADDA, word):
        return False
    else:
        return True


#####################################
# {Char functions
#####################################
def first_char(word):
    """
    Return the first char
    @param word: given word
    @type word: unicode
    @return: the first char
    @rtype: unicode char
    """
    return word[0]


def second_char(word):
    """
    Return the second char
    @param word: given word
    @type word: unicode
    @return: the first char
    @rtype: unicode char
    """
    return word[1:2]


def last_char(word):
    """
    Return the last letter
    example: zerrouki; 'i' is the last.
    @param word: given word
    @type word: unicode
    @return: the last letter
    @rtype: unicode char
    """
    return word[-1:]


def secondlast_char(word):
    """
    Return the second last letter example: zerrouki; 'k' is the second last.
    @param word: given word
    @type word: unicode
    @return: the second last letter
    @rtype: unicode char
    """
    return word[-2:-1]


#####################################
# {Strip functions
#####################################
def strip_harakat(text):
    """Strip Harakat from arabic word except Shadda.
    The stripped marks are :
        - FATHA, DAMMA, KASRA
        - SUKUN
        - FATHATAN, DAMMATAN, KASRATAN,

    Example:
        >>> text = u"الْعَرَبِيّةُ"
        >>> strip_harakat(text)
        >>> العربيّة

    @param text: arabic text.
    @type text: unicode.
    @return: return a stripped text.
    @rtype: unicode.
    """
    # if text:
    # return  re.sub(HARAKAT_PATTERN, u'', text)
    # return text
    if not text:
        return text
    elif is_vocalized(text):
        for char in HARAKAT:
            text = text.replace(char, '')
    return text


def strip_lastharaka(text):
    """Strip the last Haraka from arabic word except Shadda.
    The stripped marks are :
        - FATHA, DAMMA, KASRA
        - SUKUN
        - FATHATAN, DAMMATAN, KASRATAN

    Example:
        >>> text = u"الْعَرَبِيّةُ"
        >>> strip_lastharaka(text)
        الْعَرَبِيّة

    @param text: arabic text.
    @type text: unicode.
    @return: return a stripped text.
    @rtype: unicode.
    """
    if text:
        if is_vocalized(text):
            return re.sub(LASTHARAKA_PATTERN, u'', text)
    return text


def strip_tashkeel(text):
    """Strip vowels from a text, include Shadda.
    The stripped marks are :
        - FATHA, DAMMA, KASRA
        - SUKUN
        - SHADDA
        - FATHATAN, DAMMATAN, KASRATAN,, , .

    Example:
        >>> text = u"الْعَرَبِيّةُ"
        >>> strip_tashkeel(text)
        العربية

    @param text: arabic text.
    @type text: unicode.
    @return: return a stripped text.
    @rtype: unicode.
    """
    if not text:
        return text
    elif is_vocalized(text):
        for char in TASHKEEL:
            text = text.replace(char, '')
    return text

def strip_small(text):
    """Strip small_letters from a text
    The stripped marks are :
        - Small Alef الألف الخنجرية, .
        -Small WAW
        -Small Yeh
    Example:
        >>> text = u"الرحمن\u0670"
        >>> strip_small(text)
        الرحمن

    @param text: arabic text.
    @type text: unicode.
    @return: return a stripped text.
    @rtype: unicode.
    """
    if not text:
        return text
    for char in SMALL:
        text = text.replace(char, '')
    return text


def strip_tatweel(text):
    """
    Strip tatweel from a text and return a result text.

    Example:
        >>> text = u"العـــــربية"
        >>> strip_tatweel(text)
        العربية

    @param text: arabic text.
    @type text: unicode.
    @return: return a stripped text.
    @rtype: unicode.

    """
    return text.replace(TATWEEL, '')


def strip_shadda(text):
    """
    Strip Shadda from a text and return a result text.

    Example:
        >>> text = u"الشّمسيّة"
        >>> strip_shadda(text)
         الشمسية

    @param text: arabic text.
    @type text: unicode.
    @return: return a stripped text.
    @rtype: unicode.
    """
    return text.replace(SHADDA, '')

def strip_diacritics(text):
    """Strip arabic diacritics from a text
    The stripped marks are :
        - Small Alef الألف الخنجرية, .
        - Harakat + Shadda
        - Quranic marks
        - Extended arabic diacritics
    Example:
        >>> text = u"الرحمن\u0670"
        >>> strip_small(text)
        الرحمن

    @param text: arabic text.
    @type text: unicode.
    @return: return a stripped text.
    @rtype: unicode.
    """
    if not text:
        return text
    for char in DIACRITICS:
        text = text.replace(char, '')
    return text
 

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
    text = text.replace(ALEF_WASLA, ALEF)
    text = TATWEEL_CARRIER_PATTERN.sub('', text)
    text = text.replace(SMALL_ALEF + MADDA_ABOVE, ALEF)
    text = QURANIC_MARKS_PATTERN.sub('', text)
    text = MADD_ALEF_PATTERN.sub(ALEF, text)
    text = text.replace(ALEF + SUKUN, ALEF)
    return text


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

def normalize_ligature(text):
    """Normalize Lam Alef ligatures into two letters (LAM and ALEF),
    and Tand return a result text.
    Some systems present lamAlef ligature as a single letter,
    this function convert it into two letters,
    The converted letters into  LAM and ALEF are :
        - LAM_ALEF, LAM_ALEF_HAMZA_ABOVE, LAM_ALEF_HAMZA_BELOW, LAM_ALEF_MADDA_ABOVE

    Example:
        >>> text = u"لانها لالء الاسلام"
        >>> normalize_ligature(text)
        لانها لالئ الاسلام

    @param text: arabic text.
    @type text: unicode.
    @return: return a converted text.
    @rtype: unicode.
    """
    if text:
        return LIGUATURES_PATTERN.sub(u'%s%s' % (LAM, ALEF), text)
    return text


def normalize_hamza(word, method="uniform"):
    """Standardize the Hamzat into one form of hamza,
    replace Madda by hamza and alef.
    Replace the LamAlefs by simplified letters.


    Example:
        >>> import pyarabic.araby as araby
        >>> text1 = u"جاء سؤال الأئمة عن الإسلام آجلا"
        >>> araby.normalize_hamza(text1)
        'جاء سءال الءءمة عن الءسلام ءءجلا'
        >>> araby.normalize_hamza(text1, method="tasheel")
            'جاء سوال الايمة عن الاسلام ا
    @param word: arabic text.
    @type word: unicode.
    @param method: how to convert hamzat (uniform, tasheel).
    @type method: unicode.
    @return: return a converted text.
    @rtype: unicode.
    """
    if method == "tasheel" or method == u"تسهيل":
        # Alefat to Alef
        word = word.replace(ALEF_MADDA, ALEF)
        word = word.replace(ALEF_HAMZA_ABOVE, ALEF)
        word = word.replace(ALEF_HAMZA_BELOW, ALEF)
        word = word.replace(HAMZA_ABOVE, ALEF)
        word = word.replace(HAMZA_BELOW, ALEF)
        # on Waw
        word = word.replace(WAW_HAMZA, WAW)
        # on Yeh
        word = word.replace(YEH_HAMZA, YEH)
    else:
        if word.startswith(ALEF_MADDA):
            if len(word) >= 3 and (word[1] not in HARAKAT) and \
                    (word[2] == SHADDA or len(word) == 3):
                word = HAMZA + ALEF + word[1:]
            else:
                word = HAMZA + HAMZA + word[1:]
        # convert all Hamza from into one form
        word = word.replace(ALEF_MADDA, HAMZA + HAMZA)
        word = HAMZAT_PATTERN.sub(HAMZA, word)
    return word


def normalize_teh(text):
    """
    converts TEH_MARBUTA to HEH
    Example:
        >>> text = 'محبة'
        >>> normalize_teh(text)
        'محبه'

    """
    return re.sub(u'[' + u''.join(TEH_MARBUTA) + u']',
                  HEH, text)


def normalize_alef(text):
    """
    converts all alefs to ALEF_MAMDODA with the exception of Alef maksura

    """
    # a small alef before Alef Maksura is ommited
    text = text.replace(SMALL_ALEF+ALEF_MAKSURA, ALEF_MAKSURA)
    text = text.replace(ALEF_MAKSURA+SMALL_ALEF, ALEF_MAKSURA)
    return re.sub(ALEFAT_PATTERN, ALEF, text)


def separate(word, extract_shadda=False):
    u"""
    separate the letters from the vowels, in arabic word,
    if a letter hasn't a haraka, the not definited haraka is attributed.
    return (letters, vowels)

    Example:
        >>> araby.separate(text)
        (u'\u0627\u0644\u0639\u0631\u0628\u064a\u0629',
        u'\u064e\u0652\u064e\u064e\u064e\u064e\u064f')
        >>> letters, marks =araby.separate(text)
        >>> print letters.encode('utf8')
        العربية
        >>> print marks.encode('utf8')
        >>> for m in marks:
        ...     print araby.name(m)
        فتحة
        سكون
        فتحة
        فتحة
        فتحة
        فتحة
        ضمة

    @param word: the input word
    @type word: unicode
    @param extract_shadda: extract shadda as seperate text
    @type extract_shadda: Boolean
    @return: (letters, vowels)
    @rtype:couple of unicode
    """
    stack1 = stack.Stack(word)
    # the word is inversed in the stack
    stack1.items.reverse()
    letters = stack.Stack()
    marks = stack.Stack()
    vowels = HARAKAT
    last1 = stack1.pop()
    # if the last element must be a letter,
    # the arabic word can't starts with a haraka
    # in th stack the word is inversed
    while last1 in vowels:
        last1 = stack1.pop()
    while last1 != None:
        if last1 in vowels:
            # we can't have two harakats beside.
            # the shadda is considered as a letter
            marks.pop()
            marks.push(last1)
        elif last1 == SHADDA:
            # is the element is a Shadda,
            # the previous letter must have a sukun as mark,
            # and the shadda takes the vowel written before it,
            # or the indefinate mark
            mark = marks.pop()
            marks.push(SUKUN)
            if mark in vowels and mark != SUKUN:
                marks.push(mark)
            else:
                marks.push(NOT_DEF_HARAKA)
            letters.push(SHADDA)
        else:
            marks.push(NOT_DEF_HARAKA)
            letters.push(last1)
        last1 = stack1.pop()
    if extract_shadda:
        # the shadda is considered as letter
        wordletters = u''.join(letters.items)
        # print wordletters.encode('utf8')
        shaddaplaces = re.sub(u'[^%s]' % SHADDA, TATWEEL, wordletters)
        shaddaplaces = re.sub(u'%s%s' % (TATWEEL, SHADDA), SHADDA,
                              shaddaplaces)
        # print wordletters.encode('utf8')
        wordletters = strip_shadda(wordletters)
        # print wordletters.encode('utf8')
        return (wordletters, u''.join(marks.items), shaddaplaces)
    else:
        return (u''.join(letters.items), u''.join(marks.items))


def joint(letters, marks):
    u""" joint the letters with the marks
    the length ot letters and marks must be equal
    return word

    Example:
        >>> letters = u"العربية"
        >>> marks = u'\u064e\u0652\u064e\u064e\u064e\u064e\u064f'
        >>> word = araby.joint(letters, marks)
        >>> print word.encode('utf8')
        اَلْعَرَبَيَةُ

    @param letters: the word letters
    @type letters: unicode
    @param marks: the word marks
    @type marks: unicode
    @return: word
    @rtype: unicode
    """
    # The length ot letters and marks must be equal
    if len(letters) != len(marks):
        return ""
    stack_letter = stack.Stack(letters)
    stack_letter.items.reverse()
    stack_mark = stack.Stack(marks)
    stack_mark.items.reverse()

    word_stack = stack.Stack()
    last_letter = stack_letter.pop()
    last_mark = stack_mark.pop()
    vowels = HARAKAT
    while last_letter != None and last_mark != None:
        if last_letter == SHADDA:
            top = word_stack.pop()
            if top not in vowels:
                word_stack.push(top)
            word_stack.push(last_letter)
            if last_mark != NOT_DEF_HARAKA:
                word_stack.push(last_mark)
        else:
            word_stack.push(last_letter)
            if last_mark != NOT_DEF_HARAKA:
                word_stack.push(last_mark)

        last_letter = stack_letter.pop()
        last_mark = stack_mark.pop()

    if not (stack_letter.is_empty() and stack_mark.is_empty()):
        return False
    else:
        return ''.join(word_stack.items)


def vocalizedlike(word1, word2):
    u"""
    if the two words has the same letters and the same harakats, this fuction return True.
    The two words can be full vocalized, or partial vocalized

    Example:
        >>> word1 = u"ضَربٌ"
        >>> word2 = u"ضَرْبٌ"
        >>> araby.vocalizedlike(word1, word2)
        True

    @param word1: first word
    @type word1: unicode
    @param word2: second word
    @type word2: unicode
    @return: if two words have similar vocalization
    @rtype: Boolean
    """
    if vocalized_similarity(word1, word2) < 0:
        return False
    else:
        return True


# -------------------------
# Function def vaznlike(word1, wazn):
# -------------------------
def waznlike(word1, wazn, extract_root=False):
    u"""If the  word1 is like a wazn (pattern), and can return root
    the letters must be equal,
    the wazn has FEH, AIN, LAM letters.
    this are as generic letters.
    The two words can be full vocalized, or partial vocalized

    Example:
        >>> word1 = u"ضارب"
        >>> wazn = u"فَاعِل"
        >>> araby.waznlike(word1, wazn)
        True

    @param word1: input word
    @type word1: unicode
    @param wazn: given word template  وزن
    @type wazn: unicode
    @param extract_root: return root if True
    @type extract_root: boolean
    @return: if two words have similar vocalization
    @rtype: Boolean
    """
    stack1 = stack.Stack(word1)
    stack2 = stack.Stack(wazn)
    root = stack.Stack()
    last1 = stack1.pop()
    last2 = stack2.pop()
    vowels = HARAKAT
    while last1 != None and last2 != None:
        if last1 == last2 and last2 not in (FEH, AIN, LAM):
            last1 = stack1.pop()
            last2 = stack2.pop()
        elif last1 not in vowels and last2 in (FEH, AIN, LAM):
            root.push(last1)
            # ~ print "t"
            last1 = stack1.pop()
            last2 = stack2.pop()
        elif last1 in vowels and last2 not in vowels:
            last1 = stack1.pop()
        elif last1 not in vowels and last2 in vowels:
            last2 = stack2.pop()
        else:
            break
    # reverse the root letters
    root.items.reverse()
    # ~ print " the root is ", root.items#"".join(root.items)
    if not (stack1.is_empty() and stack2.is_empty()):
        return False
    # if one letter is remind after pop in one stack
    elif last1 != None or last2 != None:
        return False
    else:
        if extract_root:
            return "".join(root.items)
        else:
            return True


def shaddalike(partial, fully):
    u"""
    If the two words has the same letters and the same harakats, this fuction return True.
    The first word is partially vocalized, the second is fully
    if the partially contians a shadda, it must be at the same place in the fully

    Example:
        >>> word1 = u"ردّ"
        >>> word2=u"ردَّ"
        >>> araby.shaddalike(word1, word2)
        True

    @param partial: the partially vocalized word
    @type partial: unicode
    @param fully: the fully vocalized word
    @type fully: unicode
    @return: if contains shadda
    @rtype: Boolean
    """
    # المدخل ليس به شدة، لا داعي للبحث
    if not has_shadda(partial):
        return True
    # المدخل به شدة، والنتيجة ليس بها شدة، خاطئ
    elif not has_shadda(fully) and has_shadda(partial):
        return False

    # المدخل والمخرج بهما شدة، نتأكد من موقعهما
    partial = strip_harakat(partial)
    fully = strip_harakat(fully)
    pstack = stack.Stack(partial)
    vstack = stack.Stack(fully)
    plast = pstack.pop()
    vlast = vstack.pop()
    # if debug: print "+0", Pstack, Vstack
    while plast != None and vlast != None:
        if plast == vlast:
            plast = pstack.pop()
            vlast = vstack.pop()
        elif plast == SHADDA and vlast != SHADDA:
            # if debug: print "+2", Pstack.items, Plast, Vstack.items, Vlast
            break
        elif plast != SHADDA and vlast == SHADDA:
            # if debug: print "+2", Pstack.items, Plast, Vstack.items, Vlast
            vlast = vstack.pop()
        else:
            # if debug: print "+2", Pstack.items, Plast, Vstack.items, Vlast
            break
    if not (pstack.is_empty() and vstack.is_empty()):
        return False
    else:
        return True


def reduce_tashkeel(text):
    u"""Reduce the Tashkeel, by deleting evident cases.

    Exmaple:
        >>> word = u"يُتَسََلَّمْنَ"
        >>> reduced = araby.reduce_tashkeel(word)
        >>> print reduced.encode('utf8')
        يُتسلّمن

    @param text: the input text fully vocalized.
    @type text: unicode.
    @return : partially vocalized text.
    @rtype: unicode.

    """
    patterns = [
        # delete all fathat, except on waw and yeh
        u"(?<!(%s|%s))(%s|%s)" % (WAW, YEH, SUKUN, FATHA), \
        # delete damma if followed by waw.

        u"%s(?=%s)" % (DAMMA, WAW), \
        # delete kasra if followed by yeh.

        u"%s(?=%s)" % (KASRA, YEH), \
        # delete fatha if followed by alef to reduce yeh maftouha
        #  and waw maftouha before alef.

        u"%s(?=%s)" % (FATHA, ALEF), \
        # delete fatha from yeh and waw if they are in the word begining.

        r"(?<=\s(%s|%s))%s" % (WAW, YEH, FATHA), \
        # delete kasra if preceded by Hamza below alef.

        u"(?<=%s)%s" % (ALEF_HAMZA_BELOW, KASRA), \
        ]
    reduced = text
    for pat in patterns:
        reduced = re.sub(pat, '', reduced)
    return reduced


def vocalized_similarity(word1, word2):
    u"""    if the two words has the same letters and the same harakats, this function return True.
    The two words can be full vocalized, or partial vocalized

    Example:
        >>> word1 = u"ضَربٌ"
        >>> word2 = u"ضَرْبٌ"
        >>> araby.vocalizedlike(word1, word2)
        True
        >>> word1 = u"ضَربٌ"
        >>> word2 = u"ضَرْبٍ"
        >>> araby.vocalized_similarity(word1, word2)
        -1

    @param word1: first word
    @type word1: unicode
    @param word2: second word
    @type word2: unicode
    @return: return if words are similar, else return negative number of errors
    @rtype: Boolean / int
    """
    stack1 = stack.Stack(word1)
    stack2 = stack.Stack(word2)
    last1 = stack1.pop()
    last2 = stack2.pop()
    err_count = 0
    vowels = HARAKAT
    while last1 != None and last2 != None:
        if last1 == last2:
            last1 = stack1.pop()
            last2 = stack2.pop()
        elif last1 in vowels and last2 not in vowels:
            last1 = stack1.pop()
        elif last1 not in vowels and last2 in vowels:
            last2 = stack2.pop()
        else:
            # break
            if last1 == SHADDA:
                last1 = stack1.pop()
            elif last2 == SHADDA:
                last2 = stack2.pop()
            else:
                last1 = stack1.pop()
                last2 = stack2.pop()
                err_count += 1
    # the letters left in the longer word set a minimum of differences
    extra = 0
    for last, rest in ((last1, stack1), (last2, stack2)):
        while last != None:
            if last not in vowels and last != SHADDA:
                extra += 1
            last = rest.pop()
    err_count = max(err_count, extra)
    if err_count > 0:
        return -err_count
    else:
        return True


# ~ def tokenize(text=u""):
# ~ u"""
# ~ Tokenize text into words.

# ~ Example:
# ~ >>> text = u"العربية لغة جميلة."
# ~ >>> tokens = araby.tokenize(text)
# ~ >>> print u"\\n".join(tokens)
# ~ ‎العربية
# ~ ‎لغة
# ~ ‎جميلة
# ~ .

# ~ @param text: the input text.
# ~ @type text: unicode.
# ~ @return: list of words.
# ~ @rtype: list.
# ~ """
# ~ if text == u'':
# ~ return []
# ~ else:
# ~ #split tokens
# ~ mylist = TOKEN_PATTERN.split(text)
# ~ # don't remove newline \n
# ~ mylist = [TOKEN_REPLACE.sub('', x) for x in mylist if x]
# ~ # remove empty substring
# ~ mylist = [x for x in mylist if x]
# ~ return mylist

def sentence_tokenize(text):
    u"""
    Tokenize text into sentences.

    Example:
        >>> text = u"العربية لغة جميلة. والبلاد بعيدة، والشوق زائد"
        >>> tokens = araby.sentence_tokenize(text)
        >>> print(tokens)
        ‎‎['العربية لغة جميلة.', 'والبلاد بعيدة،', 'والشوق زائد']

    @param text: the input text.
    @type text: unicode.
    @return: list of sentences.
    @rtype: list.
    """
    text = re.sub(u"([.,:;،؟?\n]+?)([\n\t\r ])+",r"\1<SPLIT>", text, flags=re.UNICODE)
    sentences = re.split("<SPLIT>", text)
    return sentences 

def tokenize(text="", conditions=[], morphs=[], preserve_special_tokens=True):
    u"""
    Tokenize text into words.

    Example:
        >>> text = u"العربية لغة جميلة."
        >>> tokens = araby.tokenize(text)
        >>> print u"\\n".join(tokens)
        ‎العربية
        ‎لغة
        ‎جميلة
        .
        
    Example 2 (To remove tashkeel and filter out non-Arabic words:):
        >>> text = u"ِاسمٌ الكلبِ في اللغةِ الإنجليزية Dog واسمُ الحمارِ Donky"
        >>> tokenize(text, conditions=is_arabicrange, morphs=strip_tashkeel)
        ['اسم', 'الكلب', 'في', 'اللغة', 'الإنجليزية', 'واسم', 'الحمار']
        
    Example 3 (This structure will enable us to create functions on the fly and pass them:):
        >>> text = u"طلع البدر علينا من ثنيات الوداع"
        >>>tokenize(text, conditions=lambda x: x.startswith(u'ال'))
        ['البدر', 'الوداع']
    
    Example 4 (keep special tokens whole; trailing punctuation is treated as
    sentence punctuation):
        >>> tokenize("زوروا https://example.com/ar.")
        ['زوروا', 'https://example.com/ar', '.']
        >>> tokenize("راسلونا info@example.com")
        ['راسلونا', 'info@example.com']
        >>> tokenize("تابعوا @pyarabic")
        ['تابعوا', '@pyarabic']
        >>> tokenize("استخدم #تعلم_البرمجة")
        ['استخدم', '#تعلم_البرمجة']
        >>> tokenize("السعر 12,500.75 ريال أو ١٢٫٥ دينار")
        ['السعر', '12,500.75', 'ريال', 'أو', '١٢٫٥', 'دينار']
        >>> tokenize("الموعد 12:30 يوم ١٢/٥/٢٠٢٦")
        ['الموعد', '12:30', 'يوم', '١٢/٥/٢٠٢٦']
        >>> tokenize("زوروا https://example.com/ar.", preserve_special_tokens=False)
        ['زوروا', 'https', '://', 'example', '.', 'com', '/', 'ar', '.']

    @param text: the input text.
    @type text: unicode.
    @param conditions: a list of conditions to be applied on tokens, like avoiding non arabic letters.
    @type conditions: one or list of conditions .
    @param morphs: a list of morphological change functions to be applied on tokens, like stripping tashkeel or normalizing tokens.
    @type morphs: one or list of morphological functions .
    @param preserve_special_tokens: keep each special token whole, instead of
        splitting it at its punctuation: URLs, ASCII email addresses, @mentions,
        #hashtags and numeric expressions (12,500.75, 12:30). Default True.
    @type preserve_special_tokens: bool.
    @return: list of words.
    @rtype: list.
    """
    if text:
        # to be tolerant and allow for a single condition and/or morph to be passed
        # without having to enclose it in a list
        if type(conditions) is not list: conditions = [conditions]
        if type(morphs) is not list: morphs = [morphs]

        # odd parts are the special tokens, kept whole; even parts are the text
        # between them, tokenized as before
        parts = SPECIAL_TOKEN_PATTERN.split(text) if preserve_special_tokens else [text]
        tokens = []
        for i, part in enumerate(parts):
            if i % 2:
                tokens.append(part)
                continue
            for tok in TOKEN_PATTERN.split(part):
                tok = TOKEN_REPLACE.sub('', tok)
                if tok:
                    tokens.append(tok)

        if conditions:
            tokens = [tok for tok in tokens if all([cond(tok) for cond in conditions])]
        if morphs:
            def morph(tok):
                for m in morphs:
                    tok = m(tok)
                return tok

            tokens = [morph(tok) for tok in tokens]
        return tokens
    else:
        return []

def tokenize_with_location(text: str, preserve_special_tokens: bool = True) -> list:
    """
    Tokenize text into words with their positions.

    Example:
        >>> text = "حدثنا ابن أبي عامر، قال: رايت مناما"
        >>> tokens = araby.tokenize_with_location(text)
        >>> print u"\\n".join(tokens)
         [{'token': 'حدثنا', 'start': 0,  'end': 5},
          {'token': 'ابن',   'start': 6,  'end': 9}, 
          {'token': 'أبي',   'start': 10, 'end': 13}, 
          {'token': 'عامر',  'start': 14, 'end': 18}, 
          {'token': 'قال',   'start': 20, 'end': 23}, 
          {'token': 'رايت',  'start': 25, 'end': 29},
           {'token': 'مناما','start': 30, 'end': 35}
           ]
        
   
    Example 2 (keep special tokens whole):
        >>> araby.tokenize_with_location("راسلونا info@example.com")
        [{'token': 'راسلونا', 'start': 0, 'end': 7},
         {'token': 'info@example.com', 'start': 8, 'end': 24}]
        >>> araby.tokenize_with_location("السعر 12,500.75 ريال")
        [{'token': 'السعر', 'start': 0, 'end': 5},
         {'token': '12,500.75', 'start': 6, 'end': 15},
         {'token': 'ريال', 'start': 16, 'end': 20}]

    @param text: the input text.
    @type text: unicode.
    @param preserve_special_tokens: keep each special token whole, instead of
        dropping its punctuation: URLs, ASCII email addresses, @mentions,
        #hashtags and numeric expressions (12,500.75, 12:30). Default True.
    @type preserve_special_tokens: bool.
    @return: list of dict of (tokens, starts, ends).
    @rtype: list of dict.
    """    
    spans = []
    start = 0
    if preserve_special_tokens:
        # the text between special tokens is split into words as before
        for special in SPECIAL_TOKEN_PATTERN.finditer(text):
            spans += [m.span() for m in TOKEN_PATTERN_SPLIT.finditer(text, start, special.start())]
            spans.append(special.span())
            start = special.end()
    spans += [m.span() for m in TOKEN_PATTERN_SPLIT.finditer(text, start)]

    return [{"token": text[s:e], "start": s, "end": e} for s, e in spans]

def fix_spaces(text):
    """
    """
    text = FIX_SPACES_PAT.sub(lambda x: "{} ".format(x.group(1).replace(" ", "")), text)
    return text.strip()

def autocorrect(text):
    """
    Correct most common errors on word 
    like repetetion of harakats,or tanwin befor alef
    @param text: input text
    @type text: unicode
    @return: corrected text
    @rtype: unicode
    """
    ## HARAKAT
    text = re.sub(r"(?<=[\s\d])([%s])+"%(TASHKEEL_STRING),"",text,  flags=re.UNICODE)
    text = re.sub(u"^([%s])+"%(TASHKEEL_STRING),"",text , flags=re.UNICODE)
    # tanwin on alef
    text = re.sub(ALEF+FATHATAN, FATHATAN + ALEF,text , flags=re.UNICODE)

    # SUKUN misplaced on alef /alef maksura and TEH merbuta
    text = re.sub(u"(?<=[%s%s%s])([%s])+"%(ALEF, ALEF_MAKSURA, TEH_MARBUTA, SUKUN),"" , text, flags=re.UNICODE)

    # Hakara before Shadda
    text = re.sub(u"([%s])+(?=[%s])"%(HARAKAT_STRING, SHADDA),"",text, flags=re.UNICODE)

    # repeated harahat
    text = re.sub(u"(?<=[%s])([%s])+"%(HARAKAT_STRING, HARAKAT_STRING),"",text, flags=re.UNICODE)
    
    ## Letters
    return text 
    
def spellit(word, lang="ar"):
    """
    write the word in full letter' names
    """
    
    names = []
    if lang == "unicode":
        for c in word:
            names.append(unicodedata.name(c, c))        
    else:
        for c in word:
            names.append(name(c, c))
    return u', '.join(names) 


if __name__ == "__main__":
    # ~WORDS = [u'الْدَرَاجَةُ', u'الدّرّاجة',
    # ~u'سّلّامْ', ]
    # ~for wrd in WORDS:
    # ~l, m, s = separate(wrd, True)
    # ~l = joint(l, s)
    # ~print u'\t'.join([wrd, l, m, s]).encode('utf8')
    # ~newword = joint(l, m)
    # ~assert (newword != wrd)
    print("like: ", vocalizedlike(u'مُتَوَهِّمًا', u'متوهمًا'))
    print("sim: ", vocalized_similarity(u'ثمّ', u'ثُمَّ'))
    print("like: ", vocalizedlike(u'ثمّ', u'ثُمَّ'))
    print("sim: ", vocalized_similarity(u'ثم', u'ثُمَّ'))
    print("like: ", vocalizedlike(u'ثم', u'ثُمَّ'))
    print("sim: ", vocalized_similarity(u'مُتَوَهِّمًا', u'متوهمًا'))
    print("sim: ", vocalized_similarity(u'مُتَوَهِّمًا', u'متوهمًا'))
    text1 = "العربية: لغة جميلة."
    wordlist = [u'العربية', u":", u"لغة", u"جميلة", u"."]
    wl = tokenize(text1)

    print(" use tokenize")
    print(wl)
    # ~ print((repr(wl)).decode('unicode-escape'))
    # ~ print((repr(wordlist)).decode('unicode-escape'))
    # ~ TOKEN_PATTERN2 = re.compile(u"[^\w\u064b-\u0652']+", re.UNICODE)
    # ~ words = TOKEN_PATTERN2.split(text1)
    # ~ print(" first")
    # ~ print((repr(words)).decode('unicode-escape'))
    # ~ TOKEN_PATTERN3 = re.compile(u"([^\w\u064b-\u0652']+)", re.UNICODE)
    # ~ words = TOKEN_PATTERN3.split(text1)
    # ~ print(" modified")
    # ~ print (repr(words)).decode('unicode-escape')

    # ~ TOKEN_PATTERN4 = re.compile(u"([^\w\u064b-\u0652']+)", re.UNICODE)
    # ~ words = TOKEN_PATTERN4.split(text1)
    # ~ print(" modified without r-prefix")
    # ~ print((repr(words)).decode('unicode-escape'))

    # ~ text = u"ِاسمٌ الكلبِ في اللغةِ الإنجليزية Dog واسمُ الحمارِ Donky"
    # ~ words = tokenize(text, conditions=is_arabicrange, morphs=strip_tashkeel)
    # ~ print((repr(words)).decode('unicode-escape'))

    # ~ #>> ['اسم', 'الكلب', 'في', 'اللغة', 'الإنجليزية', 'واسم', 'الحمار']

    # ~ text = u"طلع البدر علينا من ثنيات الوداع"
    # ~ words = tokenize(text, conditions=lambda x: x.startswith(u'ال'))
    # ~ # >> ['البدر', 'الوداع']
    # ~ print((repr(words)).decode('unicode-escape'))
