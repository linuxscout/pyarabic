from abc import ABC, abstractmethod

from typing_extensions import override

from pyarabic.number_const import NumberTag
from .araby import is_vocalized

try:
    import araby
    import number_const as nbconst
    from numberhelper import ArNumberHelper, ModifiedNumberHelper

except ImportError:
    from . import araby
    from . import number_const as nbconst
    from . import numberhelper
from .number_const import (
    GENDER_ML, GENDER_FM,
    CASE_RF3, CASE_NSB, CASE_JR
)
import math
from .arnumbers import ArNumbers, WAW_JOINER

class AbstractNumericWord(ABC):
    """
    Base class for a single word in an Arabic number.
    """

    def __init__(
        self,
        lemma="",
        gender=GENDER_ML,
        number_tag=0,
        inflection=CASE_RF3,
        is_vocalized=False,
        attached=False,
    ):
        self.lemma = lemma
        self.gender = gender
        self.number_tag = number_tag
        self.inflection = inflection
        self.is_vocalized = is_vocalized
        self.attached = attached
        self.word = ""
        self.vocalized = ""
        # used to hide the numeric word, for example:
        # 1000 => ألف
        # 2000 => الفان
        # 2 => ديناران
        self.hidden = False

    # Gender

    @property
    def gender(self):
        return self._gender

    @gender.setter
    def gender(self, value):
        if value not in (GENDER_ML, GENDER_FM):
            raise ValueError("Invalid gender")
        self._gender = value

    @property
    def is_masculine(self):
        return self.gender == GENDER_ML

    @property
    def is_feminine(self):
        return self.gender == GENDER_FM

    def set_masculine(self):
        self.gender = GENDER_ML

    def set_feminine(self):
        self.gender = GENDER_FM

    # Inflection

    @property
    def inflection(self):
        return self._inflection

    @inflection.setter
    def inflection(self, value):
        if value not in (CASE_RF3, CASE_NSB, CASE_JR):
            raise ValueError("Invalid inflection")
        self._inflection = value

    @property
    def is_marfou3(self):
        return self.inflection == CASE_RF3

    @property
    def is_mansoub(self):
        return self.inflection == CASE_NSB

    @property
    def is_majrour(self):
        return self.inflection == CASE_JR

    def set_marfou3(self):
        self.inflection = CASE_RF3

    def set_mansoub(self):
        self.inflection = CASE_NSB

    def set_majrour(self):
        self.inflection = CASE_JR

    # Number tag

    @property
    def number_tag(self):
        return self._number_tag

    @number_tag.setter
    def number_tag(self, value):
        allowed = (
            0,
            NumberTag.SINGULAR,
            NumberTag.DUAL,
            NumberTag.PLURAL,
        )
        if value not in allowed:
            raise ValueError("Invalid number tag")
        self._number_tag = value

    @property
    def is_singular(self):
        return self.number_tag == NumberTag.SINGULAR

    @property
    def is_dual(self):
        return self.number_tag == NumberTag.DUAL

    @property
    def is_plural(self):
        return self.number_tag == NumberTag.PLURAL

    def set_singular(self):
        self.number_tag = NumberTag.SINGULAR

    def set_dual(self):
        self.number_tag = NumberTag.DUAL

    def set_plural(self):
        self.number_tag = NumberTag.PLURAL

    # Vocalization

    @property
    def is_vocalized(self):
        return self._is_vocalized

    @is_vocalized.setter
    def is_vocalized(self, value):
        if not isinstance(value, bool):
            raise TypeError("is_vocalized must be a boolean")
        self._is_vocalized = value

    # Attachment

    @property
    def attached(self):
        return self._attached

    @attached.setter
    def attached(self, value):
        if not isinstance(value, bool):
            raise TypeError("attached must be a boolean")
        self._attached = value

    # Lemma

    @property
    def lemma(self):
        return self._lemma

    @lemma.setter
    def lemma(self, value):
        if not isinstance(value, str):
            raise TypeError("lemma must be a string")
        self._lemma = value

    # Word

    @property
    def word(self):
        return self._word


    @word.setter
    def word(self, value):
        if not isinstance(value, str):
            raise TypeError("word must be a string")
        self._word = value

    @property
    def vocalized(self):
        return self._vocalized


    @vocalized.setter
    def vocalized(self, value):
        if not isinstance(value, str):
            raise TypeError("vocalized must be a string")
        self._vocalized = value

    def get_tags(self):
        """
        return word tags
        """
        return {
            "inflection": self.inflection,
            "is_vocalized": self.is_vocalized,
            "attached": self.attached,
            "lemma": self.lemma,
            "word": self.word,
            "vocalized": self.vocalized,
            "gender": self.gender,
            "number_tag": self.number_tag,
        }
    @abstractmethod
    def inflect(self):
        """Apply grammatical inflection."""
        pass

    def hide(self):
        self.hidden = True
    def show(self):
        self.hidden = False
    @property
    def is_hidden(self):
        return self.hidden

    def __str__(self):
        return self.vocalized  if self.is_vocalized else self.word

    def __repr__(self):
        return (
            f"{self.__class__.__name__}("
            f"lemma={self.lemma!r}, "
            f"gender={self.gender}, "
            f"number_tag={self.number_tag}, "
            f"inflection={self.inflection}, "
            f"is_vocalized={self.is_vocalized}, "
            f"attached={self.attached},"
            f"vocalized='{self.vocalized}',"
            f"word='{self.word}',"
            ")"
        )

