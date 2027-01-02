"""is_number_like(): tokens that look like a number, as Token.like_num in spaCy"""
import unittest

import pyarabic.araby as araby
from pyarabic.number import is_number_like


class NumberLikeTestCase(unittest.TestCase):
    """Tests for is_number_like()"""

    def test_digits(self):
        """Arabic-Indic, Persian and Latin digits, with a sign, separators and a fraction bar"""
        for token in (u"5", u"٥", u"۵", u"2027", u"٢٠٢٧", u"۲۰۲۷",
                      u"-3", u"+3", u"\u22123", u"±3", u"~3",
                      u"3.14", u"1,000", u"1,000.5", u"١٢٫٥", u"١٬٠٠٠", u"١٬٠٠٠٫٥", u"1/2", u"١/٢"):
            self.assertTrue(is_number_like(token), token)

    def test_other_digits(self):
        """The digits of other scripts are not read, as tokenize() does not read them"""
        for token in (u"\u0967\u0968\u0969", u"\u0967\u0968.\u096b", u"\uff11\uff12"):
            self.assertFalse(is_number_like(token), token)

    def test_separators_not_checked(self):
        """The separators are not checked for a number format"""
        for token in (u"1.2,3", u"1,2.3", u"١٫٢٬٣"):
            self.assertTrue(is_number_like(token), token)

    def test_not_digits(self):
        """Times, dates, percentages, lone signs and separators, and other characters"""
        for token in (u"", u" ", u"10:30", u"2026/12/31", u"1/2/3", u"٥٠٪", u"50%", u"-", u"٫",
                      u"1,", u",5", u"٣،", u"1..2", u"\u00b2", u"a1", u"1a", u"٣أيام", u"كتاب",
                      u"abc", u"؟"):
            self.assertFalse(is_number_like(token), token)


if __name__ == "__main__":
    unittest.main()
