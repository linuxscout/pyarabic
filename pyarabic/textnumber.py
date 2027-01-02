import itertools
import re

from . import araby
from . import normalize
from . import number_const as nbconst
from . import named_const as nmconst
from . import arnumbers


class TextNumber():
    def __init__(self,):
        pass

    def text2number(self,text):
        """
        Convert arabic text into number, for example convert تسعة وعشرون = >29.

        Example:
            >>> text2number(u"خمسمئة وثلاث وعشرون")
            523

        @param text: input text
        @type text: unicode
        @return: number extracted from text
        @rtype: integer
        """
        # the result total is 0
        total = 0
        # the partial total for the three number
        partial = 0
        text = araby.strip_tashkeel(text)
        words = text.split(u' ')
        number_words = dict(nbconst.NUMBER_WORDS, **nbconst.TEXT2NUMBER_WORDS)
        # print words
        for word in words:
            if word and word[0] in (u'ف', u'ل', u'ب', u'ك'):
                word = word[1:]
            if self.startswith_waw(word):
                word = word[1:]

            if word in number_words:
                actualnumber = number_words[word]
                if actualnumber % 1000 == 0:
                    # the case of 1000 or 1 million
                    if partial == 0:
                        partial = 1
                    total += partial * actualnumber
                    # re-initiate the partial total
                    partial = 0
                else:
                    partial += number_words[word]
        # add the final partial to total
        total += partial
        return total


    def vocalize_number(self, wordlist, syn_tags=""):
        """ Vocalize a number words clause

        Example:
            >>> txt = u"خمسمئة وثلاثة وعشرين"
            >>> wordlist = araby.tokenize(txt)
            >>> vocalized = vocalize_number(wordlist)
            >>> print u" ".join(vocalized)
            خَمْسمِئَة وَثَلاثَة وَعِشْرِينَ

        @param wordlist: words to vocalize
        @type wordlist: unicode list
        @param syn_tags: tags about the clause
        @type syn_tags: unicode
        @return: the vocalized wordlist.
        @rtype: unicode
        """
        newlist = []
        prefix = u""
        nextword = u""
        # we can pass tags to this number word
        tags = syn_tags
        if len(wordlist) == 1:
            word = wordlist[0]
            word_nm = araby.strip_tashkeel(word)
            key = word_nm
            voc = word
            # the word can have a prefix
            if word_nm and not word_nm.startswith(u'واحد') \
                    and word_nm[0] in (u'و', u'ف', u'ل', u'ب', u'ك'):
                key = word_nm[1:]
                prefix = self.vocalize_prefix(word_nm[0])
            # تحذب بعض الكلمات لأنها تلتبس مع أسماء الأجزاء مثل خُمس وخمس
            # NUMBER_WORDS has spellings without a vocalized form, such as الف and اربعة
            if key in nbconst.VOCALIZED_NUMBER_WORDS and \
                    key not in (u'عشر', u'خمس', u'سبع', u'تسع', u'خمسا', \
                                u'سبعا', u'تسعا', u'عشرا', u'ألفين', u'عشرة', u'صفر', u'ألف'):
                voc = prefix + nbconst.VOCALIZED_NUMBER_WORDS[key]['i']
            return [voc, ]
        for i, word in enumerate(wordlist):
            # save the original word with possible harakat if exist
            # ~ word = wordlist[i]
            word_nm = araby.strip_tashkeel(word)
            key = word_nm
            # the first word can have prefixes
            if i == 0 and word_nm and word_nm != u'واحد' and \
                    word[0] in (u'و', u'ف', u'ل', u'ب', u'ك'):
                if word_nm[0] in (u'ل', u'ب', u'ك'):
                    tags += u"مجرور"
                key = word[1:]
            # elif not word_nm.startswith(u'واحد') and word_nm.startswith(u'و'):
            elif self.startswith_waw(word_nm):
                key = word_nm[1:]
            if key in nbconst.NUMBER_WORDS:
                if word_nm.endswith(u'ين'):
                    tags += u"مجهول"  # إما مجرور أو منصوب
                elif word_nm.endswith(u'ان') or word_nm.endswith(u'ون'):
                    tags += u"مرفوع"
        # add tashkeel
        # wordlist = araby.stripTashkeel(u" ".join(wordlist)).split(' ')
        pre_key = u''
        for i, word in enumerate(wordlist):
            # ~ word = wordlist[i]
            if i + 1 < len(wordlist):
                nextword = wordlist[i + 1]
            else:
                nextword = u""
            key = word
            # the first word can have prefixes
            if word and not word.startswith(u'واحد') and \
                    word[0] in (u'و', u'ف', u'ل', u'ب', u'ك'):
                key = word[1:]
                prefix = self.vocalize_prefix(word[0])
            else:
                prefix = u''
            if key in nbconst.VOCALIZED_NUMBER_WORDS:
                voc = u''
                if nbconst.VOCALIZED_NUMBER_WORDS[key]['s'] == "*":
                    voc = prefix + nbconst.VOCALIZED_NUMBER_WORDS[key]['i']

                # مبني على النصب في حالة المركب العددي
                elif nextword == u'عشر' or nextword == u'عشرة':
                    voc = prefix + nbconst.VOCALIZED_NUMBER_WORDS[key]['n']
                # مبني على النصب في حالة المركب العددي
                elif key == u'عشر' and pre_key in nbconst.NUMBER_TEN_MASCULIN_UNITS:
                    voc = u'عَشَرَ'
                elif key == u'عشرة' and pre_key in nbconst.NUMBER_TEN_FEMININ_UNITS:
                    voc = u'عَشْرَةَ'
                elif u'مرفوع' in tags:
                    if nextword.startswith(u'و'):
                        voc = prefix + nbconst.VOCALIZED_NUMBER_WORDS[key]['r2']
                    else:
                        voc = prefix + nbconst.VOCALIZED_NUMBER_WORDS[key]['r']
                elif u'مجهول' in tags:
                    voc = prefix + nbconst.VOCALIZED_NUMBER_WORDS[key]['i']

                elif u'مجرور' in tags:
                    if nextword.startswith(u'و'):
                        voc = prefix + nbconst.VOCALIZED_NUMBER_WORDS[key]['j2']
                    else:
                        voc = prefix + nbconst.VOCALIZED_NUMBER_WORDS[key]['j']
                # منصوب
                elif u'منصوب' in tags:
                    if nextword.startswith(u'و'):
                        voc = prefix + nbconst.VOCALIZED_NUMBER_WORDS[key]['n2']
                    else:
                        voc = prefix + \
                              nbconst.VOCALIZED_NUMBER_WORDS[key]['n']
                else:
                    voc = prefix + nbconst.VOCALIZED_NUMBER_WORDS[key]['i']
                if voc == prefix:
                    # some words have no such form, as آلاف with a fathatan
                    voc = prefix + nbconst.VOCALIZED_NUMBER_WORDS[key]['i']
                newlist.append(voc)
            else:
                newlist.append(prefix + key)
            pre_key = key
        return newlist

    @staticmethod
    def vocalize_prefix(prefix):
        """
        Add its haraka to the prefix of a number word
        @param prefix: one of the letters و ف ك ل ب
        @type prefix: unicode
        @return: the vocalized prefix
        @rtype: unicode
        """
        return prefix + (araby.KASRA if prefix in (u'ل', u'ب') else araby.FATHA)

    @staticmethod
    def is_unit(word):
        """
        return if the given word is a unit
        @param word: given word to be tested
        @type word: unicode
        @return: if word is a unit return True else False.
        @rtype: Boolean
        """
        return word in nbconst.UNIT_WORDS


    def vocalize_unit(self, numeric, unit):
        """ Vocalize a number words
        @param numeric: given number
        @type numeric: integer
        @param unit: unit to vocalize
        @type unit: unicode
        @return: the vocalized unit, or unit word if itsnt a unit word.
        @rtype: unicode
        """
        # detect tags
        # The given word is not a unit
        unit_nm = araby.strip_tashkeel(unit)
        if not self.is_unit(unit_nm):
            return unit
        tags = u""
        vocalizedunit = unit

        # العدد بين واحد واثنان يتطلب صفة للوحدة ويكون بعدها
        # هذه الحالة لا تبرمج

        if numeric >= 0 and numeric <= 2:
            return unit
        # الإضافة إلى تمييز مضاف  إليه مجرور مفرد
        # تممييز الألف والمئة والمليون والمليار
        # يتطلب إضافة إلى مفرد
        # مثلا ألف رجل
        elif numeric % 100 == 0 or numeric % 1000 == 0:
            tags = u'SingleMajrour'
            vocalizedunit = nbconst.UNIT_WORDS[unit_nm]['a']
        # العدد المفرد يتطلب
        # إضافة إلى الجمع
        elif numeric % 100 <= 10:
            tags += "Plural"
            vocalizedunit = nbconst.UNIT_WORDS[unit_nm]['p']

        elif numeric % 100 < 100:
            tags += 'SingleMansoub'
            vocalizedunit = nbconst.UNIT_WORDS[unit_nm]['n']
        else:
            tags = ''
            vocalizedunit = nbconst.UNIT_WORDS[unit_nm]['i']
        if not vocalizedunit:
            return 'Error' + tags
        else:
            return vocalizedunit

    @staticmethod
    def get_previous_tag(word):
        """Get the word tags
        @param word: given word
        @type word: unicode
        @return:word tag
        @rtype: unicode
        """
        word = araby.strip_tashkeel(word)
        # ~ tags = u''
        if word in nmconst.NOUN_NASEB_LIST:
            return u'منصوب'
        elif word in nmconst.JAR_LIST:
            return u'مجرور'
        elif word in nmconst.RAFE3_LIST:
            return u'مرفوع'
        else:
            return u''


    def extract_number_phrases(self, text):
        """
        Extract number words in a text.

        Example:
            >>> extract_number_phrases(u"وجدت خمسمئة وثلاثة وعشرين دينارا فاشتريت ثلاثة عشر دفترا")
            خمسمئة وثلاثة وعشرين
            ثلاثة عشر

        @param text: input text
        @type text: unicode
        @return: number words extracted from text
        @rtype: integer
        """
        phrases = []

        wordlist = araby.tokenize(text)  # text.split(' ')
        positions = self.detect_number_phrases_position(wordlist)

        for pos in positions:
            if len(pos) >= 2:
                if pos[0] <= len(wordlist) and pos[1] <= len(wordlist):
                    phrases.append(u' '.join(wordlist[pos[0]: pos[1] + 1]))
        return phrases


    def extract_number_context(self, text, ):
        """
        Extract number words in a text within context.

        Example:
            >>> extract_number_context(u"وجدت خمسمئة وثلاثة وعشرين دينارا فاشتريت ثلاثة عشر دفترا")
            ‎وجدت، خمسمئة وثلاثة وعشرين، دينارا
            ‎فاشتريت، ثلاثة عشر ، دفتر

        @param text: input text
        @type text: unicode
        @return: number words extracted from text
        @rtype: integer
        """
        phrases = []
        wordlist = araby.tokenize(text)
        positions = self.detect_number_phrases_position(wordlist)

        for pos in positions:
            if len(pos) >= 2:
                if pos[0] <= len(wordlist) and pos[1] <= len(wordlist):
                    if pos[0] - 1 >= 0:
                        prev = wordlist[pos[0] - 1]
                    else:
                        prev = u''
                    if pos[1] + 1 < len(wordlist):
                        nextword = wordlist[pos[1] + 1]
                    else:
                        nextword = u''
                    phrases.append( \
                        (prev, u' '.join(wordlist[pos[0]:pos[1] + 1]), nextword))
        return phrases


    @staticmethod
    def is_number_word(word, nextword):
        """
        Test if a word is a number word. Some words, such as أحد, are only a
        number word before عشر or عشرة, and أحد and إحدى before the tens too.
        @param word: given word, without tashkeel and prefix
        @type word: unicode
        @param nextword: the word after it, without tashkeel, or None
        @type nextword: unicode
        @return: True if the word is a number word
        @rtype: Boolean
        """
        if word in (u'أحد', u'إحدى', u'اثنا', u'اثني', u'اثنتي', u'اثنتا'):
            if nextword in (u'عشر', u'عشرة'):
                return True
            if word in (u'أحد', u'إحدى') and nextword and nextword.startswith(araby.WAW):
                return 20 <= nbconst.NUMBER_WORDS.get(nextword[1:], 0) <= 90
            return False
        return word in nbconst.NUMBER_WORDS or word in nbconst.TEXT2NUMBER_WORDS or word.isnumeric()

    def detect_number_phrases_position(self, wordlist):
        """
        Detect number words in a text and return positions of each phrase.

        Example:
            >>> txt = u"وجدت خمسمئة وثلاثة وعشرين دينارا فاشتريت ثلاثة عشر دفترا"
            >>> wordlist = araby.tokenize(txt)
            >>> positions_phrases = detect_number_phrases_position(wordlist)
            >>> print positions_phrase
            >>> print positions_phrases
            [(1, 3), (6, 7)]

        @param wordlist: wordlist
        @type wordlist: unicode list
        @return: list of numbers clause positions [(start,end),(start2,end2),]
        @rtype: list of tuple
        """
        # ~ wordlist# = text.split(u' ')
        # print words
        phrases = []
        startnumber = -1
        endnumber = False
        # ~ taglist = []
        for i, word in enumerate(wordlist):
            # ~ word = wordlist[i]
            if i + 1 < len(wordlist):
                nextword = araby.strip_tashkeel(wordlist[i + 1])
            else:
                nextword = None
            # save the original word with possible harakat if exist
            word_nm = araby.strip_tashkeel(word)
            key = word_nm
            # the first word can have prefixes
            if word_nm and startnumber < 0 and not word_nm.startswith(u'واحد') \
                    and word_nm[0] in (u'و', u'ف', u'ل', u'ب', u'ك'):
                key = word_nm[1:]
            elif self.startswith_waw(word_nm):
                key = word_nm[1:]
            if self.is_number_word(key, nextword):
                if startnumber < 0:
                    startnumber = i
                endnumber = i
                # phrase.append(word)
            else:
                if startnumber >= 0:  # There are a previous number phrase.
                    phrases.append((startnumber, endnumber))
                startnumber = -1
        # add the final phrases
        if startnumber >= 0:  # There are a previous number phrase.
            phrases.append((startnumber, endnumber))

        return phrases


    def detect_numbers(self, wordlist):
        """
        Detect number words in a text and return a taglist as BIO.

        Example:
            >>> wordlist = araby.tokenize(u"وجدت خمسمئة وثلاثة وعشرين دينارا فاشتريت ثلاثة عشر دفترا")
            >>> detect_numbers(wordlist)
            ['DO', 'DB', 'DI', 'DI', 'DO', 'DO', 'DB', 'DI', 'DO']

        @param wordlist: wordlist
        @type wordlist: unicode list
        @return: list of tags BIO
        @rtype: list of unicode
        """
        # ~ phrases = []
        starts = False
        taglist = []

        for i, word in enumerate(wordlist):
            # ~ word = wordlist[i]
            if i + 1 < len(wordlist):
                nextword = araby.strip_tashkeel(wordlist[i + 1])
            else:
                nextword = None
            # save the original word with possible harakat if exist
            word_nm = araby.strip_tashkeel(word)
            key = word_nm
            # the first word can have prefixes
            if word_nm and not starts and not word_nm.startswith(u'واحد') \
                    and word_nm[0] in (u'و', u'ف', u'ل', u'ب', u'ك'):
                key = word_nm[1:]
            elif self.startswith_waw(word_nm):
                key = word_nm[1:]
            if self.is_number_word(key, nextword):
                if not starts:
                    taglist.append("DB")
                    starts = True
                else:
                    taglist.append("DI")
            else:
                starts = False
                taglist.append("O")
        return taglist

    #TODO:To remove
    # @deprecated
    def detect_number_words(self, text):
        """
        Detect number words in a text.

        Example:
            >>> detect_number_words(u"وجدت خمسمئة وثلاثة وعشرين دينارا")
            خمسمئة وثلاثة وعشرين

        @param text: input text
        @type text: unicode
        @return: number words extracted from text
        @rtype: integer
        """

        phrases_context = self.extract_number_context(text)
        for ph_con in phrases_context:
            if len(ph_con) >= 3:
                previous = ph_con[0]
                phrase = ph_con[1]
                nextword = ph_con[2]
                numberedwords = phrase
                numeric = self.text2number(numberedwords)
                tags = self.get_previous_tag(previous)
                wordlist = araby.strip_tashkeel(numberedwords).split(' ')
                vocalized = self.vocalize_number(wordlist, tags)
                # calcul  vocalization similarity:
                sim = araby.vocalized_similarity(numberedwords, vocalized)
                voc_unit = self.vocalize_unit(numeric, nextword)
                sim_unit = araby.vocalized_similarity(voc_unit, nextword)

                if sim < 0:
                    print(u'\t'.join([str(sim), u' '.join(numberedwords), u' '.join(vocalized)]))
                    print(str(numeric), u' '.join([previous, phrase, nextword]))
                    print(u'\t'.join([nextword, voc_unit, str(sim_unit)]))


    def pre_tashkeel_number(self, wordlist):
        """
        Vocalized a number clauses in a text.

        Example:
            >>> txt = u"وجدت خمسمئة وثلاثة وعشرين دينارا فاشتريت ثلاثة عشر دفترا"
            >>> wordlist = araby.tokenize(txt)
            >>> vocalized = pre_tashkeel_number(wordlist)
            >>> print u" ".join(vocalized)
            وجدت خَمْسمِئَة وَثَلاثَة وَعِشْرِينَ دينارا فاشتريت ثَلاثَةَ عَشَرَ دفترا

        @param wordlist: input text
        @type wordlist: unicode
        @return: wordlist with vocalized number clause
        @rtype: list
      """
        taglist = self.detect_numbers(wordlist)
        previous = ""
        vocalized_list = []
        chunk = []
        previous_tag = ""
        for word, tag in zip(wordlist, taglist):
            if tag in ("DB", "DI"):
                chunk.append(word)
            else:
                if chunk:
                    # get the tag of previous word
                    previous_tag = self.get_previous_tag(previous)
                    vocalized = self.vocalize_number(chunk, previous_tag)
                    vocalized_list.extend(vocalized)
                    chunk = []
                vocalized_list.append(word)
                previous = word
        if chunk:
            previous_tag = self.get_previous_tag(previous)
            vocalized = self.vocalize_number(chunk, previous_tag)
            vocalized_list.extend(vocalized)
            chunk = []
        return vocalized_list
    @staticmethod
    def _strip_waw(word):
        """
        Remove a leading conjunction waw, but keep the waw of واحد and واحدة
        """
        if word.startswith(araby.WAW) and word not in (u'واحد', u'واحدة'):
            return word[1:]
        return word
    @staticmethod
    def startswith_waw(word):
        """
        return True if the current word start with Waw
        """
        return word.startswith(araby.WAW) and not word.startswith("واحد")

    def autocorrect(self, text,
                    gender=arnumbers.GENDER_ML,
                    inflection = arnumbers.CASE_RF3,
                    with_counted_name=False):
        """
        Autocorrect the numeric clause.
        """
        # extract number from text
        number = self.text2number(text)
        converter = arnumbers.ArNumbers()
        converter.set_inflection(inflection)
        if gender == arnumbers.GENDER_FM:
            converter.set_feminine()

        if with_counted_name:
            converter.enable_counted_noun()

        new_text = converter.int2str(str(number))
        return new_text