class ArDigitWord(AbstractNumericWord):

    def __init__(
        self,
        digit=0,
        ten_power=0,
        gender=GENDER_ML,
        inflection=CASE_RF3,
        is_vocalized=True,
        attached=False,
        lemma_variant=0,
    ):
        super().__init__(
            gender=gender,
            number_tag=0,
            inflection=inflection,
            is_vocalized=is_vocalized,
            attached=attached,
        )

        self.digit = digit
        self.ten_power = ten_power
        self.nbhelper = numberhelper.ModifiedNumberHelper()
        self.lemma_variant = lemma_variant
        self.lemma = self.get_lemma()
        # used to avoid waw on 10 with 11 to 19
        self.no_waw = False

    @property
    def digit(self):
        return self._digit

    @digit.setter
    def digit(self, value):
        if not isinstance(value, int) or isinstance(value, bool):
            raise TypeError("digit must be an integer")
        if not 0 <= value <= 10:
            raise ValueError("digit must be between 0 and 10")
        self._digit = value

    @property
    def ten_power(self):
        return self._ten_power

    @ten_power.setter
    def ten_power(self, value):
        if not isinstance(value, int) or isinstance(value, bool):
            raise TypeError("ten_power must be an integer")
        self._ten_power = value

    def inflect(self):
        """
        inflect word according to tags
        """
        number = int(self.digit) * 10**(self.ten_power)
        tags_new = self.get_tags()
        tags_new["inflection"] = self.inflection
        # tags_new["inflection"] = self.nbhelper.map_inflection(self.inflection)
        tags_new["variant"] = self.lemma_variant
        # tags_new["gender"] = self.nbhelper.map_gender(self.gender)
        nword  = self.lemma
        if self.ten_power == 2:
            nword = self.nbhelper._get_hundreds_word_by_tags(number, tags_new, vocalized=True)
        elif self.ten_power == 1:
            nword = self.nbhelper._get_tens_word_by_tags(number, tags_new, vocalized=True)
        # working on
        elif self.ten_power == 0:
            nword = self.nbhelper._get_unit_word_by_tags(number, tags_new, vocalized=True)
        self.vocalized = nword
        self.word = araby.strip_tashkeel(nword)
        return self.vocalized



    def get_lemma(self):
        # lookup for lemma in a dictonary
        # or using proper methods, using ArNumbersHelper class
        number = self.digit * 10**(self.ten_power)
        tags = {
            "inflection": "مرفوع", #CASE_RF3
            "is_vocalized": True,
            "attached": False,
            "gender":  self.gender,
            "number_tag": 0,
            "variant": self.lemma_variant,
        }
        if number >= 100:
            nword = self.nbhelper._get_hundreds_word_by_tags(number, tags, True)
        elif number > 10:
            nword = self.nbhelper._get_tens_word_by_tags(number, tags, True)
        # working on
        elif number <= 10:
            nword = self.nbhelper._get_unit_word_by_tags(number, tags, True)
        return nword

    def with_waw(self):
        if not self.no_waw:
            return araby.WAW +araby.FATHA+ self.vocalized
        else:
            return self.vocalized







