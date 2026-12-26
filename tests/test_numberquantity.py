#!/usr/bin/python
# -*- coding=utf-8 -*-
import unittest
import pyarabic.number as nb
import pyarabic.numberquantity as nq
import pyarabic.number_const as nbconst

NUMERIC = "number"
MASCULINE="masculine"
FEMININE = "feminine"
CASE_MARFOU3 = "مرفوع"
UNVOCALIZED = "unvocalized"
VOCALIZED = "vocalized"
CORRECT = True
INCORRECT = False

TestData_GROUPS = {}
class NumberQuantityTestCase(unittest.TestCase):
    """Tests for `number.py`."""
    def setUp(self):
        self.converter = nq.NumberQuantity()

        self.dinar = {
            "gender": "مذكر",
            "مفرد": {
                "مرفوع": "دِينَارٌ",
                "منصوب": "دِينَارًا",
                "مجرور": "دِينَارٍ",
            },
            "مثنى": {
                "مرفوع": "دِينَارَانِ",
                "منصوب": "دِينَارَيْنِ",
                "مجرور": "دِينَارَيْنِ",
            },
            "جمع": {
                "مرفوع": "دَنَانِيرُ",
                "منصوب": "دَنَانِيرَ",
                "مجرور": "دَنَانِيرَ",
            },
        }

        self.lira = {
            "gender": "مؤنث",
            "مفرد": {
                "مرفوع": "لِيرَةٌ",
                "منصوب": "لِيرَةً",
                "مجرور": "لِيرَةٍ",
            },
            "مثنى": {
                "مرفوع": "لِيرَتَانِ",
                "منصوب": "لِيرَتَيْنِ",
                "مجرور": "لِيرَتَيْنِ",
            },
            "جمع": {
                "مرفوع": "لِيرَاتٌ",
                "منصوب": "لِيرَاتٍ",
                "مجرور": "لِيرَاتٍ",
            },
        }


    def compare(self, unity, number, words, message="", expected_match=True):

        output = self.converter.number2quantity(number, unity)
        self.assertEqual(output==words,expected_match,
                              f"{message} -u:{unity}: n:{number} --→ {output!r}, expected {words!r}")

    def check_set(self, test_data_groups):
        for group in test_data_groups:
            test_data = test_data_groups[group]
            for unity, number, words, message, expected in test_data:
                with self.subTest(unity=unity,
                                  number=number):
                    self.compare(number, unity, words, group, expected)
    @unittest.skip("skipping this test")
    def test_gender_unvocalized_marfou3(self):
        self.converter.set_marfou3()
        samples_groups = TestData_GROUPS
        self.check_set(samples_groups)


    def test_unity_1(self):
        """The default is a masculine counted object, set_feminine(2) a feminine one."""
        cases = [
        ("دينار", '3', u"ثلاثة دنانير"),
        ("دينار", '10', u"عشرة دنانير"),
        ("دينار", '13', u"ثلاثة عشر دينارا"),
        ("دينار", '25', u"خمسة وعشرون دينارا"),
        ("دينار", '3000', u"ثلاثة آلاف دينار"),
        ("دينار", '101', u"مئة دينار ودينار"),
        ("دينار", '1001', u"ألف دينار ودينار"),
        ("دينار", '1002', u"ألف دينار وديناران"),
        ("دينار", '3000', u"ثلاثة آلاف دينار"),
        ("دينار", '3001', u"ثلاثة آلاف دينار ودينار"),
        ("دينار", '3002', u"ثلاثة آلاف دينار وديناران"),

        ("سنة", '1', u"سنة"),
        ("سنة", '2', u"سنتان"),
        ("سنة", '3', u"ثلاث سنوات"),
        ("سنة", '10', u"عشر سنوات"),
        ("سنة", '13', u"ثلاث عشرة سنة"),
        ("سنة", '25', u"خمس وعشرون سنة"),
        ("سنة", '101', u"مئة سنة وسنة"),
        ("سنة", '1001', u"ألف سنة وسنة"),
        ("سنة", '1002', u"ألف سنة وسنتان"),
        ("سنة", '3000', u"ثلاثة آلاف سنة"),
        ("سنة", '3001', u"ثلاثة آلاف سنة وسنة"),
        ("سنة", '3002', u"ثلاثة آلاف سنة وسنتان"),
        ("سنة", '3000000', u"ثلاثة ملايين سنة"),
        ("سنة", '3000000000', u"ثلاثة مليارات سنة"),
        ("وحدة", '1', 'وحدة-مفرد-مرفوع',),
        ("وحدة", '2', 'وحدة-مثنى-مرفوع',),
        ("وحدة", '3', 'ثلاثة وحدة-جمع-مجرور',),
        ("وحدة", '10', 'عشرة وحدة-جمع-مجرور',),
        ("وحدة", '13', 'ثلاثة عشر وحدة-مفرد-منصوب',),
        ("وحدة", '25', 'خمسة وعشرون وحدة-مفرد-منصوب',),
        ("وحدة", '101', 'مئة وحدة-مفرد-مجرور ووحدة-مفرد-مرفوع',),
        ("وحدة", '1001', 'ألف وحدة-مفرد-مجرور ووحدة-مفرد-مرفوع',),
        ("وحدة", '1002', 'ألف وحدة-مفرد-مجرور ووحدة-مثنى-مجرور',),
        ("وحدة", '3000', 'ثلاثة آلاف وحدة-مفرد-مجرور',),
        ("وحدة", '3001', 'ثلاثة آلاف وحدة-مفرد-مجرور ووحدة-مفرد-مرفوع',),
        ("وحدة", '3002', 'ثلاثة آلاف وحدة-مفرد-مجرور ووحدة-مثنى-مرفوع',),
        ("وحدة", '3000000', 'ثلاثة ملايين وحدة-مفرد-مجرور',),
        ("وحدة", '3000000000', 'ثلاثة مليارات وحدة-مفرد-مجرور',),
        ]
        for unity, number, words in cases:
            with self.subTest(unity=unity, number=number):
                self.compare(unity, number, words)


