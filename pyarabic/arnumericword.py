from abc import ABC, abstractmethod
from pyarabic.number_const import NumberTag
try:
    import araby
    import number_const as nbconst
    from numberhelper import ArNumberHelper

except ImportError:
    from . import araby
    from . import number_const as nbconst
    from . import numberhelper
from .number_const import (
    GENDER_ML, GENDER_FM,
    CASE_RF3, CASE_NSB, CASE_JR
)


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

    def __str__(self):
        return self.vocalized if self.is_vocalized else self.word

    def __repr__(self):
        return (
            f"{self.__class__.__name__}("
            f"lemma={self.lemma!r}, "
            f"gender={self.gender}, "
            f"number_tag={self.number_tag}, "
            f"inflection={self.inflection}, "
            f"is_vocalized={self.is_vocalized}, "
            f"attached={self.attached})"
            f"Lemma={self.lemma})"
        )

class ArDigitWord(AbstractNumericWord):

    def __init__(
        self,
        digit=0,
        ten_power=0,
        gender=GENDER_ML,
        inflection=CASE_RF3,
        is_vocalized=False,
        attached=False,
        lemma_variant="",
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
        self.nbhelper = numberhelper.ArNumbersHelper()
        if lemma_variant:
            self.lemma = lemma_variant
        else:
            self.lemma = self.get_lemma()

    @property
    def digit(self):
        return self._digit

    @digit.setter
    def digit(self, value):
        if not isinstance(value, int) or isinstance(value, bool):
            raise TypeError("digit must be an integer")
        if not 0 <= value <= 9:
            raise ValueError("digit must be between 0 and 9")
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
        tags_new["inflection"] = self.nbhelper.map_inflection(self.inflection)
        tags_new["gender"] = self.nbhelper.map_gender(self.gender)
        nword  = self.lemma
        if number >= 100:
            nword = self.nbhelper._get_hundreds_word_by_tags(number, tags_new, vocalized=True)
        elif number >= 10:
            nword = self.nbhelper._get_tens_word_by_tags(number, tags_new, vocalized=True)
        # working on
        elif number < 10:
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
            "gender":  #GENDER_ML,
                "مؤنث",
            "number_tag": 0,
        }
        if number >= 100:
            nword = self.nbhelper._get_hundreds_word_by_tags(number, tags, True)
        elif number >= 10:
            nword = self.nbhelper._get_tens_word_by_tags(number, tags, True)
        # working on
        elif number < 10:
            nword = self.nbhelper._get_unit_word_by_tags(number, tags, True)
        return nword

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
         ):
        super().__init__(
        lemma="",
        gender=gender,
        number_tag= 0,
        inflection= inflection,
        is_vocalized=is_vocalized,
        attached=attached,
        )
        self._digit = digit
        self._thousand_power = thousand_power
        # use costomized lemma, or a variant firstly,
        #  or, the lemma is extracted from constant for digits
        self.nbhelper = numberhelper.ArNumbersHelper()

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
        return self.nbhelper._get_thausands_multiples_word_by_tags(number, tags, self.is_vocalized)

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