from . import araby
from . import number_const as nbconst
from . import numberhelper
from . import arnumbers as nb
from .number import ArNumbers


class NumberOrdinal(nb.ArNumbers):
    def __init__(self, case=nb.CASE_RF3, type="ordinal"):
        super().__init__(gender=nb.GENDER_ML, case=case, type=type, with_counted_noun=False)

    def number2ordinalX(self, anumber):
        """
        Convert number to arabic words in ordinal form, for example convert 25 --> الخامس والعشرون

          Example:
            >>> number2ordinal(523)
            الخمسمئة والثالث والعشرون
        @param anumber: input number
        @type anumber: int
        @return: number words
        @rtype: unicode
        """
        # test if the given type is numeric(float or int
        # if ok, convert it to string
        a = 0
        if type(anumber) is int:
            anumber = str(anumber)
        # if the given type is str/unicode, test if it's a valid number
        elif type(anumber) is str:
            try:
                _ = int(anumber)
            except ValueError:
                return u"الصفر"
        # if the given number not a valid return 0
        else:
            return u"الصفر"

        # arbn = ArNumbers()
        # self.set_format(case)
        arbn_str = self.int2str(anumber)

        # substitute numeral words to ordinal words
        # normalize waw
        arbn_str = arbn_str.replace(u"و ", u"و")
        tokens = arbn_str.split(" ")
        # the first token:
        # if it's  unit, change it to ordinal
        # and add definate article
        new_list = []
        if self.is_fem():
            ordinal_words = nbconst.UNITS_ORDINAL_WORDS_FEMININ
        else:
            ordinal_words = nbconst.UNITS_ORDINAL_WORDS
        if tokens:
            START = object()
            END = object()
            items = [START, *tokens, END]
            for previous, current, next_ in zip(items, items[1:], items[2:]):
                new_tok = ""
                next_value = self.get_word_value(next_) if next_ is not END else 0
                previous_value = self.get_word_value(previous) if previous is not START else 0
                tmp_tok = current[1:] if self.startswith_waw(current) else current
                # prepare prefix
                if previous is START:
                    prefix = u"ال"
                elif self.startswith_waw(current):
                    prefix = "وال"
                else:
                    prefix = ""
                # if previous is START:
                if  (3<= self.get_word_value(tmp_tok) <= 9
                      and next_value in (1000, 1000000, 1000000000)):
                    new_tok = tmp_tok
                elif self.get_word_value(tmp_tok) == 1 and next_ is END:
                        new_tok = "أول" if not self.is_fem() else "أولى"
                elif current in ("عشر","عشرة")   and 1<= previous_value <= 9:
                    new_tok = "عشرة" if self.is_fem() else "عشر"
                else:
                    new_tok = ordinal_words.get(tmp_tok, tmp_tok)
                # add prefix
                new_tok = prefix + new_tok
                new_list.append(new_tok)

        ordinal_string = u" ".join(new_list)
        return ordinal_string

    def number2ordinal(self,anumber):
        """
        Convert number to arabic words in ordinal form, for example convert 25 --> الخامس والعشرون

          Example:
            >>> number2ordinal(523)
            الخمسمئة والثالث والعشرون
        @param anumber: input number
        @type anumber: int
        @return: number words
        @rtype: unicode
        """
        # test if the given type is numeric(float or int
        # if ok, convert it to string
        a = 0
        if type(anumber) is int:
            anumber = str(anumber)
        # if the given type is str/unicode, test if it's a valid number
        elif type(anumber) is str:
            try:
                _ = int(anumber)
            except ValueError:
                return u"الصفر"
        # if the given number not a valid return 0
        else:
            return u"الصفر"
        arbn_str = self.int2str(anumber)

        # substitute numeral words to ordinal words
        # normalize waw
        arbn_str = arbn_str.replace(u"و ", u"و")
        tokens = arbn_str.split(" ")
        # the first token:
        # if it's  unit, change it to ordinal
        # and add definate article
        new_list = []
        if self.is_fem():
            ordinal_words = nbconst.UNITS_ORDINAL_WORDS_FEMININ
        else:
            ordinal_words = nbconst.UNITS_ORDINAL_WORDS
        if tokens:
            START = object()
            END = object()
            items = [START, *tokens, END]
            for previous, current, next_ in zip(items, items[1:], items[2:]):
                new_tok = ""
                next_value = self.get_word_value(next_) if next_ is not END else 0
                previous_value = self.get_word_value(self._strip_waw(previous)) if previous is not START else 0

                tmp_tok = self._strip_waw(current)
                # prepare prefix
                if previous is START:
                    prefix = u"ال"
                elif current != tmp_tok:
                    prefix = "وال"
                else:
                    prefix = ""
                # if previous is START:
                if (3 <= self.get_word_value(tmp_tok) <= 9
                        and next_value in (1000, 1000000, 1000000000)):
                    new_tok = tmp_tok
                elif self.get_word_value(tmp_tok) == 1 and next_ is END:
                    new_tok = "أول" if not self.is_fem() else "أولى"
                elif current in ("عشر", "عشرة") and 1 <= previous_value <= 9:
                    new_tok = "عشرة" if self.is_fem() else "عشر"
                else:
                    new_tok = ordinal_words.get(tmp_tok, tmp_tok)
                # add prefix
                new_tok = prefix + new_tok
                new_list.append(new_tok)

        ordinal_string = u" ".join(new_list)
        return ordinal_string
    @staticmethod
    def _strip_waw(word):
        """
        Remove a leading conjunction waw, but keep the waw of واحد and واحدة
        """
        if word.startswith(araby.WAW) and not word.startswith(u'واحد'):
            return word[1:]
        return word
    @staticmethod
    def startswith_waw(word):
        """
        return True if the current word start with Waw
        """
        return word.startswith(araby.WAW) and not word.startswith("واحد")

def number2ordinal(anumber, feminin=False, case=1):
    """
    Convert number to arabic words in ordinal form, for example convert 25 --> الخامس والعشرون

      Example:
        >>> number2ordinal(523)
        الخمسمئة والثالث والعشرون
    @param anumber: input number
    @type anumber: int
    @return: number words
    @rtype: unicode
    """
    arbn = NumberOrdinal()
    arbn.set_inflection(case)
    if feminin: arbn.set_feminine()
    arbn_str = arbn.number2ordinal(anumber)
    return arbn_str