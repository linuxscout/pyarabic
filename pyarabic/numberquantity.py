from . import araby
from . import number_const as nbconst
from . import numberhelper
from . import number as nb

class NumberQuantity(nb.ArNumbers):
    def __init__(self, case=nb.CASE_RF3, type="quantity"):
        super().__init__(gender=nb.GENDER_ML, case=case, type=type, with_counted_noun=True)
        self.select_table = "default"
        self.default_unity_table = nbconst.VOCALIZED_UNITY_TABLE
        self.custom_unity_table = {}


    def is_available_unit(self, unit):
        """
        Check if a unit is available in unity table
        """
        return bool(unit in self.default_unity_table)

    def show_available_units(self):
        """
        Return the available units, with the custom units marked [custom]
        """
        units = list(self.default_unity_table.keys())
        custom_units = [unit+"[custom]" for unit in self.custom_unity_table]
        return units + custom_units

    def add_custom_unit(self, unit, unit_dict):
        """ Add costumized unit"""
        # check format
        if self.validate_unit(unit_dict):
            self.custom_unity_table[unit] = unit_dict

    @staticmethod
    def validate_unit(unit):
        """
        Check whether a unit dictionary respects the expected template.

        @param unit: Unit dictionary.
        @return: True if valid, False otherwise.
        """
        if not isinstance(unit, dict):
            return False

        required_sections = {
            "gender": None,
            "مفرد": {"مرفوع", "منصوب", "مجرور"},
            "مثنى": {"مرفوع", "منصوب", "مجرور"},
            "جمع": {"مرفوع", "منصوب", "مجرور"},
        }

        if not required_sections.keys() <= unit.keys():
            return False

        if unit["gender"] not in ("مذكر", "مؤنث"):
            return False

        for section, keys in required_sections.items():
            if section == "gender":
                continue

            values = unit[section]

            if not isinstance(values, dict):
                return False

            if not keys <= values.keys():
                return False

            if not all(isinstance(values[key], str) for key in keys):
                return False

        return True

    def make_unit_template(self, unit="", gender="", singular="", plural=""):
        """
        Create and customize a unit dictionary template.

        @param unit: Unit name.
        @param gender: Unit gender.
        @param singular: Singular inflection.
        @param plural: Plural inflection.
        @return: Unit dictionary.
        """
        singular_d = {
            "مرفوع": singular + araby.DAMMATAN,
            "منصوب": singular + araby.FATHATAN + araby.ALEF,
            "مجرور": singular + araby.KASRATAN
        }
        dual =  singular + araby.FATHA
        dual_d = {
            "مرفوع": dual + "انِ",
            "منصوب": dual + "ينِ",
            "مجرور":dual  + "ينِ",
        }
        # if plural can be broken or feminine

        plural_d = {
            "مرفوع": plural + araby.DAMMATAN,
            "منصوب": plural + araby.KASRA if plural.endswith("ات") else plural + araby.FATHA,
            "مجرور": plural + araby.KASRA if plural.endswith("ات") else plural + araby.FATHA,
        }
        return  {
                "gender": gender,
                "مفرد": singular_d,
                "مثنى": dual_d,
                "جمع": plural_d,
            }


    def number2quantity(self, number, unity="", inflection = nb.CASE_RF3, vocalized=False):
        """
        Get word value by tag
        """
        if vocalized and not self.vocalized:
            # vocalize this call only
            self.enable_vocalization()
            try:
                return self.number2quantity(number, unity, inflection)
            finally:
                self.vocalized = False
        # gender extract from the unity
        # inflection, input

        self.set_gender(self.get_unity_gender(unity))
        self.set_inflection(inflection)

        text = self.int2str(number)
        qty_tags, qty_tags_2nd = self._prepare_complement_tags(int(number),
                                                               inflection=self.get_inflection(),
                                                               complement=True)
        qword = self._get_quantity_words(number, unity, qty_tags)
        qword2nd = self._get_quantity_words(number, unity, qty_tags_2nd)

        # حالة الواحد والاثنين
        # int2str() writes the waw with a fatha when vocalized
        waw = araby.WAW + araby.FATHA if self.vocalized else araby.WAW
        joiner = " " + waw
        if text == "<EMPTY>":
            text = qword
        elif text.endswith("<EMPTY>"):
            qty1000_tags, _ = self._prepare_complement_tags(1000, complement=True)
            qword1000 = self._get_quantity_words(1000, unity, qty1000_tags)
            text = text.replace(waw + "<EMPTY>", joiner.join([qword1000,qword2nd]))
        elif text.endswith("<REPEAT>"):
            text = text.replace(waw + "<REPEAT>", "")
            text += joiner.join([qword, qword2nd])
        else:
            text += " " + qword
        return text

    def get_unity_gender(self, unity=""):

        gender = self._get_unity_table(unity).get("gender", nb.GENDER_ML)
        return nb.GENDER_FM if gender in ("مؤنث",2, "feminine") else nb.GENDER_ML

    def _get_unity_table(self, unity=""):
        """
        Get the dictionary of a unit from the custom table if select_table
        is "custom", else from the default table, or {} if it is not found
        """
        unit_nm = araby.strip_tashkeel(unity)
        # lookup in customized table, then if not exist, lookup in default table,
        # by this way, we allow to a user, to use it's own configuation,
        # and override available units
        if self.select_table == "custom":
            return self.custom_unity_table.get(unit_nm, {})
        return self.default_unity_table.get(unit_nm, {})

    def map_number_tag(self, num_code):
        mapping = {
            nbconst.NumberTag.SINGULAR:"مفرد",
            nbconst.NumberTag.DUAL:"مثنى",
            nbconst.NumberTag.PLURAL: "جمع",
        }
        return mapping.get(num_code, num_code)

    def _get_quantity_words(self, number, unity, tags={}):
        """
        Get word value by tag
        """
        inflection = tags.get("inflection", nb.CASE_RF3)
        number_tag = tags.get("number_tag", nbconst.NumberTag.SINGULAR)
        vocalized = self.vocalized

        # ntag_key = self.map_number_tag(number_tag)
        ntag_key = self.map_number_tag(number_tag)
        inf_tag_key = self.map_inflection(inflection)

        unit_nm = araby.strip_tashkeel(unity)
        unity_table = self._get_unity_table(unity)

        if not unity_table:
            # return a unity with tags
            return f"{unity}-{ntag_key}-{inflection}"


        vocalizedunit = unity_table.get(ntag_key, {}).get(inf_tag_key, unit_nm)
        if vocalized:
            return vocalizedunit
        else:
            return araby.strip_tashkeel(vocalizedunit)