# -----------------
# Induvidual routins, used for legacy
# -----------------
def text2number(text):
    """
    Convert arabic text into number, for example convert تسعة وعشرون = >29.

    Example:
        >>> text2number(u"خمسمئة وثلاث وعشرون")
        523

    @param text: input text
    @type text: unicode
    @return: number extracted from text
    @rtype: integer
    """
    tn = TextNumber()
    return tn.text2number(text)


# A number in digits, as is_number_like() reads it: Arabic-Indic, Persian or
# Latin digits, the digits of tokenize() and normalize_digits(), with a sign,
# the separators . , ٫ ٬ between digits and one fraction bar, as in -3,
# 1,000.5, ١٢٫٥ and ١/٢. The separators are not checked for a number format:
# 1.2,3 is read as a number too.
_DIGIT = u"[%s]" % u"".join(araby.NUMBERS_WEST + araby.NUMBERS_EAST + araby.NUMBERS_PERS)
_NUMBER_LIKE_DIGITS = re.compile(u"[+\\-\u2212±~]?%s+(?:[.,\u066b\u066c]%s+)*(?:/%s+)?"
                                 % (_DIGIT, _DIGIT, _DIGIT))
# Number words, as is_number_like() reads them, in the form that
# normalize_searchtext() gives: the cardinals that text2number() reads, and
# the ordinals. أحد and إحدى are left out: they are number words only before
# عشر or a ten, as in أحد عشر, and mean someone and one of elsewhere.
_NUMBER_LIKE_WORDS = frozenset(
    normalize.normalize_searchtext(word) for word in itertools.chain(
        nbconst.NUMBER_WORDS, nbconst.TEXT2NUMBER_WORDS,
        nbconst.UNITS_ORDINAL_WORDS.values(), nbconst.UNITS_ORDINAL_WORDS_FEMININ.values(),
        (u"أول", u"أولى"))
) - {normalize.normalize_searchtext(u"أحد"), normalize.normalize_searchtext(u"إحدى")}
# The prefixes taken off a number word: the conjunctions و ف, then the
# prepositions ب ك ل, then the article ال, written لل after ل
_NUMBER_LIKE_PREFIXES = tuple(conj + rest for conj in (u"", u"و", u"ف")
                              for rest in (u"", u"ال", u"ب", u"بال", u"ك", u"كال", u"ل", u"لل"))


