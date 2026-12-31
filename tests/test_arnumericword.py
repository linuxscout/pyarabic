
import unittest
from itertools import product
from math import log, log10
from pyarabic.arnumericword import (
    AbstractNumericWord,
    ArDigitWord,
    ArThousandsWord,
    GENDER_ML,
    GENDER_FM,
    CASE_RF3,
    CASE_NSB,
    CASE_JR,
)
from pyarabic.number_const import NumberTag

TEST_CASE_INLFECTION_NUMBERS =[
(0, 'masculine', 'مرفوع', 'مضاف', '', True),
(0, 'masculine', 'مرفوع', '', '', True),
(0, 'masculine', 'منصوب', 'مضاف', '', True),
(0, 'masculine', 'منصوب', '', '', True),
(0, 'masculine', 'مجرور', 'مضاف', '', True),
(0, 'masculine', 'مجرور', '', '', True),
(0, 'feminine', 'مرفوع', 'مضاف', '', True),
(0, 'feminine', 'مرفوع', '', '', True),
(0, 'feminine', 'منصوب', 'مضاف', '', True),
(0, 'feminine', 'منصوب', '', '', True),
(0, 'feminine', 'مجرور', 'مضاف', '', True),
(0, 'feminine', 'مجرور', '', '', True),
(0, 'masculine', 'مرفوع', 'مضاف', '', True),
(0, 'masculine', 'مرفوع', '', '', True),
(0, 'masculine', 'منصوب', 'مضاف', '', True),
(0, 'masculine', 'منصوب', '', '', True),
(0, 'masculine', 'مجرور', 'مضاف', '', True),
(0, 'masculine', 'مجرور', '', '', True),
(0, 'feminine', 'مرفوع', 'مضاف', '', True),
(0, 'feminine', 'مرفوع', '', '', True),
(0, 'feminine', 'منصوب', 'مضاف', '', True),
(0, 'feminine', 'منصوب', '', '', True),
(0, 'feminine', 'مجرور', 'مضاف', '', True),
(0, 'feminine', 'مجرور', '', '', True),
(0, 'masculine', 'مرفوع', 'مضاف', '', True),
(0, 'masculine', 'مرفوع', '', '', True),
(0, 'masculine', 'منصوب', 'مضاف', '', True),
(0, 'masculine', 'منصوب', '', '', True),
(0, 'masculine', 'مجرور', 'مضاف', '', True),
(0, 'masculine', 'مجرور', '', '', True),
(0, 'feminine', 'مرفوع', 'مضاف', '', True),
(0, 'feminine', 'مرفوع', '', '', True),
(0, 'feminine', 'منصوب', 'مضاف', '', True),
(0, 'feminine', 'منصوب', '', '', True),
(0, 'feminine', 'مجرور', 'مضاف', '', True),
(0, 'feminine', 'مجرور', '', '', True),
(1, 'masculine', 'مرفوع', 'مضاف', 'وَاحِدُ', True),
(1, 'masculine', 'مرفوع', '', 'وَاحِدٌ', True),
(1, 'masculine', 'منصوب', 'مضاف', 'وَاحِدَ', True),
(1, 'masculine', 'منصوب', '', 'وَاحِدًا', True),
(1, 'masculine', 'مجرور', 'مضاف', 'وَاحِدِ', True),
(1, 'masculine', 'مجرور', '', 'وَاحِدِ', True),
(1, 'feminine', 'مرفوع', 'مضاف', 'وَاحِدَةُ', True),
(1, 'feminine', 'مرفوع', '', 'وَاحِدَةٌ', True),
(1, 'feminine', 'منصوب', 'مضاف', 'وَاحِدَةَ', True),
(1, 'feminine', 'منصوب', '', 'وَاحِدَةً', True),
(1, 'feminine', 'مجرور', 'مضاف', 'وَاحِدَةِ', True),
(1, 'feminine', 'مجرور', '', 'وَاحِدَةِ', True),
(10, 'masculine', 'مرفوع', 'مضاف', 'عَشَرُ', True),
(10, 'masculine', 'مرفوع', '', 'عَشَرٌ', True),
(10, 'masculine', 'منصوب', 'مضاف', 'عَشَرَ', True),
(10, 'masculine', 'منصوب', '', 'عَشَرًا', True),
(10, 'masculine', 'مجرور', 'مضاف', 'عَشَرِ', True),
(10, 'masculine', 'مجرور', '', 'عَشَرٍ', True),
(10, 'feminine', 'مرفوع', 'مضاف', 'عَشَرَةُ', True),
(10, 'feminine', 'مرفوع', '', 'عَشَرَةٌ', True),
(10, 'feminine', 'منصوب', 'مضاف', 'عَشَرَةَ', True),
(10, 'feminine', 'منصوب', '', 'عَشَرَةً', True),
(10, 'feminine', 'مجرور', 'مضاف', 'عَشَرَةِ', True),
(10, 'feminine', 'مجرور', '', 'عَشَرَةٍ', True),
(100, 'masculine', 'مرفوع', 'مضاف', 'مِئَةُ', True),
(100, 'masculine', 'مرفوع', '', 'مِئَةٌ', True),
(100, 'masculine', 'منصوب', 'مضاف', 'مِئَةَ', True),
(100, 'masculine', 'منصوب', '', 'مِئَةً', True),
(100, 'masculine', 'مجرور', 'مضاف', 'مِئَةِ', True),
(100, 'masculine', 'مجرور', '', 'مِئَةٍ', True),
(100, 'feminine', 'مرفوع', 'مضاف', 'مِئَةُ', True),
(100, 'feminine', 'مرفوع', '', 'مِئَةٌ', True),
(100, 'feminine', 'منصوب', 'مضاف', 'مِئَةَ', True),
(100, 'feminine', 'منصوب', '', 'مِئَةً', True),
(100, 'feminine', 'مجرور', 'مضاف', 'مِئَةِ', True),
(100, 'feminine', 'مجرور', '', 'مِئَةٍ', True),
(2, 'masculine', 'مرفوع', 'مضاف', 'اِثْنَا', True),
(2, 'masculine', 'مرفوع', '', 'اِثْنَانِ', True),
(2, 'masculine', 'منصوب', 'مضاف', 'اِثْنَي', True),
(2, 'masculine', 'منصوب', '', 'اِثْنَينِ', True),
(2, 'masculine', 'مجرور', 'مضاف', 'اِثْنَي', True),
(2, 'masculine', 'مجرور', '', 'اِثْنَينِ', True),
(2, 'feminine', 'مرفوع', 'مضاف', 'اِثْنَتَا', True),
(2, 'feminine', 'مرفوع', '', 'اِثْنَتَانِ', True),
(2, 'feminine', 'منصوب', 'مضاف', 'اِثْنَتَي', True),
(2, 'feminine', 'منصوب', '', 'اِثْنَتَينِ', True),
(2, 'feminine', 'مجرور', 'مضاف', 'اِثْنَتَي', True),
(2, 'feminine', 'مجرور', '', 'اِثْنَتَينِ', True),
(20, 'masculine', 'مرفوع', 'مضاف', 'عِشْرُونَ', True),
(20, 'masculine', 'مرفوع', '', 'عِشْرُونَ', True),
(20, 'masculine', 'منصوب', 'مضاف', 'عِشْرِينَ', True),
(20, 'masculine', 'منصوب', '', 'عِشْرِينَ', True),
(20, 'masculine', 'مجرور', 'مضاف', 'عِشْرِينَ', True),
(20, 'masculine', 'مجرور', '', 'عِشْرِينَ', True),
(20, 'feminine', 'مرفوع', 'مضاف', 'عِشْرُونَ', True),
(20, 'feminine', 'مرفوع', '', 'عِشْرُونَ', True),
(20, 'feminine', 'منصوب', 'مضاف', 'عِشْرِينَ', True),
(20, 'feminine', 'منصوب', '', 'عِشْرِينَ', True),
(20, 'feminine', 'مجرور', 'مضاف', 'عِشْرِينَ', True),
(20, 'feminine', 'مجرور', '', 'عِشْرِينَ', True),
(200, 'masculine', 'مرفوع', 'مضاف', 'مِئَتَا', True),
(200, 'masculine', 'مرفوع', '', 'مِئَتَانِ', True),
(200, 'masculine', 'منصوب', 'مضاف', 'مِئَتَي', True),
(200, 'masculine', 'منصوب', '', 'مِئَتَينِ', True),
(200, 'masculine', 'مجرور', 'مضاف', 'مِئَتَي', True),
(200, 'masculine', 'مجرور', '', 'مِئَتَينِ', True),
(200, 'feminine', 'مرفوع', 'مضاف', 'مِئَتَا', True),
(200, 'feminine', 'مرفوع', '', 'مِئَتَانِ', True),
(200, 'feminine', 'منصوب', 'مضاف', 'مِئَتَي', True),
(200, 'feminine', 'منصوب', '', 'مِئَتَينِ', True),
(200, 'feminine', 'مجرور', 'مضاف', 'مِئَتَي', True),
(200, 'feminine', 'مجرور', '', 'مِئَتَينِ', True),
(3, 'masculine', 'مرفوع', 'مضاف', 'ثَلَاثُ', True),
(3, 'masculine', 'مرفوع', '', 'ثَلَاثٌ', True),
(3, 'masculine', 'منصوب', 'مضاف', 'ثَلَاثَ', True),
(3, 'masculine', 'منصوب', '', 'ثَلَاثًا', True),
(3, 'masculine', 'مجرور', 'مضاف', 'ثَلَاثِ', True),
(3, 'masculine', 'مجرور', '', 'ثَلَاثِ', True),
(3, 'feminine', 'مرفوع', 'مضاف', 'ثَلَاثَةُ', True),
(3, 'feminine', 'مرفوع', '', 'ثَلَاثَةٌ', True),
(3, 'feminine', 'منصوب', 'مضاف', 'ثَلَاثَةَ', True),
(3, 'feminine', 'منصوب', '', 'ثَلَاثَةً', True),
(3, 'feminine', 'مجرور', 'مضاف', 'ثَلَاثَةِ', True),
(3, 'feminine', 'مجرور', '', 'ثَلَاثَةِ', True),
(30, 'masculine', 'مرفوع', 'مضاف', 'ثَلَاثُونَ', True),
(30, 'masculine', 'مرفوع', '', 'ثَلَاثُونَ', True),
(30, 'masculine', 'منصوب', 'مضاف', 'ثَلَاثِينَ', True),
(30, 'masculine', 'منصوب', '', 'ثَلَاثِينَ', True),
(30, 'masculine', 'مجرور', 'مضاف', 'ثَلَاثِينَ', True),
(30, 'masculine', 'مجرور', '', 'ثَلَاثِينَ', True),
(30, 'feminine', 'مرفوع', 'مضاف', 'ثَلَاثُونَ', True),
(30, 'feminine', 'مرفوع', '', 'ثَلَاثُونَ', True),
(30, 'feminine', 'منصوب', 'مضاف', 'ثَلَاثِينَ', True),
(30, 'feminine', 'منصوب', '', 'ثَلَاثِينَ', True),
(30, 'feminine', 'مجرور', 'مضاف', 'ثَلَاثِينَ', True),
(30, 'feminine', 'مجرور', '', 'ثَلَاثِينَ', True),
(300, 'masculine', 'مرفوع', 'مضاف', 'ثَلَاثُمِئَةِ', True),
(300, 'masculine', 'مرفوع', '', 'ثَلَاثُمِئَةٍ', True),
(300, 'masculine', 'منصوب', 'مضاف', 'ثَلَاثَمِئَةِ', True),
(300, 'masculine', 'منصوب', '', 'ثَلَاثَمِئَةٍ', True),
(300, 'masculine', 'مجرور', 'مضاف', 'ثَلَاثِمِئَةِ', True),
(300, 'masculine', 'مجرور', '', 'ثَلَاثِمِئَةٍ', True),
(300, 'feminine', 'مرفوع', 'مضاف', 'ثَلَاثُمِئَةِ', True),
(300, 'feminine', 'مرفوع', '', 'ثَلَاثُمِئَةٍ', True),
(300, 'feminine', 'منصوب', 'مضاف', 'ثَلَاثَمِئَةِ', True),
(300, 'feminine', 'منصوب', '', 'ثَلَاثَمِئَةٍ', True),
(300, 'feminine', 'مجرور', 'مضاف', 'ثَلَاثِمِئَةِ', True),
(300, 'feminine', 'مجرور', '', 'ثَلَاثِمِئَةٍ', True),
(8, 'masculine', 'مرفوع', 'مضاف', 'ثَمَانِي', True),
(8, 'masculine', 'مرفوع', '', 'ثَمَانٍ', True),
(8, 'masculine', 'منصوب', 'مضاف', 'ثَمَانِيَ', True),
(8, 'masculine', 'منصوب', '', 'ثَمَانِيًا', True),
(8, 'masculine', 'مجرور', 'مضاف', 'ثَمَانِي', True),
(8, 'masculine', 'مجرور', '', 'ثَمَانٍ', True),
(8, 'feminine', 'مرفوع', 'مضاف', 'ثَمَانِيَةُ', True),
(8, 'feminine', 'مرفوع', '', 'ثَمَانِيَةٌ', True),
(8, 'feminine', 'منصوب', 'مضاف', 'ثَمَانِيَةَ', True),
(8, 'feminine', 'منصوب', '', 'ثَمَانِيَةً', True),
(8, 'feminine', 'مجرور', 'مضاف', 'ثَمَانِيَةِ', True),
(8, 'feminine', 'مجرور', '', 'ثَمَانِيَةِ', True),
(80, 'masculine', 'مرفوع', 'مضاف', 'ثَمَانُونَ', True),
(80, 'masculine', 'مرفوع', '', 'ثَمَانُونَ', True),
(80, 'masculine', 'منصوب', 'مضاف', 'ثَمَانِينَ', True),
(80, 'masculine', 'منصوب', '', 'ثَمَانِينَ', True),
(80, 'masculine', 'مجرور', 'مضاف', 'ثَمَانِينَ', True),
(80, 'masculine', 'مجرور', '', 'ثَمَانِينَ', True),
(80, 'feminine', 'مرفوع', 'مضاف', 'ثَمَانُونَ', True),
(80, 'feminine', 'مرفوع', '', 'ثَمَانُونَ', True),
(80, 'feminine', 'منصوب', 'مضاف', 'ثَمَانِينَ', True),
(80, 'feminine', 'منصوب', '', 'ثَمَانِينَ', True),
(80, 'feminine', 'مجرور', 'مضاف', 'ثَمَانِينَ', True),
(80, 'feminine', 'مجرور', '', 'ثَمَانِينَ', True),
(800, 'masculine', 'مرفوع', 'مضاف', 'ثَمَانُمِئَةِ', True),
(800, 'masculine', 'مرفوع', '', 'ثَمَانُمِئَةٍ', True),
(800, 'masculine', 'منصوب', 'مضاف', 'ثَمَانَمِئَةِ', True),
(800, 'masculine', 'منصوب', '', 'ثَمَانَمِئَةٍ', True),
(800, 'masculine', 'مجرور', 'مضاف', 'ثَمَانِمِئَةِ', True),
(800, 'masculine', 'مجرور', '', 'ثَمَانِمِئَةٍ', True),
(800, 'feminine', 'مرفوع', 'مضاف', 'ثَمَانُمِئَةِ', True),
(800, 'feminine', 'مرفوع', '', 'ثَمَانُمِئَةٍ', True),
(800, 'feminine', 'منصوب', 'مضاف', 'ثَمَانَمِئَةِ', True),
(800, 'feminine', 'منصوب', '', 'ثَمَانَمِئَةٍ', True),
(800, 'feminine', 'مجرور', 'مضاف', 'ثَمَانِمِئَةِ', True),
(800, 'feminine', 'مجرور', '', 'ثَمَانِمِئَةٍ', True),

]
TEST_CASE_INLFECTION_THOUSANDS= [
(1, 'masculine', 'مرفوع', 'مضاف', 'مفرد', '', True),
(1, 'masculine', 'مرفوع', 'مضاف', 'مثنى', '', True),
(1, 'masculine', 'مرفوع', 'مضاف', 'جمع', '', True),
(1, 'masculine', 'مرفوع', '', 'مفرد', '', True),
(1, 'masculine', 'مرفوع', '', 'مثنى', '', True),
(1, 'masculine', 'مرفوع', '', 'جمع', '', True),
(1, 'masculine', 'منصوب', 'مضاف', 'مفرد', '', True),
(1, 'masculine', 'منصوب', 'مضاف', 'مثنى', '', True),
(1, 'masculine', 'منصوب', 'مضاف', 'جمع', '', True),
(1, 'masculine', 'منصوب', '', 'مفرد', '', True),
(1, 'masculine', 'منصوب', '', 'مثنى', '', True),
(1, 'masculine', 'منصوب', '', 'جمع', '', True),
(1, 'masculine', 'مجرور', 'مضاف', 'مفرد', '', True),
(1, 'masculine', 'مجرور', 'مضاف', 'مثنى', '', True),
(1, 'masculine', 'مجرور', 'مضاف', 'جمع', '', True),
(1, 'masculine', 'مجرور', '', 'مفرد', '', True),
(1, 'masculine', 'مجرور', '', 'مثنى', '', True),
(1, 'masculine', 'مجرور', '', 'جمع', '', True),
(1, 'feminine', 'مرفوع', 'مضاف', 'مفرد', '', True),
(1, 'feminine', 'مرفوع', 'مضاف', 'مثنى', '', True),
(1, 'feminine', 'مرفوع', 'مضاف', 'جمع', '', True),
(1, 'feminine', 'مرفوع', '', 'مفرد', '', True),
(1, 'feminine', 'مرفوع', '', 'مثنى', '', True),
(1, 'feminine', 'مرفوع', '', 'جمع', '', True),
(1, 'feminine', 'منصوب', 'مضاف', 'مفرد', '', True),
(1, 'feminine', 'منصوب', 'مضاف', 'مثنى', '', True),
(1, 'feminine', 'منصوب', 'مضاف', 'جمع', '', True),
(1, 'feminine', 'منصوب', '', 'مفرد', '', True),
(1, 'feminine', 'منصوب', '', 'مثنى', '', True),
(1, 'feminine', 'منصوب', '', 'جمع', '', True),
(1, 'feminine', 'مجرور', 'مضاف', 'مفرد', '', True),
(1, 'feminine', 'مجرور', 'مضاف', 'مثنى', '', True),
(1, 'feminine', 'مجرور', 'مضاف', 'جمع', '', True),
(1, 'feminine', 'مجرور', '', 'مفرد', '', True),
(1, 'feminine', 'مجرور', '', 'مثنى', '', True),
(1, 'feminine', 'مجرور', '', 'جمع', '', True),
(1000, 'masculine', 'مرفوع', 'مضاف', 'مفرد', 'أَلْفُ', True),
(1000, 'masculine', 'مرفوع', 'مضاف', 'مثنى', 'أَلْفَا', True),
(1000, 'masculine', 'مرفوع', 'مضاف', 'جمع', 'آلَافُ', True),
(1000, 'masculine', 'مرفوع', '', 'مفرد', 'أَلْفٌ', True),
(1000, 'masculine', 'مرفوع', '', 'مثنى', 'أَلْفَانِ', True),
(1000, 'masculine', 'مرفوع', '', 'جمع', 'آلَافٌ', True),
(1000, 'masculine', 'منصوب', 'مضاف', 'مفرد', 'أَلْفَ', True),
(1000, 'masculine', 'منصوب', 'مضاف', 'مثنى', 'أَلْفَي', True),
(1000, 'masculine', 'منصوب', 'مضاف', 'جمع', 'آلَافَ', True),
(1000, 'masculine', 'منصوب', '', 'مفرد', 'أَلْفًا', True),
(1000, 'masculine', 'منصوب', '', 'مثنى', 'أَلْفَينِ', True),
(1000, 'masculine', 'منصوب', '', 'جمع', 'آلَافًا', True),
(1000, 'masculine', 'مجرور', 'مضاف', 'مفرد', 'أَلْفِ', True),
(1000, 'masculine', 'مجرور', 'مضاف', 'مثنى', 'أَلْفَي', True),
(1000, 'masculine', 'مجرور', 'مضاف', 'جمع', 'آلَافِ', True),
(1000, 'masculine', 'مجرور', '', 'مفرد', 'أَلْفٍ', True),
(1000, 'masculine', 'مجرور', '', 'مثنى', 'أَلْفَينِ', True),
(1000, 'masculine', 'مجرور', '', 'جمع', 'آلَافٍ', True),
(1000, 'feminine', 'مرفوع', 'مضاف', 'مفرد', 'أَلْفُ', True),
(1000, 'feminine', 'مرفوع', 'مضاف', 'مثنى', 'أَلْفَا', True),
(1000, 'feminine', 'مرفوع', 'مضاف', 'جمع', 'آلَافُ', True),
(1000, 'feminine', 'مرفوع', '', 'مفرد', 'أَلْفٌ', True),
(1000, 'feminine', 'مرفوع', '', 'مثنى', 'أَلْفَانِ', True),
(1000, 'feminine', 'مرفوع', '', 'جمع', 'آلَافٌ', True),
(1000, 'feminine', 'منصوب', 'مضاف', 'مفرد', 'أَلْفَ', True),
(1000, 'feminine', 'منصوب', 'مضاف', 'مثنى', 'أَلْفَي', True),
(1000, 'feminine', 'منصوب', 'مضاف', 'جمع', 'آلَافَ', True),
(1000, 'feminine', 'منصوب', '', 'مفرد', 'أَلْفًا', True),
(1000, 'feminine', 'منصوب', '', 'مثنى', 'أَلْفَينِ', True),
(1000, 'feminine', 'منصوب', '', 'جمع', 'آلَافًا', True),
(1000, 'feminine', 'مجرور', 'مضاف', 'مفرد', 'أَلْفِ', True),
(1000, 'feminine', 'مجرور', 'مضاف', 'مثنى', 'أَلْفَي', True),
(1000, 'feminine', 'مجرور', 'مضاف', 'جمع', 'آلَافِ', True),
(1000, 'feminine', 'مجرور', '', 'مفرد', 'أَلْفٍ', True),
(1000, 'feminine', 'مجرور', '', 'مثنى', 'أَلْفَينِ', True),
(1000, 'feminine', 'مجرور', '', 'جمع', 'آلَافٍ', True),
(1000000, 'masculine', 'مرفوع', 'مضاف', 'مفرد', 'مِلْيُونُ', True),
(1000000, 'masculine', 'مرفوع', 'مضاف', 'مثنى', 'مِلْيُونَا', True),
(1000000, 'masculine', 'مرفوع', 'مضاف', 'جمع', 'مَلَايِينُ', True),
(1000000, 'masculine', 'مرفوع', '', 'مفرد', 'مِلْيُونٌ', True),
(1000000, 'masculine', 'مرفوع', '', 'مثنى', 'مِلْيُونَانِ', True),
(1000000, 'masculine', 'مرفوع', '', 'جمع', 'مَلَايِينُ', True),
(1000000, 'masculine', 'منصوب', 'مضاف', 'مفرد', 'مِلْيُونَ', True),
(1000000, 'masculine', 'منصوب', 'مضاف', 'مثنى', 'مِلْيُونَي', True),
(1000000, 'masculine', 'منصوب', 'مضاف', 'جمع', 'مَلَايِينَ', True),
(1000000, 'masculine', 'منصوب', '', 'مفرد', 'مِلْيُونًا', True),
(1000000, 'masculine', 'منصوب', '', 'مثنى', 'مِلْيُونَينِ', True),
(1000000, 'masculine', 'منصوب', '', 'جمع', 'مَلَايِينَ', True),
(1000000, 'masculine', 'مجرور', 'مضاف', 'مفرد', 'مِلْيُونِ', True),
(1000000, 'masculine', 'مجرور', 'مضاف', 'مثنى', 'مِلْيُونَي', True),
(1000000, 'masculine', 'مجرور', 'مضاف', 'جمع', 'مَلَايِينَ', True),
(1000000, 'masculine', 'مجرور', '', 'مفرد', 'مِلْيُونٍ', True),
(1000000, 'masculine', 'مجرور', '', 'مثنى', 'مِلْيُونَينِ', True),
(1000000, 'masculine', 'مجرور', '', 'جمع', 'مَلَايِينَ', True),
(1000000, 'feminine', 'مرفوع', 'مضاف', 'مفرد', 'مِلْيُونُ', True),
(1000000, 'feminine', 'مرفوع', 'مضاف', 'مثنى', 'مِلْيُونَا', True),
(1000000, 'feminine', 'مرفوع', 'مضاف', 'جمع', 'مَلَايِينُ', True),
(1000000, 'feminine', 'مرفوع', '', 'مفرد', 'مِلْيُونٌ', True),
(1000000, 'feminine', 'مرفوع', '', 'مثنى', 'مِلْيُونَانِ', True),
(1000000, 'feminine', 'مرفوع', '', 'جمع', 'مَلَايِينُ', True),
(1000000, 'feminine', 'منصوب', 'مضاف', 'مفرد', 'مِلْيُونَ', True),
(1000000, 'feminine', 'منصوب', 'مضاف', 'مثنى', 'مِلْيُونَي', True),
(1000000, 'feminine', 'منصوب', 'مضاف', 'جمع', 'مَلَايِينَ', True),
(1000000, 'feminine', 'منصوب', '', 'مفرد', 'مِلْيُونًا', True),
(1000000, 'feminine', 'منصوب', '', 'مثنى', 'مِلْيُونَينِ', True),
(1000000, 'feminine', 'منصوب', '', 'جمع', 'مَلَايِينَ', True),
(1000000, 'feminine', 'مجرور', 'مضاف', 'مفرد', 'مِلْيُونِ', True),
(1000000, 'feminine', 'مجرور', 'مضاف', 'مثنى', 'مِلْيُونَي', True),
(1000000, 'feminine', 'مجرور', 'مضاف', 'جمع', 'مَلَايِينَ', True),
(1000000, 'feminine', 'مجرور', '', 'مفرد', 'مِلْيُونٍ', True),
(1000000, 'feminine', 'مجرور', '', 'مثنى', 'مِلْيُونَينِ', True),
(1000000, 'feminine', 'مجرور', '', 'جمع', 'مَلَايِينَ', True),
(1000000000, 'masculine', 'مرفوع', 'مضاف', 'مفرد', 'مِلْيَارُ', True),
(1000000000, 'masculine', 'مرفوع', 'مضاف', 'مثنى', 'مِلْيَارَا', True),
(1000000000, 'masculine', 'مرفوع', 'مضاف', 'جمع', 'مِلْيَارَاتُ', True),
(1000000000, 'masculine', 'مرفوع', '', 'مفرد', 'مِلْيَارٌ', True),
(1000000000, 'masculine', 'مرفوع', '', 'مثنى', 'مِلْيَارَانِ', True),
(1000000000, 'masculine', 'مرفوع', '', 'جمع', 'مِلْيَارَاتٌ', True),
(1000000000, 'masculine', 'منصوب', 'مضاف', 'مفرد', 'مِلْيَارَ', True),
(1000000000, 'masculine', 'منصوب', 'مضاف', 'مثنى', 'مِلْيَارَي', True),
(1000000000, 'masculine', 'منصوب', 'مضاف', 'جمع', 'مِلْيَارَاتِ', True),
(1000000000, 'masculine', 'منصوب', '', 'مفرد', 'مِلْيَارًا', True),
(1000000000, 'masculine', 'منصوب', '', 'مثنى', 'مِلْيَارَينِ', True),
(1000000000, 'masculine', 'منصوب', '', 'جمع', 'مِلْيَارَاتٍ', True),
(1000000000, 'masculine', 'مجرور', 'مضاف', 'مفرد', 'مِلْيَارِ', True),
(1000000000, 'masculine', 'مجرور', 'مضاف', 'مثنى', 'مِلْيَارَي', True),
(1000000000, 'masculine', 'مجرور', 'مضاف', 'جمع', 'مِلْيَارَاتِ', True),
(1000000000, 'masculine', 'مجرور', '', 'مفرد', 'مِلْيَارٍ', True),
(1000000000, 'masculine', 'مجرور', '', 'مثنى', 'مِلْيَارَينِ', True),
(1000000000, 'masculine', 'مجرور', '', 'جمع', 'مِلْيَارَاتٍ', True),
(1000000000, 'feminine', 'مرفوع', 'مضاف', 'مفرد', 'مِلْيَارُ', True),
(1000000000, 'feminine', 'مرفوع', 'مضاف', 'مثنى', 'مِلْيَارَا', True),
(1000000000, 'feminine', 'مرفوع', 'مضاف', 'جمع', 'مِلْيَارَاتُ', True),
(1000000000, 'feminine', 'مرفوع', '', 'مفرد', 'مِلْيَارٌ', True),
(1000000000, 'feminine', 'مرفوع', '', 'مثنى', 'مِلْيَارَانِ', True),
(1000000000, 'feminine', 'مرفوع', '', 'جمع', 'مِلْيَارَاتٌ', True),
(1000000000, 'feminine', 'منصوب', 'مضاف', 'مفرد', 'مِلْيَارَ', True),
(1000000000, 'feminine', 'منصوب', 'مضاف', 'مثنى', 'مِلْيَارَي', True),
(1000000000, 'feminine', 'منصوب', 'مضاف', 'جمع', 'مِلْيَارَاتِ', True),
(1000000000, 'feminine', 'منصوب', '', 'مفرد', 'مِلْيَارًا', True),
(1000000000, 'feminine', 'منصوب', '', 'مثنى', 'مِلْيَارَينِ', True),
(1000000000, 'feminine', 'منصوب', '', 'جمع', 'مِلْيَارَاتٍ', True),
(1000000000, 'feminine', 'مجرور', 'مضاف', 'مفرد', 'مِلْيَارِ', True),
(1000000000, 'feminine', 'مجرور', 'مضاف', 'مثنى', 'مِلْيَارَي', True),
(1000000000, 'feminine', 'مجرور', 'مضاف', 'جمع', 'مِلْيَارَاتِ', True),
(1000000000, 'feminine', 'مجرور', '', 'مفرد', 'مِلْيَارٍ', True),
(1000000000, 'feminine', 'مجرور', '', 'مثنى', 'مِلْيَارَينِ', True),
(1000000000, 'feminine', 'مجرور', '', 'جمع', 'مِلْيَارَاتٍ', True),
(1000000000000, 'masculine', 'مرفوع', 'مضاف', 'مفرد', 'تِرِيلْيُونُ', True),
(1000000000000, 'masculine', 'مرفوع', 'مضاف', 'مثنى', 'تِرِيلْيُونَا', True),
(1000000000000, 'masculine', 'مرفوع', 'مضاف', 'جمع', 'تِرِيلْيُونَاتُ', True),
(1000000000000, 'masculine', 'مرفوع', '', 'مفرد', 'تِرِيلْيُونٌ', True),
(1000000000000, 'masculine', 'مرفوع', '', 'مثنى', 'تِرِيلْيُونَانِ', True),
(1000000000000, 'masculine', 'مرفوع', '', 'جمع', 'تِرِيلْيُونَاتٌ', True),
(1000000000000, 'masculine', 'منصوب', 'مضاف', 'مفرد', 'تِرِيلْيُونَ', True),
(1000000000000, 'masculine', 'منصوب', 'مضاف', 'مثنى', 'تِرِيلْيُونَي', True),
(1000000000000, 'masculine', 'منصوب', 'مضاف', 'جمع', 'تِرِيلْيُونَاتِ', True),
(1000000000000, 'masculine', 'منصوب', '', 'مفرد', 'تِرِيلْيُونًا', True),
(1000000000000, 'masculine', 'منصوب', '', 'مثنى', 'تِرِيلْيُونَينِ', True),
(1000000000000, 'masculine', 'منصوب', '', 'جمع', 'تِرِيلْيُونَاتٍ', True),
(1000000000000, 'masculine', 'مجرور', 'مضاف', 'مفرد', 'تِرِيلْيُونِ', True),
(1000000000000, 'masculine', 'مجرور', 'مضاف', 'مثنى', 'تِرِيلْيُونَي', True),
(1000000000000, 'masculine', 'مجرور', 'مضاف', 'جمع', 'تِرِيلْيُونَاتِ', True),
(1000000000000, 'masculine', 'مجرور', '', 'مفرد', 'تِرِيلْيُونٍ', True),
(1000000000000, 'masculine', 'مجرور', '', 'مثنى', 'تِرِيلْيُونَينِ', True),
(1000000000000, 'masculine', 'مجرور', '', 'جمع', 'تِرِيلْيُونَاتٍ', True),
(1000000000000, 'feminine', 'مرفوع', 'مضاف', 'مفرد', 'تِرِيلْيُونُ', True),
(1000000000000, 'feminine', 'مرفوع', 'مضاف', 'مثنى', 'تِرِيلْيُونَا', True),
(1000000000000, 'feminine', 'مرفوع', 'مضاف', 'جمع', 'تِرِيلْيُونَاتُ', True),
(1000000000000, 'feminine', 'مرفوع', '', 'مفرد', 'تِرِيلْيُونٌ', True),
(1000000000000, 'feminine', 'مرفوع', '', 'مثنى', 'تِرِيلْيُونَانِ', True),
(1000000000000, 'feminine', 'مرفوع', '', 'جمع', 'تِرِيلْيُونَاتٌ', True),
(1000000000000, 'feminine', 'منصوب', 'مضاف', 'مفرد', 'تِرِيلْيُونَ', True),
(1000000000000, 'feminine', 'منصوب', 'مضاف', 'مثنى', 'تِرِيلْيُونَي', True),
(1000000000000, 'feminine', 'منصوب', 'مضاف', 'جمع', 'تِرِيلْيُونَاتِ', True),
(1000000000000, 'feminine', 'منصوب', '', 'مفرد', 'تِرِيلْيُونًا', True),
(1000000000000, 'feminine', 'منصوب', '', 'مثنى', 'تِرِيلْيُونَينِ', True),
(1000000000000, 'feminine', 'منصوب', '', 'جمع', 'تِرِيلْيُونَاتٍ', True),
(1000000000000, 'feminine', 'مجرور', 'مضاف', 'مفرد', 'تِرِيلْيُونِ', True),
(1000000000000, 'feminine', 'مجرور', 'مضاف', 'مثنى', 'تِرِيلْيُونَي', True),
(1000000000000, 'feminine', 'مجرور', 'مضاف', 'جمع', 'تِرِيلْيُونَاتِ', True),
(1000000000000, 'feminine', 'مجرور', '', 'مفرد', 'تِرِيلْيُونٍ', True),
(1000000000000, 'feminine', 'مجرور', '', 'مثنى', 'تِرِيلْيُونَينِ', True),
(1000000000000, 'feminine', 'مجرور', '', 'جمع', 'تِرِيلْيُونَاتٍ', True),

]
TEST_CASE_LEMMA = [(0,0,  False, 1, ''),
(0,0,  True, 2, ''),
(0,0,  False, 2, ''),
(0,1,  True, 1, ''),
(0,1,  False, 1, ''),
(0,1,  True, 2, ''),
(0,1,  False, 2, ''),
(0,2,  True, 1, ''),
(0,2,  False, 1, ''),
(0,2,  True, 2, ''),
(0,2,  False, 2, ''),
(1,0,  True, 1, 'وَاحِدٌ'),
(1,0,  False, 1, 'وَاحِدٌ'),
(1,0,  True, 2, 'وَاحِدٌ'),
(1,0,  False, 2, 'وَاحِدٌ'),
(1,1,  True, 1, 'عَشَرٌ'),
(1,1,  False, 1, 'عَشَرٌ'),
(1,1,  True, 2, 'عَشَرٌ'),
(1,1,  False, 2, 'عَشَرٌ'),
(1,2,  True, 1, 'مِئَةٌ'),
(1,2,  False, 1, 'مِئَةٌ'),
(1,2,  True, 2, 'مِئَةٌ'),
(1,2,  False, 2, 'مِئَةٌ'),
(2,0,  True, 1, 'اِثْنَانِ'),
(2,0,  False, 1, 'اِثْنَانِ'),
(2,0,  True, 2, 'اِثْنَانِ'),
(2,0,  False, 2, 'اِثْنَانِ'),
(2,1,  True, 1, 'عِشْرُونَ'),
(2,1,  False, 1, 'عِشْرُونَ'),
(2,1,  True, 2, 'عِشْرُونَ'),
(2,1,  False, 2, 'عِشْرُونَ'),
(2,2,  True, 1, 'مِئَتَانِ'),
(2,2,  False, 1, 'مِئَتَانِ'),
(2,2,  True, 2, 'مِئَتَانِ'),
(2,2,  False, 2, 'مِئَتَانِ'),
(3,0,  True, 1, 'ثَلَاثٌ'),
(3,0,  False, 1, 'ثَلَاثٌ'),
(3,0,  True, 2, 'ثَلَاثٌ'),
(3,0,  False, 2, 'ثَلَاثٌ'),
(3,1,  True, 1, 'ثَلَاثُونَ'),
(3,1,  False, 1, 'ثَلَاثُونَ'),
(3,1,  True, 2, 'ثَلَاثُونَ'),
(3,1,  False, 2, 'ثَلَاثُونَ'),
(3,2,  True, 1, 'ثَلَاثُمِئَةٍ'),
(3,2,  False, 1, 'ثَلَاثُمِئَةٍ'),
(3,2,  True, 2, 'ثَلَاثُمِئَةٍ'),
(3,2,  False, 2, 'ثَلَاثُمِئَةٍ'),
(8,0,  True, 1, 'ثَمَانٌ'),
(8,0,  False, 1, 'ثَمَانٌ'),
(8,0,  True, 2, 'ثَمَانٌ'),
(8,0,  False, 2, 'ثَمَانٌ'),
(8,1,  True, 1, 'ثَمَانُونَ'),
(8,1,  False, 1, 'ثَمَانُونَ'),
(8,1,  True, 2, 'ثَمَانُونَ'),
(8,1,  False, 2, 'ثَمَانُونَ'),
(8,2,  True, 1, 'ثَمَانُمِئَةٍ'),
(8,2,  False, 1, 'ثَمَانُمِئَةٍ'),
(8,2,  True, 2, 'ثَمَانُمِئَةٍ'),
(8,2,  False, 2, 'ثَمَانُمِئَةٍ'),
]
TEST_CASE_THOUSANDS_LEMMA = [(0,0,  True, 1, ''),
(0,0,  False, 1, ''),
(0,0,  True, 2, ''),
(0,0,  False, 2, ''),
(0,1,  True, 1, 'أَلْفٌ'),
(0,1,  False, 1, 'أَلْفٌ'),
(0,1,  True, 2, 'أَلْفٌ'),
(0,1,  False, 2, 'أَلْفٌ'),
(0,2,  True, 1, 'مِلْيُونٌ'),
(0,2,  False, 1, 'مِلْيُونٌ'),
(0,2,  True, 2, 'مِلْيُونٌ'),
(0,2,  False, 2, 'مِلْيُونٌ'),
(0,3,  True, 1, 'مِلْيَارٌ'),
(0,3,  False, 1, 'مِلْيَارٌ'),
(0,3,  True, 2, 'مِلْيَارٌ'),
(0,3,  False, 2, 'مِلْيَارٌ'),
(0,4,  True, 1, 'تِرِيلْيُونٌ'),
(0,4,  False, 1, 'تِرِيلْيُونٌ'),
(0,4,  True, 2, 'تِرِيلْيُونٌ'),
(0,4,  False, 2, 'تِرِيلْيُونٌ'),
(1,0,  True, 1, ''),
(1,0,  False, 1, ''),
(1,0,  True, 2, ''),
(1,0,  False, 2, ''),
(1,1,  True, 1, 'أَلْفٌ'),
(1,1,  False, 1, 'أَلْفٌ'),
(1,1,  True, 2, 'أَلْفٌ'),
(1,1,  False, 2, 'أَلْفٌ'),
(1,2,  True, 1, 'مِلْيُونٌ'),
(1,2,  False, 1, 'مِلْيُونٌ'),
(1,2,  True, 2, 'مِلْيُونٌ'),
(1,2,  False, 2, 'مِلْيُونٌ'),
(1,3,  True, 1, 'مِلْيَارٌ'),
(1,3,  False, 1, 'مِلْيَارٌ'),
(1,3,  True, 2, 'مِلْيَارٌ'),
(1,3,  False, 2, 'مِلْيَارٌ'),
(1,4,  True, 1, 'تِرِيلْيُونٌ'),
(1,4,  False, 1, 'تِرِيلْيُونٌ'),
(1,4,  True, 2, 'تِرِيلْيُونٌ'),
(1,4,  False, 2, 'تِرِيلْيُونٌ'),
(2,0,  True, 1, ''),
(2,0,  False, 1, ''),
(2,0,  True, 2, ''),
(2,0,  False, 2, ''),
(2,1,  True, 1, 'أَلْفٌ'),
(2,1,  False, 1, 'أَلْفٌ'),
(2,1,  True, 2, 'أَلْفٌ'),
(2,1,  False, 2, 'أَلْفٌ'),
(2,2,  True, 1, 'مِلْيُونٌ'),
(2,2,  False, 1, 'مِلْيُونٌ'),
(2,2,  True, 2, 'مِلْيُونٌ'),
(2,2,  False, 2, 'مِلْيُونٌ'),
(2,3,  True, 1, 'مِلْيَارٌ'),
(2,3,  False, 1, 'مِلْيَارٌ'),
(2,3,  True, 2, 'مِلْيَارٌ'),
(2,3,  False, 2, 'مِلْيَارٌ'),
(2,4,  True, 1, 'تِرِيلْيُونٌ'),
(2,4,  False, 1, 'تِرِيلْيُونٌ'),
(2,4,  True, 2, 'تِرِيلْيُونٌ'),
(2,4,  False, 2, 'تِرِيلْيُونٌ'),
(3,0,  True, 1, ''),
(3,0,  False, 1, ''),
(3,0,  True, 2, ''),
(3,0,  False, 2, ''),
(3,1,  True, 1, 'أَلْفٌ'),
(3,1,  False, 1, 'أَلْفٌ'),
(3,1,  True, 2, 'أَلْفٌ'),
(3,1,  False, 2, 'أَلْفٌ'),
(3,2,  True, 1, 'مِلْيُونٌ'),
(3,2,  False, 1, 'مِلْيُونٌ'),
(3,2,  True, 2, 'مِلْيُونٌ'),
(3,2,  False, 2, 'مِلْيُونٌ'),
(3,3,  True, 1, 'مِلْيَارٌ'),
(3,3,  False, 1, 'مِلْيَارٌ'),
(3,3,  True, 2, 'مِلْيَارٌ'),
(3,3,  False, 2, 'مِلْيَارٌ'),
(3,4,  True, 1, 'تِرِيلْيُونٌ'),
(3,4,  False, 1, 'تِرِيلْيُونٌ'),
(3,4,  True, 2, 'تِرِيلْيُونٌ'),
(3,4,  False, 2, 'تِرِيلْيُونٌ'),
(8,0,  True, 1, ''),
(8,0,  False, 1, ''),
(8,0,  True, 2, ''),
(8,0,  False, 2, ''),
(8,1,  True, 1, 'أَلْفٌ'),
(8,1,  False, 1, 'أَلْفٌ'),
(8,1,  True, 2, 'أَلْفٌ'),
(8,1,  False, 2, 'أَلْفٌ'),
(8,2,  True, 1, 'مِلْيُونٌ'),
(8,2,  False, 1, 'مِلْيُونٌ'),
(8,2,  True, 2, 'مِلْيُونٌ'),
(8,2,  False, 2, 'مِلْيُونٌ'),
(8,3,  True, 1, 'مِلْيَارٌ'),
(8,3,  False, 1, 'مِلْيَارٌ'),
(8,3,  True, 2, 'مِلْيَارٌ'),
(8,3,  False, 2, 'مِلْيَارٌ'),
(8,4,  True, 1, 'تِرِيلْيُونٌ'),
(8,4,  False, 1, 'تِرِيلْيُونٌ'),
(8,4,  True, 2, 'تِرِيلْيُونٌ'),
(8,4,  False, 2, 'تِرِيلْيُونٌ'),

]
class TestAbstractNumericWord(unittest.TestCase):
    """Test the common properties of numeric words."""

    def setUp(self):
        # Minimal concrete implementation for testing the abstract class.
        class TestWord(AbstractNumericWord):
            def inflect(self):
                pass

        self.word = TestWord()

    def test_initialization(self):
        self.assertEqual(self.word.gender, GENDER_ML)
        self.assertEqual(self.word.inflection, CASE_RF3)
        self.assertEqual(self.word.number_tag, 0)
        self.assertFalse(self.word.is_vocalized)
        self.assertFalse(self.word.attached)
        self.assertEqual(self.word.lemma, "")
        self.assertEqual(self.word.word, "")
        self.assertEqual(self.word.vocalized, "")

    # Gender

    def test_gender_setters(self):
        self.word.set_masculine()
        self.assertTrue(self.word.is_masculine)
        self.assertFalse(self.word.is_feminine)

        self.word.set_feminine()
        self.assertTrue(self.word.is_feminine)
        self.assertFalse(self.word.is_masculine)

    def test_gender_property(self):
        for gender in (GENDER_ML, GENDER_FM):
            with self.subTest(gender=gender):
                self.word.gender = gender
                self.assertEqual(self.word.gender, gender)

    def test_invalid_gender(self):
        for value in (0, 3, "masculine", None):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    self.word.gender = value

    # Inflection

    def test_inflection_setters(self):
        cases = [
            (self.word.set_marfou3, CASE_RF3, "is_marfou3"),
            (self.word.set_mansoub, CASE_NSB, "is_mansoub"),
            (self.word.set_majrour, CASE_JR, "is_majrour"),
        ]

        for setter, expected, property_name in cases:
            with self.subTest(inflection=expected):
                setter()
                self.assertEqual(self.word.inflection, expected)
                self.assertTrue(getattr(self.word, property_name))

    def test_inflection_property(self):
        for value in (CASE_RF3, CASE_NSB, CASE_JR):
            with self.subTest(value=value):
                self.word.inflection = value
                self.assertEqual(self.word.inflection, value)

    def test_invalid_inflection(self):
        for value in (0, 4, "marfou3", None):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    self.word.inflection = value

    # Number tag

    def test_number_setters(self):
        cases = [
            (self.word.set_singular, NumberTag.SINGULAR, "is_singular"),
            (self.word.set_dual, NumberTag.DUAL, "is_dual"),
            (self.word.set_plural, NumberTag.PLURAL, "is_plural"),
        ]

        for setter, expected, property_name in cases:
            with self.subTest(number=expected):
                setter()
                self.assertEqual(self.word.number_tag, expected)
                self.assertTrue(getattr(self.word, property_name))

    def test_invalid_number_tag(self):
        for value in (-1, 4, "plural", None):
            with self.subTest(value=value):
                with self.assertRaises((ValueError, TypeError)):
                    self.word.number_tag = value

    # Boolean attributes

    def test_is_vocalized(self):
        self.word.is_vocalized = True
        self.assertTrue(self.word.is_vocalized)

        self.word.is_vocalized = False
        self.assertFalse(self.word.is_vocalized)

    def test_invalid_is_vocalized(self):
        for value in (0, 1, "True", None):
            with self.subTest(value=value):
                with self.assertRaises(TypeError):
                    self.word.is_vocalized = value

    def test_attached(self):
        self.word.attached = True
        self.assertTrue(self.word.attached)

        self.word.attached = False
        self.assertFalse(self.word.attached)

    def test_invalid_attached(self):
        for value in (0, 1, "True", None):
            with self.subTest(value=value):
                with self.assertRaises(TypeError):
                    self.word.attached = value

    # Text attributes

    def test_text_attributes(self):
        self.word.lemma = "ثلاثة"
        self.word.word = "ثلاثة"
        self.word.vocalized = "ثَلَاثَةٌ"

        self.assertEqual(self.word.lemma, "ثلاثة")
        self.assertEqual(self.word.word, "ثلاثة")
        self.assertEqual(self.word.vocalized, "ثَلَاثَةٌ")

    def test_invalid_text_attributes(self):
        for attribute in ("lemma", "word", "vocalized"):
            with self.subTest(attribute=attribute):
                with self.assertRaises(TypeError):
                    setattr(self.word, attribute, 123)

    # String representation

    def test_str_unvocalized(self):
        self.word.word = "ثلاثة"
        self.word.vocalized = "ثَلَاثَةٌ"
        self.word.is_vocalized = False

        self.assertEqual(str(self.word), "ثلاثة")

    def test_str_vocalized(self):
        self.word.word = "ثلاثة"
        self.word.vocalized = "ثَلَاثَةٌ"
        self.word.is_vocalized = True

        self.assertEqual(str(self.word), "ثَلَاثَةٌ")