class ArThousandsWord(AbstractNumericWord):
    """
    A class that handles the properties of a  Thousands word in an Arabic number.
    Inherits from abstractNumericWord.
    Attributes:
        digit (int): The digit value (0-9).
        thousand_power (int): The power of thousands associated with the digit.
    """

    def __init__(
        self,
        digit=0,
        thousand_power=0,
        gender=GENDER_ML,
        inflection=CASE_RF3,
        is_vocalized=False,
        attached=False,
        lemma_variant="",
        number_tag=0,
         ):
        super().__init__(
        lemma="",
        gender=gender,
        number_tag= number_tag,
        inflection= inflection,
        is_vocalized=is_vocalized,
        attached=attached,
        )
        self._digit = digit
        self._thousand_power = thousand_power
        # use costomized lemma, or a variant firstly,
        #  or, the lemma is extracted from constant for digits
        self.nbhelper = numberhelper.ModifiedNumberHelper()

        if lemma_variant:
            self.lemma = lemma_variant
        else:
            # get lemma from dictionary using digit or number
            self.lemma = self.get_lemma()


    @property
    def digit(self):
        """Get the digit value."""
        return self._digit

    @digit.setter
    def digit(self, value):
        """Set the digit value (0-9)."""
        if not isinstance(value, int) or isinstance(value, bool):
            raise TypeError("digit must be an integer")
        if not 0 <= value <= 9:
            raise ValueError("digit must be between 0 and 9")
        self._digit = value

    @property
    def thousand_power(self):
        """Get the power of thousand."""
        return self._thousand_power

    @thousand_power.setter
    def thousand_power(self, value):
        """Set the power of thousand."""
        if not isinstance(value, int) or isinstance(value, bool):
            raise TypeError("thousand_power must be an integer")
        self._thousand_power = value

    def inflect(self):
        """
        Inflection using other methods, or using tables.
        """
        number = 1000 ** (self.thousand_power)
        tags = self.get_tags()
        tags["inflection"] = self.nbhelper.map_inflection(self.inflection)
        tags["gender"] = self.nbhelper.map_gender(self.gender)
        nword = self.nbhelper._get_thausands_multiples_word_by_tags(number, tags, self.is_vocalized)
        self.vocalized = nword
        self.word = araby.strip_tashkeel(nword)
        return nword

    def get_lemma(self):
        # lookup for lemma in a dictonary
        # or using proper methods, using ArNumbersHelper class
        tags = {
            "inflection": "مرفوع",
            "is_vocalized": True,
            "attached": False,
            "gender": "مذكر",
            "number_tag": 1,
        }

        number = 1000 ** (self.thousand_power)
        return self.nbhelper._get_thausands_multiples_word_by_tags(number, tags, True)