# class TestNumberQuantity(unittest.TestCase):
#
#     def setUp(self):
#         self.converter = nq.NumberQuantity()
#
#         self.dinar = {
#             "gender": "مذكر",
#             "مفرد": {
#                 "مرفوع": "دِينَارٌ",
#                 "منصوب": "دِينَارًا",
#                 "مجرور": "دِينَارٍ",
#             },
#             "مثنى": {
#                 "مرفوع": "دِينَارَانِ",
#                 "منصوب": "دِينَارَيْنِ",
#                 "مجرور": "دِينَارَيْنِ",
#             },
#             "جمع": {
#                 "مرفوع": "دَنَانِيرُ",
#                 "منصوب": "دَنَانِيرَ",
#                 "مجرور": "دَنَانِيرَ",
#             },
#         }
#
#         self.lira = {
#             "gender": "مؤنث",
#             "مفرد": {
#                 "مرفوع": "لِيرَةٌ",
#                 "منصوب": "لِيرَةً",
#                 "مجرور": "لِيرَةٍ",
#             },
#             "مثنى": {
#                 "مرفوع": "لِيرَتَانِ",
#                 "منصوب": "لِيرَتَيْنِ",
#                 "مجرور": "لِيرَتَيْنِ",
#             },
#             "جمع": {
#                 "مرفوع": "لِيرَاتٌ",
#                 "منصوب": "لِيرَاتٍ",
#                 "مجرور": "لِيرَاتٍ",
#             },
#         }

    # -------------------------
    # Unit validation
    # -------------------------

    def test_validate_unit(self):
        self.assertTrue(
            self.converter.validate_unit(self.dinar)
        )
        self.assertTrue(
            self.converter.validate_unit(self.lira)
        )

    def test_validate_invalid_unit(self):
        invalid_units = [
            None,
            "",
            [],
            {},
            {"gender": "مذكر"},
        ]

        for unit in invalid_units:
            with self.subTest(unit=unit):
                self.assertFalse(
                    self.converter.validate_unit(unit)
                )

    def test_validate_missing_section(self):
        unit = self.dinar.copy()
        del unit["مثنى"]

        self.assertFalse(
            self.converter.validate_unit(unit)
        )

    def test_validate_missing_inflection(self):
        unit = {
            **self.dinar,
            "مفرد": {
                "مرفوع": "دِينَارٌ",
                "منصوب": "دِينَارًا",
            },
        }

        self.assertFalse(
            self.converter.validate_unit(unit)
        )

    def test_validate_invalid_gender(self):
        unit = {
            **self.dinar,
            "gender": "unknown",
        }

        self.assertFalse(
            self.converter.validate_unit(unit)
        )

    def test_validate_invalid_value_type(self):
        unit = {
            **self.dinar,
            "مفرد": {
                **self.dinar["مفرد"],
                "مرفوع": 123,
            },
        }

        self.assertFalse(
            self.converter.validate_unit(unit)
        )

    # -------------------------
    # Unit template
    # -------------------------

    def test_make_unit_template(self):
        unit = self.converter.make_unit_template(
            unit="دينار",
            gender="مذكر",
            singular="دِينَار",
            plural="دَنَانِير",
        )

        self.assertIsInstance(unit, dict)
        self.assertNotIn("دينار", unit)
        self.assertEqual(unit["gender"], "مذكر")

        self.assertTrue(
            self.converter.validate_unit(unit)
        )

    def test_make_unit_template_feminine(self):
        unit = self.converter.make_unit_template(
            unit="ليرة",
            gender="مؤنث",
            singular="لِيرَة",
            plural="لِيرَات",
        )

        self.assertTrue(
            self.converter.validate_unit(unit)
        )

        self.assertEqual(unit["gender"], "مؤنث")

    # -------------------------
    # Custom units
    # -------------------------

    def test_add_custom_unit(self):
        self.converter.add_custom_unit("دينار", self.dinar)

        self.assertIn(
            "دينار",
            self.converter.custom_unity_table
        )

        self.assertEqual(
            self.converter.custom_unity_table["دينار"],
            self.dinar
        )

    def test_add_invalid_custom_unit(self):
        self.converter.add_custom_unit("invalid", {})

        self.assertNotIn(
            "invalid",
            self.converter.custom_unity_table
        )

    def test_add_multiple_custom_units(self):
        self.converter.add_custom_unit("دينار", self.dinar)
        self.converter.add_custom_unit("ليرة", self.lira)

        self.assertEqual(
            len(self.converter.custom_unity_table), 2
        )

    def test_show_available_units(self):
        self.converter.add_custom_unit("دينار", self.dinar)
        self.converter.add_custom_unit("ليرة", self.lira)

        units = self.converter.show_available_units("")

        self.assertIn("دينار[custom]", units)
        self.assertIn("ليرة[custom]", units)

    # -------------------------
    # Number tags
    # -------------------------

    def test_map_number_tag(self):
        cases = [
            (nbconst.NumberTag.SINGULAR, "مفرد"),
            (nbconst.NumberTag.DUAL, "مثنى"),
            (nbconst.NumberTag.PLURAL, "جمع"),
        ]

        for tag, expected in cases:
            with self.subTest(tag=tag):
                self.assertEqual(
                    self.converter.map_number_tag(tag),
                    expected
                )


if __name__ == "__main__":
    unittest.main()
if __name__ == '__main__':
    unittest.main()