class TestArDigitWord(unittest.TestCase):
    """Test digit-specific properties."""

    def setUp(self):
        self.digit = ArDigitWord(digit=3)

    def test_digit_initialization(self):
        self.assertEqual(self.digit.digit, 3)

    def test_digit_values(self):
        for value in range(10):
            with self.subTest(digit=value):
                self.digit.digit = value
                self.assertEqual(self.digit.digit, value)

    def test_invalid_digit(self):
        for value in (-1, 10, 1.5, "3", True):
            with self.subTest(value=value):
                with self.assertRaises((ValueError, TypeError)):
                    self.digit.digit = value

    def test_ten_power(self):
        self.digit.ten_power = 2
        self.assertEqual(self.digit.ten_power, 2)

    def test_invalid_ten_power(self):
        for value in (1.5, "2", True):
            with self.subTest(value=value):
                with self.assertRaises(TypeError):
                    self.digit.ten_power = value
    @unittest.skip("Used to generate test cases")
    def test_generate_test_case_lemma(self):
        """Used to generate test case lemma."""
        numbers = [0,1,2,3,8]
        ten_powers = [0,1,2]
        genders = [GENDER_ML,GENDER_FM ]
        vocalizeds = [True, False]
        combinitions = list(product(numbers, ten_powers, genders, vocalizeds))
        for digit, ten_power, gender, is_vocalized in combinitions:
            dword = ArDigitWord(
                digit=digit,
                ten_power=ten_power,
                gender=gender,
                is_vocalized=is_vocalized,
            )
            print(f"({dword.digit},{dword.ten_power},  {is_vocalized}, {gender}, '{dword.lemma}'), ")

    def test_get_lemma(self):
        test_cases = TEST_CASE_LEMMA

        combinitions = test_cases
        for (digit, ten_power, is_vocalized, gender,  lemma) in combinitions:
            dword = ArDigitWord(
                digit=digit,
                ten_power= ten_power,
                gender=gender,
                is_vocalized=is_vocalized,
            )
            self.assertEqual(dword.lemma, lemma, f"A ({dword.digit},{dword.ten_power},'{dword.lemma}', {is_vocalized}, {gender}),")

    @unittest.skip("skip test")
    def test_generate_test_cases_inflect(self):
        numbers = [0,1,2,3,8]
        ten_powers = [0,1,2]
        genders = [GENDER_ML,GENDER_FM ]
        inflections = [CASE_RF3, CASE_NSB, CASE_JR]
        attacheds = [True, False]
        vocalizeds = [True]
        combinitions = list(product(numbers, ten_powers, genders, inflections, attacheds, vocalizeds))
        for digit, ten_power, gender, inflection, attached,is_vocalized in combinitions:
            dword = ArDigitWord(
                digit=digit,
                ten_power=ten_power,
                gender=gender,
                inflection=inflection,
                is_vocalized=is_vocalized,
                attached=attached
            )
            dword.inflect()
            d= dword
            gender = dword.nbhelper.map_gender(d.gender)
            inflection = dword.nbhelper.map_inflection(dword.inflection)
            attached = "مضاف" if attached else ""
            word = d.vocalized if is_vocalized else dword.word
            print(f"({d.digit*10**d.ten_power}, '{gender}', '{inflection}', '{attached}', '{word}', True),")
    def separate(self, number):
        if 100 <= number <= 999:
            digit = number // 100
            ten_power = 2
        elif 10 <= number <= 99:
            digit = number // 10
            ten_power = 1
        else:
            digit = number % 10
            ten_power = 0
        return digit, ten_power

    def test_inflect(self):
        test_cases = TEST_CASE_INLFECTION_NUMBERS

        for number, gender, inflection, attached, vocalized_word, correct in test_cases[:20]:
            # digit, ten_power = self.separate(number)
            if number == 0:
                ten_power, digit = 0,0
            else:
                ten_power = int(log10(number))
                digit = number // 10**ten_power
            _gender  = self.digit.nbhelper.map_gender_to_int(gender)
            _attached = True if attached == "مضاف" else False
            _inflection = self.digit.nbhelper.map_inflection_to_int(inflection)

            dword = ArDigitWord(
                digit=digit,
                ten_power= ten_power,
                gender=_gender,
                is_vocalized=True,
                attached=_attached,
                inflection=_inflection,
            )
            infl = dword.inflect()
            self.assertEqual(dword.vocalized, vocalized_word,
                             f"({dword.digit*10**dword.ten_power}, '{gender}', '{inflection}', '{attached}', '{infl}'),")



