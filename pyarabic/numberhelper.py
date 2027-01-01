from typing_extensions import override

from . import araby
from . import number_const as nbconst
from .number_const import (
GENDER_ML, GENDER_FM,
CASE_RF3, CASE_NSB, CASE_JR
)


class ArNumbersHelper:
    def __init__(self):
        pass

    def _get_unit_word_by_tags(self, number, tags={}, vocalized=False):
        """
        Get word value by tag
        """
        gender = tags.get("gender",1)
        inflection = tags.get("inflection",nbconst.InflectionTag.MARFOU3)
        attached = tags.get("attached", False)
        variant = tags.get("variant", False)
        stems = {
             0: {"vocalized": "", "unvocalized": ""},
            # 0: {"vocalized": "صِفْر", "unvocalized": "صفر"},
            1: {"vocalized": "وَاحِد", "unvocalized": "واحد"},
            2: {"vocalized": "اِثْن", "unvocalized": "اثن"},
            3: {"vocalized": "ثَلَاث", "unvocalized": "ثلاث"},
            4: {"vocalized": "أَرْبَع", "unvocalized": "أربع"},
            5: {"vocalized": "خَمْس", "unvocalized": "خمس"},
            6: {"vocalized": "سِتّ", "unvocalized": "ست"},
            7: {"vocalized": "سَبْع", "unvocalized": "سبع"},
            8: {"vocalized": "ثَمَان", "unvocalized": "ثمان"},
            9: {"vocalized": "تِسْع", "unvocalized": "تسع"},
        }
        if variant == 1:
            return self._get_special_unit_word_by_tags(number, tags, vocalized)
        word = stems.get(number, {}).get("vocalized", "")
        if not word:
            return word
        # feminin
        if gender == nbconst.GenderTag.FEMININE:
            haraka = araby.FATHA

            # adapt 8's stem to be feminine
            if number == 8:
                word += araby.KASRA + araby.YEH

            if number == 2:
                suffix = haraka + araby.TEH
            elif number in (1, 3, 4, 5, 6, 7, 8, 9):
                suffix = haraka + araby.TEH_MARBUTA
            else:
                suffix = ""
            word += suffix

        if inflection == nbconst.InflectionTag.MARFOU3:
            if number == 2:
                suffix = araby.FATHA + araby.ALEF if attached else araby.FATHA + araby.ALEF + araby.NOON + araby.KASRA
            elif number == 8 and gender == nbconst.GenderTag.MASCULINE:
                suffix = araby.KASRA + araby.YEH if attached else araby.KASRATAN
            elif number in (0, 1, 3, 4, 5, 6, 7, 8, 9):
                suffix = araby.DAMMA if attached else araby.DAMMATAN
            else:
                suffix = ""
            word += suffix
        elif inflection == nbconst.InflectionTag.MANSOUB:
            if number == 8 and gender == nbconst.GenderTag.MASCULINE:
                word += araby.KASRA + araby.YEH
            if number == 2:
                suffix = araby.FATHA + araby.YEH if attached else araby.FATHA + araby.YEH + araby.NOON + araby.KASRA
            elif number in (0, 1, 3, 4, 5, 6, 7, 8, 9):
                suffix = araby.FATHA if attached else araby.FATHATAN
                if gender == nbconst.GenderTag.MASCULINE and not attached:
                    suffix += araby.ALEF
            else:
                suffix = ""
            word += suffix
        elif inflection == nbconst.InflectionTag.MAJROUR:
            if number == 2:
                suffix = araby.FATHA + araby.YEH if attached else araby.FATHA + araby.YEH + araby.NOON + araby.KASRA
            elif number == 8 and gender == nbconst.GenderTag.MASCULINE:
                suffix = araby.KASRA + araby.YEH if attached else araby.KASRATAN
            elif number in (0, 1, 3, 4, 5, 6, 7, 8, 9):
                suffix = araby.KASRA if attached else araby.KASRA
            else:
                suffix = ""
            word += suffix
        if vocalized:
            return word
        else:
            return araby.strip_tashkeel(word)

    def _get_special_unit_word_by_tags(self, number, tags={}, vocalized=False):
        """
        Get word value by tag
        """
        gender = tags.get("gender",1)
        inflection = tags.get("inflection",nbconst.InflectionTag.MARFOU3)
        attached = tags.get("attached", False)
        variant = tags.get("variant", 0)
        stems = {
             0: {"vocalized": "صِفْر", "unvocalized": "صفر"},
            1: {"vocalized": "أَحَدَ", "feminine": "إِحْدَى"},
        }
        word = stems.get(number, {}).get("vocalized", "")
        if not word:
            return word
        if number == 1:
            if gender == nbconst.GenderTag.FEMININE:
                word = stems.get(number, {}).get("feminine", "")
        else:
            # feminin no effect
            if inflection == nbconst.InflectionTag.MARFOU3:
                if number == 0:
                    suffix = araby.DAMMA if attached else araby.DAMMATAN
                else:
                    suffix = ""
                word += suffix
            elif inflection == nbconst.InflectionTag.MANSOUB:
                if number == 0:
                    suffix = araby.FATHA if attached else araby.FATHATAN
                    if  not attached:
                        suffix += araby.ALEF
                else:
                    suffix = ""
                word += suffix
            elif inflection == nbconst.InflectionTag.MAJROUR:
                if number == 0 :
                    suffix = araby.KASRA if attached else araby.KASRA
                else:
                    suffix = ""
                word += suffix
        if vocalized:
            return word
        else:
            return araby.strip_tashkeel(word)


    def _get_tens_word_by_tags(self, number, tags = {}, vocalized = False):
        """
        Get word value by tag
        """
        gender = tags.get("gender",1)
        inflection = tags.get("inflection",nbconst.InflectionTag.MARFOU3)
        attached = tags.get("attached", False)
        variant = tags.get("variant", 0)

        stems = {
            0: {"vocalized": "", "unvocalized": ""},
            10: {"vocalized": "عَشَر", "unvocalized": "عشر"},
            20: {"vocalized": "عِشْر", "unvocalized": "عشر"},
            30: {"vocalized": "ثَلَاث", "unvocalized": "ثلاث"},
            40: {"vocalized": "أَرْبَع", "unvocalized": "أربع"},
            50: {"vocalized": "خَمْس", "unvocalized": "خمس"},
            60: {"vocalized": "سِتّ", "unvocalized": "ست"},
            70: {"vocalized": "سَبْع", "unvocalized": "سبع"},
            80: {"vocalized": "ثَمَان", "unvocalized": "ثمان"},
            90: {"vocalized": "تِسْع", "unvocalized": "تسع"},
        }
        stems_variant = {
            0: {"vocalized": "", "unvocalized": ""},
            10: {"vocalized":  "عَشْر", "unvocalized": "عشر"},
         }
        word = stems.get(number, {}).get("vocalized", "")
        if variant == 1:
            word = stems_variant.get(number, {}).get("vocalized", "")
        if not word:
            return word
        # feminin
        if gender == nbconst.GenderTag.FEMININE:
            # The 10 only take feminine mark
            if number == 10:
                word += araby.FATHA + araby.TEH_MARBUTA

        if inflection == nbconst.InflectionTag.MARFOU3:
            if number == 10:
                suffix = araby.DAMMA if attached else araby.DAMMATAN
            else:
                suffix = araby.DAMMA + araby.WAW + araby.NOON + araby.FATHA
            word += suffix
        elif inflection == nbconst.InflectionTag.MANSOUB:
            if number == 10:
                suffix = araby.FATHA if attached else araby.FATHATAN
                if gender == nbconst.GenderTag.MASCULINE and not attached:
                    suffix += araby.ALEF
            else:
                suffix = araby.KASRA + araby.YEH + araby.NOON + araby.FATHA
            word += suffix
        elif inflection == nbconst.InflectionTag.MAJROUR:
            if number == 10:
                suffix = araby.KASRA if attached else araby.KASRATAN
            else:
                suffix = araby.KASRA + araby.YEH + araby.NOON + araby.FATHA
            word += suffix
        if vocalized:
            return word
        else:
            return araby.strip_tashkeel(word)


    def _get_hundreds_word_by_tags(self, number, tags={}, vocalized=False):
        """
        Get word value by tag
        """
        # gender = tags.get("gender",1)
        inflection = tags.get("inflection",nbconst.InflectionTag.MARFOU3)
        attached = tags.get("attached", False)
        stems = {
            0: {"vocalized": "", "unvocalized": ""},
            100: {"vocalized": "مِئَة", "unvocalized": "مئة"},
            200: {"vocalized": "مِئَتَ", "unvocalized": "مئت"},
            300: {"vocalized": "ثَلَاث", "unvocalized": "ثلاث"},
            400: {"vocalized": "أَرْبَع", "unvocalized": "أربع"},
            500: {"vocalized": "خَمْس", "unvocalized": "خمس"},
            600: {"vocalized": "سِتّ", "unvocalized": "ست"},
            700: {"vocalized": "سَبْع", "unvocalized": "سبع"},
            800: {"vocalized": "ثَمَان", "unvocalized": "ثمان"},
            900: {"vocalized": "تِسْع", "unvocalized": "تسع"},
        }
        word = stems.get(number, {}).get("vocalized", "")
        if not word:
            return word
        # feminin no effect
        hundred = "مِئَة"
        if inflection == nbconst.InflectionTag.MARFOU3:
            if number == 100:
                suffix = araby.DAMMA if attached else araby.DAMMATAN
            elif number == 200:
                suffix = araby.ALEF if attached else araby.ALEF + araby.NOON + araby.KASRA
            else:
                suffix = araby.DAMMA + hundred
                suffix += araby.KASRA if attached else araby.KASRATAN
            word += suffix
        elif inflection == nbconst.InflectionTag.MANSOUB:
            if number == 100:
                suffix = araby.FATHA if attached else araby.FATHATAN
            elif number == 200:
                suffix = araby.YEH if attached else araby.YEH + araby.NOON + araby.KASRA
            else:
                suffix = araby.FATHA + hundred
                suffix += araby.KASRA if attached else araby.KASRATAN
            word += suffix
        elif inflection == nbconst.InflectionTag.MAJROUR:
            if number == 100:
                suffix = araby.KASRA if attached else araby.KASRATAN
            elif number == 200:
                suffix = araby.YEH if attached else araby.YEH + araby.NOON + araby.KASRA
            else:
                suffix = araby.KASRA + hundred
                suffix += araby.KASRA if attached else araby.KASRATAN
            word += suffix
        if vocalized:
            return word
        else:
            return araby.strip_tashkeel(word)


    def _get_thausands_multiples_word_by_tags(self, number, tags={}, vocalized=False):
        """
        Get word value by tag
        """
        gender = tags.get("gender",1)
        inflection = tags.get("inflection",nbconst.InflectionTag.MARFOU3)
        attached = tags.get("attached", False)
        number_tag = tags.get("number_tag", nbconst.NumberTag.SINGULAR)
        stems = {
            0: {"vocalized": "", "unvocalized": ""},
            1000: {"vocalized": "أَلْف", "unvocalized": "ألف", "plural": "آلَاف"},
            1000000: {"vocalized": "مِلْيُون", "unvocalized": "مليون", "plural": "مَلَايِين"},
            1000000000: {"vocalized": "مِلْيَار", "unvocalized": "مليار", "plural": "مِلْيَارَات"},
            1000000000000: {"vocalized": "تِرِيلْيُون", "unvocalized": "تريليون", "plural": "تِرِيلْيُونَات"},
        }
        word = stems.get(number, {}).get("vocalized", "")
        if not word:
            return word
        if number_tag == 3:
            word = stems.get(number, {}).get("plural")
        # feminin no effect

        if inflection == nbconst.InflectionTag.MARFOU3:
            if number_tag == 1:
                suffix = araby.DAMMA if attached else araby.DAMMATAN
            elif number_tag == 2:
                suffix = araby.FATHA + araby.ALEF
                suffix += araby.NOON + araby.KASRA if not attached else ""
            else:
                if number == 1000:
                    suffix = araby.DAMMA if attached else araby.DAMMATAN
                elif number == 1000000:
                    suffix = araby.DAMMA
                elif number == 1000000000 or number == 1000000000000:
                    suffix = araby.DAMMA if attached else araby.DAMMATAN
                else:
                    suffix = ""
            word += suffix
        elif inflection == nbconst.InflectionTag.MANSOUB:
            if number_tag == 1:
                suffix = araby.FATHA if attached else araby.FATHATAN + araby.ALEF
            elif number_tag == 2:
                suffix = araby.FATHA + araby.YEH
                suffix += araby.NOON + araby.KASRA if not attached else ""
            else:
                if number == 1000:
                    suffix = araby.FATHA if attached else araby.FATHATAN + araby.ALEF
                elif number == 1000000:
                    suffix = araby.FATHA
                elif number == 1000000000 or number == 1000000000000:
                    suffix = araby.KASRA if attached else araby.KASRATAN
                else:
                    suffix = ""
            word += suffix
        elif inflection == nbconst.InflectionTag.MAJROUR:
            if number_tag == 1:
                suffix = araby.KASRA if attached else araby.KASRATAN
            elif number_tag == 2:
                suffix = araby.FATHA + araby.YEH
                suffix += araby.NOON + araby.KASRA if not attached else ""
            else:
                if number == 1000:
                    suffix = araby.KASRA if attached else araby.KASRATAN
                elif number == 1000000:
                    suffix = araby.FATHA
                elif number == 1000000000 or number == 1000000000000:
                    suffix = araby.KASRA if attached else araby.KASRATAN
                else:
                    suffix = ""
            word += suffix
        if vocalized:
            return word
        else:
            return araby.strip_tashkeel(word)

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
    def map_number_tag_to_int(self, str_code):
        mapping = {
            "مفرد": nbconst.NumberTag.SINGULAR,
            "مثنى": nbconst.NumberTag.DUAL,
            "جمع": nbconst.NumberTag.PLURAL,
        }
        return mapping.get(str_code, str_code)

    def reverse(self, gender):
        """
        Reverse the gender flag of the counted object
        """
        return nbconst.GenderTag.FEMININE if gender == nbconst.GenderTag.MASCULINE  else nbconst.GenderTag.MASCULINE


