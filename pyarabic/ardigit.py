GENDER_ML = 1
GENDER_FM = 2
CASE_RF3 = 1
CASE_NSB = 2
CASE_JR  = 3

class NumberWord:
    """
    A class that handles the properties of a single Number word
    in an Arabic number.

    Attributes:
        value (string /int): the value of this word
        stem = "", the stem of the word,
        number_tag (int): The grammatical number of the word
        gender (int): The grammatical gender (masculine/feminine).
        inflection (int): The grammatical case (marfou3, mansoub, majrour).
        is_vocalized (bool): Whether the output should be vocalized.
        attached (bool): Whether the digit is attached to another word.
        word: The unvocalized Arabic word.
        vocalized: The fully vocalized Arabic word.
    """

    def __init__(
        self,
        value=0,
        gender=GENDER_ML,
        inflection=CASE_RF3,
        is_vocalized=False,
        attached=False
    ):
        self._value = value
        self._gender = gender
        self._inflection = inflection
        self._is_vocalized = is_vocalized
        self._attached = attached
        self.word = ""
        self.vocalized = ""

    @property
    def gender(self):
        """Get the grammatical gender."""
        return self._gender

    @gender.setter
    def gender(self, value):
        """Set the grammatical gender."""
        if value not in (GENDER_ML, GENDER_FM):
            raise ValueError("gender must be masculine or feminine")
        self._gender = value

    @property
    def inflection(self):
        """Get the grammatical inflection."""
        return self._inflection

    @inflection.setter
    def inflection(self, value):
        """Set the grammatical inflection."""
        if value not in (CASE_RF3, CASE_NSB, CASE_JR):
            raise ValueError(
                "inflection must be marfou3, mansoub or majrour"
            )
        self._inflection = value

    @property
    def is_vocalized(self):
        """Get the vocalization flag."""
        return self._is_vocalized

    @is_vocalized.setter
    def is_vocalized(self, value):
        """Set the vocalization flag."""
        if not isinstance(value, bool):
            raise TypeError("is_vocalized must be a boolean")
        self._is_vocalized = value

    @property
    def attached(self):
        """Get the attachment flag."""
        return self._attached

    @attached.setter
    def attached(self, value):
        """Set the attachment flag."""
        if not isinstance(value, bool):
            raise TypeError("attached must be a boolean")
        self._attached = value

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

    def __repr__(self):
        return (
            f"ArDigit(digit={self.digit}, "
            f"ten_power={self.ten_power}, "
            f"gender={self.gender}, "
            f"inflection={self.inflection}, "
            f"is_vocalized={self.is_vocalized}, "
            f"attached={self.attached})"
        )
    def __str__(self):
        if self.is_vocalized:
            return self.vocalized
        else:
            return self.word

class ArDigit:
    """
    A class that handles the properties of a single digit
    in an Arabic number.

    Attributes:
        digit (int): The digit value (0-9).
        ten_power (int): The power of ten associated with the digit.
        gender (int): The grammatical gender (masculine/feminine).
        inflection (int): The grammatical case (marfou3, mansoub, majrour).
        is_vocalized (bool): Whether the output should be vocalized.
        attached (bool): Whether the digit is attached to another word.
        word: The unvocalized Arabic word.
        vocalized: The fully vocalized Arabic word.
    """

    def __init__(
        self,
        digit=0,
        ten_power=0,
        gender=GENDER_ML,
        inflection=CASE_RF3,
        is_vocalized=False,
        attached=False
    ):
        self._digit = digit
        self._ten_power = ten_power
        self._gender = gender
        self._inflection = inflection
        self._is_vocalized = is_vocalized
        self._attached = attached
        self.word = ""
        self.vocalized = ""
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
    def ten_power(self):
        """Get the power of ten."""
        return self._ten_power

    @ten_power.setter
    def ten_power(self, value):
        """Set the power of ten."""
        if not isinstance(value, int) or isinstance(value, bool):
            raise TypeError("ten_power must be an integer")
        self._ten_power = value

    @property
    def gender(self):
        """Get the grammatical gender."""
        return self._gender

    @gender.setter
    def gender(self, value):
        """Set the grammatical gender."""
        if value not in (GENDER_ML, GENDER_FM):
            raise ValueError("gender must be masculine or feminine")
        self._gender = value

    @property
    def inflection(self):
        """Get the grammatical inflection."""
        return self._inflection

    @inflection.setter
    def inflection(self, value):
        """Set the grammatical inflection."""
        if value not in (CASE_RF3, CASE_NSB, CASE_JR):
            raise ValueError(
                "inflection must be marfou3, mansoub or majrour"
            )
        self._inflection = value

    @property
    def is_vocalized(self):
        """Get the vocalization flag."""
        return self._is_vocalized

    @is_vocalized.setter
    def is_vocalized(self, value):
        """Set the vocalization flag."""
        if not isinstance(value, bool):
            raise TypeError("is_vocalized must be a boolean")
        self._is_vocalized = value

    @property
    def attached(self):
        """Get the attachment flag."""
        return self._attached

    @attached.setter
    def attached(self, value):
        """Set the attachment flag."""
        if not isinstance(value, bool):
            raise TypeError("attached must be a boolean")
        self._attached = value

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

    def __repr__(self):
        return (
            f"ArDigit(digit={self.digit}, "
            f"ten_power={self.ten_power}, "
            f"gender={self.gender}, "
            f"inflection={self.inflection}, "
            f"is_vocalized={self.is_vocalized}, "
            f"attached={self.attached})"
        )
    def __str__(self):
        if self.is_vocalized:
            return self.vocalized
        else:
            return self.word
