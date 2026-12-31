#!/usr/bin/python
# -*- coding=utf-8 -*-
"""
Arabic numbers routins
@author: Taha Zerrouki
@contact: taha dot zerrouki at gmail dot com
@copyright: Arabtechies, Arabeyes, Taha Zerrouki
@license: GPL
@date:2017/02/14
@version: 0.3
# ArNumbers is imported from
license:   LGPL <http://www.gnu.org/licenses/lgpl.txt>
link      http://www.ar-php.org
category  Text
author    Khaled Al-Shamaa <khaled.alshamaa@gmail.com>
copyright 2009 Khaled Al-Shamaa
"""
from __future__ import (
    absolute_import,
    print_function,
    unicode_literals,
    division,
)

import math
# from six import text_type as unicode


try:
    import araby
    import number_const as nbconst
    import named_const as nmconst
    from numberhelper import ArNumberHelper
    import arabrepr

except ImportError:
    from . import araby
    from . import number_const as nbconst
    from . import named_const as nmconst
    from . import arabrepr
    from . import numberhelper
# WAW_JOINER = u' و '
WAW_JOINER = u' '+araby.WAW
GENDER_ML = 1
GENDER_FM = 2
CASE_RF3 = 1
CASE_NSB = 2
CASE_JR  = 3



