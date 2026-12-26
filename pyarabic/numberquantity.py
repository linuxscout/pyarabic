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
        self.custom_unity_short_table = {}

    def is_available_unit(self, unit):
        """
        Check if a unit is available in unity table
        """
        return bool(unit in self.default_unity_table)

    def show_available_units(self, unit):
        """
        Show available units
        """
        units = list(self.default_unity_table.keys())
        custom_units = [unit+"[custom]" for u in self.custom_unity_table]
        short_custom_units = [unit+"[short-custom]" for u in self.custom_unity_table]
        return units + custom_units + short_custom_units

    def add_custom_unit(self, unit):
        """ Add costumized unit"""
        # check format
        if True:
            self.custom_unity_table[unit] = unit
    def add_custom_short_unit(self, unit):
        """ Add costumized short unit (needed cases only)"""
        # check format
        if True:
            self.custom_unity_short_table[unit] = unit

    def number2quantity(self, number, unity="", inflection = nb.CASE_RF3, vocalized=False):
        """
        Get word value by tag
        """
        # gender extract from the unity
        # inflection, input

        self.set_gender(self.get_unity_gender(unity))
        self.set_inflection(inflection)
        if vocalized:
            self.enable_vocalization()

        text = self.int2str(number)
        qty_tags, qty_tags_2nd = self._prepare_complement_tags(int(number), complement=True)
        qword = self._get_quantity_words(number, unity, qty_tags)
        if text == "<EMPTY>":
            text = qword
        elif text.endswith("<REPEAT>"):
            text = text.replace("و<REPEAT>", "")
            qword2nd = self._get_quantity_words(number, unity, qty_tags_2nd)

            text += "" + nb.WAW_JOINER.join([qword, qword2nd])
        #     # print("YYYY-", text, repeated_complement_tags)
        else:
            text += " " + qword
        return text

    def get_unity_gender(self, unity=""):

        gender = nbconst.VOCALIZED_UNITY_TABLE.get(unity, {}).get("gender", nb.GENDER_ML)
        return nb.GENDER_FM if gender == "مؤنث" else nb.GENDER_ML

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
        vocalized = tags.get("vocalized")

        ntag_key = self.map_number_tag(number_tag)
        inf_tag_key = self.map_inflection(inflection)

        unit_nm = araby.strip_tashkeel(unity)
        if self.select_table == "default":
            unity_table = nbconst.VOCALIZED_UNITY_TABLE.get(unit_nm, {})
        elif self.select_table == "custom":
            unity_table = nbconst.custom_unity_table.get(unit_nm, {})
        elif self.select_table == "short":
            unity_table = nbconst.custom_unity_short_table.get(unit_nm, {})
        if not unity_table:
            # return a unity with tags
            return f"{unity}-{number_tag}-{inflection}"


        vocalizedunit = unity_table.get(ntag_key, {}).get(inf_tag_key, unit_nm)
        if vocalized:
            return vocalizedunit
        else:
            return araby.strip_tashkeel(vocalizedunit)