def is_number_like(token):
    """Checks if a token looks like a number, as Token.like_num does in
    spaCy. The token is a number:
        - in digits: Arabic-Indic, Persian or Latin digits, as in
          tokenize(), with a sign, the separators . , ٫ ٬ between digits
          and one fraction bar, such as 5, ٥ and ۵, -3, 1,000.5, ١٢٫٥ or
          ١/٢. The separators are not checked for a number format.
          A time such as 10:30, a date such as 2026/12/31 and a percentage
          such as ٥٠٪ are not numbers.
        - or in words: a number word that text2number() reads, or an
          ordinal from أول to عاشر, and حادي, masculine or feminine,
          vocalized or not, with the Hamza and Teh Marbuta forms that
          normalize_searchtext() unifies, such as ثلاثة, ثلاثه, ثَلَاثَةُ,
          مئة, مائة, أول or ثالثة.
    The conjunctions و ف, the prepositions ب ك ل and the article ال are
    taken off a number word when three letters or more are left, as in
    والعشرين, بخمسة or للعشرين, so لست is not read as ل + ست.
    The token is read alone and out of context, as in spaCy: a number
    phrase such as أحد عشر is read by text2number(), not here. أحد and
    إحدى are number words only before عشر or a ten, and mean someone and
    one of elsewhere, so they are not counted. Words such as ست, سبع or
    خمس are counted, though they are not numbers everywhere.

    Example:
        >>> is_number_like(u"١٢٫٥")
        True
        >>> is_number_like(u"ثَلَاثَةُ")
        True
        >>> is_number_like(u"والعشرين")
        True
        >>> is_number_like(u"10:30")
        False
        >>> from pyarabic.araby import tokenize
        >>> text = u"دفع خمسمئة وعشرين دينارا في ٣ أيام، أي ١٢٫٥ في المئة"
        >>> [token for token in tokenize(text) if is_number_like(token)]
        ['خمسمئة', 'وعشرين', '٣', '١٢٫٥', 'المئة']

    @param token: a token, as tokenize() gives it
    @type token: unicode
    @return: True if the token looks like a number
    @rtype: Boolean
    """
    if _NUMBER_LIKE_DIGITS.fullmatch(token):
        return True
    word = normalize.normalize_searchtext(token)
    # a prefix is taken off only when three letters or more of the
    # normalized word are left, so that لست is not read as ل + ست
    return any(word.startswith(prefix) and word[len(prefix):] in _NUMBER_LIKE_WORDS
               and (not prefix or len(word) - len(prefix) >= 3)
               for prefix in _NUMBER_LIKE_PREFIXES)