class ArNumbers(object):
    '''
    Arabic number class
    '''
    # _individual = {}
    # _feminine = 1
    # _format = 1


    ##"""
    ##     * Loads initialize values
    ##"""
    def __init__(self, gender=GENDER_ML, case=CASE_RF3, type="number", with_counted_noun = False):
        # self._format = case
        self._inflection = case
        self._type = type
        self._gender = gender
        # self._feminine = gender
        self.vocalized = False
        self.with_counted_noun = with_counted_noun
        self._individual = nbconst.INDIVIDUALS
        self._individual_variant = nbconst.INDIVIDUALS_VARIANT
        self.complications = nbconst.COMPLICATIONS
        self.nbhelper = numberhelper.ArNumbersHelper()

    @property
    def _format(self):
        return self._inflection
    @property
    def _feminine(self):
        return self._gender

    def set_feminine(self, value=GENDER_FM):
        """
         Set feminine flag of the counted object
         @param value: value Counted object feminine (1 for masculine & 2 for feminine)
         @type value: integer
         @return: True if success, or False if fail
         @rtype: boolean
         """
        self.set_gender(value)
    def set_masculine(self):
        """
         Set feminine flag of the counted object
         @param value: value Counted object feminine (1 for masculine & 2 for feminine)
         @type value: integer
         @return: True if success, or False if fail
         @rtype: boolean
         """
        self.set_gender(GENDER_ML)

    def set_gender(self, value):
        """
         Set the gender flag of the counted object
         @param value: value Counted object feminine (1 for masculine & 2 for feminine)
         @type value: integer
         @return: True if success, or False if fail
         @rtype: boolean
         """
        if type(value) == str:
            value = self.map_gender_to_int(value)
        self._gender = value


    def set_format(self, value):
        """
        Set the grammar position flag of the counted object
        @param value: Grammar position of counted object (1 if Marfoua & 2 if Mansoub or Majrour)
        @type value: integer
        @return: True if success, or False if fail
        @rtype: boolean
        """
        self.set_inflection(value)
        # if value in (CASE_RF3, CASE_NSB, CASE_JR):
        #     self._format = value

    def enable_vocalization(self):
        self.vocalized = True

    def disabble_vocalization(self):
        self.vocalized = False

    def has_counted_noun(self):
        return self.with_counted_noun
    def enable_counted_noun(self):
        self.with_counted_noun = True
    def disabble_counted_noun(self):
        self.with_counted_noun = False
    def get_feminine(self):
        """
        Get the feminine flag of counted object
        @return: return current setting of counted object feminine flag
        @rtype: integer
        """
        return self.get_gender()

    def get_gender(self):
        """
        Get the feminine flag of counted object
        @return: return current setting of counted object feminine flag
        @rtype: integer
        """
        return self._gender
    def is_fem(self):
        """
        get if is feminine
        @return: return current setting of counted object feminine flag
        @rtype: Boolean
        """
        return self._gender == GENDER_FM
    def is_male(self):
        """
        get if is masculine
        @return: return current setting of counted object feminine flag
        @rtype: integer
        """
        return self._gender == GENDER_ML

    def is_marfou3(self, inflection):
        return inflection == nbconst.InflectionTag.MARFOU3
    def is_mansoub(self, inflection):
        return inflection == nbconst.InflectionTag.MANSOUB
    def is_majrour(self, inflection):
        return inflection == nbconst.InflectionTag.MAJROUR

    def is_signular(self, number_tag):
        return number_tag == nbconst.NumberTag.SINGULAR
    def is_dual(self, number_tag):
        return number_tag == nbconst.NumberTag.DUAL
    def is_plural(self, number_tag):
        return number_tag == nbconst.NumberTag.PLURAL

    def reverse(self, gender):
        """
        Reverse the gender flag of the counted object
        """
        return GENDER_FM if gender == GENDER_ML  else GENDER_ML

    def get_format(self):
        """
        Get the grammer position flag of counted object
        @return: return current setting of counted object grammer position flag
        @rtype: integer
        """
        return self.get_inflection()
        return self._format

    def get_inflection(self):
        """
        Get the grammer position flag of counted object
        @return: return current setting of counted object grammer position flag
        @rtype: integer
        """
        return self._inflection

    def set_marfou3(self):
        self._inflection = CASE_RF3
    def set_mansoub(self):
        self._inflection = CASE_NSB
    def set_majrour(self):
        self._inflection = CASE_JR

    def  map_inflection(self, num_code):
        """
        Convert inflection code
        """
        infl_map = {
            CASE_RF3: nbconst.InflectionTag.MARFOU3,
            CASE_NSB: nbconst.InflectionTag.MANSOUB,
            CASE_JR: nbconst.InflectionTag.MAJROUR,
        }
        return infl_map.get(num_code,num_code)

    def  map_inflection_to_int(self, str_code):
        """
        Convert inflection code
        """
        infl_map = {
            nbconst.InflectionTag.MARFOU3:CASE_RF3,
            nbconst.InflectionTag.MANSOUB:CASE_NSB,
            nbconst.InflectionTag.MAJROUR:CASE_JR,
        }
        return infl_map.get(str_code,str_code)

    def set_inflection(self, value):
        """
        Get the grammer position flag of counted object
        @return: return current setting of counted object grammer position flag
        @rtype: integer
        """
        # if type(value) == str:
        #     value = self.map_inflection_to_int(value)
        # # self._inflection = value
        # if value in (CASE_RF3, CASE_NSB, CASE_JR):
        #     self._inflection = value
        # else:
        #     self._inflection = CASE_RF3
        if value in (CASE_RF3, CASE_NSB, CASE_JR):
            self._inflection = value
        elif value == nbconst.InflectionTag.MARFOU3:
            self._inflection = CASE_RF3
        elif value == nbconst.InflectionTag.MANSOUB:
            self._inflection = CASE_NSB
        elif value == nbconst.InflectionTag.MAJROUR:
            self._inflection = CASE_JR


    def get_word_value(self, word):
        """
        Get the numeric value of a word
        @return: return  a value for a word
        @rtype: integer
        """
        return nbconst.NUMBER_WORDS.get(word, 0)



    def  map_gender(self, num_code):
        """
        Convert gender code
        """
        gender_map = {
            GENDER_ML: nbconst.GenderTag.MASCULINE,
            GENDER_FM: nbconst.GenderTag.FEMININE,
        }
        return gender_map.get(num_code,num_code)


    def  map_gender_to_int(self, str_code):
        """
        Convert gender code
        """
        gender_map = {
            "m":GENDER_ML,
            "مذكر":GENDER_ML,
            nbconst.GenderTag.MASCULINE:GENDER_ML,
            "f": GENDER_FM,
            "مؤنث": GENDER_FM,
            nbconst.GenderTag.FEMININE: GENDER_FM,
        }
        return gender_map.get(str(str_code).lower(),GENDER_ML)

    def map_number_tag(self, num_code):
        mapping = {
            nbconst.NumberTag.SINGULAR:"مفرد",
            nbconst.NumberTag.DUAL:"مثنى",
            nbconst.NumberTag.PLURAL: "جمع",
        }
        return mapping.get(num_code, num_code)

    def int2str(self, number, output_charset=None, main=None):
        """
         Spell integer number in Arabic idiom
         @param number: The number you want to spell in Arabic idiom
         @type number: integer, float or string
         @param  output_charset: (optional) Output charset [utf-8|windows-1256|iso-8859-6]
         default value is None (use set output charset)
         @type  output_charset: string
         @param main:  Main Ar-PHP object to access charset converter options
         @type main: object
         @return: The Arabic idiom that spells inserted number
         @rtype: string
         """
        temp = str(number).split('.')
        string = self._int2str(temp[0])
        if len(temp) > 1:
            # Leading zeros of the decimal part are part of the value: 1.05 and 1.5
            # must not read the same, so they are spelled as zeros before the digits.
            fraction = temp[1]
            zeros = len(fraction) - len(fraction.lstrip(u'0'))
            if zeros == len(fraction):
                dec = self._int2str(fraction)
            else:
                dec = (u'صفر ' * zeros) + self._int2str(fraction[zeros:])
            string += u' فاصلة ' + dec
        if main:
            if output_charset is None:
                output_charset = main.getOutputCharset()
            string = main.coreConvert(string, 'utf-8', output_charset)
        return string

    def _get_thausands_multiples_words(self, order, tags={}):
        """
        Get the thausands word accroding to order and inflection mark, and number.
        """
        number = 1000**(order)
        return self.nbhelper._get_thausands_multiples_word_by_tags(number, tags, self.vocalized)



    def _int2str(self, number_str):
        """
        Spell integer number in Arabic idiom
        @param number_str: The number you want to spell in Arabic idiom
        @type number_str: integer.
        @return: The Arabic idiom that spells inserted number
        @rtype:string
        """

        blocks = []
        items = []
        string = u''
        # ~ number = number#trunc(int(number)) #(int)number)
        try:
            number = int(number_str)
        except  ValueError:
            number = 0

        if int(number) > 0:
            while len(number_str) > 3:
                blocks.append(number_str[-3:])
                number_str = number_str[:len(number_str) - 3]
            blocks.append(number_str)
            blocks_num = len(blocks) - 1
            ### build a table of partial total
            ## to be used to determine if the block is the last one
            sums = []
            sum = 0
            for i, b in enumerate(blocks):
                sum += int(b) * 10 ** (3 * i)
                sums.append(sum)
            #--------------------
            i = blocks_num
            inflection = self.get_inflection()
            while i >= 0:  # (i = blocks_num i > = 0 i--):
                is_last_bloc =  i==0  or (i!=0 and sums[i-1] <= 2)
                number = math.floor(int(blocks[i]))
                gender = 1 if i!=0 else self.get_gender()

                complement = True if i!=0 else (self.has_counted_noun() and is_last_bloc)
                final_complement = self.has_counted_noun() and is_last_bloc

                text = self._written_block_features(number, gender, inflection, complement)
                complement_tags, repeated_complement_tags = self._prepare_complement_tags(number,
                                                                                          gender,
                                                                                          inflection,
                                                                                          complement,
                                                                                          final_complement
                                                                                          )
                if text:
                    if i != 0:
                        # inflect_tag =  complement_tags.get("inflection","مرفوع")
                        # number_tag =  complement_tags.get("number",1)
                        thausands_word = self._get_thausands_multiples_words(i, complement_tags)

                        if text == "<EMPTY>":
                            text = thausands_word
                        elif text.endswith("<REPEAT>"):
                            text = text.replace("و<REPEAT>", "")
                            repeated_thausands_word = self._get_thausands_multiples_words(i, repeated_complement_tags)

                            text += "" + WAW_JOINER.join([thausands_word, repeated_thausands_word])
                            # print("YYYY-", text, repeated_complement_tags)
                        else:
                            text += " " + thausands_word


                    items.append(text)
                i -= 1
            string = WAW_JOINER.join(items)
        else:
            string = self._get_zero_word()
            # string = u'صفر'
        if not self.vocalized:
            return araby.strip_tashkeel(string)
        else:
            # adjust all waw harakat
            string = string.replace(WAW_JOINER, WAW_JOINER+araby.FATHA)
        return string

    def _get_zero_word(self):
        """
        Get the zero word from Arabic zero Number
        """
        tags_zero ={"inflection": self._format,
                    "gender": self.get_feminine(),
                    "attached":False,}
        word = self.nbhelper._get_special_unit_word_by_tags(0, tags_zero, self.vocalized)
        return word


    def _written_block_features(self, number, gender=GENDER_ML, inflection=CASE_RF3, complement=False):
        """
        Spell sub block number of three digits max in Arabic idiom
        @param number: number Sub block number of three digits max you want to spell in Arabic idiom
        @type number: integer
        @return: The Arabic idiom that spells inserted sub block
        @rtype: String
        """
        tags = {"gender": gender, "inflection": inflection,
                # "attached": complement
                }
        number = int(number)
        # hundle special cases
        if  number == 1 :
            if complement:
                return "<EMPTY>"
            else:
                 return self._get_numerical_word(number, tags)
        elif complement and   number == 2:
            return "<EMPTY>"

        items = []

        if number > 99:
            if 200 <= number <= 202 and complement:
                tags_200 = {"gender": gender, "inflection": inflection,
                            "attached": complement

                            }
                # nword = self._get_numerical_word(200, tags_200)
                items.append(self._get_numerical_word(200, tags_200))
            else:
                hundred = (number // 100) * 100
                if number % 100 == 0:
                    tags["attached"]=complement

                items.append(self._get_numerical_word(hundred, tags))
            tmp_number = number % 100
        else:
            tmp_number = number

        # hundle part under hundred
        if tmp_number==1:
            # same gender
            if complement:
                items.append( "<REPEAT>")
            else:
                items.append(self._get_numerical_word(tmp_number, tags))
        elif complement and  tmp_number == 2:
            items.append( "<REPEAT>")

        elif tmp_number == 2:
            # same gender
            items.append(self._get_numerical_word(tmp_number, tags))
        elif 3<= tmp_number <= 10:
            # reverse gender
            tags["gender"] =  self.reverse(gender)
            # choose a variant of vocalization 3achra or 3achAra
            variant = 1 if tmp_number == 10 and gender==GENDER_FM else 0
            tags["variant"] =  variant

            # if number == tmp_number:
            #     tags["attached"]=complement
            tags["attached"]=complement

            items.append(self._get_numerical_word(tmp_number, tags))

        elif 11<=tmp_number <= 19:
            # same gender,
            # special form of One and two
            # the inflection is mansoub, except 12's case
            infl = CASE_NSB if tmp_number!=12 else inflection
            tags_unit = {"gender": gender,
                         "inflection":  infl,
                         "attached": True,
                         }
            unit = tmp_number % 10
            ten = tmp_number - unit
            if unit == 1:
                tags_unit["variant"] = 1
            if unit >= 3:
                tags_unit["gender"] = self.reverse(gender)

            nw_unit = self._get_numerical_word(unit, tags_unit)
            tags_10 = {"gender": gender, "inflection": CASE_NSB,
                       "attached": True,
                       # choose a variant of vocalization
                       "variant":1 if gender==GENDER_FM else 0}
            nw_ten = self._get_numerical_word(ten, tags_10)
            items.append(nw_unit+ " "+nw_ten)

        elif 20<=tmp_number <= 99:
            # same gender,
            # special form of One and two
            unit = tmp_number % 10
            ten = tmp_number - unit
            if unit != 0:
                tags_unit = {"gender": gender,
                             "inflection": inflection,
                             "attached": False,
                             }
                if unit == 1 and gender == GENDER_FM:
                    tags_unit["variant"] = 1
                if unit >= 3:
                    tags_unit["gender"] = self.reverse(gender)
                nw_unit = self._get_numerical_word(unit, tags_unit)
                items.append(nw_unit)
            tags_20 = {"gender": gender, "inflection": inflection, "attached": False}
            nw_ten = self._get_numerical_word(ten, tags_20)
            items.append(nw_ten)
        if u'' in items:
            items.remove(u'')
        string_ = WAW_JOINER.join(items)

        return string_


    def _get_numerical_word(self, number, tags={}, variant=False):
        """
        Get word value by tags
        """

        # gender = self.map_gender(tags.get("gender", GENDER_ML))
        # inflection = self.map_inflection(tags.get("inflection", CASE_RF3))
        # # variant = tags.get("variant", False)
        # tags_new = {"gender": gender,
        #             "inflection": inflection,
        #             "attached": tags.get("attached", False),
        #             "variant": tags.get("variant", False),
        # }
        tags_new = tags.copy()
        tags_new["gender"] = self.map_gender(tags.get("gender", GENDER_ML))
        tags_new["inflection"] = self.map_inflection(tags.get("inflection", CASE_RF3))

        if number >= 100:
            nword = self.nbhelper._get_hundreds_word_by_tags(number, tags_new, self.vocalized)
            return nword
        elif number >= 10:
            nword = self.nbhelper._get_tens_word_by_tags(number, tags_new, self.vocalized)
            return nword
        # working on
        elif number < 10:
            nword = self.nbhelper._get_unit_word_by_tags(number, tags_new, self.vocalized)
            # if variant == 1:
            #     nword = self.nbhelper._get_special_unit_word_by_tags(number, tags_new, self.vocalized)
            # else:
            #     nword = self.nbhelper._get_unit_word_by_tags(number, tags_new, self.vocalized)
            return nword

    def _prepare_complement_tags(self, number, gender=GENDER_ML, inflection=CASE_RF3,
                                 complement=False,
                                 complement_extra = False):
        # prepare complement tags
        complement_tags = {"inflection":"",
                           "number_tag":"",
                           "gender":"",
                           "attached":complement_extra,
                           }
        repeated_complement_tags = {}
        if complement:
            # number
            if number == 2:
                complement_tags["number_tag"] = nbconst.NumberTag.DUAL
            elif 3 <= number%100 <= 10:
                complement_tags["number_tag"] = nbconst.NumberTag.PLURAL
                # text += u' ' + self.complications[i][3]
            else:
                complement_tags["number_tag"] = nbconst.NumberTag.SINGULAR


            # inflection
            if number == 1:
                complement_tags["inflection"] = "مرفوع" if inflection == 1 else "مجرور"
            elif number == 2:
                # text = self.complications[i][inflection]
                complement_tags["inflection"] = "مرفوع" if inflection == 1 else "منصوب"
            elif 0 <= number%100 <= 10 or number in (100,200, 300, 400, 500, 600, 700, 800, 900):
                complement_tags["inflection"] = "مجرور"
            # elif 20 <= number <= 99:
            #     complement_tags["inflection"] = "منصوب"
            else:
                complement_tags["inflection"] = "منصوب"

            # for cases of one and two
            if number >= 101:
                if number%100 == 2:
                    repeated_complement_tags["number_tag"] = nbconst.NumberTag.DUAL
                    repeated_complement_tags["inflection"] = "مرفوع" if inflection == 1 else "منصوب"
                    repeated_complement_tags["attached"] = complement_extra
                elif number%100 == 1:
                    repeated_complement_tags["number_tag"] = nbconst.NumberTag.SINGULAR
                    repeated_complement_tags["inflection"] = "مرفوع" if inflection == 1 else "مجرور"
                    repeated_complement_tags["attached"] = complement_extra

        return complement_tags, repeated_complement_tags
    # TODO:remove
    #  @deprecated
    def _get_numerical_word_usign_table(self, number, tags={}, variant=False):
        """
        Get word value by tags
        """
        gender = tags.get("gender", GENDER_ML)
        inflection = tags.get("inflection", CASE_RF3)
        attached = tags.get("attached", False)

        lookup_table = self._individual
        if variant:
            lookup_table = self._individual_variant

        if number < 20:
            word = lookup_table.get(number, {}).get(gender,{}).get(inflection,"<N/A>")
        else:
            if not attached:
                word = lookup_table.get(number, {}).get(inflection, "<N/A>")
            else:
                word = lookup_table.get(number, {}).get("attached",{}).get(inflection, "<N/A>")
        return word

def number2text(anumber,
                gender=GENDER_ML,
                inflection=CASE_RF3,
                with_counted_name=False
                ):
    """
    Convert number to arabic words, for example convert 25 --> خمسة و عشرون

    Example:
        >>> number2text(523)
        خمسمئة وثلاث وعشرون

    @param anumber: input number
    @type anumber: int
    @return: number words
    @rtype: unicode
    """
    # test if the given type is numeric(float or int
    # if ok, convert it to string
    if type(anumber) is int or type(anumber) is float:
        anumber = str(anumber)
    # if the given type is str/unicode, test if it's a valid number
    elif type(anumber) is str:
        try:
            a = float(anumber);
        except ValueError:
            return u"صفر"
    # if the given number not a valid return 0
    else:
        return u"صفر"
    arbn = ArNumbers()
    # configure
    if type(inflection) == str:
        inflection = arbn.map_inflection_to_int(inflection)
    arbn.set_inflection(inflection)
    arbn.set_gender(gender)
    if with_counted_name:
        arbn.enable_counted_noun()

    return arbn.int2str(anumber)

