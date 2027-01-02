#### الوظائف- الدوال

##### أهم الوظائف

وصف الدالة  |الدالة
------|------------
حذف الحركات كلها بما فيها الشدة|strip_tashkeel(text)
حذف الحركات كلها ماعدا الشدة|strip_harakat(text)
حذف الحركة الأخيرة|strip_lastharaka(text)
حذف التطويل| strip_tatweel(text)
تقليص الحروف المكررة| reduce_repeated_letters(text)
استبدال الروابط والبريد الإلكتروني والإشارات والوسوم| replace_urls(text)
تنميط أشكال الهمزة المختلفة | normalize_hamza(text)
تحويل علامات الترقيم اللاتينية إلى عربية بعد النص العربي | normalize_punctuation(text)
تفريق كلمات النص |tokenize(text)
تفريق جمل النص |sentence_tokenize(text)
تفريق النص إلى كلمات مع مواضع الكلمات| ar.tokenize_with_location(text)

* حذف الحركات

 * حذف كل الحركات عدا الشدة

Strip Harakat from arabic word except Shadda. The stripped marks are :
Example:

```python
>>> from pyarabic.araby import strip_harakat
>>> text = u"الْعَرَبِيّةُ"
>>> strip_harakat(text)
>>> العربيّة
```
 * حذف الحركات بما فيها الشدة

Strip vowels from a text, include Shadda. 

```python
>>> from pyarabic.araby import strip_tashkeel
>>> text = u"الْعَرَبِيّةُ"
>>> strip_tashkeel(text)
العربية
```

 * حذف الحركة الأخيرة فقط:
 قد تكون هي الحركة الإعرابية، لكن ليس في كل الحالات، مثلا يضربه، حركة الإعراب على الباء وليس على الهاء

Strip the last Haraka from arabic word except Shadda. 
```python
>>> from pyarabic.araby import strip_lastharaka
>>> text = u"الْعَرَبِيّةُ"
>>> strip_lastharaka(text)
الْعَرَبِيّة
```

* حذف الزخرفات المختلفة على النص منها الحركات والحروف الصغيرة

Strip diacritics from a text, include harakats and small lettres The stripped marks are :

```python
>>> from pyarabic.araby import strip_diacritics
>>> text = u"الرّحمٰن"
>>> strip_diacritics(text)
الرحمن
```

* حذف علامات المصحف مثل علامات الوقف والحروف الصغيرة مع الإبقاء على الحركات

Strip Quranic marks, and convert Uthmani spelling marks (Alef Wasla, Madda) into standard spelling. Harakat are kept.

```python
>>> from pyarabic.normalize import strip_quranic_marks
>>> text = u"فَسَبِّحْ بِحَمْدِ رَبِّكَ وَٱسْتَغْفِرْهُ ۚ إِنَّهُۥ كَانَ تَوَّابًۢا"
>>> strip_quranic_marks(text)
فَسَبِّحْ بِحَمْدِ رَبِّكَ وَاسْتَغْفِرْهُ إِنَّهُ كَانَ تَوَّابًا
```

* حذف الزخرفة المضافة إلى الحروف كما في الأسماء المزخرفة

Strip decoration added to Arabic letters (Heh Goal used as a fake tatweel, combining marks, harakat, tatweel).

```python
>>> from pyarabic.normalize import strip_decoration
>>> text = u"الہلہغہة ال͠ع͠رب͠ي͠ة"
>>> strip_decoration(text)
اللغة العربية
```

* حذف الرموز التعبيرية (إيموجي)

Strip emoji, including emoji with a skin tone, joined sequences, flags and keycaps. Text symbols such as © and arrows are removed only when shown as emoji.

```python
>>> from pyarabic.normalize import strip_emoji
>>> text = u"عائلة 👨‍👩‍👧‍👦 ومهندس 👩🏽‍💻"
>>> strip_emoji(text)
عائلة ومهندس
```
* استبدال الروابط والبريد الإلكتروني والإشارات والوسوم

Replace URLs, email addresses, @mentions and #hashtags with a placeholder, as `tokenize()` finds them with `preserve_special_tokens=True`. Each function replaces only its own kind: the `#` of a URL is not a hashtag. The default placeholders, `_URL_`, `_EMAIL_`, `_MENTION_` and `_HASHTAG_`, stay one token in `tokenize()`: a space is added next to a placeholder only where `tokenize()` would otherwise join it to the text around the token, as و in و@علي. Where there is no space within 1,000 characters of a token, only those characters are looked at, and a space may be added where it is not needed, or missed. Nothing else in the text changes. Pass `repl` to use another text, or `repl=""` to remove them: the spaces around them are kept.