class ModifiedArNumbers(ArNumbers):
    def __init__(self, gender=GENDER_ML, case=CASE_RF3, type="number", with_counted_noun = False):
        super().__init__(gender=gender,
                       case=case,
                       type=type,
                       with_counted_noun = with_counted_noun
                    )

    @override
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
            # --------------------
            i = blocks_num
            inflection = self.get_inflection()
            while i >= 0:  # (i = blocks_num i > = 0 i--):
                is_last_bloc = i == 0 or (i != 0 and sums[i - 1] <= 2)
                number = math.floor(int(blocks[i]))
                gender = 1 if i != 0 else self.get_gender()

                complement = True if i != 0 else (self.has_counted_noun() and is_last_bloc)
                final_complement = self.has_counted_noun() and is_last_bloc

                tuple_word_list = self._written_block_features(number, gender, inflection, complement)
                # update complement with given complement
                text = ""

                for dword, thword in tuple_word_list:
                    d_vocalized = ""
                    th_vocalized = ""

                    if thword is not None:
                        if i != 0:
                            thword.thousand_power = i
                            thword.attached = final_complement
                            thword.inflect()

                        th_vocalized = thword.vocalized

                    if dword is not None:
                        if th_vocalized and dword.is_hidden:
                            if text:
                                d_vocalized = dword.with_waw()
                        else:
                            d_vocalized = dword.inflect()
                            if text:
                                d_vocalized = dword.with_waw()

                    text = " ".join(filter(None, [
                        text,
                        d_vocalized,
                        th_vocalized,
                    ]))

                if text:
                    items.append(text)
                # complement_tags, repeated_complement_tags = self._prepare_complement_tags(number,
                #                                                                           gender,
                #                                                                           inflection,
                #                                                                           complement,
                #                                                                           final_complement
                #                                                                           )
                # if text:
                #     if i != 0:
                #         # inflect_tag =  complement_tags.get("inflection","مرفوع")
                #         # number_tag =  complement_tags.get("number",1)
                #         thausands_word = self._get_thausands_multiples_words(i, complement_tags)
                #
                #         if text == "<EMPTY>":
                #             text = thausands_word
                #         elif text.endswith("<REPEAT>"):
                #             text = text.replace("و<REPEAT>", "")
                #             repeated_thausands_word = self._get_thausands_multiples_words(i, repeated_complement_tags)
                #
                #             text += "" + WAW_JOINER.join([thausands_word, repeated_thausands_word])
                #             # print("YYYY-", text, repeated_complement_tags)
                #         else:
                #             text += " " + thausands_word
                #
                #     items.append(text)
                i -= 1
            string = WAW_JOINER.join(items)
        else:
            string = self._get_zero_word()
            # string = u'صفر'

        if not self.vocalized:
            return araby.strip_tashkeel(string)
        else:
            # adjust all waw harakat
            string = string.replace(WAW_JOINER+araby.FATHA+" ", WAW_JOINER+araby.FATHA)
        return string


    def _written_block_features(self, number, gender=GENDER_ML, inflection=CASE_RF3, complement=False):
        """
        Spell sub block number of three digits max in Arabic idiom
        @param number: number Sub block number of three digits max you want to spell in Arabic idiom
        @type number: integer
        @return: The Arabic idiom that spells inserted sub block
        @rtype: String
        """
        if number >= 1000:
            return ((None, None), (None, None), (None, None))
        # unit  = number % 10 if number != 10 else 10
        # the number ten is considered as unit, in only one case (when number == 10)
        unit  = number % 10 if number != 10 else 10
        ten = (number % 100 )//10 if number != 10 else 0
        hundred = number //100
        unit_dword = None
        unit_complement = None
        ten_dword = None
        ten_complement = None
        hundred_dword = None
        hundred_complement = None
        unit_variant = 0
        if unit:
            if unit == 1 and gender == GENDER_FM:
                if number == 1 or ten == 0:
                    unit_variant = 1
            unit_inflection = inflection
            cmp_inflection = inflection
            attached = complement
            if ten == 1:
                attached = True
                if unit == 2:
                    unit_inflection = inflection
                if unit == 1 and gender == GENDER_ML:
                    unit_variant = 1
                else:
                    unit_inflection = CASE_NSB

            unit_dword = ArDigitWord(digit=unit,ten_power=0,
                                     gender=gender,
                                     inflection= unit_inflection,
                                     attached=attached,
                                     is_vocalized=True,
                                     lemma_variant=unit_variant,
                                     )
            if unit == 1:
                number_tag = NumberTag.SINGULAR
            elif unit == 2:
                number_tag = NumberTag.DUAL
            else:
                number_tag = NumberTag.PLURAL
                cmp_inflection = CASE_JR

            unit_complement = ArThousandsWord(
                                # to be configured out of this function
                                # thousand_power=thousand_power,
                                inflection=cmp_inflection,
                                number_tag= number_tag,
                                # attached, to be fixed later, when the external unt is given
                                is_vocalized=True,
                                )
        if ten:

            attached = complement
            if ten == 1:
                inflection = CASE_NSB
                attached = True

                # if unit == 0:
                #     inflection = CASE_JR
                #     attached = complement
                # else:
                #     inflection = CASE_NSB
                #     attached = True
            ten_dword = ArDigitWord(digit=ten,ten_power=1,
                                     gender=gender,
                                     inflection=inflection,
                                     attached= attached,
                                     is_vocalized=True,
                                     )
            cmp_inflection = CASE_NSB
            cmp_number_tag = NumberTag.SINGULAR
            if ten == 1:
                # this case is handled as unit (number == 10 as unit)
                # cmp_inflection = CASE_JR
                # cmp_number_tag = NumberTag.PLURAL
                if unit != 0:
                    ten_dword.no_waw = True
                # if unit == 0:
                #     cmp_inflection = CASE_JR
                #     cmp_number_tag = NumberTag.PLURAL
                # else:
                #     cmp_inflection = CASE_NSB
                    # cmp_number_tag = NumberTag.SINGULAR
            ten_complement = ArThousandsWord(
                                # to be configured out of this function
                                # thousand_power=thousand_power,
                                inflection= cmp_inflection,
                                number_tag=  cmp_number_tag,
                                # attached, to be fixed later, when the external unt is given
                                is_vocalized=True,
                                )
        if hundred:
            hundred_dword = ArDigitWord(digit=hundred,ten_power=2,
                                        gender=gender,
                                        inflection=inflection,
                                        # attached or not, will be decided later
                                        # attached= attached,
                                        is_vocalized=True,
                                        )
            hundred_complement = ArThousandsWord(
                                # to be configured out of this function
                                # thousand_power=thousand_power,
                                inflection=CASE_JR,
                                number_tag= NumberTag.SINGULAR,
                                # attached, to be fixed later, when the external unt is given
                                is_vocalized=True,
                                )
        # filter the complement to be used
        ############################
        ##
        # tens | units | Hund.| used complements
        # 0    |    0  | 0   |  None
        # 0    |    0  | 1   |  hundred complement
        # 0    |    1  | 0   | unit complement
        # 0    |    1  | 1   | Both if unit in (1,2) else unit complement
        #----------------------
        # 1    |    0  | 0   | ten complement
        # 1    |    0  | 1   | ten complement
        # 1    |    1  | 0   | ten complement
        # 1    |    1  | 1   | ten complement
        # print(hundred_complement)
        if ten:
            unit_complement =  None
            hundred_complement = None
            if hundred_dword:
                hundred_dword.attached = False
        elif unit:
            if unit > 2:
                hundred_complement = None
                if hundred_dword:
                    hundred_dword.attached = False
            elif 1<=unit<=2:
                # if unit and complement hide unit
                unit_dword.hide()
            ten_complement = None
        else:
            if hundred_dword:
                hundred_dword.attached = complement
        #     unit_complement = None
        #     ten_complement = None

        nword_list = ((hundred_dword, hundred_complement), (unit_dword, unit_complement), (ten_dword, ten_complement), )
        # print(nword_list)
        return nword_list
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

