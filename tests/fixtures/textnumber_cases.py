
TEST_CASES = [
    {
        "text": "مليونان وألفان واثنا عشر",
        "tokens": ["مليونان", "وألفان", "واثنا", "عشر"],
        "phrases": ["مليونان وألفان واثنا عشر"],
        "positions":[(0,3)],
        "tags":['DB', 'DI', 'DI', 'DI'],
        "tashkeel":"مِلْيُونَانِ وَألْفَانِ وَاِثْنَا عَشَرَ",
        "number":[2002012,],
        "context": [("","مليونان وألفان واثنا عشر",'')],

    },
    {
        "text": "جاء مليونان وألفان واثنا عشر",
        "tokens": ["جاء", "مليونان", "وألفان", "واثنا", "عشر"],
        "phrases": ["مليونان وألفان واثنا عشر"],
        "positions": [(1, 4)],
        "tags":['O', 'DB', 'DI', 'DI', 'DI'],
        "tashkeel":"جاء مِلْيُونَانِ وَألْفَانِ وَاِثْنَا عَشَرَ",
        "number": [2002012,],
        "context": [("جاء", "مليونان وألفان واثنا عشر", '')],
    },
    {
        "text": "وجدت خمسمئة وثلاث وعشرين دينارا",
        "tokens": ["وجدت", "خمسمئة", "وثلاث", "وعشرين", "دينارا"],
        "phrases": ["خمسمئة وثلاث وعشرين"],
        "positions": [(1, 3)],
        "tags": ['O', 'DB', 'DI', 'DI', 'O'],
        "tashkeel": "وَجدت خَمْسمِئَة وَثَلاث وَعِشْرِينَ دينارا",
        "number": [523,],
        "context": [('وجدت', 'خمسمئة وثلاث وعشرين', 'دينارا')],

    },
    {
        "text": "خمسمئة وثلاث وعشرون دينارا",
        "tokens": ["خمسمئة", "وثلاث", "وعشرون", "دينارا"],
        "phrases": ["خمسمئة وثلاث وعشرون"],
        "positions": [(0,2)],
        "tags": ['DB', 'DI', 'DI', 'O'],
        "tashkeel": "خَمْسُمِئَةٍ وَثَلاثٌ وَعِشْرُونَ دينارا",
        "number": [523,],
        "context": [('', 'خمسمئة وثلاث وعشرون', 'دينارا')],
    },
    {
        "text": "وجدت خمسمئة وثلاثة وعشرين دينارا فاشتريت ثلاثة عشر دفترا",
        "tokens": [
            "وجدت", "خمسمئة", "وثلاثة", "وعشرين", "دينارا",
            "فاشتريت", "ثلاثة", "عشر", "دفترا"
        ],
        "phrases": [
            "خمسمئة وثلاثة وعشرين",
            "ثلاثة عشر",
        ],
        "positions": [(1, 3), (6,7)],
        "tags": ['O', 'DB', 'DI', 'DI', 'O', 'O','DB', 'DI', 'O'],
        "tashkeel":"وَجدت خَمْسمِئَة وَثَلاثَة وَعِشْرِينَ دينارا فَاشتريت ثَلاثَةَ عَشَرَ دفترا",
        "number": [523,13],
        "context": [('وجدت', 'خمسمئة وثلاثة وعشرين', 'دينارا'),
                    ('فاشتريت', 'ثلاثة عشر', 'دفترا')
                    ],
    },
    {
        "text": "لم أجد شيئا",
        "tokens": ["لم", "أجد", "شيئا"],
        "phrases": [],
        "positions": [],
        "tags": ["O", "O", "O"],
        # "tashkeel":"لم أجد شيئا",
        "number":[0,],
        "context": [],
    },
    {
        "text": "من ثلاثمئة وخمسين بلدا",
        "tokens": ["من", "ثلاثمئة", "وخمسين", "بلدا"],
        "phrases": ["ثلاثمئة وخمسين"],
        "positions": [(1, 2)],
         "tags": ["O","DB","DI","O"],
        "number": [350, ],
         # "tashkeel":"من ثَلَاثمِئَة وَخَمْسِينَ بلدا",
        "context": [("من", "ثلاثمئة وخمسين", "بلدا")],
    },
    {
        "text": "من أربعمئة وخمسين بلدا",
        "tokens": ["من", "أربعمئة", "وخمسين", "بلدا"],
        "phrases": ["أربعمئة وخمسين"],
        "positions": [(1, 2)],
        "tags": ["O","DB","DI","O"],
        "number": [450, ],
        "context": [("من", "أربعمئة وخمسين", "بلدا")],
        # "tashkeel":"من أَرْبَعمِئَة وَخَمْسِينَ بلدا",

    },
    {
        "text": "السلام عليكم 2014",
        "tokens": ["السلام", "عليكم", "2014"],
        "phrases": ["2014"],
        "positions": [(2,2)],
        "tags": ["O","O","DB"],
        "tashkeel":"السلام عليكم 2014",
        "number": [0,],
        "context": [('عليكم', '2014', '')],
    },
]

from pyarabic.number_const import (
GENDER_ML, GENDER_FM,
CASE_NSB, CASE_JR, CASE_RF3)

MASCULINE = GENDER_ML
FEMININE = GENDER_FM
CASE_MARFOU3 = CASE_RF3
CASE_MANSOUB = CASE_NSB
CASE_MAJROUR = CASE_JR

TEST_CASES_AUTOCORRECT = [
    # Masculine
    {
        "text": "ثلاث الاف وخمسمئة وسبع وعشرين",
        "gender": MASCULINE,
        "inflection": CASE_MARFOU3,
        "with_counted_name": True,
        "correction": "ثلاثة آلاف وخمسمئة وسبعة وعشرون",
        "iscorrect":True,
    },
    {
        "text": "اثنا عشر الفً وثلاثمئة وخمس واربعون",
        "gender": MASCULINE,
        "inflection": CASE_MANSOUB,
        "with_counted_name": True,
        "correction": "اثني عشر ألفا وثلاثمئة وخمسة وأربعين",
        "iscorrect":True,
    },
    {
        "text": "مليون ومئتا الف وثلاث الاف واربعمئة وخمس وستون",
        "gender": MASCULINE,
        "inflection": CASE_MAJROUR,
        "with_counted_name": True,
        "correction": "مليون ومئتين وثلاثة آلاف وأربعمئة وخمسة وستين",
        "iscorrect":True,
    },

    # Feminine
    {
        "text": "ثلاثة مليون وخمسمئة الف وسبع الاف وتسعمئة واثنان",
        "gender": FEMININE,
        "inflection": CASE_MARFOU3,
        "with_counted_name": False,
        "correction": "ثلاثة ملايين وخمسمئة وسبعة آلاف وتسعمئة واثنتان",
        "iscorrect":True,
    },
    {
        "text": "مئة واثنان عشر الف وخمسمئة وثلاث",
        "gender": FEMININE,
        "inflection": CASE_MANSOUB,
        "with_counted_name": True,
        "correction": "مئة واثني عشر ألفا وخمسمئة وثلاث",
        "iscorrect":True,
    },
    {
        "text": "مليار ومئتان وخمسة وثلاثون مليونًا وأربعمئة ألف وسبعة",
        "gender": FEMININE,
        "inflection": CASE_MAJROUR,
        "with_counted_name": True,
        "correction": "مليار ومئتين وخمسة وثلاثين مليونا وأربعمئة ألف وسبع",
        "iscorrect":True,
    },
]