```python
>>> from pyarabic.normalize import replace_urls, replace_emails, replace_mentions, replace_hashtags
>>> text = u"راسلوا @سارة و@علي على sara@example.com أو زوروا https://example.com/#top #مصر"
>>> replace_urls(text)
راسلوا @سارة و@علي على sara@example.com أو زوروا _URL_ #مصر
>>> replace_hashtags(replace_mentions(replace_emails(replace_urls(text))))
راسلوا _MENTION_ و _MENTION_ على _EMAIL_ أو زوروا _URL_ _HASHTAG_
>>> replace_urls(text, repl=u"")
راسلوا @سارة و@علي على sara@example.com أو زوروا  #مصر
```
* تحويل علامات الترقيم اللاتينية إلى عربية بعد النص العربي

Replace the Latin marks `,` `;` `?` with the Arabic marks ، ؛ ؟ where they follow Arabic text: where the last letter, digit or symbol before the mark is a letter of the Arabic script. Spaces, other punctuation marks and harakat in between are skipped, so a mark after a closing bracket or quote, as in «نعم», is replaced too, and so is each mark of a run, as in ماذا?! A mark after a Latin letter, a digit or a symbol is kept, so Latin text, numbers (1,000 and ٣,٥) and HTML entities (&amp;) do not change. An Arabic sentence that ends with a Latin word keeps the Latin mark: هل تعرف ChatGPT? does not change. URLs and email addresses, as `tokenize()` finds them with `preserve_special_tokens=True`, are kept as they are, and so is a mark right after one. Nothing else changes: the other marks, the digits and the spaces around the marks are kept. Pass `to="latin"` to replace the Arabic marks ، ؛ ؟ with `,` `;` `?` instead, wherever they are: unlike the default direction, the text around them is not looked at. This is for tools made for Latin punctuation.

```python
>>> from pyarabic.normalize import normalize_punctuation
>>> normalize_punctuation(u"هل قرأت «الأيام», لطه حسين?")
هل قرأت «الأيام»، لطه حسين؟
>>> normalize_punctuation(u"Hello, world? العدد 1,000 والرابط https://x.com/?a=1,2")
Hello, world? العدد 1,000 والرابط https://x.com/?a=1,2
>>> normalize_punctuation(u"هل تعرف ChatGPT?")
هل تعرف ChatGPT?
>>> normalize_punctuation(u"هل قرأت «الأيام»، لطه حسين؟", to="latin")
هل قرأت «الأيام», لطه حسين?
```
 * اختزال التشكيل 
Reduce the Tashkeel, by deleting evident cases.

```python
>>> from pyarabic import araby
>>> word = u"يُتَسََلَّمْنَ"
>>> reduced = araby.reduce_tashkeel(word)
>>> print(reduced.encode('utf8'))
يُتسلّمن
```

*  حذف التطويل أو الشدة

Strip tatweel or Shadda from a text.

```python
>>> from pyarabic.araby import strip_tatweel, strip_shadda
>>> text = u"العـــــربية"
>>> strip_tatweel(text)
العربية
>>> text = u"الشّمسيّة"
>>> strip_shadda(text)
 الشمسية
```

* تقليص الحروف المكررة

Reduce a run of the same Arabic letter to at most `max_repeat` letters (3 by default), as in elongated words and laughter in informal text such as social media. The elongation carries meaning (emphasis, laughter, hesitation), and this removes some of it: use it when matching or counting words matters more.

```python
>>> from pyarabic.normalize import reduce_repeated_letters
>>> reduce_repeated_letters(u"هههههههه")
ههه
>>> reduce_repeated_letters(u"جمييييييل", max_repeat=2)
جمييل
>>> reduce_repeated_letters(u"يَيَيَيَيَ", max_repeat=2)
يَيَ
>>> reduce_repeated_letters(u"مُمٌمًمَمَمٌ")
مُمٌمًمَمَمٌ
```
Only Arabic letters are reduced: tatweel, digits, punctuation, emoji and Latin letters are kept. A letter and its combining marks form one unit. Only consecutive identical units are considered repetitions, so marks are never removed or moved. Units are compared code point by code point, not by how they look: normalize the text first (`unicodedata.normalize("NFC", text)`) if the order of its marks varies. `max_repeat` must be an integer of at least 2, as some words have the same letter twice (الله, الليل, مما).

`reduce_repeated_letters()` keeps tatweel and harakat: `strip_tatweel()` removes tatweel and `strip_tashkeel()` removes harakat. Tatweel and different harakat hide a repeat, so call them first to reduce it:

```python
>>> from pyarabic.normalize import strip_tatweel, strip_tashkeel
>>> reduce_repeated_letters(strip_tatweel(u"جمييــيييل"))
جميييل
>>> reduce_repeated_letters(strip_tashkeel(u"مُمٌمًمَمَمٌ"))
ممم
```

* تنميط الحروف المركبة والهمزة

بعض البرامج تعطي حروف متراكبة، توحيدها يرجعها إلى حروف بسيطة

Normalize Lam Alef ligatures into two letters (LAM and ALEF)
    LAM_ALEF, LAM_ALEF_HAMZA_ABOVE, LAM_ALEF_HAMZA_BELOW, LAM_ALEF_MADDA_ABOVE