def vocalize_number(wordlist, syn_tags=""):
    """ Vocalize a number words clause

    Example:
        >>> txt = u"خمسمئة وثلاثة وعشرين"
        >>> wordlist = araby.tokenize(txt)
        >>> vocalized = vocalize_number(wordlist)
        >>> print u" ".join(vocalized)
        خَمْسمِئَة وَثَلاثَة وَعِشْرِينَ

    @param wordlist: words to vocalize
    @type wordlist: unicode list
    @param syn_tags: tags about the clause
    @type syn_tags: unicode
    @return: the vocalized wordlist.
    @rtype: unicode
    """
    tn = TextNumber()
    return tn.vocalize_number(wordlist, syn_tags)

def extract_number_phrases(text):
    """
    Extract number words in a text.

    Example:
        >>> extract_number_phrases(u"وجدت خمسمئة وثلاثة وعشرين دينارا فاشتريت ثلاثة عشر دفترا")
        خمسمئة وثلاثة وعشرين
        ثلاثة عشر

    @param text: input text
    @type text: unicode
    @return: number words extracted from text
    @rtype: integer
    """
    tn = TextNumber()
    return tn.extract_number_phrases(text)


def extract_number_context(text, ):
    """
    Extract number words in a text within context.

    Example:
        >>> extract_number_context(u"وجدت خمسمئة وثلاثة وعشرين دينارا فاشتريت ثلاثة عشر دفترا")
        ‎وجدت، خمسمئة وثلاثة وعشرين، دينارا
        ‎فاشتريت، ثلاثة عشر ، دفتر

    @param text: input text
    @type text: unicode
    @return: number words extracted from text
    @rtype: integer
    """
    tn = TextNumber()
    return tn.extract_number_context(text)


