from . import araby
from . import number_const as nbconst
from . import numberhelper
from . import number as nb

class NumberQuantity(nb.ArNumbers):
    def __init__(self, case=nb.CASE_RF3, type="quantity"):
        super().__init__(gender=nb.GENDER_ML, case=case, type=type, with_counted_noun=True)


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
        return nb.GENDER_FM if gender == "feminine" else nb.GENDER_ML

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

        unit_nm = araby.strip_tashkeel(unity)
        unity_table = nbconst.VOCALIZED_UNITY_TABLE.get(unit_nm, {})
        if not unity_table:
            return unity

        ntag_key = self.map_number_tag(number_tag)
        inf_tag_key = self.map_inflection(inflection)
        vocalizedunit = unity_table.get(ntag_key, {}).get(inf_tag_key, unit_nm)
        if vocalized:
            return vocalizedunit
        else:
            return araby.strip_tashkeel(vocalizedunit)