class TestArThousandsWord(unittest.TestCase):
    """Test thousand-specific properties."""

    def setUp(self):
        self.word = ArThousandsWord(
            digit=3,
            thousand_power=1
        )

    def test_digit(self):
        self.assertEqual(self.word.digit, 3)

    def test_thousand_power(self):
        self.assertEqual(self.word.thousand_power, 1)

        self.word.thousand_power = 2
        self.assertEqual(self.word.thousand_power, 2)

    def test_invalid_thousand_power(self):
        for value in (1.5, "2", True):
            with self.subTest(value=value):
                with self.assertRaises(TypeError):
                    self.word.thousand_power = value

    @unittest.skip("skip Generation")
    def test_generate_test_case_lemma(self):
        """ Used to generate test case lemma"""
        numbers = [0,1,2,3,8]
        th_powers = [0,1,2,3,4]
        genders = [GENDER_ML,GENDER_FM ]
        vocalizeds = [True, False]
        combinitions = list(product(numbers, th_powers, genders, vocalizeds))
        for digit, th_power, gender, is_vocalized in combinitions:
            dword = ArThousandsWord(
                digit=digit,
                thousand_power= th_power,
                gender=gender,
                is_vocalized=is_vocalized,
            )
            print(f"({dword.digit},{dword.thousand_power},  {is_vocalized}, {gender}, '{dword.lemma}'), ")

    def test_get_lemma(self):
        test_cases = TEST_CASE_THOUSANDS_LEMMA

        combinitions = test_cases
        for (digit, th_power, is_vocalized, gender,  lemma) in combinitions:
            dword = ArThousandsWord(
                digit=digit,
                thousand_power= th_power,
                gender=gender,
                is_vocalized=is_vocalized,
            )
            self.assertEqual(dword.lemma, lemma, f"A ({dword.digit},{dword.thousand_power},'{dword.lemma}', {is_vocalized}, {gender}),")

    @unittest.skip("Used only to generate test case for inflection")
    def test_generate_test_cases_inflect(self):
        """
        Used to generate test case inflection
        """
        numbers = [0,1,2,3]
        powers = [0,1,2,3,4]
        genders = [GENDER_ML,GENDER_FM ]
        inflections = [CASE_RF3, CASE_NSB, CASE_JR]
        attacheds = [True, False]
        number_tags = [NumberTag.SINGULAR, NumberTag.DUAL, NumberTag.PLURAL]

        combinitions = list(product(powers, genders, inflections, attacheds, number_tags))
        for power, gender, inflection, attached, number_tag in combinitions:

            dword = ArThousandsWord(
                digit=1,
                thousand_power=power,
                gender=gender,
                inflection=inflection,
                is_vocalized=True,
                attached=attached,
                number_tag=number_tag,
            )
            dword.inflect()
            d= dword
            gender = dword.nbhelper.map_gender(d.gender)
            inflection = dword.nbhelper.map_inflection(dword.inflection)
            number_tag = dword.nbhelper.map_number_tag(dword.number_tag)
            attached = "مضاف" if attached else ""

            print(f"({d.digit*1000**d.thousand_power}, '{gender}', '{inflection}', '{attached}', '{number_tag}', '{d.vocalized}', True),")


    def test_inflect(self):
        """
        Test thousand-specific inflection
        """
        test_cases = TEST_CASE_INLFECTION_THOUSANDS

        for number, gender, inflection, attached, number_tag, vocalized_word, correct in test_cases[:20]:
            with self.subTest(number=number, gender=gender):
                _gender  = self.word.nbhelper.map_gender_to_int(gender)
                _attached = True if attached == "مضاف" else False
                _inflection = self.word.nbhelper.map_inflection_to_int(inflection)
                _number_tag = self.word.nbhelper.map_number_tag_to_int(number_tag)
                power = log(number)/log(1000) if number > 0 else 0
                dword = ArThousandsWord(
                    thousand_power= power,
                    gender=_gender,
                    is_vocalized=True,
                    attached=_attached,
                    inflection=_inflection,
                    number_tag=_number_tag,
                )
                infl = dword.inflect()
                self.assertEqual(dword.vocalized, vocalized_word,
                                 f"({1000**dword.thousand_power}, '{gender}', '{inflection}', '{attached}', '{number_tag}', '{infl}'!={vocalized_word}),")


if __name__ == "__main__":
    unittest.main()