```python
>>> from pyarabic.araby import normalize_ligature
>>> text = u"لانها لالء الاسلام"
>>> normalize_ligature(text)
لانها لالء الاسلام
```

 * توحيد الهمزة

توحيد الهمزة إلى همزة إلى السطر، مثل (الءسءلة)
 أو تسهيلها بتحويلها إلى الحرف الذي تكتب عليه، مثل، الاسيلة)

Standardize the Hamzat into one form of hamza, replace Madda by hamza and alef. 

if Method is "tasheel" تسهيل, the Hamza is converted to the near letters, for example, Hamza on Alef is converted to Alef, where Hamza on Yeh is converted to Yeh.

```python
>>> import pyarabic.araby as araby
>>> text1 = u"جاء سؤال الأئمة عن الإسلام آجلا"
>>> araby.normalize_hamza(text1)
'جاء سءال الءءمة عن الءسلام ءءجلا'
>>> araby.normalize_hamza(text1, method="tasheel")
'جاء سوال الايمة عن الاسلام ا
```

* فصل الحركات والحروف

يمكن استخلاص الحروف والحركات في سلسلتين متوازيتين، بحيث يقابل كل حرف حركة محددة، إذا غابت الحركة رمزنا لها بتطويل

separate the letters from the vowels, in arabic word, if a letter hasn't a haraka, the not definited haraka is attributed. return ( letters, vowels)

```python
>>> from pyarabic import araby
>>> araby.separate(text)
(u'\u0627\u0644\u0639\u0631\u0628\u064a\u0629', u'\u064e\u0652\u064e\u064e\u064e\u064e\u064f')
>>> letters, marks =araby.separate(text)
>>> print(letters.encode('utf8'))
العربية
>>> print(marks.encode('utf8'))
>>> for m in marks:
...     print(araby.name(m))
فتحة
سكون
فتحة
فتحة
فتحة
فتحة
ضمة
```
يمكن دمج الحركات والحروف في كلمة واحدة، شرط أن يكون طول السلسلتين متساويا.
ينوب عن غياب الحركة حرف التطويل

joint the letters with the marks the length ot letters and marks must be equal return word

```python
>>> from pyarabic import araby
>>> letters = u"العربية"
>>> marks   = u'\u064e\u0652\u064e\u064e\u064e\u064e\u064f'
>>> word = araby.joint(letters, marks)
>>> print(word.encode('utf8'))
اَلْعَرَبَيَةُ
```

* تهجئة الحركات و الحروف

