#!/usr/bin/python
# -*- coding=utf-8 -*-
"""
soundex
Utility functions used by to encode homophones to the same representation so that they can be matched despite minor differences in spelling (Method was imitated with the one in phpAr)
@author: Odai Alghamdi <odai-alghamdi at outlook dot com>
@author: Odai Alghamdi
@contact: Odai Alghamdi at outlook dot com
@copyright: Arabtechies, Arabeyes, Taha Zerrouki
@license: GPL
@date:2023/10/31
@version:0.3
"""
from . import araby

SOUNDEX_CODE = {
    u"\u0627" : "0", #ألف
    u"\u0648" : "0",  # واو
    u"\u064a" : "0",  # ياء
    u'\u0621' : "0",  # همزة على السطر
    u'\u0622' : "0",  # آلف مد
    u'\u0623' : "0",  # همزة قطع
    u'\u0624' : "0",  # همزة على الواو
    u'\u0625' : "0",  # همزة تحت الألف
    u'\u0626' : "0",  # همزة على النبرة
    u'\u0649' : "0",  # ألف مقصورة
    u"\u0639" : "0", #عين
    u"\u062d" : "0", #حاء
    u"\u0647" : "0", #هاء
    u"\u0641" : "1", #فاء
    u"\u0628" : "1", #باء
    u"\u062e" : "2", #خاء
    u"\u062c" : "2", #جيم
    u"\u0632" : "2", #زاي
    u"\u0633" : "2", #سين
    u"\u0635" : "2", #صاد
    u"\u0638" : "2", #ظاء
    u"\u0642" : "2", #قاف
    u"\u0643" : "2", #كاف
    u"\u063a" : "2", #غين
    u"\u0634" : "2", #شين
    u"\u062a" : "3", #تاء
    u"\u062b" : "3", #ثاء
    u"\u062f" : "3", #دال
    u"\u0630" : "3", #ذال
    u"\u0636" : "3", #ضاد
    u"\u0637" : "3", #طاء
    u"\u0629" : "3", #تاء مربوطة
    u"\u0644" : "4", #لام
    u"\u0645" : "5", #ميم
    u"\u0646" : "5", #نون
    u"\u0631" : "6", #راء
}

SOUNDEX_TRANSLATION = {
    u'\u0621' : "A", # ء
    u'\u0622' : "A", # آ
    u'\u0623' : "A", # أ
    u'\u0624' : "W", # ؤ
    u'\u0625' : "A", # إ
    u'\u0626' : "Y", # ئ
    u'\u0627' : "A", # ا
    u'\u0629' : "T", # ة
    u'\u0649' : "Y", # ى
    u'\u0628' : "B", # ب
    u'\u062a' : "T", # ت
    u'\u062b' : "T", # ث
    u'\u062c' : "J", # ج
    u'\u062d' : "H", # ح
    u'\u062e' : "K", # خ
    u'\u062f' : "D", # د
    u'\u0630' : "Z", # ذ
    u'\u0631' : "R", # ر
    u'\u0632' : "Z", # ز
    u'\u0633' : "S", # س
    u'\u0634' : "S", # ش
    u'\u0635' : "S", # ص
    u'\u0636' : "D", # ض
    u'\u0637' : "T", # ط
    u'\u0638' : "Z", # ظ
    u'\u0639' : "A", # ع
    u'\u063a' : "G", # غ
    u'\u0641' : "F", # ف
    u'\u0642' : "Q", # ق
    u'\u0643' : "K", # ك
    u'\u0644' : "L", # ل
    u'\u0645' : "M", # م
    u'\u0646' : "N", # ن
    u'\u0647' : "H", # ه
    u'\u0648' : "W", # و
    u'\u064a' : "Y", # ي
}



def soundex_map_code(word: str):

    encoded_word = ''
    word_length = len(word)

    for i in range(word_length):
        char = word[i]
        if char in SOUNDEX_CODE:
            encoded_word += SOUNDEX_CODE[char]
        else:
            encoded_word+= str(0)
        
    return encoded_word


def soundex_trim_rep(word: str):

    last_char  = None
    clean_word = ""
    word_length = len(word)

    for i in range(word_length):
        char = word[i]
        if char != last_char:
            clean_word+= char
        last_char = char
    return clean_word


def soundex(word:str , length:int = 6) -> str:
    if not word:
        return ""

    # Diacritics and tatweel are not letters: left in the word they are
    # encoded as vowels, so identical codes around them were no longer merged
    # and a vocalized word got another code than the same word unvocalized.
    word = araby.strip_tatweel(araby.strip_tashkeel(word))
    if not word:
        return ""

    soundex = word[0]
    soundex = SOUNDEX_TRANSLATION.get(soundex, soundex)
    rest = word[1:]

    encoded_rest = soundex_map_code(rest)
    clean_encoded_rest = soundex_trim_rep(encoded_rest)
    
    soundex += clean_encoded_rest
    soundex = soundex.replace("0","")
    total_len = len(soundex)

    if total_len > length :
        soundex = soundex[0:length]
    else:
        soundex += "0"*(length - total_len)
    
    return soundex