def detect_number_phrases_position(wordlist):
    """
    Detect number words in a text and return positions of each phrase.

    Example:
        >>> txt = u"وجدت خمسمئة وثلاثة وعشرين دينارا فاشتريت ثلاثة عشر دفترا"
        >>> wordlist = araby.tokenize(txt)
        >>> positions_phrases = detect_number_phrases_position(wordlist)
        >>> print positions_phrase
        >>> print positions_phrases
        [(1, 3), (6, 7)]

    @param wordlist: wordlist
    @type wordlist: unicode list
    @return: list of numbers clause positions [(start,end),(start2,end2),]
    @rtype: list of tuple
    """
    # ~ wordlist# = text.split(u' ')
    # print words
    tn = TextNumber()
    return tn.detect_number_phrases_position(wordlist)


def detect_numbers(wordlist):
    """
    Detect number words in a text and return a taglist as BIO.

    Example:
        >>> wordlist = araby.tokenize(u"وجدت خمسمئة وثلاثة وعشرين دينارا فاشتريت ثلاثة عشر دفترا")
        >>> detect_numbers(wordlist)
        ['DO', 'DB', 'DI', 'DI', 'DO', 'DO', 'DB', 'DI', 'DO']

    @param wordlist: wordlist
    @type wordlist: unicode list
    @return: list of tags BIO
    @rtype: list of unicode
    """
    tn = TextNumber()
    return tn.detect_numbers(wordlist)


def pre_tashkeel_number(wordlist):
    """
    Vocalized a number clauses in a text.

    Example:
        >>> txt = u"وجدت خمسمئة وثلاثة وعشرين دينارا فاشتريت ثلاثة عشر دفترا"
        >>> wordlist = araby.tokenize(txt)
        >>> vocalized = pre_tashkeel_number(wordlist)
        >>> print u" ".join(vocalized)
        وجدت خَمْسمِئَة وَثَلاثَة وَعِشْرِينَ دينارا فاشتريت ثَلاثَةَ عَشَرَ دفترا

    @param wordlist: input text
    @type wordlist: unicode
    @return: wordlist with vocalized number clause
    @rtype: list
  """
    tn = TextNumber()
    return tn.pre_tashkeel_number(wordlist)

def autocorrect_number_phrase(text, gender=arnumbers.GENDER_ML, inflection=arnumbers.CASE_RF3, with_counted_name=False):
    """
    Autocorrect a number clause in a text.
    """
    tn = TextNumber()
    return tn.autocorrect(text, gender, inflection, with_counted_name)