class ModifiedNumberHelper(ArNumbersHelper):
    def __init__(self,):
        super().__init__()

    @override
    def _get_unit_word_by_tags(self, number, tags={}, vocalized=False):
        """
        Get word value by tag
        """
        gender = tags.get("gender",GENDER_ML)
        gender = self.map_gender_to_int(gender)
        inflection = tags.get("inflection",nbconst.InflectionTag.MARFOU3)
        attached = tags.get("attached", False)
        variant = tags.get("variant", False)
        stems = {
             0: {"vocalized": "", "unvocalized": ""},
            # 0: {"vocalized": "صِفْر", "unvocalized": "صفر"},
            1: {"مؤنث": "وَاحِد", "unvocalized": "واحد"},
            2: {"vocalized": "اِثْن", "unvocalized": "اثن"},
            3: {"vocalized": "ثَلَاث", "unvocalized": "ثلاث"},
            4: {"vocalized": "أَرْبَع", "unvocalized": "أربع"},
            5: {"vocalized": "خَمْس", "unvocalized": "خمس"},
            6: {"vocalized": "سِتّ", "unvocalized": "ست"},
            7: {"vocalized": "سَبْع", "unvocalized": "سبع"},
            8: {"vocalized": "ثَمَان", "unvocalized": "ثمان"},
            9: {"vocalized": "تِسْع", "unvocalized": "تسع"},
        }
        stems2 = {
                1: {"m": "وَاحِد", "f": "إِحْدَى", "m1":"أَحَد", "f1":"وَاحِدَة"},
                2: {"m": "اِثْنَانِ", "f": "اِثْنَتَانِ"},
                3: {"m": "ثَلَاثَة", "f": "ثَلَاث"},
                4: {"m": "أَرْبَعَة", "f": "أَرْبَع"},
                5: {"m": "خَمْسَة", "f": "خَمْس"},
                6: {"m": "سِتَّة", "f": "سِتّ"},
                7: {"m": "سَبْعَة", "f": "سَبْع"},
                8: {"m": "ثَمَانِيَة", "f": "ثَمَانِي"},
                9: {"m": "تِسْعَة", "f": "تِسْع"},
                10: {"m": "عَشَرَة", "f": "عَشْر"},
              }
        suffixes_table  = {
            nbconst.InflectionTag.MARFOU3:{
            True:araby.DAMMA,
            False: araby.DAMMATAN,
            },
            nbconst.InflectionTag.MANSOUB: {
                True: araby.FATHA,
                False: araby.FATHATAN,
            },
            nbconst.InflectionTag.MAJROUR: {
                True: araby.KASRA,
                False: araby.KASRATAN,
            },
        }

        key = "m" if  gender == nbconst.GenderTag.MASCULINE else "f"
        if variant == 1:
            key  += "1"
        word = stems2.get(number, {}).get(key, "")

        if not word:
            return word

        if number == 2 :
            if inflection == nbconst.InflectionTag.MARFOU3:
                word.replace(araby.YEH, araby.ALEF)
            if attached:
                if word.endswith(araby.NOON + araby.KASRA):
                    word = word[:-2]

            return word
        elif number == 1:
            if gender == GENDER_FM:
                # invariant word
                return word
            elif variant:
                return word

        elif number == 8 and gender == GENDER_FM :
           if inflection == nbconst.InflectionTag.MARFOU3:
               word +=  araby.KASRATAN
               return word
        # all other cases
        suffix = suffixes_table.get(inflection,{}).get(attached,"")
        word += suffix
        return word


    @override
    def _get_unit_word_by_tagsOLD(self, number, tags={}, vocalized=False):
        """
        Get word value by tag
        """
        gender = tags.get("gender",GENDER_ML)
        inflection = tags.get("inflection",nbconst.InflectionTag.MARFOU3)
        attached = tags.get("attached", False)
        variant = tags.get("variant", False)
        stems = {
             0: {"vocalized": "", "unvocalized": ""},
            # 0: {"vocalized": "صِفْر", "unvocalized": "صفر"},
            1: {"vocalized": "وَاحِد", "unvocalized": "واحد"},
            2: {"vocalized": "اِثْن", "unvocalized": "اثن"},
            3: {"vocalized": "ثَلَاث", "unvocalized": "ثلاث"},
            4: {"vocalized": "أَرْبَع", "unvocalized": "أربع"},
            5: {"vocalized": "خَمْس", "unvocalized": "خمس"},
            6: {"vocalized": "سِتّ", "unvocalized": "ست"},
            7: {"vocalized": "سَبْع", "unvocalized": "سبع"},
            8: {"vocalized": "ثَمَان", "unvocalized": "ثمان"},
            9: {"vocalized": "تِسْع", "unvocalized": "تسع"},
        }
        if variant == 1:
            return self._get_special_unit_word_by_tags(number, tags, vocalized)
        word = stems.get(number, {}).get("vocalized", "")
        if not word:
            return word
        print(f"{number}: Gender:{gender}")
        if number > 2:
            gender = self.reverse(gender)

        # feminin
        if gender == nbconst.GenderTag.FEMININE:
            haraka = araby.FATHA

            # adapt 8's stem to be feminine
            if number == 8:
                word += araby.KASRA + araby.YEH

            if number == 2:
                suffix = haraka + araby.TEH
            elif number in (1, 3, 4, 5, 6, 7, 8, 9):
                suffix = haraka + araby.TEH_MARBUTA
            else:
                suffix = ""
            word += suffix

        if inflection == nbconst.InflectionTag.MARFOU3:
            if number == 2:
                suffix = araby.FATHA + araby.ALEF if attached else araby.FATHA + araby.ALEF + araby.NOON + araby.KASRA
            elif number == 8 and gender == nbconst.GenderTag.MASCULINE:
                suffix = araby.KASRA + araby.YEH if attached else araby.KASRATAN
            elif number in (0, 1, 3, 4, 5, 6, 7, 8, 9):
                suffix = araby.DAMMA if attached else araby.DAMMATAN
            else:
                suffix = ""
            word += suffix
        elif inflection == nbconst.InflectionTag.MANSOUB:
            if number == 8 and gender == nbconst.GenderTag.MASCULINE:
                word += araby.KASRA + araby.YEH
            if number == 2:
                suffix = araby.FATHA + araby.YEH if attached else araby.FATHA + araby.YEH + araby.NOON + araby.KASRA
            elif number in (0, 1, 3, 4, 5, 6, 7, 8, 9):
                suffix = araby.FATHA if attached else araby.FATHATAN
                if gender == nbconst.GenderTag.MASCULINE and not attached:
                    suffix += araby.ALEF
            else:
                suffix = ""
            word += suffix
        elif inflection == nbconst.InflectionTag.MAJROUR:
            if number == 2:
                suffix = araby.FATHA + araby.YEH if attached else araby.FATHA + araby.YEH + araby.NOON + araby.KASRA
            elif number == 8 and gender == nbconst.GenderTag.MASCULINE:
                suffix = araby.KASRA + araby.YEH if attached else araby.KASRATAN
            elif number in (0, 1, 3, 4, 5, 6, 7, 8, 9):
                suffix = araby.KASRA if attached else araby.KASRA
            else:
                suffix = ""
            word += suffix
        if vocalized:
            return word
        else:
            return araby.strip_tashkeel(word)