يمكن تهجئة الحروف لاستخراج الحروف (كما تنطق) مفصولة ب"فاصلة". يمكن استخراج اليونيكود أو النطق العربي للحرف، حسب اختيار المستخدم. يسرد النطق العربي المستخدم في المتغير [NAMES](https://github.com/linuxscout/pyarabic/blob/50c3a3bf0479fb2d9a8189a066044ab074a974b4/pyarabic/araby.py#L205) , و يُستخرج الاسم اليونيكود باستخدام [unicodedata](https://docs.python.org/3.8/library/unicodedata.html#unicodedata.name).

```python
>>> from pyarabic import araby

>>> words_list = araby.spellit('لَاحظ أن المسافة تطبع كمسافة و ليس كلمة "مسافة"، كما تطبع علامات الترقيم.. كما هي!')
>>> print(words_list)
>>> print("-------------------------------")

>>> words_list_unicode = araby.spellit('لَاحظ أن المسافة تطبع كمسافة و ليس كلمة "مسافة"، كما تطبع علامات الترقيم.. كما هي!', lang="unicode")
>>> print(words_list_unicode[:154])  # printed some only. For display purposes.

لام, فتحة, ألف, حاء, ظاء,  , همزة على الألف, نون,  , ألف, لام, ميم, سين, ألف, فاء, تاء مربوطة,  , تاء, طاء, باء, عين,  , كاف, ميم, سين, ألف, فاء, تاء مربوطة,  , واو,  , لام, ياء, سين,  , كاف, لام, ميم, تاء مربوطة,  , ", ميم, سين, ألف, فاء, تاء مربوطة, ", ،,  , كاف, ميم, ألف,  , تاء, طاء, باء, عين,  , عين, لام, ألف, ميم, ألف, تاء,  , ألف, لام, تاء, راء, قاف, ياء, ميم, ., .,  , كاف, ميم, ألف,  , هاء, ياء, !
-------------------------------
ARABIC LETTER LAM, ARABIC FATHA, ARABIC LETTER ALEF, ARABIC LETTER HAH, ARABIC LETTER ZAH, SPACE, ARABIC LETTER ALEF WITH HAMZA ABOVE, ARABIC LETTER NOON,

```


* حساب التماثل

التماثل في الحركات بين كلمتين يون صحيحا 
إذا كان للكلمتين نفس الحروف، ونفس الحركات، ولو كانت الحركات ناقصة 

if the two words has the same letters and the same harakats, this function returns True. The two words can be full vocalized, or partial vocalized

```python
>>> from pyarabic import araby
>>> word1 = u"ضَربٌ"
>>> word2 = u"ضَرْبٌ"
>>> araby.vocalizedlike(word1, word2)
True
```

 * تماثل الوزن
تتماثل كلمة مع وزن إذا كانت الحروف تتطابق مع الوزن  والحركات مع الحركات، يمكن أن يكون التشكيل غير كامل

If the word1 is like a wazn (pattern), the letters must be equal, the wazn has FEH, AIN, LAM letters. this are as generic letters. The two words can be full vocalized, or partial vocalized

```python
>>> from pyarabic import araby
>>> word1 = u"ضارب"
>>> wazn =  u"فَاعِل"
>>> araby.waznlike(word1, wazn)
True
```

 * تتماثل كلمتان في الشدة إذ كانت لهما نفس المكان، والحركات أيضا
وقد يكون التشكيل غير كامل

If the two words has the same letters and the same harakats, this function returns True. The first word is partially vocalized, the second is fully if the partially contains a shadda, it must be at the same place in the fully

```python
>>> from pyarabic import araby
>>> word1 = u"ردّ"
>>> word2=u"ردَّ"
>>> araby.shaddalike(word1, word2)
True
```

 * حساب التماثل في الحركات

نقيس التماثل في الحركات ، بحيث كل اختلاف ننقص 1
فنحصل على عدد سالب حسب عدد مرات الاختلاف

if the two words has the same letters and the same harakats, this function return True. The two words can be full vocalized, or partial vocalized

```python
>>> from pyarabic import araby
>>> word1 = u"ضَربٌ"
>>> word2 = u"ضَرْبٌ"
>>> araby.vocalizedlike(word1, word2)
True
>>> word1 = u"ضَربٌ"
>>> word2 = u"ضَرْبٍ"
>>> araby.vocalized_similarity(word1, word2)
-1
```

*  تفريق النص

يمكن استعمال الدالة tokenize لتفريق النص إلى كلمات

Tokenize text into words.

```python 
>>> from pyarabic import araby
>>> text = u"العربية لغة جميلة."
>>> tokens = araby.tokenize(text)
>>> print(u"\n".join(tokens))
‎العربية
‎لغة
‎جميلة
.

```
You can use it with conditions (restrict Arabic, keep or remove numbers, exclude stop words ...etc).

To remove tashkeel and filter out non-Arabic words:
```python
>>> from pyarabic.araby import tokenize, is_arabicrange, strip_tashkeel
>>> text = u"ِاسمٌ الكلبِ في اللغةِ الإنجليزية Dog واسمُ الحمارِ Donky"
>>> tokenize(text, conditions=is_arabicrange, morphs=strip_tashkeel)
        ['اسم', 'الكلب', 'في', 'اللغة', 'الإنجليزية', 'واسم', 'الحمار']
```
This structure will enable us to create functions on the fly and pass them:       
```python
>>> from pyarabic.araby import tokenize
>>> text = u"طلع البدر علينا من ثنيات الوداع"
>>> tokenize(text, conditions=lambda x: x.startswith(u'ال'))
        ['البدر', 'الوداع']
```
To drop the punctuation tokens, Arabic or Latin, use `is_punctuation()`. A token is punctuation if all its characters are punctuation marks in Unicode, such as ، ؛ ؟ « » … . ! ?; symbols such as $ + = are not:
```python
>>> from pyarabic.araby import tokenize, is_punctuation
>>> text = u"قال: «مرحبا»؟ نعم!! (حقا) ١٢٫٥ ..."
>>> tokenize(text, conditions=lambda token: not is_punctuation(token))
        ['قال', 'مرحبا', 'نعم', 'حقا', '١٢٫٥']
```
It filters whole tokens, and does not remove the marks inside a token. Some marks are part of numbers: ٪ and % are punctuation in Unicode, and tokenize() gives them apart from the number, so the percent sign of ٥٠٪ is dropped too.
URLs, ASCII email addresses, @mentions, #hashtags and numeric expressions are kept as one token each. Trailing punctuation is treated as sentence punctuation. Use `preserve_special_tokens=False` to split them at their punctuation:
```python
>>> from pyarabic.araby import tokenize
>>> text = "زوروا https://example.com/ar وتابعوا @pyarabic و#اللغة_العربية"
>>> tokenize(text)
        ['زوروا', 'https://example.com/ar', 'وتابعوا', '@pyarabic', 'و', '#اللغة_العربية']
>>> tokenize(text, preserve_special_tokens=False)
        ['زوروا', 'https', '://', 'example', '.', 'com', '/', 'ar', 'وتابعوا', '@', 'pyarabic', 'و', '#', 'اللغة_العربية']
>>> tokenize("السعر 12,500.75 ريال أو ١٢٫٥ دينار")
        ['السعر', '12,500.75', 'ريال', 'أو', '١٢٫٥', 'دينار']
>>> tokenize("الموعد 12:30 يوم ١٢/٥/٢٠٢٦")
        ['الموعد', '12:30', 'يوم', '١٢/٥/٢٠٢٦']
```
Numeric expressions are kept as one token when every separator (`.` `,` `:` `/` `٫` `٬`) has a digit on both sides: decimal and grouped numbers, dates, times, fractions, ratios and references such as `2:255`. The digits may be ASCII, Arabic-Indic or Persian. The tokenizer does not interpret what an expression means.
Only ASCII email addresses are recognized: in `علي@x.com`, `@x` is taken as a mention.
A special token is not made of Arabic letters only, so `conditions=is_arabicrange` drops it:
```python
>>> from pyarabic.araby import tokenize, is_arabicrange
>>> tokenize("أحب #مصر و @محمد", conditions=is_arabicrange)
        ['أحب', 'و']
>>> tokenize("أحب #مصر و @محمد", conditions=is_arabicrange, preserve_special_tokens=False)
        ['أحب', 'مصر', 'و', 'محمد']
```
* تفريق النص إلى جمل
Tokenize text into Sentences.

```python 
>>> from pyarabic import araby
>>> text = u"العربية لغة جميلة. والبلاد بعيدة، والشوق زائد"
>>> sentences  = araby.sentence_tokenize(text)
>>> print(sentences)
['العربية لغة جميلة.', 'والبلاد بعيدة،', 'والشوق زائد']

```
* تفريق النص إلى كلمات مع مواضع الكلمات
Tokenize text into tokens with locations
```python
>>> text = "حدثنا ابن أبي عامر، قال: رايت مناما"
>>> tokens = araby.tokenize_with_location(text)
>>> print u"\\n".join(tokens)
 [{'token': 'حدثنا', 'start': 0,  'end': 5},
 {'token': 'ابن',   'start': 6,  'end': 9}, 
 {'token': 'أبي',   'start': 10, 'end': 13}, 
 {'token': 'عامر',  'start': 14, 'end': 18}, 
 {'token': 'قال',   'start': 20, 'end': 23}, 
 {'token': 'رايت',  'start': 25, 'end': 29},
 {'token': 'مناما','start': 30, 'end': 35}
 ]
```
URLs, ASCII email addresses, @mentions, #hashtags and numeric expressions are kept as one token each here too:
```python
>>> araby.tokenize_with_location("راسلونا info@example.com")
[{'token': 'راسلونا', 'start': 0, 'end': 7}, {'token': 'info@example.com', 'start': 8, 'end': 24}]
```
#### وظائف الحروف
دوال الحروف وهي تعيد صواب إذا انتمى الحرف إلى المجموعة المطلوبة

وصف الدالة  |الدالة
------|------------
إذا كان الحرف المعطى سكونا يرجع صحيح | is_sukun(archar)
إذا كان الحرف المعطى شدة يرجع صحيح | is_shadda(archar)
إذا كان الحرف المعطى تطويلا يرجع صحيح | is_tatweel(archar)
إذا كان الحرف المعطى تنوينا يرجع صحيح | is_tanwin(archar)
إذا كان الحرف المعطى تشكيلا (حركة أو شدة) يرجع صحيح | is_tashkeel(archar)
إذا كان الحرف المعطى حركة يرجع صحيح | is_haraka(archar)
إذا كان الحرف المعطى حركة قصيرة يرجع صحيح | is_shortharaka(archar)
إذا كان الحرف المعطى لام ألف يرجع صحيح | is_ligature(archar)
إذا كان الحرف المعطى همزة يرجع صحيح | is_hamza(archar)
إذا كان الحرف المعطى ألفا يرجع صحيح | is_alef(archar)
إذا كان الحرف المعطى يماثل الياء في رسمه يرجع صحيح | is_yehlike(archar)
إذا كان الحرف المعطى يماثل الواو في رسمه يرجع صحيح | is_wawlike(archar)
إذا كان الحرف المعطى تاء مفتوحة أو مربوطة يرجع صحيح | is_teh(archar)
إذا كان الحرف المعطى حرفا صغيرا يرجع صحيح | is_small(archar)
إذا كان الحرف المعطى حرف علة يرجع صحيح | is_weak(archar)
إذا كان الحرف المعطى حرفا قمريا يرجع صحيح | is_moon(archar)
إذا كان الحرف المعطى حرفا شمسيا يرجع صحيح | is_sun(archar)
إذا كان الحرف أو النص المعطى علامات ترقيم فقط يرجع صحيح | is_punctuation(text)

##### مثال

في نطق الأسماء يتحوّل الحرف الشمسي بعد ال التعريف إلى حرف مشدد أي أنّ "الشمس" تنطق "أششمس"، 

```python
#!/usr/bin/python
# -*- coding=utf-8 -*-
import pyarabic.araby as araby
words=[u'الشمس', u'القمر', u'الرجل', u'بصل', u'البصل']
for word in words:
    if word.startswith(araby.ALEF+araby.LAM) and araby.isSun(word[2]):
        word=u''.join([araby.ALEF+word[2],word[2:]]);
    print(word.encode('utf8');)
```
في المثال، نعطي عددا من الكلمات لكتابة نطقها، بتحويل الحرف الشمسي بعد ال التعريف إلى حرف مكرر والنتيجة تكون 
```
اششمس
القمر
اررجل
بصل
البصل
```

# وظائف الأعداد والأرقام
## number.py

توفر هذه المكتبة وظائف مثل : 

 * تحويل عدد إلى كلمات
 * البحث عن مواضع العبارات العددية
 * تحويل الكلمات إلى أعداد، 
 * استخلاص العبارات العددية
 * تشكيلها
 * تنميط الأرقام بتنويعاتها المختلفة

* تحويل عدد إلى كلمات
Convert number to words

```python
>>> import pyarabic.number
>>> an = pyarabic.number.ArNumbers()
>>> an.int2str('125')
مئة و خمسة وعشرون

```
* تحويل عدد إلى كلمات مع تحديد الجنس والحالة الإعرابية

Convert a number to words for a feminine counted noun with
`gender=GENDER_FM`, and in the accusative or genitive case with
`inflection=CASE_NSB` or `inflection=CASE_JR`. The default is masculine
and nominative (`GENDER_ML`, `CASE_RF3`). The case can also be given by
its Arabic name: "مرفوع", "منصوب" or "مجرور".

```python
>>> from pyarabic.number import number2text, GENDER_FM, CASE_NSB
>>> number2text(523, gender=GENDER_FM)
خمسمئة وثلاث وعشرون
>>> number2text(22, inflection=CASE_NSB)
اثنين وعشرين
>>> number2text(12, gender=GENDER_FM, inflection="مجرور")
اثنتي عشرة
```

* تشكيل الأعداد المكتوبة بالحروف

Write a number in words with harakat, using the `ArNumbers` class. The
class takes the same gender and case options as `number2text()`.

```python
>>> from pyarabic.number import ArNumbers, GENDER_FM, CASE_NSB
>>> converter = ArNumbers()
>>> converter.enable_vocalization()
>>> converter.int2str("523")
خَمْسُمِئَةٍ وَثَلَاثَةٌ وَعِشْرُونَ
>>> converter = ArNumbers(gender=GENDER_FM, case=CASE_NSB)
>>> converter.enable_vocalization()
>>> converter.int2str("13")
ثَلَاثَ عَشْرَةَ
```

* تحويل عدد إلى كلمات ترتيبية
Convert number to ordinal words

```python
>>> import pyarabic.number
>>> pyarabic.number.number2ordinal(125)
المئة والخامس والعشرون

```

* تحويل عدد إلى كلمات ترتيبية مع تحديد الجنس والحالة الإعرابية

`number2ordinal()` gives the feminine ordinal with `feminin=True`, and
the accusative or genitive case with `case=CASE_NSB` or `case=CASE_JR`.
The `NumberOrdinal` class does the same conversion.

```python
>>> from pyarabic.number import number2ordinal, NumberOrdinal, CASE_JR
>>> number2ordinal(11, feminin=True)
الحادية عشرة
>>> number2ordinal(20, case=CASE_JR)
العشرين
>>> converter = NumberOrdinal()
>>> converter.set_feminine()
>>> converter.number2ordinal(3)
الثالثة
```

* تحويل الكلمات إلى أعداد
Convert arabic text into number, for example convert تسعة وعشرون = >29.

```python
>>> from pyarabic.number import text2number
>>> text2number(u"خمسمئة وثلاث وعشرون")
523
```

* تصحيح العبارات العددية

`autocorrect_number_phrase()` reads the number in a number phrase and
writes it again correctly, for the given gender and case. Give it the
number phrase alone: other words are not kept.

The functions that read numbers in a text are also methods of the
`TextNumber` class: `text2number()`, `extract_number_phrases()`,
`extract_number_context()`, `detect_number_phrases_position()`,
`detect_numbers()` and `pre_tashkeel_number()`.
`autocorrect_number_phrase()` is its `autocorrect()` method.

```python
>>> from pyarabic.number import autocorrect_number_phrase, TextNumber
>>> from pyarabic.number import GENDER_FM, CASE_NSB
>>> autocorrect_number_phrase("ثلاث الاف وخمسمئة وسبع وعشرين")
ثلاثة آلاف وخمسمئة وسبعة وعشرون
>>> autocorrect_number_phrase("اثنا عشر", gender=GENDER_FM, inflection=CASE_NSB)
اثنتي عشرة
>>> tn = TextNumber()
>>> tn.text2number("ثلاثة عشر")
13
>>> tn.autocorrect("ثلاثة عشر", gender=GENDER_FM)
ثلاث عشرة
```

* تشكيل جملة كلمات عددية
Vocalize a number words clause

```python
>>> from pyarabic import araby
>>> from pyarabic.number import vocalize_number
>>> txt = u"خمسمئة وثلاثة وعشرين"
>>> wordlist = araby.tokenize(txt)
>>> vocalized =  vocalize_number(wordlist)
>>> print(u" ".join(vocalized))
خَمْسمِئَة وَثَلاثَة وَعِشْرِينَ
>>>
```

* استخلاص العبارات العددية من جملة

Extract number words in a text.

```python
>>> from pyarabic.number import extract_number_phrases
>>> extract_number_phrases(u"وجدت خمسمئة وثلاثة وعشرين دينارا فاشتريت ثلاثة عشر دفترا")
خمسمئة وثلاثة وعشرين
ثلاثة عشر
```

* استخلاص العبارات العددية مع سياقها

Extract number words in a text with context.

```python
>>> from pyarabic.number import extract_number_context
>>> extract_number_context(u"وجدت خمسمئة وثلاثة وعشرين دينارا فاشتريت ثلاثة عشر دفترا")
‎وجدت، خمسمئة وثلاثة وعشرين، دينارا
‎فاشتريت، ثلاثة عشر ، دفتر
```

* استخلاص مواضع العبارات العددية

Detect number words in a text and return positions of each phrase.

```python
>>> from pyarabic import araby
>>> from pyarabic.number import detect_number_phrases_position
>>> txt = u"وجدت خمسمئة وثلاثة وعشرين دينارا فاشتريت ثلاثة عشر دفترا"
>>> wordlist = araby.tokenize(txt)
>>> positions_phrases =  detect_number_phrases_position(wordlist)
>>> print(positions_phrases)
[(1, 3), (6, 7)]
```

* استخلاص مواضع العبارات العددية باستعمال الوسوم 

 * DO: لاشيء
 * DB: بداية العبارة العددية
 * DI: داخل العبارة العددية

Detect number words in a text and return a taglist as BIO.

```python
>>> from pyarabic import araby
>>> from pyarabic.number import detect_numbers
>>> wordlist = araby.tokenize(u"وجدت خمسمئة وثلاثة وعشرين دينارا فاشتريت ثلاثة عشر دفترا")
>>> detect_numbers(wordlist)
['DO', 'DB', 'DI', 'DI', 'DO', 'DO', 'DB', 'DI', 'DO']
```

* استخلاص العبارات العددية وإرجاع الجمل

Detect number words in a text, return strings.

```python
>>> from pyarabic.number import detect_number_words
>>> detect_number_words(u"وجدت خمسمئة وثلاثة وعشرين دينارا")
خمسمئة وثلاثة وعشرين
```
* تشكيل أولي للعبارات العددية

Vocalized a number clauses in a text.

```python
>>> from pyarabic import araby
>>> from pyarabic.number import pre_tashkeel_number
>>> txt = u"وجدت خمسمئة وثلاثة وعشرين دينارا فاشتريت ثلاثة عشر دفترا"
>>> wordlist = araby.tokenize(txt)
>>> vocalized =  pre_tashkeel_number(wordlist)
>>> print(u" ".join(vocalized))
وجدت خَمْسمِئَة وَثَلاثَة وَعِشْرِينَ دينارا فاشتريت ثَلاثَةَ عَشَرَ دفترا
```
* تحويل عدد مع المعدود

`NumberQuantity` writes a number with its unit (the counted noun), and
makes them agree: the number takes the gender of the unit, and the unit
takes the form the number calls for (dual, plural, or singular in the
accusative or genitive). The case is given as for `number2text()`.

The unit must be one of these units:

| النوع | الوحدات |
|:---|:---|
| الزمن | يوم، ليلة، أسبوع، شهر، سنة، عام |
| الطول | شبر، ذراع، بوصة، ميل، فرسخ، كيلومتر |
| الوزن والحجم | رطل، كيلوغرام، لتر |
| العملات | دينار، درهم، ريال، جنيه، ليرة، دولار، يورو، قرش، فلس، هللة، سنتيم |
| أخرى | درجة، صفحة، نقطة |

```python
>>> from pyarabic.numberquantity import NumberQuantity
>>> from pyarabic.number import CASE_NSB
>>> converter = NumberQuantity()
>>> converter.number2quantity("3", "دينار")
ثلاثة دنانير
>>> converter.number2quantity("3", "ليرة")
ثلاث ليرات
>>> converter.number2quantity("11", "ليرة")
إحدى عشرة ليرة
>>> converter.number2quantity("25", "دينار")
خمسة وعشرون دينارا
>>> converter.number2quantity("2000", "دينار", CASE_NSB)
ألفي دينار
>>> converter.is_available_unit("دينار")
True
```

#### وظائف تنميط الأرقام 
تستعمل في العربية تنويعتين مشرقية ومغربية، وتنويعات أخرى مثل الفارسية والهندية

Normalize digits to and from the following writing systems:
west:    Western Arabic numerals                (0123456789)
east:    Eastern Arabic (Hindu-Arabic) numerals (٠١٢٣٤٥٦٧٨٩)
persian: Persian/Urdu numerals                  (۰۱۲۳۴۵۶۷۸۹) 

if `source = all`, then all digits contained in the text 
will be normalized into `out` writing system.
Otherwise digits written in `source` will be normalized
without affecting the rest of the digits. 

Uniformize Arabic digits
normalize_digits(nd_text, source='all', out='east')
```python 
>>> import pyarabic.trans
>>> text = u'۰۱۲۳۴۵۶۷۸۹ ٠١٢٣٤٥٦٧٨٩ 123456789'
>>> pyarabic.trans.normalize_digits(text, source='all', out='west')
'0123456789 0123456789 123456789'
>>> pyarabic.trans.normalize_digits(text, source='persian', out='west')
'0123456789 ٠١٢٣٤٥٦٧٨٩ 123456789'

```

#### وظائف قلب النصوص
تستعمل لقلب الحروف، بسبب عدم دعم بعض البرامج للغة العربية، مما يدعونا إلى قلب الحروف.

* قلب النص 

Unshape a text

```python 
>>> from pyarabic.unshape import unshaping_text
>>> TEXTS = u'فليتك تحلو والحيـاة مريرة   وليتك ترضى والانـــام غضاب '
>>> print(unshaping_text(TEXTS))
باضغ ماـــنالاو ىضرت كتيلو ةريرم ةاـيحلاو ولحت كتيلف

```
* قلب سطر

Unshape a line

```python
>>> from pyarabic.unshape import unshaping_line
>>> line = u'فليتك تحلو والحيـاة مريرة   وليتك ترضى والانـــام غضاب '
>>> print(unshaping_line(line))
باضغ ماـــنالاو ىضرت كتيلو ةريرم ةاـيحلاو ولحت كتيلف

```
* قلب كلمة

Unshape a word
```python
>>> from pyarabic.unshape import unshaping_word
>>> word = u'العربية'
>>> print(unshaping_word(word))
ةيبرعلا
```
* تحويل أشكال العرض (الحروف المنسوخة من PDF) إلى حروف عادية

Convert glyphs (presentation forms, e.g. text copied from PDF files) into standard letters, keeping the text order
```python
>>> from pyarabic.unshape import glyphs_to_letters
>>> word = u'\ufee3\ufeb4\ufe8e\ufee3\ufecc\ufeec\ufee2'
>>> print(glyphs_to_letters(word))
مسامعهم
```



#### وظائف نقل حرفي
تستعمل في تحويل ترميز النص من العربية يونيكود إلى ترميز Tim buckwalter أو sampa

Transliterate

Unshape a text

```python 
>>> import pyarabic.trans
>>> worda = u"العربية"
>>> wordb=u"Al'rabiya"
>>> pyarabic.trans.convert(worda,'arabic','tim')
u'AlErbyp'
>>> pyarabic.trans.convert(wordb,'tim','arabic')
الءرَبِيَ
```


#### وظائف كشف اللغة
كشف اللغة العربية بواسطة
segment_language
وضع علامات على لغة معينة
delimite_language
```python
>>> import pyarabic.trans
>>> text =u"""السلام عليكم how are you, لم اسمع أخبارك منذ مدة, where are you going"""
>>> pyarabic.trans.segment_language(text)
[(u'arabic', u'السلام عليكم'), (u'latin', u' how are you, '), (u'arabic', u'لم اسمع أخبارك منذ مدة'), (u'latin', u', where are you going')]
>>> pyarabic.trans.delimite_language(text, start='\RL{', end="}")
\RL{السلام عليكم}  how are you,  \RL{لم اسمع أخبارك منذ مدة} , where are you going
>>> pyarabic.trans.delimite_language(text, start="<arabic>", end="</arabic>")
<arabic>السلام عليكم</arabic>  how are you,  <arabic>لم اسمع أخبارك منذ مدة</arabic> , where are you going

>>> pyarabic.trans.delimite_language(text, language="latin")
السلام عليكم < how are you, > لم اسمع أخبارك منذ مدة <, where are you going>

```
#### ترميز التشكيل رقميا 
تفيد هذه الوظيفة في ترميز الحركات من الكلمة بطريقة قابلة للقراءة، في شكل عدد أو سلسلة حروف لاتينية، ويهدف إلى تسهيل حفظها على حدى أو إرسالها.

Encode word marks into decimal or Ascii string to be saved or transmitted.


```python
>>> import pyarabic.trans
>>> word1 = u"هَارِبًا"
>>> pyarabic.trans.encode_tashkeel(word1)
('هاربا', 'a0iA0')
>>> pyarabic.trans.encode_tashkeel(word1, "decimal")
('هاربا', 40610)
>>> letters = u"هاربا" 
>>> encoded_marks = u"a0iA0"
>>> pyarabic.trans.decode_tashkeel(letters, encoded_marks)
'هَارِبًا'
>>> letters = u"هاربا" 
>>> encoded_marks = 40610
>>> pyarabic.trans.decode_tashkeel(letters, encoded_marks, "decimal")
'هَارِبًا'

```
