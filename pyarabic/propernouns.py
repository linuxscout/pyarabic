# -*- coding=utf-8 -*-
#Lexeme Label
"""
Proper Nouns Constants, actually whole list
"""
TEXT = u"""
السيسي nasab
محمد    nom
أبا زبر konia
أبا زبيد    konia
أبا زحارة   konia
أبا زرارة   konia
أبا زرعة    konia
أبا زفر konia
أبا زكريا   konia
أبا زميل    konia
أبا زهرة    konia
أبا زهير    konia
أبا زياد    konia
أبا زيادة   konia
أبا زيد konia
أبا زينب    konia
أبا زينب الحجازى    konia
أبا زينب الحجازي    konia
أبا ساج konia
أبا ساسان   konia
أبا سالم    konia
أبا سبأ konia
أبا سبرة    konia
أبا سحيم    konia
أبا سخيلة   konia
أبا سروعة   konia
أبا سريحة   konia
أبا سريرة   konia
أبا سعاد    konia
أبا سعد konia
أبا سعدة    konia
أبا سعيد    konia
أبا سعيد الخير  konia
أبا سعيد المؤدب konia
أبا سفيان   konia
أبا سكينة   konia
أبا سلام    konia
أبا سلامة   konia
أبا سلمان   konia
أبا سلمان المؤذن    konia
أبا سلمة    konia
أبا سلمى    konia
أبا سلمي    konia
أبا سليم    konia
أبا سليمان  konia
أبا سماك    konia
أبا سمية    konia
أبا سنان    konia
أبا سهل konia
أبا سهلة    konia
أبا سهيل    konia
أبا سورة    konia
أبا سوية    konia
أبا سويد    konia
أبا سويرة   konia
أبا سيارة   konia
أبا سيدان   konia
أبا سيف konia
أبا شاكر    konia
أبا شبرمة   konia
أبا شبل konia
أبا شجاع    konia
أبا شجرة    konia
أبا شرحبيل  konia
أبا شريح    konia
أبا شريك    konia
أبا شعبة    konia
أبا شعيب    konia
أبا شمر konia
أبا شهاب    konia
أبا شهر konia
أبا شهم konia
أبا شهيد    konia
أبا شيبان   konia
أبا شيبة    konia
أبا شيخ konia
أبا صادق    konia
أبا صالح    konia
أبا صخر konia
أبا صخرة    konia
أبا صدقة    konia
أبا صرمة    konia
أبا صعير    konia
أبا صفوان   konia
أبا صيفى    konia
أبا صيفي    konia
أبا ضمرة    konia
أبا طارق    konia
أبا طالب    konia
أبا طالوت   konia
أبا طاهر    konia
أبا طريف    konia
أبا طعمة    konia
أبا طلحة    konia
أبا طوالة   konia
أبا طيبة    konia
أبا ظبيان   konia
أبا ظبية    konia
أبا ظفر konia
أبا ظلال    konia
أبا عائذ    konia
أبا عائذ الله   konia
أبا عائشة   konia
أبا عاتكة   konia
أبا عازب    konia
أبا عاصم    konia
أبا عامر    konia
أبا عباد    konia
أبا عبادة   konia
أبا عبد الجبار  konia
أبا عبد الحمن   konia
أبا عبد الحميد  konia
أبا عبد الدائم  konia
أبا عبد الرحمن  konia
أبا عبد الرحمن ‎    konia
أبا عبد الرحيم  konia
أبا عبد السلام  konia
أبا عبد الصمد   konia
أبا عبد العزيز  konia
أبا عبد القدوس  konia
أبا عبد الكريم  konia
أبا عبد الله    konia
أبا عبد الله الجهنى konia
أبا عبد الله الجهني konia
أبا عبد الله الخياط konia
أبا عبد الله الضرير konia
أبا عبد الله المؤدب المكتب  konia
أبا عبد الله المؤذن konia
أبا عبد الملك   konia
أبا عبد رب  konia
أبا عبد رب العزة    konia
أبا عبد ربه konia
أبا عبدالرحمن   konia
أبا عبدة    konia
أبا عبس konia
أبا عبيد    konia
أبا عبيد الله   konia
أبا عبيدة   konia
أبا عتاب    konia
أبا عتبة    konia
أبا عتيق    konia
أبا عتيك    konia
أبا عثمان   konia
أبا عثيم    konia
أبا عدى konia
أبا عدي konia
أبا عذرة    konia
أبا عرفة    konia
أبا عروبة   konia
أبا عروة    konia
أبا عزة konia
أبا عشانة   konia
أبا عصام    konia
أبا عصمة    konia
أبا عصيدة   konia
أبا عطاء    konia
أبا عطية    konia
أبا عفان    konia
أبا عقال    konia
أبا عقبة    konia
أبا عقرب    konia
أبا عقيل    konia
أبا عكاشة   konia
أبا عكرمة   konia
أبا علقمة   konia
أبا علوان   konia
أبا علويه   konia
أبا علي konia
أبا عمار    konia
أبا عمارة   konia
أبا عمر konia
‏أبا عمران  konia
أبا عمرة    konia
أبا عمرو    konia
أبا عمير    konia
أبا عميرة   konia
أبا عنبة    konia
أبا عنبسة   konia
‏أبا عوانة  konia
أبا عوف konia
أبا عون konia
أبا عياش    konia
أبا عياض    konia
أبا عيسى    konia
أبا عيسي    konia
أبا غالب    konia
أبا غانم    konia
أبا غرارة   konia
أبا غزوان   konia
أبا غسان    konia
أبا غطفان   konia
أبا غطيف    konia
أبا غفار    konia
أبا غلاب    konia
أبا غلباء   konia
أبا غياث    konia
أبا فاختة   konia
أبا فاطمة   konia
أبا فراس    konia
أبا فروة    konia
أبا فروة الأصغر konia
أبا فزارة   konia
أبا فضالة   konia
أبا قابوس   konia
أبا قبيصة   konia
أبا قبيل    konia
أبا قتادة   konia
أبا قتيبة   konia
أبا قتيلة   konia
أبا قدامة   konia
أبا قديد    konia
أبا قرة konia
أبا قرصافة  konia
أبا قريش    konia
أبا قزعة    konia
أبا قضاعة   konia
أبا قطن konia
أبا قلابة   konia
أبا قنان    konia
أبا قيس konia
أبا كامل    konia
أبا كاهل    konia
أبا كباش    konia
أبا كبشة    konia
أبا كبشة البراء konia
أبا كثير    konia
أبا كدينة   konia
أبا كرب konia
أبا كردوس   konia
أبا كرز konia
أبا كريب    konia
أبا كريمة   konia
أبا كعب konia
أبا كلثم    konia
أبا كليب    konia
أبا كنانة   konia
أبا لاس konia
أبا لبابة   konia
أبا لبيد    konia
أبا لقمان   konia
أبا لوط konia
أبا ليث konia
أبا ليلى    konia
أبا ليلي    konia
أبا ماجد    konia
أبا ماجدة   konia
أبا مالك    konia
أبا مجاهد   konia
أبا مجلز    konia
أبا محذورة  konia
أبا محرر    konia
أبا محرز    konia
أبا محصن    konia
أبا محلم    konia
أبا محمد    konia
أبا محمود   konia
أبا محيريز  konia
أبا مخارق   konia
أبا مخاشن   konia
أبا مخلد    konia
أبا مدرك    konia
أبا مدلة    konia
أبا مرازم   konia
أبا مراوح   konia
أبا مرة konia
أبا مرثد    konia
أبا مرحب    konia
أبا مرحوم   konia
أبا مرزوق   konia
أبا مروان   konia
أبا مريم    konia
أبا مزاحم   konia
أبا مزرد    konia
أبا مساحق   konia
أبا مسافر   konia
أبا مسعود   konia
أبا مسقبة   konia
أبا مسكين   konia
أبا مسلم    konia
أبا مسلمة   konia
أبا مسهر    konia
أبا مشجعة   konia
أبا مصبح    konia
أبا مصعب    konia
أبا مصلح    konia
أبا مضر konia
آل أبى بردة kabila
آل أبي بردة kabila
آل أبى بكر  kabila
آل أبي بكر  kabila
آل أبى سفيان    kabila
آل أبي سفيان    kabila
آل الحارث   kabila
آل الحكم    kabila
آل الزبير   kabila
آل العباس   kabila
آل بنى أسد  kabila
آل جرير kabila
آل جعدة kabila
آل حجير kabila
آل حنين kabila
آل رياح kabila
آل زيد  kabila
آل سعيد kabila
آل طلحة kabila
آل عباس kabila
آل عثمان    kabila
آل عقبة kabila
آل عمر  kabila
آل عمرو kabila
آل قارظ kabila
آل قيس  kabila
آل كثير kabila
آل مروان    kabila
آل معاوية   kabila
أهل البصرة  kabila
الأنصار kabila
النضير  kabila
بنو عمرو بن عوف kabila
بني أبي معيط    kabila
بنى أسد kabila
بنى أمية    kabila
بنى الحارث  kabila
بنى الحريش  kabila
بنى الديل   kabila
بنى الصيداء من بنى أسد  kabila
بني النجار  kabila
بنى بكر kabila
بنى تميم    kabila
بنى تيم kabila
بنى تيم الله    kabila
بنى ثعلبة   kabila
بني حارثة   kabila
بنى حمان    kabila
بني حنيفة   kabila
بنى رياح    kabila
بنى زهرة    kabila
بني سالم    kabila
بنى سامة    kabila
بنى سعد kabila
بنى سليم    kabila
الرسول  rasoul
بنى شيبان   kabila
بنى عامر    kabila
بنى عبد الدار   kabila
بنى عبيد الله   kabila
بنى عجل kabila
بنى عدى kabila
بنى عدي kabila
بني عمرو بن عوف kabila
بنى عوذ kabila
بنى غفار    kabila
بنى غنى kabila
بنى غني kabila
بني فراس    kabila
بنى فزارة   kabila
بني فزارة   kabila
بنى قيس kabila
بنى كعب kabila
بنى كعب من خزاعة    kabila
بنى كليب    kabila
بنى كنانة   kabila
بنى ليث kabila
بنى مخزوم   kabila
بنى نوفل    kabila
بنى هاشم    kabila
بنى هلال    kabila
بهراء   kabila
تميم    kabila
ثقيف    kabila
خزاعة   kabila
قريش    kabila
قريظة   kabila
أبا أبا konia
أبا إبراهيم konia
أبا أحمد    konia
أبا إدام    konia
أبا إدريس   konia
أبا أرطاة   konia
أبا أسامة   konia
أبا إسحاق   konia
أبا أسد konia
أبا إسرائيل konia
أبا أسماء   konia
أبا إسماعيل konia
أبا أسيد    konia
أبا أفلح    konia
أبا إلياس   konia
أبا أمامة   konia
أبا أمية    konia
أبا أمية المكى  konia
أبا أمية المكي  konia
أبا أميمة   konia
أبا أمين    konia
أبا أنس konia
أبا أنيس    konia
أبا أنيسة   konia
أبا أويس    konia
أبا إياس    konia
أبا أيمن    konia
أبا أيوب    konia
أبا الأباض  konia
أبا الأبرد  konia
أبا الأحوص  konia
أبا الأخيل  konia
أبا الأزهر  konia
أبا الأسباط konia
أبا الأسد   konia
أبا الأسقع  konia
أبا الأسود  konia
أبا الأشرس  konia
أبا الأشعث  konia
أبا الأشهب  konia
أبا الأصبغ  konia
أبا الأعور  konia
أبا الأعيس  konia
أبا الأغر   konia
أبا البخترى konia
أبا البختري konia
أبا البداح  konia
أبا البزرى  konia
أبا البزري  konia
أبا التجيب  konia
أبا التياح  konia
أبا الثورين konia
أبا الجارود konia
أبا الجارية konia
أبا الجحاف  konia
أبا الجراح  konia
أبا الجزل   konia
أبا الجعد   konia
أبا الجلاس  konia
أبا الجماهر konia
أبا الجنوب  konia
أبا الجنيد  konia
أبا الجهم   konia
أبا الجواب  konia
أبا الجودى  konia
أبا الجودي  konia
أبا الجوزاء konia
أبا الجويرية    konia
أبا الجويرية الصغير konia
أبا الجيش   konia
أبا الحارث  konia
أبا الحباب  konia
أبا الحجاج  konia
أبا الحجر   konia
أبا الحسام  konia
أبا الحسن   konia
أبا الحسناء konia
أبا الحسين  konia
أبا الحصن   konia
أبا الحصين  konia
أبا الحكم   konia
أبا الحمراء konia
أبا الحوارى konia
أبا الحواري konia
أبا الحوراء konia
أبا الحويرث konia
أبا الخصيب  konia
أبا الخطاب  konia
أبا الخليل  konia
أبا الخيار  konia
أبا الخير   konia
أبا الدرداء konia
أبا الدهماء konia
أبا الذيال  konia
أبا الربيع  konia
أبا الرحال  konia
أبا الرشيد  konia
أبا الرقاد  konia
أبا الرواع  konia
أبا الريان  konia
أبا الزاهرية    konia
أبا الزبير  konia
أبا الزرقاء konia
أبا الزعراء konia
أبا الزناد  konia
أبا الزنباع konia
أبا السائب  konia
أبا السباق  konia
أبا السرى   konia
أبا السري   konia
أبا السفاح  konia
أبا السفر   konia
أبا السقر   konia
أبا السكن   konia
أبا السكين  konia
أبا السلم   konia
أبا السليل  konia
أبا السمح   konia
أبا السمط   konia
أبا السنابل konia
أبا السوار  konia
أبا السوداء konia
أبا الشعثاء konia
أبا الشمال  konia
أبا الشموس  konia
أبا الصامت  konia
أبا الصباح  konia
أبا الصديق  konia
أبا الصعبة  konia
أبا الصفير  konia
أبا الصقر   konia
أبا الصلت   konia
أبا الصهباء konia
أبا الصواب  konia
أبا الضحاك  konia
أبا الضحى   konia
أبا الضحي   konia
أبا الطاهر  konia
أبا الطفيل  konia
أبا الطيب   konia
أبا العالية konia
أبا العباس  konia
أبا العبيد ين   konia
أبا العبيدين    konia
أبا العجفاء konia
أبا العجلان konia
أبا العجماء konia
أبا العدبس  konia
أبا العدبس الأصغر   konia
أبا العدبس الأكبر   konia
أبا العريان konia
أبا العشراء konia
أبا العلاء  konia
أبا العلانية    konia
أبا العلباء konia
أبا العميس  konia
أبا العنبر  konia
أبا العنبس  konia
أبا العوام  konia
أبا الغادية konia
أبا الغاز   konia
أبا الغريف  konia
أبا الغصن   konia
أبا الغوث   konia
أبا الغيث   konia
أبا الفتح   konia
أبا الفرات  konia
أبا الفرات البصرى   konia
أبا الفرات البصري   konia
أبا الفرج   konia
أبا الفرجل  konia
أبا الفضل   konia
‏أبا الفضيل konia
أبا الفيض   konia
أبا القاسم  konia
أبا القلوص  konia
أبا القموص  konia
أبا الكنود  konia
أبا الليث   konia
أبا المؤمر  konia
أبا المؤمن  konia
أبا المبارك konia
أبا المتوكل konia
أبا المثنى  konia
أبا المثني  konia
أبا المحياة konia
أبا المخارق konia
أبا المختار konia
أبا المساور konia
أبا المسور  konia
أبا المسيب  konia
أبا المصفى  konia
أبا المصفي  konia
أبا المضاء  konia
أبا المطرف  konia
أبا المطوس  konia
أبا المطوس هو يزيد  konia
أبا المعافى konia
أبا المعافي konia
أبا المعتمر konia
أبا المعلى  konia
أبا المعلي  konia
أبا المغراء konia
أبا المغلس  konia
أبا المغيرة konia
أبا المفضل  konia
أبا المقدام konia
أبا الملك   konia
أبا المليح  konia
أبا المنازل konia
أبا المنذر  konia
أبا المنقع  konia
أبا المنهال konia
أبا المنيب  konia
أبا المنير  konia
أبا المهاجر konia
أبا المهزم  konia
أبا المهلب  konia
أبا المهنا  konia
أبا المورع  konia
أبا النجاشى konia
أبا النجاشي konia
أبا النجم   konia
أبا النجيب  konia
أبا النضر   konia
أبا النعمان konia
أبا الهذيل  konia
أبا الهياج  konia
أبا الهيثم  konia
أبا الوازع  konia
أبا الوداك  konia
أبا الورد   konia
أبا الورقاء konia
أبا الوزير  konia
أبا الوسيم  konia
أبا الوضىء  konia
أبا الوليد  konia
أبا اليسر   konia
أبا اليسع   konia
أبا اليسير  konia
أبا اليقظان konia
أبا اليمان  konia
أبا اليمن   konia
أبا بجير    konia
أبا بحر konia
أبا بحرية   konia
أبا بدر konia
أبا بدل konia
أبا بردة    konia
أبا برزة    konia
أبا بريد    konia
أبا بسر konia
أبا بسرة    konia
أبا بسطام   konia
أبا بشر konia
أبا بشر ‎   konia
أبا بشير    konia
أبا بصرة    konia
أبا بصير    konia
أبا بكار    konia
أبا بكر konia
أبا بكرة    konia
أبا بكير    konia
أبا بلال    konia
أبا بلج konia
أبا بلج الصغير  konia
أبا بهيسة   konia
أبا تحيى    konia
أبا تحيي    konia
أبا تقى konia
أبا تقي konia
أبا تمام    konia
أبا تميلة   konia
أبا تميم    konia
أبا تميمة   konia
أبا توبة    konia
أبا ثابت    konia
أبا ثابت المدنى konia
أبا ثابت المدني konia
أبا ثرية    konia
أبا ثعلبة   konia
أبا ثفال    konia
أبا ثلجة    konia
أبا ثمامة   konia
أبا ثوبان   konia
أبا ثور konia
أبا جابر    konia
أبا جبر konia
أبا جبير    konia
أبا جبيرة   konia
أبا جحيفة   konia
أبا جرو konia
أبا جرى konia
أبا جري konia
أبا جزء konia
أبا جعفر    konia
أبا جعفر المؤذن konia
أبا جمرة    konia
أبا جمعة    konia
أبا جميع    konia
أبا جميلة   konia
أبا جناب    konia
أبا جنادة   konia
أبا جهضم    konia
أبا جهمة    konia
أبا جهيم    konia
أبا جوين    konia
أبا حاتم    konia
أبا حاجب    konia
أبا حاجر    konia
أبا حارثة   konia
أبا حازم    konia
أبا حاضر    konia
أبا حبة konia
أبا حبيب    konia
أبا حبيبة   konia
أبا حجر konia
أبا حجية    konia
أبا حجير    konia
أبا حدرد    konia
أبا حدير    konia
أبا حذافة   konia
أبا حذيفة   konia
أبا حرب konia
أبا حرة konia
أبا حرمل    konia
أبا حرملة   konia
أبا حريز    konia
أبا حزرة    konia
أبا حسان    konia
أبا حصين    konia
أبا حضير    konia
أبا حفص konia
أبا حفصة    konia
أبا حكيم    konia
أبا حلبس    konia
أبا حليمة   konia
أبا حماد    konia
أبا حمان    konia
أبا حمة konia
أبا حمدان   konia
أبا حمران   konia
أبا حمزة    konia
أبا حميد    konia
أبا حمير    konia
أبا حنظلة   konia
أبا حنيفة   konia
أبا حوالة   konia
أبا حومل    konia
أبا حى  konia
أبا حي  konia
أبا حيان    konia
أبا حية konia
أبا حيوة    konia
أبا حيويل   konia
أبا حيى konia
أبا حيي konia
أبا حيية    konia
أبا خارجة   konia
أبا خازم    konia
أبا خالد    konia
أبا خبيب    konia
أبا خثيمة   konia
أبا خداش    konia
أبا خديج    konia
أبا خراش    konia
أبا خربق    konia
أبا خريم    konia
أبا خزامة   konia
أبا خزيمة   konia
أبا خشينة   konia
أبا خفاف    konia
أبا خلاد    konia
أبا خلدة    konia
أبا خلف konia
أبا خلف الأعمى  konia
أبا خلف الأعمي  konia
أبا خليد    konia
أبا خليفة   konia
أبا خنيس    konia
أبا خيثمة   konia
أبا داود    konia
أبا دثار    konia
أبا دحية    konia
أبا دسمة    konia
أبا دغفل    konia
أبا دلان    konia
أبا دلف konia
أبا دوس konia
أبا ذبيان   konia
أبا ذر  konia
أبا ذراع    konia
أبا ذرامة   konia
أبا رئاب    konia
أبا راشد    konia
أبا رافع    konia
أبا ربعى    konia
أبا ربعي    konia
أبا ربيعة   konia
أبا رجاء    konia
أبا رزيق    konia
أبا رزين    konia
أبا رشدين   konia
أبا رفاعة   konia
أبا رفيع    konia
أبا رقية    konia
أبا رمثة    konia
أبا رملة    konia
أبا رهم konia
أبا رواحة   konia
أبا روح konia
أبا روق konia
أبا رويحة   konia
أبا رويق    konia
أبا رويم    konia
أبا رياح    konia
أبا ريحانة  konia
أبا زائد    konia
أبا زائدة   konia
أبا زايد    konia
أبا مطر konia
أبا مطرف    konia
أبا مطيع    konia
أبا معاذ    konia
أبا معان    konia
أبا معانق   konia
أبا معاوية  konia
أبا معبد    konia
أبا معدان   konia
أبا معشر    konia
‏أبا معفس   konia
أبا معقل    konia
أبا معمر    konia
أبا معن konia
أبا معن محمد    konia
أبا معيد    konia
أبا معيوف   konia
أبا مقاتل   konia
أبا مكرم    konia
أبا مكين    konia
أبا مليكة   konia
أبا منصور   konia
أبا منظور   konia
أبا منين    konia
أبا مهدى    konia
أبا مهدي    konia
أبا مهل konia
أبا مودود   konia
أبا مودود هو بحر    konia
أبا موسى    konia
أبا موسي    konia
أبا موسى هو علي konia
أبا مية konia
أبا ميسرة   konia
أبا ميمون   konia
أبا ميمونة  konia
أبا نافع    konia
أبا نباتة   konia
أبا نجيح    konia
أبا نجيد    konia
‏أبا نحيلة  konia
أبا نخيلة   konia
أبا نذير    konia
أبا نشيط    konia
أبا نصر konia
‏أبا نصير   konia
أبا نصيرة   konia
أبا نضرة    konia
أبا نضلة    konia
أبا نعامة   konia
أبا نعيم    konia
أبا نملة    konia
أبا نهار    konia
أبا نهيك    konia
أبا نوح konia
أبا نوفل    konia
أبا ه   konia
أبا هارون   konia
أبا هاشم    konia
أبا هانىء   konia
أبا هبيرة   konia
أبا هريرة   konia
أبا هشام    konia
أبا هلال    konia
أبا همام    konia
أبا هند konia
أبا هنيد    konia
أبا هنيدة   konia
أبا هود konia
أبا وائل    konia
أبا واثلة   konia
أبا واقد    konia
أبا وجزة    konia
أبا وحشية   konia
أبا وقاص    konia
أبا وكيع    konia
أبا وهب konia
أبا ياسر    konia
أبا يحمد    konia
أبا يحيى    konia
أبا يحيي    konia
أبا يربوع   konia
أبا يزيد    konia
أبا يسار    konia
أبا يعفور   konia
أبا يعقوب   konia
أبا يعلى    konia
أبا يعلي    konia
أبا يعيش    konia
أبا يوسف    konia
أبا يونس    konia
أبو إبراهيم konia
أبو أبى konia
أبو أبي konia
أبو أحمد    konia
أبو إدام    konia
أبو إدريس   konia
أبو أرطاة   konia
أبو أسامة   konia
أبو إسحاق   konia
أبو أسد konia
أبو إسرائيل konia
أبو أسماء   konia
أبو إسماعيل konia
أبو أسيد    konia
أبو أفلح    konia
أبو إلياس   konia
أبو أمامة   konia
أبو أمية    konia
أبو أمية المكى  konia
أبو أمية المكي  konia
أبو أميمة   konia
أبو أمين    konia
أبو أنس konia
أبو أنيس    konia
أبو أنيسة   konia
أبو أويس    konia
أبو إياس    konia
أبو أيمن    konia
أبو أيوب    konia
أبو اسامة   konia
أبو الأبرد  konia
أبو الأبيض  konia
أبو الأحوص  konia
أبو الأخيل  konia
أبو الأزهر  konia
أبو الأسباط konia
أبو الأسد   konia
أبو الأسقع  konia
أبو الأسود  konia
أبو الأشرس  konia
أبو الأشعث  konia
أبو الأشهب  konia
أبو الأصبغ  konia
أبو الأعور  konia
أبو الأعيس  konia
أبو الأغر   konia
أبو البخترى konia
أبو البختري konia
أبو البداح  konia
أبو البزرى  konia
أبو البزري  konia
أبو التجيب  konia
أبو التياح  konia
أبو الثورين konia
أبو الجارود konia
أبو الجارية konia
أبو الجحاف  konia
أبو الجراح  konia
أبو الجزل   konia
أبو الجعد   konia
أبو الجلاس  konia
أبو الجماهر konia
أبو الجنوب  konia
أبو الجنيد  konia
أبو الجهم   konia
أبو الجواب  konia
أبو الجودى  konia
أبو الجودي  konia
أبو الجوزاء konia
أبو الجويرية    konia
أبو الجويرية الصغير konia
أبو الجيش   konia
أبو الحارث  konia
أبو الحباب  konia
أبو الحجاج  konia
أبو الحجر   konia
أبو الحسام  konia
أبو الحسن   konia
أبو الحسناء konia
أبو الحسين  konia
أبو الحصن   konia
أبو الحصين  konia
أبو الحكم   konia
أبو الحمراء konia
أبو الحوارى konia
أبو الحواري konia
أبو الحوراء konia
أبو الحويرث konia
أبو الخصيب  konia
أبو الخطاب  konia
أبو الخليل  konia
أبو الخيار  konia
أبو الخير   konia
أبو الدرداء konia
أبو الدهماء konia
أبو الذيال  konia
أبو الربيع  konia
أبو الرحال  konia
أبو الرشيد  konia
أبو الرقاد  konia
أبو الرواع  konia
أبو الريان  konia
أبو الزاهرية    konia
أبو الزبير  konia
أبو الزرقاء konia
أبو الزعراء konia
أبو الزناد  konia
أبو الزنباع konia
أبو السائب  konia
أبو السباق  konia
أبو السرى   konia
أبو السري   konia
أبو السفاح  konia
أبو السفر   konia
أبو السقر   konia
أبو السكن   konia
أبو السكين  konia
أبو السلم   konia
أبو السليل  konia
أبو السمح   konia
أبو السمط   konia
أبو السنابل konia
أبو السوار  konia
أبو السوداء konia
أبو الشعثاء konia
أبو الشمال  konia
أبو الشموس  konia
أبو الصامت  konia
أبو الصباح  konia
أبو الصديق  konia
أبو الصعبة  konia
أبو الصفير  konia
أبو الصقر   konia
أبو الصلت   konia
أبو الصهباء konia
أبو الصواب  konia
أبو الضحاك  konia
أبو الضحى   konia
أبو الضحي   konia
أبو الطاهر  konia
أبو الطفيل  konia
أبو الطيب   konia
أبو العالية konia
أبو العباس  konia
أبو العبيد ين   konia
أبو العبيدين    konia
أبو العجفاء konia
أبو العجلان konia
أبو العجماء konia
أبو العدبس  konia
أبو العدبس الأصغر   konia
أبو العدبس الأكبر   konia
أبو العريان konia
أبو العشراء konia
أبو العلاء  konia
أبو العلانية    konia
أبو العلباء konia
أبو العميس  konia
أبو العنبر  konia
أبو العنبس  konia
أبو العوام  konia
أبو الغادية konia
أبو الغاز   konia
أبو الغريف  konia
أبو الغصن   konia
أبو الغوث   konia
أبو الغيث   konia
أبو الفتح   konia
أبو الفرات  konia
أبو الفرات البصرى   konia
أبو الفرات البصري   konia
أبو الفرج   konia
أبو الفرجل  konia
أبو الفضل   konia
‏أبو الفضيل konia
أبو الفيض   konia
أبو القاسم  konia
أبو القلوص  konia
أبو القموص  konia
أبو الكنود  konia
أبو الليث   konia
أبو المؤمر  konia
أبو المؤمن  konia
أبو المبارك konia
أبو المتوكل konia
أبو المثنى  konia
أبو المثني  konia
أبو المحياة konia
أبو المخارق konia
أبو المختار konia
أبو المساور konia
أبو المسور  konia
أبو المسيب  konia
أبو المصفى  konia
أبو المصفي  konia
أبو المضاء  konia
أبو المطرف  konia
أبو المطوس  konia
أبو المطوس هو يزيد  konia
أبو المعافى konia
أبو المعافي konia
أبو المعتمر konia
أبو المعلى  konia
أبو المعلي  konia
أبو المغراء konia
أبو المغلس  konia
أبو المغيرة konia
أبو المفضل  konia
أبو المقدام konia
أبو الملك   konia
أبو المليح  konia
أبو المنازل konia
أبو المنذر  konia
أبو المنقع  konia
أبو المنهال konia
أبو المنيب  konia
أبو المنير  konia
أبو المهاجر konia
أبو المهزم  konia
أبو المهلب  konia
أبو المهنا  konia
أبو المورع  konia
أبو النجاشى konia
أبو النجاشي konia
أبو النجم   konia
أبو النجيب  konia
أبو النضر   konia
أبو النعمان konia
أبو الهذيل  konia
أبو الهياج  konia
أبو الهيثم  konia
أبو الوازع  konia
أبو الوداك  konia
أبو الورد   konia
أبو الورقاء konia
أبو الوزير  konia
أبو الوسيم  konia
أبو الوضىء  konia
أبو الوليد  konia
أبو اليسر   konia
أبو اليسع   konia
أبو اليسير  konia
أبو اليقظان konia
أبو اليمان  konia
أبو اليمن   konia
أبو بجير    konia
أبو بحر konia
أبو بحرية   konia
أبو بدر konia
أبو بدل konia
أبو بردة    konia
أبو برزة    konia
أبو بريد    konia
أبو بسر konia
أبو بسرة    konia
أبو بسطام   konia
أبو بشر konia
أبو بشر ‎   konia
أبو بشير    konia
أبو بصرة    konia
أبو بصير    konia
أبو بكار    konia
أبو بكر konia
أبو بكرة    konia
أبو بكير    konia
أبو بلال    konia
أبو بلج konia
أبو بلج الصغير  konia
أبو بهيسة   konia
أبو تحيى    konia
أبو تحيي    konia
أبو تقى konia
أبو تقي konia
أبو تمام    konia
أبو تميلة   konia
أبو تميم    konia
أبو تميمة   konia
أبو توبة    konia
أبو ثابت    konia
أبو ثابت المدنى konia
أبو ثابت المدني konia
أبو ثرية    konia
أبو ثعلبة   konia
أبو ثفال    konia
أبو ثلجة    konia
أبو ثمامة   konia
أبو ثوبان   konia
أبو ثور konia
أبو جابر    konia
أبو جبر konia
أبو جبير    konia
أبو جبيرة   konia
أبو جحيفة   konia
أبو جرو konia
أبو جرى konia
أبو جري konia
أبو جزء konia
أبو جعفر    konia
أبو جعفر المؤذن konia
أبو جمرة    konia
أبو جمعة    konia
أبو جميع    konia
أبو جميلة   konia
أبو جناب    konia
أبو جنادة   konia
أبو جهضم    konia
أبو جهمة    konia
أبو جهيم    konia
أبو جوين    konia
أبو حاتم    konia
أبو حاجب    konia
أبو حاجر    konia
أبو حارثة   konia
أبو حازم    konia
أبو حاضر    konia
أبو حبة konia
أبو حبيب    konia
أبو حبيبة   konia
أبو حجر konia
أبو حجية    konia
أبو حجير    konia
أبو حدرد    konia
أبو حدير    konia
أبو حذافة   konia
أبو حذيفة   konia
أبو حرب konia
أبو حرة konia
أبو حرمل    konia
أبو حرملة   konia
أبو حريز    konia
أبو حزرة    konia
أبو حسان    konia
أبو حصين    konia
أبو حضير    konia
أبو حفص konia
أبو حفصة    konia
أبو حكيم    konia
أبو حلبس    konia
أبو حليمة   konia
أبو حماد    konia
أبو حمان    konia
أبو حمة konia
أبو حمدان   konia
أبو حمران   konia
أبو حمزة    konia
أبو حميد    konia
أبو حمير    konia
أبو حنظلة   konia
أبو حنيفة   konia
أبو حوالة   konia
أبو حومل    konia
أبو حى  konia
أبو حي  konia
أبو حيان    konia
أبو حية konia
أبو حيوة    konia
أبو حيويل   konia
أبو حيى konia
أبو حيي konia
أبو حيية    konia
أبو خارجة   konia
أبو خازم    konia
أبو خالد    konia
أبو خبيب    konia
أبو خثيمة   konia
أبو خداش    konia
أبو خديج    konia
أبو خراش    konia
أبو خربق    konia
أبو خريم    konia
أبو خزامة   konia
أبو خزيمة   konia
أبو خشينة   konia
أبو خفاف    konia
أبو خلاد    konia
أبو خلدة    konia
أبو خلف konia
أبو خلف الأعمى  konia
أبو خلف الأعمي  konia
أبو خليد    konia
أبو خليفة   konia
أبو خنيس    konia
أبو خيثمة   konia
أبو داود    konia
أبو دثار    konia
أبو دحية    konia
أبو دسمة    konia
أبو دغفل    konia
أبو دلان    konia
أبو دلف konia
أبو دوس konia
أبو ذبيان   konia
أبو ذر  konia
أبو ذراع    konia
أبو ذرامة   konia
أبو رئاب    konia
أبو راشد    konia
أبو رافع    konia
أبو ربعى    konia
أبو ربعي    konia
أبو ربيعة   konia
أبو رجاء    konia
أبو رزيق    konia
أبو رزين    konia
أبو رشدين   konia
أبو رفاعة   konia
أبو رفيع    konia
أبو رقية    konia
أبو رمثة    konia
أبو رملة    konia
أبو رهم konia
أبو رواحة   konia
أبو روح konia
أبو روق konia
أبو رويحة   konia
أبو رويق    konia
أبو رويم    konia
أبو رياح    konia
أبو ريحانة  konia
أبو زائد    konia
أبو زائدة   konia
أبو زايد    konia
أبو زبر konia
أبو زبيد    konia
أبو زحارة   konia
أبو زرارة   konia
أبو زرعة    konia
أبو زفر konia
أبو زكريا   konia
أبو زميل    konia
أبو زهرة    konia
أبو زهير    konia
أبو زياد    konia
أبو زيادة   konia
أبو زيد konia
أبو زينب    konia
أبو زينب الحجازى    konia
أبو زينب الحجازي    konia
أبو ساج konia
أبو ساسان   konia
أبو سالم    konia
أبو سبأ konia
أبو سبرة    konia
أبو سحيم    konia
أبو سخيلة   konia
أبو سروعة   konia
أبو سريحة   konia
أبو سريرة   konia
أبو سعاد    konia
أبو سعد konia
أبو سعدة    konia
أبو سعيد    konia
أبو سعيد الخير  konia
أبو سعيد المؤدب konia
أبو سفيان   konia
أبو سكينة   konia
أبو سلام    konia
أبو سلامة   konia
أبو سلمان   konia
أبو سلمان المؤذن    konia
أبو سلمة    konia
أبو سلمى    konia
أبو سلمي    konia
أبو سليم    konia
أبو سليمان  konia
أبو سماك    konia
أبو سمية    konia
أبو سنان    konia
أبو سهل konia
أبو سهلة    konia
أبو سهيل    konia
أبو سورة    konia
أبو سوية    konia
أبو سويد    konia
أبو سويرة   konia
أبو سيارة   konia
أبو سيدان   konia
أبو سيف konia
أبو شاكر    konia
أبو شبرمة   konia
أبو شبل konia
أبو شجاع    konia
أبو شجرة    konia
أبو شرحبيل  konia
أبو شريح    konia
أبو شريك    konia
أبو شعبة    konia
أبو شعيب    konia
أبو شمر konia
أبو شهاب    konia
أبو شهر konia
أبو شهم konia
أبو شهيد    konia
أبو شيبان   konia
أبو شيبة    konia
أبو شيخ konia
أبو صادق    konia
أبو صالح    konia
أبو صخر konia
أبو صخرة    konia
أبو صدقة    konia
أبو صرمة    konia
أبو صعير    konia
أبو صفوان   konia
أبو صيفى    konia
أبو صيفي    konia
أبو ضمرة    konia
أبو طارق    konia
أبو طالب    konia
أبو طالوت   konia
أبو طاهر    konia
أبو طريف    konia
أبو طعمة    konia
أبو طلحة    konia
أبو طوالة   konia
أبو طيبة    konia
أبو ظبيان   konia
أبو ظبية    konia
أبو ظفر konia
أبو ظلال    konia
أبو عائذ    konia
أبو عائذ الله   konia
أبو عائشة   konia
أبو عاتكة   konia
أبو عازب    konia
أبو عاصم    konia
أبو عامر    konia
أبو عباد    konia
أبو عبادة   konia
أبو عبد الجبار  konia
أبو عبد الحمن   konia
أبو عبد الحميد  konia
أبو عبد الدائم  konia
أبو عبد الرحمن  konia
أبو عبد الرحمن ‎    konia
أبو عبد الرحيم  konia
أبو عبد السلام  konia
أبو عبد الصمد   konia
أبو عبد العزيز  konia
أبو عبد القدوس  konia
أبو عبد الكريم  konia
أبو عبد الله    konia
أبو عبد الله الجهنى konia
أبو عبد الله الجهني konia
أبو عبد الله الخياط konia
أبو عبد الله الضرير konia
أبو عبد الله المؤدب المكتب  konia
أبو عبد الله المؤذن konia
أبو عبد الملك   konia
أبو عبد رب  konia
أبو عبد رب العزة    konia
أبو عبد ربه konia
أبو عبدالرحمن   konia
أبو عبدة    konia
أبو عبس konia
أبو عبيد    konia
أبو عبيد الله   konia
أبو عبيدة   konia
أبو عتاب    konia
أبو عتبة    konia
أبو عتيق    konia
أبو عتيك    konia
أبو عثمان   konia
أبو عثيم    konia
أبو عدى konia
أبو عدي konia
أبو عذرة    konia
أبو عرفة    konia
أبو عروبة   konia
أبو عروة    konia
أبو عزة konia
أبو عشانة   konia
أبو عصام    konia
أبو عصمة    konia
أبو عصيدة   konia
أبو عطاء    konia
أبو عطية    konia
أبو عفان    konia
أبو عقال    konia
أبو عقبة    konia
أبو عقرب    konia
أبو عقيل    konia
أبو عكاشة   konia
أبو عكرمة   konia
أبو علقمة   konia
أبو علوان   konia
أبو علويه   konia
أبو علي konia
أبو عمار    konia
أبو عمارة   konia
أبو عمر konia
‏أبو عمران  konia
أبو عمرة    konia
أبو عمرو    konia
أبو عمير    konia
أبو عميرة   konia
أبو عميس    konia
أبو عنبة    konia
أبو عنبسة   konia
أبو عوانة   konia
أبو عوف konia
أبو عون konia
أبو عياش    konia
أبو عياض    konia
أبو عيسى    konia
أبو عيسي    konia
أبو غالب    konia
أبو غانم    konia
أبو غرارة   konia
أبو غزوان   konia
أبو غسان    konia
أبو غطفان   konia
أبو غطيف    konia
أبو غفار    konia
أبو غلاب    konia
أبو غلباء   konia
أبو غياث    konia
أبو فاختة   konia
أبو فاطمة   konia
أبو فراس    konia
أبو فروة    konia
أبو فروة الأصغر konia
أبو فزارة   konia
أبو فضالة   konia
أبو قابوس   konia
أبو قبيصة   konia
أبو قبيل    konia
أبو قتادة   konia
أبو قتيبة   konia
أبو قتيلة   konia
أبو قدامة   konia
أبو قديد    konia
أبو قرة konia
أبو قرصافة  konia
أبو قريش    konia
أبو قزعة    konia
أبو قضاعة   konia
أبو قطن konia
أبو قلابة   konia
أبو قنان    konia
أبو قيس konia
أبو كامل    konia
أبو كاهل    konia
أبو كباش    konia
أبو كبشة    konia
أبو كبشة البراء konia
أبو كثير    konia
أبو كدينة   konia
أبو كرب konia
أبو كردوس   konia
أبو كرز konia
أبو كريب    konia
أبو كريمة   konia
أبو كعب konia
أبو كلثم    konia
أبو كليب    konia
أبو كنانة   konia
أبو لاس konia
أبو لبابة   konia
أبو لبيد    konia
أبو لقمان   konia
أبو لوط konia
أبو ليث konia
أبو ليلى    konia
أبو ليلي    konia
أبو ماجد    konia
أبو ماجدة   konia
أبو مالك    konia
أبو مجاهد   konia
أبو مجلز    konia
أبو محذورة  konia
أبو محرر    konia
أبو محرز    konia
أبو محصن    konia
أبو محلم    konia
أبو محمد    konia
أبو محمود   konia
أبو محيريز  konia
أبو مخارق   konia
أبو مخاشن   konia
أبو مخلد    konia
أبو مدرك    konia
أبو مدلة    konia
أبو مرازم   konia
أبو مراوح   konia
أبو مرة konia
أبو مرثد    konia
أبو مرحب    konia
أبو مرحوم   konia
أبو مرزوق   konia
أبو مروان   konia
أبو مريم    konia
أبو مزاحم   konia
أبو مزرد    konia
أبو مساحق   konia
أبو مسافر   konia
أبو مسعود   konia
أبو مسقبة   konia
أبو مسكين   konia
أبو مسلم    konia
أبو مسلمة   konia
أبو مسهر    konia
أبو مشجعة   konia
أبو مصبح    konia
أبو مصعب    konia
أبو مصلح    konia
أبو مضر konia
أبو مطر konia
أبو مطرف    konia
أبو مطيع    konia
أبو معاذ    konia
أبو معان    konia
أبو معانق   konia
أبو معاوية  konia
أبو معبد    konia
أبو معدان   konia
أبو معشر    konia
أبو معفس    konia
أبو معقل    konia
أبو معمر    konia
أبو معن konia
أبو معن محمد    konia
أبو معيد    konia
أبو معيوف   konia
أبو مقاتل   konia
أبو مكرم    konia
أبو مكين    konia
أبو مليكة   konia
أبو منصور   konia
أبو منظور   konia
أبو منين    konia
أبو مهدى    konia
أبو مهدي    konia
أبو مهر konia
أبو مهل konia
أبو مودود   konia
أبو مودود هو بحر    konia
أبو موسى    konia
أبو موسي    konia
أبو موسى هو علي konia
أبو مية konia
أبو ميسرة   konia
أبو ميمون   konia
أبو ميمونة  konia
أبو نافع    konia
أبو نباتة   konia
أبو نجيح    konia
أبو نجيد    konia
‏أبو نحيلة  konia
أبو نخيلة   konia
أبو نذير    konia
أبو نشيط    konia
أبو نصر konia
‏أبو نصير   konia
أبو نصيرة   konia
أبو نضرة    konia
أبو نضلة    konia
أبو نعامة   konia
أبو نعيم    konia
أبو نملة    konia
أبو نهار    konia
أبو نهيك    konia
أبو نوح konia
أبو نوفل    konia
أبو ه   konia
أبو هارون   konia
أبو هاشم    konia
أبو هانىء   konia
أبو هبيرة   konia
أبو هريرة   konia
أبو هشام    konia
أبو هلال    konia
أبو همام    konia
أبو هند konia
أبو هنيد    konia
أبو هنيدة   konia
أبو هود konia
أبو وائل    konia
أبو واثلة   konia
أبو واقد    konia
أبو وجزة    konia
أبو وحشية   konia
أبو وقاص    konia
أبو وكيع    konia
أبو وهب konia
أبو ياسر    konia
أبو يحمد    konia
أبو يحيى    konia
أبو يحيي    konia
أبو يربوع   konia
أبو يزيد    konia
أبو يسار    konia
أبو يعفور   konia
أبو يعقوب   konia
أبو يعلى    konia
أبو يعلي    konia
أبو يعيش    konia
أبو يوسف    konia
أبو يونس    konia
أبوعبد ربه  konia
أبى إبراهيم konia
أبي إبراهيم konia
أبى أبى konia
أبى أبي konia
أبي أبى konia
أبي أبي konia
أبى أحمد    konia
أبي أحمد    konia
أبى إدام    konia
أبي إدام    konia
أبى إدريس   konia
أبي إدريس   konia
أبى أرطاة   konia
أبي أرطاة   konia
أبى أسامة   konia
أبي أسامة   konia
أبى إسحاق   konia
أبي إسحاق   konia
أبى أسد konia
أبي أسد konia
أبى إسرائيل konia
أبي إسرائيل konia
أبى أسماء   konia
أبي أسماء   konia
أبى إسماعيل konia
أبي إسماعيل konia
أبى أسيد    konia
أبي أسيد    konia
أبى أفلح    konia
أبي أفلح    konia
أبى إلياس   konia
أبي إلياس   konia
أبى أمامة   konia
أبي أمامة   konia
أبى أمية    konia
أبي أمية    konia
أبى أمية المكى  konia
أبى أمية المكي  konia
أبي أمية المكى  konia
أبي أمية المكي  konia
أبى أميمة   konia
أبي أميمة   konia
أبى أمين    konia
أبي أمين    konia
أبى أنس konia
أبي أنس konia
أبى أنيس    konia
أبي أنيس    konia
أبى أنيسة   konia
أبي أنيسة   konia
أبى أويس    konia
أبي أويس    konia
أبى إياس    konia
أبي إياس    konia
أبى أيمن    konia
أبي أيمن    konia
أبى أيوب    konia
أبي أيوب    konia
أبى الأبرد  konia
أبي الأبرد  konia
أبى الأبيض  konia
أبي الأبيض  konia
أبى الأحوص  konia
أبي الأحوص  konia
أبى الأخيل  konia
أبي الأخيل  konia
أبى الأزهر  konia
أبي الأزهر  konia
أبى الأسباط konia
أبي الأسباط konia
أبى الأسد   konia
أبي الأسد   konia
أبى الأسقع  konia
أبي الأسقع  konia
أبى الأسود  konia
أبي الأسود  konia
أبى الأشرس  konia
أبي الأشرس  konia
أبى الأشعث  konia
أبي الأشعث  konia
أبى الأشهب  konia
أبي الأشهب  konia
أبى الأصبغ  konia
أبي الأصبغ  konia
أبى الأعور  konia
أبي الأعور  konia
أبى الأعيس  konia
أبي الأعيس  konia
أبى الأغر   konia
أبي الأغر   konia
أبى البخترى konia
أبى البختري konia
أبي البخترى konia
أبي البختري konia
أبى البداح  konia
أبي البداح  konia
أبى البزرى  konia
أبى البزري  konia
أبي البزرى  konia
أبي البزري  konia
أبى التجيب  konia
أبي التجيب  konia
أبى التياح  konia
أبي التياح  konia
أبى الثورين konia
أبي الثورين konia
أبى الجارود konia
أبي الجارود konia
أبى الجارية konia
أبي الجارية konia
أبى الجحاف  konia
أبي الجحاف  konia
أبى الجراح  konia
أبي الجراح  konia
أبى الجزل   konia
أبي الجزل   konia
أبى الجعد   konia
أبي الجعد   konia
أبى الجلاس  konia
أبي الجلاس  konia
أبى الجماهر konia
أبي الجماهر konia
أبى الجنوب  konia
أبي الجنوب  konia
أبى الجنيد  konia
أبي الجنيد  konia
أبى الجهم   konia
أبي الجهم   konia
أبى الجواب  konia
أبي الجواب  konia
أبى الجودى  konia
أبى الجودي  konia
أبي الجودى  konia
أبي الجودي  konia
أبى الجوزاء konia
أبي الجوزاء konia
أبي الجون   konia
أبى الجويرية    konia
أبي الجويرية    konia
أبى الجويرية الصغير konia
أبي الجويرية الصغير konia
أبى الجيش   konia
أبي الجيش   konia
أبى الحارث  konia
أبي الحارث  konia
أبى الحباب  konia
أبي الحباب  konia
أبى الحجاج  konia
أبي الحجاج  konia
أبى الحجر   konia
أبي الحجر   konia
أبى الحسام  konia
أبي الحسام  konia
أبى الحسن   konia
أبي الحسن   konia
أبى الحسناء konia
أبي الحسناء konia
أبى الحسين  konia
أبي الحسين  konia
أبى الحصن   konia
أبي الحصن   konia
أبى الحصين  konia
أبي الحصين  konia
أبى الحكم   konia
أبي الحكم   konia
أبى الحمراء konia
أبي الحمراء konia
أبى الحوارى konia
أبى الحواري konia
أبي الحوارى konia
أبي الحواري konia
أبى الحوراء konia
أبي الحوراء konia
أبي الحوص   konia
أبى الحويرث konia
أبي الحويرث konia
أبى الخصيب  konia
أبي الخصيب  konia
أبى الخطاب  konia
أبي الخطاب  konia
أبى الخليل  konia
أبي الخليل  konia
أبى الخيار  konia
أبي الخيار  konia
أبى الخير   konia
أبي الخير   konia
أبى الدرداء konia
أبي الدرداء konia
أبى الدهماء konia
أبي الدهماء konia
أبى الذيال  konia
أبي الذيال  konia
أبى الربيع  konia
أبي الربيع  konia
أبي الرجال  konia
أبى الرحال  konia
أبي الرحال  konia
أبى الرشيد  konia
أبي الرشيد  konia
أبى الرقاد  konia
أبي الرقاد  konia
أبى الرواع  konia
أبي الرواع  konia
أبى الريان  konia
أبي الريان  konia
أبى الزاهرية    konia
أبي الزاهرية    konia
أبى الزبير  konia
أبي الزبير  konia
أبى الزرقاء konia
أبي الزرقاء konia
أبى الزعراء konia
أبي الزعراء konia
أبى الزناد  konia
أبي الزناد  konia
أبى الزنباع konia
أبي الزنباع konia
أبى السائب  konia
أبي السائب  konia
أبى السباق  konia
أبي السباق  konia
أبى السرى   konia
أبى السري   konia
أبي السرى   konia
أبي السري   konia
أبى السفاح  konia
أبي السفاح  konia
أبى السفر   konia
أبي السفر   konia
أبى السقر   konia
أبي السقر   konia
أبى السكن   konia
أبي السكن   konia
أبى السكين  konia
أبي السكين  konia
أبى السلم   konia
أبي السلم   konia
أبى السليل  konia
أبي السليل  konia
أبى السمح   konia
أبي السمح   konia
أبى السمط   konia
أبي السمط   konia
أبى السنابل konia
أبي السنابل konia
أبى السوار  konia
أبي السوار  konia
أبى السوداء konia
أبي السوداء konia
أبى الشعثاء konia
أبي الشعثاء konia
أبى الشمال  konia
أبي الشمال  konia
أبى الشموس  konia
أبي الشموس  konia
أبى الصامت  konia
أبي الصامت  konia
أبى الصباح  konia
أبي الصباح  konia
أبى الصديق  konia
أبي الصديق  konia
أبى الصعبة  konia
أبي الصعبة  konia
أبى الصفير  konia
أبي الصفير  konia
أبى الصقر   konia
أبي الصقر   konia
أبى الصلت   konia
أبي الصلت   konia
أبى الصهباء konia
أبي الصهباء konia
أبى الصواب  konia
أبي الصواب  konia
أبى الضحاك  konia
أبي الضحاك  konia
أبى الضحى   konia
أبى الضحي   konia
أبي الضحى   konia
أبي الضحي   konia
أبى الطاهر  konia
أبي الطاهر  konia
أبى الطفيل  konia
أبي الطفيل  konia
أبى الطيب   konia
أبي الطيب   konia
أبي العاتكة konia
أبي العاص   konia
أبى العالية konia
أبي العالية konia
أبى العباس  konia
أبي العباس  konia
أبى العبيد ين   konia
أبي العبيد ين   konia
أبى العبيدين    konia
أبي العبيدين    konia
أبى العجفاء konia
أبي العجفاء konia
أبى العجلان konia
أبي العجلان konia
أبى العجماء konia
أبي العجماء konia
أبى العدبس  konia
أبي العدبس  konia
أبى العدبس الأصغر   konia
أبي العدبس الأصغر   konia
أبى العدبس الأكبر   konia
أبي العدبس الأكبر   konia
أبى العريان konia
أبي العريان konia
أبى العشراء konia
أبي العشراء konia
أبى العلاء  konia
أبي العلاء  konia
أبى العلانية    konia
أبي العلانية    konia
أبى العلباء konia
أبي العلباء konia
أبى العميس  konia
أبي العميس  konia
أبى العنبر  konia
أبي العنبر  konia
أبى العنبس  konia
أبي العنبس  konia
أبى العوام  konia
أبي العوام  konia
أبى الغادية konia
أبي الغادية konia
أبى الغاز   konia
أبي الغاز   konia
أبى الغريف  konia
أبي الغريف  konia
أبى الغصن   konia
أبي الغصن   konia
أبى الغوث   konia
أبي الغوث   konia
أبى الغيث   konia
أبي الغيث   konia
أبى الفتح   konia
أبي الفتح   konia
أبى الفرات  konia
أبي الفرات  konia
أبى الفرات البصرى   konia
أبى الفرات البصري   konia
أبي الفرات البصرى   konia
أبي الفرات البصري   konia
أبى الفرج   konia
أبي الفرج   konia
أبى الفرجل  konia
أبي الفرجل  konia
أبى الفضل   konia
أبي الفضل   konia
أبى الفضيل  konia
أبي الفضيل  konia
أبى الفيض   konia
أبي الفيض   konia
أبى القاسم  konia
أبي القاسم  konia
أبى القلوص  konia
أبي القلوص  konia
أبى القموص  konia
أبي القموص  konia
أبى الكنود  konia
أبي الكنود  konia
أبى الليث   konia
أبي الليث   konia
أبى المؤمر  konia
أبي المؤمر  konia
أبى المؤمن  konia
أبي المؤمن  konia
أبى المبارك konia
أبي المبارك konia
أبى المتوكل konia
أبي المتوكل konia
أبى المثنى  konia
أبى المثني  konia
أبي المثنى  konia
أبي المثني  konia
أبى المحياة konia
أبي المحياة konia
أبى المخارق konia
أبي المخارق konia
أبى المختار konia
أبي المختار konia
أبى المساور konia
أبي المساور konia
أبى المسور  konia
أبي المسور  konia
أبى المسيب  konia
أبي المسيب  konia
أبى المصفى  konia
أبى المصفي  konia
أبي المصفى  konia
أبي المصفي  konia
أبى المضاء  konia
أبي المضاء  konia
أبى المطرف  konia
أبي المطرف  konia
أبى المطوس  konia
أبي المطوس  konia
أبى المطوس هو يزيد  konia
أبي المطوس هو يزيد  konia
أبى المعافى konia
أبى المعافي konia
أبي المعافى konia
أبي المعافي konia
أبى المعتمر konia
أبي المعتمر konia
أبى المعلى  konia
أبى المعلي  konia
أبي المعلى  konia
أبي المعلي  konia
أبى المغراء konia
أبي المغراء konia
أبى المغلس  konia
أبي المغلس  konia
أبى المغيرة konia
أبي المغيرة konia
أبى المفضل  konia
أبي المفضل  konia
أبى المقدام konia
أبي المقدام konia
أبى الملك   konia
أبي الملك   konia
أبى المليح  konia
أبي المليح  konia
أبى المنازل konia
أبي المنازل konia
أبى المنذر  konia
أبي المنذر  konia
أبى المنقع  konia
أبي المنقع  konia
أبى المنهال konia
أبي المنهال konia
أبى المنيب  konia
أبي المنيب  konia
أبى المنير  konia
أبي المنير  konia
أبى المهاجر konia
أبي المهاجر konia
أبى المهزم  konia
أبي المهزم  konia
أبى المهلب  konia
أبي المهلب  konia
أبى المهنا  konia
أبي المهنا  konia
أبى المورع  konia
أبي المورع  konia
أبى النجاشى konia
أبى النجاشي konia
أبي النجاشى konia
أبي النجاشي konia
أبى النجم   konia
أبي النجم   konia
أبى النجيب  konia
أبي النجيب  konia
أبى النضر   konia
أبي النضر   konia
أبى النعمان konia
أبي النعمان konia
أبى الهذيل  konia
أبي الهذيل  konia
أبى الهياج  konia
أبي الهياج  konia
أبى الهيثم  konia
أبي الهيثم  konia
أبى الوازع  konia
أبي الوازع  konia
أبى الوداك  konia
أبي الوداك  konia
أبى الورد   konia
أبي الورد   konia
أبى الورقاء konia
أبي الورقاء konia
أبى الوزير  konia
أبي الوزير  konia
أبى الوسيم  konia
أبي الوسيم  konia
أبى الوضىء  konia
أبي الوضىء  konia
أبى الوليد  konia
أبي الوليد  konia
أبى اليسر   konia
أبي اليسر   konia
أبى اليسع   konia
أبي اليسع   konia
أبى اليسير  konia
أبي اليسير  konia
أبى اليقظان konia
أبي اليقظان konia
أبى اليمان  konia
أبي اليمان  konia
أبى اليمن   konia
أبي اليمن   konia
أبى بجير    konia
أبي بجير    konia
أبى بحر konia
أبي بحر konia
أبى بحرية   konia
أبي بحرية   konia
أبى بدر konia
أبي بدر konia
أبى بدل konia
أبي بدل konia
أبى بردة    konia
أبي بردة    konia
أبى برزة    konia
أبي برزة    konia
أبى بريد    konia
أبي بريد    konia
أبى بسر konia
أبي بسر konia
أبى بسرة    konia
أبي بسرة    konia
أبى بسطام   konia
أبي بسطام   konia
أبى بشر konia
أبي بشر konia
أبى بشر ‎   konia
أبي بشر ‎   konia
أبى بشير    konia
أبي بشير    konia
أبى بصرة    konia
أبي بصرة    konia
أبى بصير    konia
أبي بصير    konia
أبى بكار    konia
أبي بكار    konia
أبى بكر konia
أبي بكر konia
أبى بكرة    konia
أبي بكرة    konia
أبى بكير    konia
أبي بكير    konia
أبى بلال    konia
أبي بلال    konia
أبى بلج konia
أبي بلج konia
أبى بلج الصغير  konia
أبي بلج الصغير  konia
أبى بهيسة   konia
أبي بهيسة   konia
أبى تحيى    konia
أبى تحيي    konia
أبي تحيى    konia
أبي تحيي    konia
أبى تقى konia
أبى تقي konia
أبي تقى konia
أبي تقي konia
أبى تمام    konia
أبي تمام    konia
أبى تميلة   konia
أبي تميلة   konia
أبى تميم    konia
أبي تميم    konia
أبى تميمة   konia
أبي تميمة   konia
أبى توبة    konia
أبي توبة    konia
أبى ثابت    konia
أبي ثابت    konia
أبى ثابت المدنى konia
أبى ثابت المدني konia
أبي ثابت المدنى konia
أبي ثابت المدني konia
أبى ثرية    konia
أبي ثرية    konia
أبى ثعلبة   konia
أبي ثعلبة   konia
أبى ثفال    konia
أبي ثفال    konia
أبى ثلجة    konia
أبي ثلجة    konia
أبى ثمامة   konia
أبي ثمامة   konia
أبى ثوبان   konia
أبي ثوبان   konia
أبى ثور konia
أبي ثور konia
أبى جابر    konia
أبي جابر    konia
أبى جبر konia
أبي جبر konia
أبى جبير    konia
أبي جبير    konia
أبى جبيرة   konia
أبي جبيرة   konia
أبى جحيفة   konia
أبي جحيفة   konia
أبى جرو konia
أبي جرو konia
أبى جرى konia
أبى جري konia
أبي جرى konia
أبي جري konia
أبى جزء konia
أبي جزء konia
أبى جعفر    konia
أبي جعفر    konia
أبى جعفر المؤذن konia
أبي جعفر المؤذن konia
أبى جمرة    konia
أبي جمرة    konia
أبى جمعة    konia
أبي جمعة    konia
أبى جميع    konia
أبي جميع    konia
أبى جميلة   konia
أبي جميلة   konia
أبى جناب    konia
أبي جناب    konia
أبى جنادة   konia
أبي جنادة   konia
أبى جهضم    konia
أبي جهضم    konia
أبى جهمة    konia
أبي جهمة    konia
أبى جهيم    konia
أبي جهيم    konia
أبى جوين    konia
أبي جوين    konia
أبى حاتم    konia
أبي حاتم    konia
أبى حاجب    konia
أبي حاجب    konia
أبى حاجر    konia
أبي حاجر    konia
أبى حارثة   konia
أبي حارثة   konia
أبى حازم    konia
أبي حازم    konia
أبى حاضر    konia
أبي حاضر    konia
أبى حبة konia
أبي حبة konia
أبى حبيب    konia
أبي حبيب    konia
أبى حبيبة   konia
أبي حبيبة   konia
أبى حثمة    konia
أبي حثمة    konia
أبى حجر konia
أبي حجر konia
أبى حجية    konia
أبي حجية    konia
أبى حجير    konia
أبي حجير    konia
أبى حدرد    konia
أبي حدرد    konia
أبى حدير    konia
أبي حدير    konia
أبى حذافة   konia
أبي حذافة   konia
أبى حذيفة   konia
أبي حذيفة   konia
أبى حرب konia
أبي حرب konia
أبى حرة konia
أبي حرة konia
أبى حرمل    konia
أبي حرمل    konia
أبى حرملة   konia
أبي حرملة   konia
أبى حريز    konia
أبي حريز    konia
أبى حزرة    konia
أبي حزرة    konia
أبى حسان    konia
أبي حسان    konia
أبي حسين    konia
أبى حصين    konia
أبي حصين    konia
أبى حضير    konia
أبي حضير    konia
أبى حفص konia
أبي حفص konia
أبى حفصة    konia
أبي حفصة    konia
أبى حكيم    konia
أبي حكيم    konia
أبى حلبس    konia
أبي حلبس    konia
أبى حليمة   konia
أبي حليمة   konia
أبى حماد    konia
أبي حماد    konia
أبى حمان    konia
أبي حمان    konia
أبى حمة konia
أبي حمة konia
أبى حمدان   konia
أبي حمدان   konia
أبى حمران   konia
أبي حمران   konia
أبى حمزة    konia
أبي حمزة    konia
أبى حميد    konia
أبي حميد    konia
أبى حمير    konia
أبي حمير    konia
أبى حنظلة   konia
أبي حنظلة   konia
أبى حنيفة   konia
أبي حنيفة   konia
أبى حوالة   konia
أبي حوالة   konia
أبى حومل    konia
أبي حومل    konia
أبى حى  konia
أبى حي  konia
أبي حى  konia
أبي حي  konia
أبى حيان    konia
أبي حيان    konia
أبى حية konia
أبي حية konia
أبى حيوة    konia
أبي حيوة    konia
أبى حيويل   konia
أبي حيويل   konia
أبى حيى konia
أبى حيي konia
أبي حيى konia
أبي حيي konia
أبى حيية    konia
أبي حيية    konia
أبى خارجة   konia
أبي خارجة   konia
أبى خازم    konia
أبي خازم    konia
أبى خالد    konia
أبي خالد    konia
أبى خبيب    konia
أبي خبيب    konia
أبى خثيمة   konia
أبي خثيمة   konia
أبى خداش    konia
أبي خداش    konia
أبى خديج    konia
أبي خديج    konia
أبى خراش    konia
أبي خراش    konia
أبى خربق    konia
أبي خربق    konia
أبى خريم    konia
أبي خريم    konia
أبى خزامة   konia
أبي خزامة   konia
أبى خزيمة   konia
أبي خزيمة   konia
أبى خشينة   konia
أبي خشينة   konia
أبى خفاف    konia
أبي خفاف    konia
أبى خلاد    konia
أبي خلاد    konia
أبى خلدة    konia
أبي خلدة    konia
أبى خلف konia
أبي خلف konia
أبى خلف الأعمى  konia
أبى خلف الأعمي  konia
أبي خلف الأعمى  konia
أبي خلف الأعمي  konia
أبى خليد    konia
أبي خليد    konia
أبى خليفة   konia
أبي خليفة   konia
أبى خنيس    konia
أبي خنيس    konia
أبى خيثمة   konia
أبي خيثمة   konia
أبى داود    konia
أبي داود    konia
أبى دثار    konia
أبي دثار    konia
أبى دحية    konia
أبي دحية    konia
أبى دسمة    konia
أبي دسمة    konia
أبى دغفل    konia
أبي دغفل    konia
أبى دلان    konia
أبي دلان    konia
أبى دلف konia
أبي دلف konia
أبى دوس konia
أبي دوس konia
أبى ذبيان   konia
أبي ذبيان   konia
أبى ذر  konia
أبي ذر  konia
أبى ذراع    konia
أبي ذراع    konia
أبى ذرامة   konia
أبي ذرامة   konia
أبى رئاب    konia
أبي رئاب    konia
أبى راشد    konia
أبي راشد    konia
أبى رافع    konia
أبي رافع    konia
أبي رباح    konia
أبى ربعى    konia
أبى ربعي    konia
أبي ربعى    konia
أبي ربعي    konia
أبى ربيعة   konia
أبي ربيعة   konia
أبى رجاء    konia
أبي رجاء    konia
أبى رزيق    konia
أبي رزيق    konia
أبى رزين    konia
أبي رزين    konia
أبى رشدين   konia
أبي رشدين   konia
أبى رفاعة   konia
أبي رفاعة   konia
أبى رفيع    konia
أبي رفيع    konia
أبى رقية    konia
أبي رقية    konia
أبى رمثة    konia
أبي رمثة    konia
أبى رملة    konia
أبي رملة    konia
أبى رهم konia
أبي رهم konia
أبى رواحة   konia
أبي رواحة   konia
أبي رواد    konia
أبى روح konia
أبي روح konia
أبى روق konia
أبي روق konia
أبى رويحة   konia
أبي رويحة   konia
أبى رويق    konia
أبي رويق    konia
أبى رويم    konia
أبي رويم    konia
أبى رياح    konia
أبي رياح    konia
أبى ريحانة  konia
أبي ريحانة  konia
أبى زائد    konia
أبي زائد    konia
أبى زائدة   konia
أبي زائدة   konia
أبى زايد    konia
أبي زايد    konia
أبى زبر konia
أبي زبر konia
أبى زبيد    konia
أبي زبيد    konia
أبى زحارة   konia
أبي زحارة   konia
أبى زرارة   konia
أبي زرارة   konia
أبى زرعة    konia
أبي زرعة    konia
أبى زفر konia
أبي زفر konia
أبى زكريا   konia
أبي زكريا   konia
أبى زميل    konia
أبي زميل    konia
أبى زهرة    konia
أبي زهرة    konia
أبى زهير    konia
أبي زهير    konia
أبى زياد    konia
أبي زياد    konia
أبى زيادة   konia
أبي زيادة   konia
أبى زيد konia
أبي زيد konia
أبى زينب    konia
أبي زينب    konia
أبى زينب الحجازى    konia
أبى زينب الحجازي    konia
أبي زينب الحجازى    konia
أبي زينب الحجازي    konia
أبى ساج konia
أبي ساج konia
أبى ساسان   konia
أبي ساسان   konia
أبى سالم    konia
أبي سالم    konia
أبى سبأ konia
أبي سبأ konia
أبى سبرة    konia
أبي سبرة    konia
أبى سحيم    konia
أبي سحيم    konia
أبى سخيلة   konia
أبي سخيلة   konia
أبى سروعة   konia
أبي سروعة   konia
أبى سريحة   konia
أبي سريحة   konia
أبى سريرة   konia
أبي سريرة   konia
أبى سعاد    konia
أبي سعاد    konia
أبى سعد konia
أبي سعد konia
أبى سعدة    konia
أبي سعدة    konia
أبى سعيد    konia
أبي سعيد    konia
أبى سعيد الخير  konia
أبي سعيد الخير  konia
أبى سعيد المؤدب konia
أبي سعيد المؤدب konia
أبى سفيان   konia
أبي سفيان   konia
أبى سكينة   konia
أبي سكينة   konia
أبى سلام    konia
أبي سلام    konia
أبى سلامة   konia
أبي سلامة   konia
أبى سلمان   konia
أبي سلمان   konia
أبى سلمان المؤذن    konia
أبي سلمان المؤذن    konia
أبى سلمة    konia
أبي سلمة    konia
أبى سلمى    konia
أبى سلمي    konia
أبي سلمى    konia
أبي سلمي    konia
أبي سليك    konia
أبى سليم    konia
أبي سليم    konia
أبى سليمان  konia
أبي سليمان  konia
أبى سماك    konia
أبي سماك    konia
أبى سمية    konia
أبي سمية    konia
أبى سنان    konia
أبي سنان    konia
أبى سهل konia
أبي سهل konia
أبى سهلة    konia
أبي سهلة    konia
أبى سهيل    konia
أبي سهيل    konia
أبى سورة    konia
أبي سورة    konia
أبى سوية    konia
أبي سوية    konia
أبى سويد    konia
أبي سويد    konia
أبى سويرة   konia
أبي سويرة   konia
أبى سيارة   konia
أبي سيارة   konia
أبى سيدان   konia
أبي سيدان   konia
أبى سيف konia
أبي سيف konia
أبى شاكر    konia
أبي شاكر    konia
أبى شبرمة   konia
أبي شبرمة   konia
أبى شبل konia
أبي شبل konia
أبى شجاع    konia
أبي شجاع    konia
أبى شجرة    konia
أبي شجرة    konia
أبى شرحبيل  konia
أبي شرحبيل  konia
أبى شريح    konia
أبي شريح    konia
أبى شريك    konia
أبي شريك    konia
أبى شعبة    konia
أبي شعبة    konia
أبى شعيب    konia
أبي شعيب    konia
أبى شمر konia
أبي شمر konia
أبى شهاب    konia
أبي شهاب    konia
أبى شهر konia
أبي شهر konia
أبى شهم konia
أبي شهم konia
أبى شهيد    konia
أبي شهيد    konia
أبى شيبان   konia
أبي شيبان   konia
أبى شيبة    konia
أبي شيبة    konia
أبى شيخ konia
أبي شيخ konia
أبى صادق    konia
أبي صادق    konia
أبى صالح    konia
أبي صالح    konia
أبى صخر konia
أبي صخر konia
أبى صخرة    konia
أبي صخرة    konia
أبى صدقة    konia
أبي صدقة    konia
أبى صرمة    konia
أبي صرمة    konia
أبي صعصعة   konia
أبى صعير    konia
أبي صعير    konia
أبى صفوان   konia
أبي صفوان   konia
أبى صيفى    konia
أبى صيفي    konia
أبي صيفى    konia
أبي صيفي    konia
أبى ضمرة    konia
أبي ضمرة    konia
أبى طارق    konia
أبي طارق    konia
أبى طالب    konia
أبي طالب    konia
أبى طالوت   konia
أبي طالوت   konia
أبى طاهر    konia
أبي طاهر    konia
أبى طريف    konia
أبي طريف    konia
أبى طعمة    konia
أبي طعمة    konia
أبى طلحة    konia
أبي طلحة    konia
أبى طوالة   konia
أبي طوالة   konia
أبى طيبة    konia
أبي طيبة    konia
أبى ظبيان   konia
أبي ظبيان   konia
أبى ظبية    konia
أبي ظبية    konia
أبى ظفر konia
أبي ظفر konia
أبى ظلال    konia
أبي ظلال    konia
أبى عائذ    konia
أبي عائذ    konia
أبى عائذ الله   konia
أبي عائذ الله   konia
أبى عائشة   konia
أبي عائشة   konia
أبى عاتكة   konia
أبي عاتكة   konia
أبى عازب    konia
أبي عازب    konia
أبى عاصم    konia
أبي عاصم    konia
أبى عامر    konia
أبي عامر    konia
أبى عباد    konia
أبي عباد    konia
أبى عبادة   konia
أبي عبادة   konia
أبى عبد الجبار  konia
أبي عبد الجبار  konia
أبى عبد الحمن   konia
أبي عبد الحمن   konia
أبى عبد الحميد  konia
أبي عبد الحميد  konia
أبى عبد الدائم  konia
أبي عبد الدائم  konia
أبى عبد الرحمن  konia
أبي عبد الرحمن  konia
أبى عبد الرحمن ‎    konia
أبي عبد الرحمن ‎    konia
أبى عبد الرحيم  konia
أبي عبد الرحيم  konia
أبى عبد السلام  konia
أبي عبد السلام  konia
أبى عبد الصمد   konia
أبي عبد الصمد   konia
أبى عبد العزيز  konia
أبي عبد العزيز  konia
أبى عبد القدوس  konia
أبي عبد القدوس  konia
أبى عبد الكريم  konia
أبي عبد الكريم  konia
أبى عبد الله    konia
أبي عبد الله    konia
أبى عبد الله الجهنى konia
أبى عبد الله الجهني konia
أبي عبد الله الجهنى konia
أبي عبد الله الجهني konia
أبى عبد الله الخياط konia
أبي عبد الله الخياط konia
أبى عبد الله الضرير konia
أبي عبد الله الضرير konia
أبى عبد الله المؤدب المكتب  konia
أبي عبد الله المؤدب المكتب  konia
أبى عبد الله المؤذن konia
أبي عبد الله المؤذن konia
أبى عبد الملك   konia
أبي عبد الملك   konia
أبى عبد رب  konia
أبي عبد رب  konia
أبى عبد رب العزة    konia
أبي عبد رب العزة    konia
أبى عبد ربه konia
أبي عبد ربه konia
أبى عبدالرحمن   konia
أبي عبدالرحمن   konia
أبى عبدة    konia
أبي عبدة    konia
أبى عبس konia
أبي عبس konia
أبى عبيد    konia
أبي عبيد    konia
أبى عبيد الله   konia
أبي عبيد الله   konia
أبى عبيدة   konia
أبي عبيدة   konia
أبى عتاب    konia
أبي عتاب    konia
أبى عتبة    konia
أبي عتبة    konia
أبى عتيق    konia
أبي عتيق    konia
أبى عتيك    konia
أبي عتيك    konia
أبى عثمان   konia
أبي عثمان   konia
أبى عثيم    konia
أبي عثيم    konia
أبى عدى konia
أبى عدي konia
أبي عدى konia
أبي عدي konia
أبى عذرة    konia
أبي عذرة    konia
أبى عرفة    konia
أبي عرفة    konia
أبي عروبة   konia
أبى عروة    konia
أبي عروة    konia
أبى عزة konia
أبي عزة konia
أبى عشانة   konia
أبي عشانة   konia
أبى عصام    konia
أبي عصام    konia
أبى عصمة    konia
أبي عصمة    konia
أبى عصيدة   konia
أبي عصيدة   konia
أبى عطاء    konia
أبي عطاء    konia
أبى عطية    konia
أبي عطية    konia
أبى عفان    konia
أبي عفان    konia
أبى عقال    konia
أبي عقال    konia
أبى عقبة    konia
أبي عقبة    konia
أبى عقرب    konia
أبي عقرب    konia
أبى عقيل    konia
أبي عقيل    konia
أبى عكاشة   konia
أبي عكاشة   konia
أبى عكرمة   konia
أبي عكرمة   konia
أبى علقمة   konia
أبي علقمة   konia
أبى علوان   konia
أبي علوان   konia
أبى علويه   konia
أبي علويه   konia
أبى علي konia
أبي علي konia
أبى عمار    konia
أبي عمار    konia
أبى عمارة   konia
أبي عمارة   konia
أبى عمر konia
أبي عمر konia
أبى عمران   konia
‏أبي عمران  konia
أبى عمرة    konia
أبي عمرة    konia
أبى عمرو    konia
أبي عمرو    konia
أبى عمير    konia
أبي عمير    konia
أبى عميرة   konia
أبي عميرة   konia
أبى عنبة    konia
أبي عنبة    konia
أبى عنبسة   konia
أبي عنبسة   konia
أبي عوان    konia
أبى عوانة   konia
أبي عوانة   konia
أبى عوف konia
أبي عوف konia
أبى عون konia
أبي عون konia
أبى عياش    konia
أبي عياش    konia
أبى عياض    konia
أبي عياض    konia
أبى عيسى    konia
أبى عيسي    konia
أبي عيسى    konia
أبي عيسي    konia
أبى غالب    konia
أبي غالب    konia
أبى غانم    konia
أبي غانم    konia
أبى غرارة   konia
أبي غرارة   konia
أبى غزوان   konia
أبي غزوان   konia
أبى غسان    konia
أبي غسان    konia
أبى غطفان   konia
أبي غطفان   konia
أبى غطيف    konia
أبي غطيف    konia
أبى غفار    konia
أبي غفار    konia
أبى غلاب    konia
أبي غلاب    konia
أبى غلباء   konia
أبي غلباء   konia
أبى غياث    konia
أبي غياث    konia
أبى فاختة   konia
أبي فاختة   konia
أبى فاطمة   konia
أبي فاطمة   konia
أبى فراس    konia
أبي فراس    konia
أبى فروة    konia
أبي فروة    konia
أبى فروة الأصغر konia
أبي فروة الأصغر konia
أبى فزارة   konia
أبي فزارة   konia
أبى فضالة   konia
أبي فضالة   konia
أبى قابوس   konia
أبي قابوس   konia
أبى قبيصة   konia
أبي قبيصة   konia
أبى قبيل    konia
أبي قبيل    konia
أبى قتادة   konia
أبي قتادة   konia
أبى قتيبة   konia
أبي قتيبة   konia
أبى قتيلة   konia
أبي قتيلة   konia
أبي قحافة   konia
أبى قدامة   konia
أبي قدامة   konia
أبى قديد    konia
أبي قديد    konia
أبى قرة konia
أبي قرة konia
أبى قرصافة  konia
أبي قرصافة  konia
أبى قريش    konia
أبي قريش    konia
أبى قزعة    konia
أبي قزعة    konia
أبى قضاعة   konia
أبي قضاعة   konia
أبى قطن konia
أبي قطن konia
أبى قلابة   konia
أبي قلابة   konia
أبى قنان    konia
أبي قنان    konia
أبى قيس konia
أبي قيس konia
أبى كامل    konia
أبي كامل    konia
أبى كاهل    konia
أبي كاهل    konia
أبى كباش    konia
أبي كباش    konia
أبى كبشة    konia
أبي كبشة    konia
أبى كبشة البراء konia
أبي كبشة البراء konia
أبى كثير    konia
أبي كثير    konia
أبى كدينة   konia
أبي كدينة   konia
أبى كرب konia
أبي كرب konia
أبى كردوس   konia
أبي كردوس   konia
أبى كرز konia
أبي كرز konia
أبى كريب    konia
أبي كريب    konia
أبى كريمة   konia
أبي كريمة   konia
أبى كعب konia
أبي كعب konia
أبى كلثم    konia
أبي كلثم    konia
أبى كليب    konia
أبي كليب    konia
أبى كنانة   konia
أبي كنانة   konia
أبى لاس konia
أبي لاس konia
أبى لبابة   konia
أبي لبابة   konia
أبى لبيد    konia
أبي لبيد    konia
أبى لقمان   konia
أبي لقمان   konia
أبى لوط konia
أبي لوط konia
أبى ليث konia
أبي ليث konia
أبى ليلى    konia
أبى ليلي    konia
أبي ليلى    konia
أبي ليلي    konia
أبى ماجد    konia
أبي ماجد    konia
أبى ماجدة   konia
أبي ماجدة   konia
أبى مالك    konia
أبي مالك    konia
أبى مجاهد   konia
أبي مجاهد   konia
أبى مجلز    konia
أبي مجلز    konia
أبى محذورة  konia
أبي محذورة  konia
أبى محرر    konia
أبي محرر    konia
أبى محرز    konia
أبي محرز    konia
أبى محصن    konia
أبي محصن    konia
أبى محلم    konia
أبي محلم    konia
أبى محمد    konia
أبي محمد    konia
أبى محمود   konia
أبي محمود   konia
أبى محيريز  konia
أبي محيريز  konia
أبى مخارق   konia
أبي مخارق   konia
أبى مخاشن   konia
أبي مخاشن   konia
أبى مخلد    konia
أبي مخلد    konia
أبى مدرك    konia
أبي مدرك    konia
أبى مدلة    konia
أبي مدلة    konia
أبى مرازم   konia
أبي مرازم   konia
أبى مراوح   konia
أبي مراوح   konia
أبى مرة konia
أبي مرة konia
أبى مرثد    konia
أبي مرثد    konia
أبى مرحب    konia
أبي مرحب    konia
أبى مرحوم   konia
أبي مرحوم   konia
أبى مرزوق   konia
أبي مرزوق   konia
أبى مروان   konia
أبي مروان   konia
أبى مريم    konia
أبي مريم    konia
أبى مزاحم   konia
أبي مزاحم   konia
أبى مزرد    konia
أبي مزرد    konia
أبى مساحق   konia
أبي مساحق   konia
أبى مسافر   konia
أبي مسافر   konia
أبى مسعود   konia
أبي مسعود   konia
أبى مسقبة   konia
أبي مسقبة   konia
أبى مسكين   konia
أبي مسكين   konia
أبى مسلم    konia
أبي مسلم    konia
أبى مسلمة   konia
أبي مسلمة   konia
أبى مسهر    konia
أبي مسهر    konia
أبى مشجعة   konia
أبي مشجعة   konia
أبى مصبح    konia
أبي مصبح    konia
أبى مصعب    konia
أبي مصعب    konia
أبى مصلح    konia
أبي مصلح    konia
أبى مضر konia
أبي مضر konia
أبى مطر konia
أبي مطر konia
أبى مطرف    konia
أبي مطرف    konia
أبى مطيع    konia
أبي مطيع    konia
أبى معاذ    konia
أبي معاذ    konia
أبى معان    konia
أبي معان    konia
أبى معانق   konia
أبي معانق   konia
أبى معاوية  konia
أبي معاوية  konia
أبى معبد    konia
أبي معبد    konia
أبى معدان   konia
أبي معدان   konia
أبى معشر    konia
أبي معشر    konia
‏أبى معفس   konia
‏أبي معفس   konia
أبى معقل    konia
أبي معقل    konia
أبى معمر    konia
أبي معمر    konia
أبى معن konia
أبي معن konia
أبى معن محمد    konia
أبي معن محمد    konia
أبى معيد    konia
أبي معيد    konia
أبي معيط    konia
أبى معيوف   konia
أبي معيوف   konia
أبى مقاتل   konia
أبي مقاتل   konia
أبى مكرم    konia
أبي مكرم    konia
أبى مكين    konia
أبي مكين    konia
أبى مليكة   konia
أبي مليكة   konia
أبى منصور   konia
أبي منصور   konia
أبى منظور   konia
أبي منظور   konia
أبى منين    konia
أبي منين    konia
أبى مهدى    konia
أبى مهدي    konia
أبي مهدى    konia
أبي مهدي    konia
أبى مهل konia
أبي مهل konia
أبى مودود   konia
أبي مودود   konia
أبى مودود هو بحر    konia
أبي مودود هو بحر    konia
أبى موسى    konia
أبى موسي    konia
أبي موسى    konia
أبي موسي    konia
أبى موسى هو علي konia
أبي موسى هو علي konia
أبى مية konia
أبي مية konia
أبى ميسرة   konia
أبي ميسرة   konia
أبى ميمون   konia
أبي ميمون   konia
أبى ميمونة  konia
أبي ميمونة  konia
أبى نافع    konia
أبي نافع    konia
أبى نباتة   konia
أبي نباتة   konia
أبى نجيح    konia
أبي نجيح    konia
أبى نجيد    konia
أبي نجيد    konia
‏أبى نحيلة  konia
‏أبي نحيلة  konia
أبى نخيلة   konia
أبي نخيلة   konia
أبى نذير    konia
أبي نذير    konia
أبى نشيط    konia
أبي نشيط    konia
أبى نصر konia
أبي نصر konia
‏أبى نصير   konia
‏أبي نصير   konia
أبى نصيرة   konia
أبي نصيرة   konia
أبي نضربة   konia
أبى نضرة    konia
أبي نضرة    konia
أبى نضلة    konia
أبي نضلة    konia
أبى نعامة   konia
أبي نعامة   konia
أبى نعيم    konia
أبي نعيم    konia
أبى نملة    konia
أبي نملة    konia
أبى نهار    konia
أبي نهار    konia
أبى نهيك    konia
أبي نهيك    konia
أبى نوح konia
أبي نوح konia
أبى نوفل    konia
أبي نوفل    konia
أبى ه   konia
أبي ه   konia
أبى هارون   konia
أبي هارون   konia
أبى هاشم    konia
أبي هاشم    konia
أبى هانىء   konia
أبي هانىء   konia
أبى هبيرة   konia
أبي هبيرة   konia
أبى هريرة   konia
أبي هريرة   konia
أبى هشام    konia
أبي هشام    konia
أبى هلال    konia
أبي هلال    konia
أبى همام    konia
أبي همام    konia
أبى هند konia
أبي هند konia
أبى هنيد    konia
أبي هنيد    konia
أبى هنيدة   konia
أبي هنيدة   konia
أبى هود konia
أبي هود konia
أبى وائل    konia
أبي وائل    konia
أبى واثلة   konia
أبي واثلة   konia
أبى واقد    konia
أبي واقد    konia
أبى وجزة    konia
أبي وجزة    konia
أبى وحشية   konia
أبي وحشية   konia
أبى وقاص    konia
أبي وقاص    konia
أبى وكيع    konia
أبي وكيع    konia
أبى وهب konia
أبي وهب konia
أبى ياسر    konia
أبي ياسر    konia
أبى يحمد    konia
أبي يحمد    konia
أبى يحيى    konia
أبى يحيي    konia
أبي يحيى    konia
أبي يحيي    konia
أبى يربوع   konia
أبي يربوع   konia
أبى يزيد    konia
أبي يزيد    konia
أبى يسار    konia
أبي يسار    konia
أبى يعفور   konia
أبي يعفور   konia
أبى يعقوب   konia
أبي يعقوب   konia
أبى يعلى    konia
أبى يعلي    konia
أبي يعلى    konia
أبي يعلي    konia
أبى يعيش    konia
أبي يعيش    konia
أبى يوسف    konia
أبي يوسف    konia
أبى يونس    konia
أبي يونس    konia
أم الدرداء  konia
أم حبيبة    konia
أم سلمة konia
أم سليم konia
أم عبد الملك    konia
أم عطية konia
أم غراب konia
أم فروة konia
أم مكتوم    konia
أم هانئ konia
ابو محمد    konia
الضرير أبو جعفر konia
الضرير أبو محمد konia
الفضيل  konia
عبد الرازق  konia
أبو الأحوص  laqab
أبو الآذان  laqab
أبو البداح  laqab
أبو التياح  laqab
أبو الجماهر laqab
أبو الجوزاء laqab
أبو الرجال  laqab
أبو الزناد  laqab
أبو الشعثاء laqab
أبو المساكين    laqab
أبو المليح  laqab
أبو المنين  laqab
أبو بطن laqab
أبو تراب    laqab
أبو ثور laqab
أبو حرزة    laqab
أبو حزرة    laqab
أبو خديج    laqab
أبو زكار    laqab
أبو زكير    laqab
أبو ساسان   laqab
أبو عصيدة   laqab
أبو عوف laqab
أبو قلابة   laqab
أبو كباش    laqab
أبو كشوثاء  laqab
أبو نشيط    laqab
أبو هريرة   laqab
أبو همام    laqab
آبى اللحم   laqab
أذينة   laqab
أسد السنة   laqab
أشج عبد القيس   laqab
إشكاب   laqab
أشهب    laqab
أشياخ كوثا  laqab
أمين هذه الأمة  laqab
أيسر    laqab
ابن أخى الإمام  laqab
‏ابن خت laqab
ابن راهويه  laqab
ابن سنوطا   laqab
ابن صفيراء  laqab
ابن علية    laqab
الأبح   laqab
الأبرش  laqab
الأثبج  laqab
الأثرم  laqab
الأجلح  laqab
الأحدب  laqab
الأحمر  laqab
الأحنف  laqab
الأحول  laqab
الأزرق  laqab
الأسود  laqab
الأشتر  laqab
الأشج   laqab
الأشدق  laqab
الأشقر  laqab
الأشل   laqab
الأشيب  laqab
الأصفر  laqab
الأصم   laqab
الأعجم  laqab
الأعرج  laqab
الأعرج الأحرد   laqab
الأعسم  laqab
الأعشى  laqab
الأعشي  laqab
الأعلم  laqab
الأعمش  laqab
الأعنق  laqab
الأعور  laqab
الأعين  laqab
الأغر   laqab
الأغطش  laqab
الأفرق  laqab
الأفطس  laqab
الأفوه  laqab
الأقرع  laqab
الأقمر  laqab
الأكبر  laqab
الأكوع  laqab
الأمير  laqab
الاسلمى laqab
الاسلمي laqab
الاعرج  laqab
الاعين  laqab
الاكوع  laqab
الاوزاعى    laqab
الاوزاعي    laqab
الباقر  laqab
البحر   laqab
البراد  laqab
البردى  laqab
البردي  laqab
البرصاء laqab
البطين  laqab
البكاء  laqab
البناي  laqab
البهى   laqab
البهي   laqab
الترك   laqab
التل    laqab
التميمي laqab
التوأم  laqab
الجرادة الصفراء laqab
الجمل   laqab
الجهدمة laqab
الجوبارى    laqab
الجوباري    laqab
الحافظ  laqab
الحافى  laqab
الحافي  laqab
الحذاء  laqab
الحسام  laqab
الحكيم  laqab
الحمال  laqab
الحناط  laqab
الحوت   laqab
الخباط  laqab
الخطاب  laqab
الخياط  laqab
الداناج laqab
الداني  laqab
الدرامي laqab
الدندانى    laqab
الدنداني    laqab
الديباج laqab
الرأى   laqab
الرأي   laqab
الرزقي  laqab
الرشك   laqab
الرضى   laqab
الرضي   laqab
الرقاشي laqab
الرميصاء    laqab
الزاهد  laqab
الزمن   laqab
الزهراء laqab
الساعدي laqab
السراج  laqab
السمين  laqab
الشاعر  laqab
الشاه   laqab
الشهيد  laqab
الصادق  laqab
الصاغاني    laqab
الصدوق  laqab
الصديق  laqab
الصغير  laqab
الصفى   laqab
الصفي   laqab
الصواف  laqab
الصيد   laqab
الصيقل  laqab
الضال   laqab
الضبى   laqab
الضبي   laqab
الضخم   laqab
الضرير  laqab
الطفيل  laqab
الطويل  laqab
الطيب   laqab
العابد  laqab
العجلى  laqab
العجلي  laqab
العرشى  laqab
الغميصاء    laqab
الغميصاء أو الرميصاء    laqab
الغول   laqab
الفأفأ  laqab
الفأفاء laqab
الفاروق laqab
الفرخ   laqab
الفقير  laqab
الفقيه  laqab
القارىء laqab
القاضى  laqab
القاضي  laqab
القباع  laqab
القراد  laqab
القرظ   laqab
القرظ المؤذن    laqab
القرظي  laqab
القس    laqab
القسملى laqab
القسملي laqab
القصير  laqab
القلب   laqab
القوى   laqab
القوي   laqab
الكاظم  laqab
الكوسج  laqab
الماجشون    laqab
المجدر  laqab
المحاربي    laqab
المحرق  laqab
المرمي  laqab
المزلق  laqab
المزي   Laqab
المسبح  laqab
المسندى laqab
المسندي laqab
‏المصبح laqab
المصفي  laqab
المصلوب laqab
المضروب laqab
المطرف  laqab
المعرقب laqab
المفلوج laqab
المقري  laqab
المقعد  laqab
المقفع  laqab
المقوم  laqab
المقومى laqab
المقومي laqab
المهاجر laqab
الناقد  laqab
النبيل  laqab
النفس الزكية    laqab
بانى كعبة الرحمن    laqab
ببة laqab
بحر الجود   laqab
بحشل    laqab
بدعة    laqab
برق laqab
بريه    laqab
بشمين   laqab
بكير    laqab
بن أذينة    laqab
بن زبان laqab
بن غراب laqab
بن مطرف laqab
بنان    laqab
بندار   laqab
بومة    laqab
بياع الأكسية    laqab
تيار الفرات laqab
جبير    laqab
جردقة   laqab
جمعة    laqab
جويبر   laqab
حبويه   laqab
حبى laqab
حبي laqab
حرمى    laqab
حرمي    laqab
حسنويه  laqab
حفيص    laqab
حلق laqab
حلقوم   laqab
حماد    laqab
حمدان   laqab
حمدون   laqab
حمدويه  laqab
حمك laqab
حميد    laqab
حنش laqab
حية الوادى  laqab
حية الوادي  laqab
حيدرة   laqab
حيكان   laqab
حيويه   laqab
خاقان   laqab
خت  laqab
ختن المقرىء laqab
خياط السنة  laqab
دار أم سلمة laqab
دافن    laqab
دجين    laqab
دحروجة الجعل    laqab
دحيم    laqab
دراج    laqab
درة العراق  laqab
دلويه   laqab
ذات النطاقين    laqab
ذو الأذنين  laqab
ذو الجناحين laqab
ذو الجوشن   laqab
ذو الزوائد  laqab
ذو الشهادتين    laqab
ذو العينين  laqab
ذو النورين  laqab
ذو مر   laqab
ذو مصر  laqab
ذى الرمحين  laqab
ذي مخبر laqab
راهب قريش   laqab
رباح    laqab
ربع الإسلام laqab
ربيح    laqab
رخ  laqab
رزق الله    laqab
رزيق    laqab
رسته    laqab
ريحانة البصرة   laqab
ريحانة النبى صلى الله عليه وسلم laqab
ريحانة نيسابور  laqab
زاج laqab
زبان    laqab
زبريق   laqab
زحابا   laqab
زرغنده  laqab
زغبة    laqab
زكار    laqab
زنبقة   laqab
زنبور   laqab
زنيج    laqab
زوج جبرة    laqab
زين العابدين    laqab
سؤر الأسد   laqab
سابق الحبشة laqab
سابق الروم  laqab
سابق العرب  laqab
سابق الفرس  laqab
سبلان   laqab
سجادة   laqab
سحبل    laqab
سرق laqab
سعدان   laqab
سعدويه  laqab
سفينة   laqab
سكرة    laqab
سلام    laqab
سلمويه  laqab
سندل    laqab
سندول   laqab
سندولا  laqab
سندولة  laqab
سنوطا   laqab
سنيد    laqab
سيف الله    laqab
سيمين كوش   laqab
شاباص   laqab
شاذ laqab
شاذان   laqab
شارب الذهب  laqab
شباب    laqab
شداد    laqab
شعبة الصغير laqab
شقران   laqab
شقوصا   laqab
صاحب الأغمية    laqab
صاحب الحرير laqab
صاحب الحلى  laqab
صاحب الحلي  laqab
صاحب الحناء laqab
صاحب الدستوائى  laqab
صاحب الدستوائي  laqab
صاحب الزيادى    laqab
صاحب الزيادي    laqab
صاحب السقاية    laqab
صاحب السلعة laqab
صاحب الطعام laqab
صاحب الطيالسة   laqab
صاحب العباء laqab
صاحب القصب  laqab
صاحب القناديل   laqab
صاحب القوهى laqab
صاحب القوهي laqab
صاحب الكرابيس   laqab
صاحب اللؤلؤ laqab
صاحب المصاحف    laqab
صاحب المصلى laqab
صاحب المصلي laqab
صاحب المقصورة   laqab
صاعقة   laqab
صدرة    laqab
صفيرا   laqab
صميد    laqab
صندل    laqab
صهيب الرومى laqab
صهيب الرومي laqab
طاووس   laqab
طلحة الجود  laqab
طلحة الخير  laqab
طلحة الفياض laqab
طلحة الندى  laqab
طلحة الندي  laqab
ظئر العناق  laqab
ظل الشيطان  laqab
عارم    laqab
عباد رقبة   laqab
عبادل   laqab
عباسويه laqab
عبثر    laqab
عبدان   laqab
عبدة    laqab
عبدوس   laqab
عبدويه  laqab
عبويه   laqab
عبيد    laqab
عتريس   laqab
عتيق    laqab
عصا ابن إدريس   laqab
عصفور الجنة laqab
عصيدة   laqab
عكة العسل   laqab
علان    laqab
علي laqab
عليلة   laqab
عنبر    laqab
عويمر   laqab
غراب    laqab
غريق الجحفة laqab
غنجار   laqab
غندر    laqab
فريخ    laqab
فليت    laqab
فليح    laqab
فهير    laqab
قاضى الجن   laqab
قاضى المصرين    laqab
قراد    laqab
قرة laqab
قريب    laqab
قصى laqab
قصي laqab
قيصر    laqab
كاتب العمرى laqab
كاتب العمري laqab
كاتب المغيرة    laqab
كاتب الواقدى    laqab
كاتب الواقدي    laqab
كاو laqab
كراع    laqab
كردوس   laqab
كزمان   laqab
كشاكش   laqab
كعبان   laqab
كميل    laqab
كيلجة   laqab
لؤلؤ    laqab
لزم laqab
لزيم    laqab
لوين    laqab
مؤذن رسول الله صلى الله عليه وسلم   laqab
محبوب   laqab
مردويه  laqab
مستقيم  laqab
مسدد    laqab
مشفر    laqab
مشكدانة laqab
مطرف    laqab
مغيرة الرأى laqab
مغيرة الرأي laqab
منبوذ   laqab
مندل    laqab
ميمون   laqab
نسيج وحده   laqab
هداب    laqab
هقل laqab
هلب laqab
وحشى    laqab
وحشي    laqab
وقدان   laqab
ولاد    laqab
وهب laqab
وهب الخير   laqab
وهبان   laqab
وهيب    laqab
يؤيؤ    laqab
ياقوتة العلماء  laqab
يتيم زيد    laqab
يتيم عروة   laqab
يزيد الخير  laqab
يوسف هذه الأمة  laqab
أصله كوفي   laqab2
الأحمر  laqab2
الأكبر  laqab2
الإمام  laqab2
الثقيفة laqab2
الجمل   laqab2
الخير   laqab2
السرح   laqab2
السفر   laqab2
الضعيف  laqab2
الطباع  laqab2
العبد   laqab2
الفرج   laqab2
القارئ  laqab2
القداح  laqab2
الكبرى  laqab2
الكبير  laqab2
المؤذن  laqab2
المبارك laqab2
اليمنى  laqab2
بدل laqab2
تمام    laqab2
ثابت    laqab2
جميع    laqab2
حميد    laqab2
خلف laqab2
خير laqab2
زيادة   laqab2
سلم laqab2
صالح    laqab2
صبح laqab2
صلح laqab2
عباد    laqab2
عبد laqab2
فارس    laqab2
فلان    laqab2
قريب    laqab2
كبير    laqab2
كثير    laqab2
لمقرئ   laqab2
مؤذن ل  laqab2
مؤذن مسجد الأكبر    laqab2
مؤذن مسجد العريان   laqab2
محبب    laqab2
محفوظ   laqab2
مرة laqab2
نسى laqab2
نسي laqab2
هدية    laqab2
مولاة   Mawla
مولاة لهم   Mawla
مولاهم  Mawla
مولى    Mawla
مولي    Mawla
مولى لهم    Mawla
أهل الشام   nasab
أهل المدينة من الأنصار  nasab
االضبى  nasab
االضبي  nasab
ابن الأصبهانى   nasab
ابن الأصبهاني   nasab
ابن البرقى  nasab
ابن البرقي  nasab
ابن البيلمانى   nasab
ابن البيلماني   nasab
ابن الثلجى  nasab
ابن الثلجي  nasab
ابن الديلمى nasab
ابن الديلمي nasab
ابن الرومى  nasab
ابن الرومي  nasab
ابن السندى  nasab
ابن السندي  nasab
ابن العجمى  nasab
ابن العجمي  nasab
ابن الواسطى nasab
ابن الواسطي nasab
الأبار  nasab
الأبلى  nasab
الأبلي  nasab
الأبناوى    nasab
الأبناوي    nasab
الأبيوردى   nasab
الأبيوردي   nasab
الأثرم  nasab
الأجروى nasab
الأجروي nasab
الأحدب  nasab
الأحدبى nasab
الأحدبي nasab
الأحرد  nasab
الأحروجى    nasab
الأحروجي    nasab
الأحلافى    nasab
الأحلافي    nasab
الأحمرى nasab
الأحمري nasab
الأحمسى nasab
الأحمسي nasab
الأحمسية    nasab
الأحنفى nasab
الأحنفي nasab
الأحول  nasab
الأخبارى    nasab
الأخباري    nasab
الأخنسى nasab
الأخنسي nasab
الآدم   nasab
الأدمى  nasab
الأدمي  nasab
الأديب  nasab
الأذرمى nasab
الأذرمي nasab
الأذنى  nasab
الأذني  nasab
الأرحبى nasab
الأرحبي nasab
الأردنى nasab
الأردني nasab
الأرزى  nasab
الأرزي  nasab
الأرسوفى    nasab
الأرسوفي    nasab
الأرطبانى   nasab
الأرطباني   nasab
الأزدى  nasab
الأزدي  nasab
الأزدية nasab
الأزرق  nasab
الأزرقى nasab
الأزرقي nasab
الأسباطى    nasab
الأسباطي    nasab
الإستراباذى nasab
الإستراباذي nasab
الأستوائى   nasab
الأستوائي   nasab
الأسدى  nasab
الأسدي  nasab
الأسدى‏العجلى   nasab
الأسدى‏العجلي   nasab
الأسدية nasab
الإسرائيلى  nasab
الإسرائيلي  nasab
الإسرائيلية nasab
الأسفاطى    nasab
الأسفاطي    nasab
الأسفذنى    nasab
الأسفذني    nasab
الإسفرايينى nasab
الإسفراييني nasab
الإسكاف nasab
الإسكافى    nasab
الإسكافي    nasab
الإسكندرانى nasab
الإسكندراني nasab
الأسلمى nasab
الأسلمي nasab
الأسلمية    nasab
الأسلى  nasab
الأسلي  nasab
الأسوارى    nasab
الأسواري    nasab
الأسيدى nasab
الأسيدي nasab
الأشجعى nasab
الأشجعي nasab
الأشجعية    nasab
الأشعثى nasab
الأشعثي nasab
الأشعرى nasab
الأشعري nasab
الأشعرية    nasab
الأشقرى nasab
الأشقري nasab
الأشنانى    nasab
الأشناني    nasab
الأشهلى nasab
الأشهلي nasab
الأشهلية    nasab
الأصبحى nasab
الأصبحي nasab
الأصبهانى   nasab
الأصبهاني   nasab
الأصغر  nasab
الأصل   nasab
الأصم   nasab
الأصمعى nasab
الأصمعي nasab
الأطرابلسى  nasab
الأطرابلسي  nasab
الأعدولى    nasab
الأعدولي    nasab
الأعرابى    nasab
الأعرابي    nasab
الأعرج  nasab
الأعرجى nasab
الأعرجي nasab
الأعشى  nasab
الأعشي  nasab
الأعمى  nasab
الأعمي  nasab
الأعور  nasab
الأفريقى    nasab
الأفريقي    nasab
الإفريقى    nasab
الإفريقي    nasab
الأفزر  nasab
الأفطس  nasab
الأكافى nasab
الأكافي nasab
الأكفانى    nasab
الأكفاني    nasab
الألهانى    nasab
الألهاني    nasab
الأمامى nasab
الأمامي nasab
الأملوكى    nasab
الأملوكي    nasab
الآملى  nasab
الآملي  nasab
الأموى  nasab
الأموي  nasab
الأموية nasab
الأنبارى    nasab
الأنباري    nasab
الأندلسى    nasab
الأندلسي    nasab
الأنصارى    nasab
الأنصاري    nasab
الأنصارية   nasab
الأنطاكى    nasab
الأنطاكي    nasab
الأنعمى nasab
الأنعمي nasab
الأنمارى    nasab
الأنماري    nasab
الأنمارية   nasab
الأنماطى    nasab
الأنماطي    nasab
الأنيسى nasab
الأنيسي nasab
الأهتمى nasab
الأهتمي nasab
الأهوازى    nasab
الأهوازي    nasab
الأوابى nasab
الأوابي nasab
الأودى  nasab
الأودي  nasab
الأوزاعى    nasab
الأوزاعي    nasab
الأوسى  nasab
الأوسي  nasab
الأوسية nasab
الأوصابى    nasab
الأوصابي    nasab
الأوصابية   nasab
الأويسى nasab
الأويسي nasab
الإيادى nasab
الإيادي nasab
الأيامى nasab
الأيامي nasab
الإيامى nasab
الإيامي nasab
الأيلى  nasab
الأيلي  nasab
الانصارى    nasab
البابلتى    nasab
البابلتي    nasab
البابوسى    nasab
البابوسي    nasab
البابونى    nasab
البابوني    nasab
البابى  nasab
البابي  nasab
الباجدائى   nasab
الباجدائي   nasab
البارقى nasab
البارقي nasab
البارودى    nasab
البارودي    nasab
الباكسائى   nasab
الباكسائي   nasab
الباكندى    nasab
الباكندي    nasab
البالسى nasab
البالسي nasab
الباهلى nasab
الباهلي nasab
الباوردى    nasab
الباوردي    nasab
البتلهى nasab
البتلهي nasab
البتى   nasab
البتي   nasab
البجلى  nasab
البجلي  nasab
البحترى nasab
البحتري nasab
البحرانى    nasab
البحراني    nasab
البخارى nasab
البخاري nasab
البخترى nasab
البختري nasab
البدرى  nasab
البدري  nasab
البدوى  nasab
البدوي  nasab
البذشى  nasab
البذشي  nasab
البراء  nasab
البراد  nasab
البربرى nasab
البربري nasab
البرجلانى   nasab
البرجلاني   nasab
البرجمى nasab
البرجمي nasab
البردى  nasab
البردي  nasab
البرزى  nasab
البرزي  nasab
البرسانى    nasab
البرساني    nasab
البرسمى nasab
البرسمي nasab
البرقى  nasab
البرقي  nasab
البركى  nasab
البركي  nasab
البرلسى nasab
البرلسي nasab
البرمكى nasab
البرمكي nasab
البريدى nasab
البريدي nasab
البزار  nasab
البزاز  nasab
البزورى nasab
البزوري nasab
البزيعى nasab
البزيعي nasab
البسرى  nasab
البسري  nasab
البسطامى    nasab
البسطامي    nasab
البصرى  nasab
البصري  nasab
البصرية nasab
البعلبكى    nasab
البعلبكي    nasab
البغدادى    nasab
البغدادي    nasab
البغلانى    nasab
البغلاني    nasab
البغوى  nasab
البغوي  nasab
البقال  nasab
البكاء  nasab
البكائى nasab
البكائي nasab
البكالى nasab
البكالي nasab
البكراوى    nasab
البكراوي    nasab
البكرى  nasab
البكري  nasab
البكرية nasab
البكيلى nasab
البكيلي nasab
البلاطى nasab
البلاطي nasab
البلخى  nasab
البلخي  nasab
البلدى  nasab
البلدي  nasab
البلقاوى    nasab
البلقاوي    nasab
البلوى  nasab
البلوي  nasab
البناء  nasab
البنانى nasab
البناني nasab
البهدلى nasab
البهدلي nasab
البهرانى    nasab
البهراني    nasab
البهزى  nasab
البهزي  nasab
البهزية nasab
البورانى    nasab
البوراني    nasab
البوشنجى    nasab
البوشنجي    nasab
البويطى nasab
البويطي nasab
البياضى nasab
البياضي nasab
البيروتى    nasab
البيروتي    nasab
البيكندى    nasab
البيكندي    nasab
البيلمانى   nasab
البيلماني   nasab
البيوردى    nasab
البيوردي    nasab
التابوتى    nasab
التابوتي    nasab
# التاجر    nasab
التبان  nasab
التبوذكى    nasab
التبوذكي    nasab
التجيبى nasab
التجيبي nasab
التجيى  nasab
التجيي  nasab
التراغمى    nasab
التراغمي    nasab
الترجمانى   nasab
الترجماني   nasab
الترقفى nasab
الترقفي nasab
التركى  nasab
التركي  nasab
الترمذى nasab
الترمذي nasab
التسترى nasab
التستري nasab
التسنيمى    nasab
التسنيمي    nasab
التغلبى nasab
التغلبي nasab
التمار  nasab
التميمى nasab
التميمي nasab
التميمية    nasab
التنعى  nasab
التنعي  nasab
التنوخى nasab
التنوخي nasab
التنورى nasab
التنوري nasab
التنيسى nasab
التنيسي nasab
التوزى  nasab
التوزي  nasab
التونسى nasab
التونسي nasab
التياس  nasab
التيمى  nasab
التيمي  nasab
التيمية nasab
الثعلبى nasab
الثعلبي nasab
الثعلى  nasab
الثعلي  nasab
الثغرى  nasab
الثغري  nasab
الثقفى  nasab
الثقفي  nasab
الثقفية nasab
الثلجى  nasab
الثلجي  nasab
الثمالى nasab
الثمالي nasab
الثوبانى    nasab
الثوباني    nasab
الثورى  nasab
الثوري  nasab
الجارودى    nasab
الجارودي    nasab
الجارى  nasab
الجاري  nasab
الجبلانى    nasab
الجبلاني    nasab
الجبلى  nasab
الجبلي  nasab
الجبيرى nasab
الجبيري nasab
الجحدرى nasab
الجحدري nasab
الجحشى  nasab
الجحشي  nasab
الجدعانى    nasab
الجدعاني    nasab
الجدلى  nasab
الجدلي  nasab
الجدى   nasab
الجدي   nasab
الجذامى nasab
الجذامي nasab
الجذمى  nasab
الجذمي  nasab
الجرار  nasab
الجرجانى    nasab
الجرجاني    nasab
الجرجرائى   nasab
الجرجرائي   nasab
الجرجسى nasab
الجرجسي nasab
الجرشى  nasab
الجرشي  nasab
الجرموزى    nasab
الجرموزي    nasab
الجرمى  nasab
الجرمي  nasab
الجروى  nasab
الجروي  nasab
الجريرى nasab
الجريري nasab
الجزار  nasab
الجزرى  nasab
الجزري  nasab
الجسرى  nasab
الجسري  nasab
الجشمى  nasab
الجشمي  nasab
الجصاص  nasab
الجعفرى nasab
الجعفري nasab
الجعفرية    nasab
الجعفى  nasab
الجعفي  nasab
الجفرى  nasab
الجفري  nasab
الجلاب  nasab
الجمال  nasab
الجمحى  nasab
الجمحي  nasab
الجملى  nasab
الجملي  nasab
الجنبى  nasab
الجنبي  nasab
الجندعى nasab
الجندعي nasab
الجندى  nasab
الجندي  nasab
الجنديسابورى    nasab
الجنديسابوري    nasab
الجهبذ  nasab
الجهضمى nasab
الجهضمي nasab
الجهنى  nasab
الجهني  nasab
الجهنية nasab
الجواز  nasab
الجوبارى    nasab
الجوباري    nasab
الجوبرى nasab
الجوبري nasab
الجوزجانى   nasab
الجوزجاني   nasab
الجوشنى nasab
الجوشني nasab
الجوفى  nasab
الجوفي  nasab
الجونى  nasab
الجوني  nasab
الجوهرى nasab
الجوهري nasab
الجوينى nasab
الجويني nasab
الجيزى  nasab
الجيزي  nasab
الجيشانى    nasab
الجيشاني    nasab
الحادى  nasab
الحادي  nasab
الحارثى nasab
الحارثي nasab
الحاطبى nasab
الحاطبي nasab
الحافظ  nasab
الحبحابى    nasab
الحبحابي    nasab
الحبرانى    nasab
الحبراني    nasab
الحبشة  nasab
الحبشى  nasab
الحبشي  nasab
الحبطى  nasab
الحبطي  nasab
الحبلى  nasab
الحبلي  nasab
الحجازى nasab
الحجازي nasab
الحجازية    nasab
الحجام  nasab
الحجبى  nasab
الحجبي  nasab
الحجرى  nasab
الحجري  nasab
الحجورى nasab
الحجوري nasab
الحداد  nasab
الحدادى nasab
الحدادي nasab
الحدانى nasab
الحداني nasab
الحدثانى    nasab
الحدثاني    nasab
الحدثى  nasab
الحدثي  nasab
الحذاء  nasab
الحرازى nasab
الحرازي nasab
الحرامى nasab
الحرامي nasab
الحرانى nasab
الحراني nasab
الحربى  nasab
الحربي  nasab
الحرسى  nasab
الحرسي  nasab
الحرشى  nasab
الحرشي  nasab
الحرقى  nasab
الحرقي  nasab
الحريرى nasab
الحريري nasab
الحزامى nasab
الحزامي nasab
الحزمى  nasab
الحزمي  nasab
الحسانى nasab
الحساني nasab
الحصار  nasab
الحصرى  nasab
الحصري  nasab
الحضرمى nasab
الحضرمي nasab
الحفرى  nasab
الحفري  nasab
الحكمى  nasab
الحكمي  nasab
الحلبى  nasab
الحلبي  nasab
الحلوانى    nasab
الحلواني    nasab
الحمال  nasab
الحمانى nasab
الحماني nasab
الحمرانى    nasab
الحمراني    nasab
الحمراوى    nasab
الحمراوي    nasab
الحمصى  nasab
الحمصي  nasab
الحميدى nasab
الحميدي nasab
الحميرى nasab
الحميري nasab
الحميرية    nasab
الحميسى nasab
الحميسي nasab
الحناط  nasab
الحنظلى nasab
الحنظلي nasab
الحنفى  nasab
الحنفي  nasab
‏الحنفىالإيادى  nasab
‏الحنفىالإيادي  nasab
الحنينى nasab
الحنيني nasab
الحوارى nasab
الحواري nasab
الحوتى  nasab
الحوتي  nasab
الحوشبى nasab
الحوشبي nasab
الحوضى  nasab
الحوضي  nasab
الحوطى  nasab
الحوطي  nasab
الحويطبى    nasab
الحويطبي    nasab
الخارجى nasab
الخارجي nasab
الخارفى nasab
الخارفي nasab
الخاركى nasab
الخاركي nasab
الخازن  nasab
الخاشتى nasab
الخاشتي nasab
الخاقانى    nasab
الخاقاني    nasab
الخبائرى    nasab
الخبائري    nasab
الخباز  nasab
الخبذعى nasab
الخبذعي nasab
الختلى  nasab
الختلي  nasab
الخثعمى nasab
الخثعمي nasab
الخثعمية    nasab
الخدرى  nasab
الخدري  nasab
الخدرية nasab
الخراز  nasab
الخراسانى   nasab
الخراساني   nasab
الخراط  nasab
الخرططى nasab
الخرططي nasab
الخرقى  nasab
الخرقي  nasab
الخريبى nasab
الخريبي nasab
الخريمى nasab
الخريمي nasab
الخزاز  nasab
الخزاعى nasab
الخزاعي nasab
الخزاعية    nasab
الخزاف  nasab
الخزرجى nasab
الخزرجي nasab
الخزرجية    nasab
الخشاب  nasab
الخشرمى nasab
الخشرمي nasab
الخشنى  nasab
الخشني  nasab
الخصى   nasab
الخصي   nasab
الخصيفى nasab
الخصيفي nasab
الخضرمى nasab
الخضرمي nasab
الخضرى  nasab
الخضري  nasab
الخطاب  nasab
الخطابى nasab
الخطابي nasab
الخطمى  nasab
الخطمي  nasab
الخفاف  nasab
الخلاطى nasab
الخلاطي nasab
الخلال  nasab
الخلقانى    nasab
الخلقاني    nasab
الخلنجى nasab
الخلنجي nasab
الخندفى nasab
الخندفي nasab
الخوارزمى   nasab
الخوارزمي   nasab
الخوارى nasab
الخواري nasab
الخواشتى    nasab
الخواشتي    nasab
الخواص  nasab
الخوزى  nasab
الخوزي  nasab
الخولانى    nasab
الخولاني    nasab
الخياط  nasab
الخيبرى nasab
الخيبري nasab
الخيوانى    nasab
الخيواني    nasab
الدؤلى  nasab
الدؤلي  nasab
الداراكانى  nasab
الداراكاني  nasab
الدارانى    nasab
الداراني    nasab
الداركانى   nasab
الداركاني   nasab
الدارمى nasab
الدارمي nasab
الدارى  nasab
الداري  nasab
الدارية nasab
الدالانى    nasab
الدالاني    nasab
الدامغانى   nasab
الدامغاني   nasab
الدباغ  nasab
الدرابجردى  nasab
الدرابجردي  nasab
الدراوردى   nasab
الدراوردي   nasab
الدرهمى nasab
الدرهمي nasab
الدستوائى   nasab
الدستوائي   nasab
الدشتكى nasab
الدشتكي nasab
الدقاق  nasab
الدقيقى nasab
الدقيقي nasab
الدلال  nasab
الدمشقى nasab
الدمشقي nasab
الدمشقيان   nasab
الدمشقية    nasab
الدندانى    nasab
الدنداني    nasab
الدهان  nasab
الدهقان nasab
الدهكى  nasab
الدهكي  nasab
الدهنى  nasab
الدهني  nasab
الدورقى nasab
الدورقي nasab
الدورى  nasab
الدوري  nasab
الدوسى  nasab
الدوسي  nasab
الدوسية nasab
الدولابى    nasab
الدولابي    nasab
الديرعاقولى nasab
الديرعاقولي nasab
الديلمى nasab
الديلمي nasab
الديلى  nasab
الديلي  nasab
الدينورى    nasab
الدينوري    nasab
الذارع  nasab
الذبحانى    nasab
الذبحاني    nasab
الذبيانى    nasab
الذبياني    nasab
الذراع  nasab
الذكوانى    nasab
الذكواني    nasab
الذمارى nasab
الذماري nasab
الذهبى  nasab
الذهبي  nasab
الذهلى  nasab
الذهلي  nasab
الذهلية nasab
الرؤاسى nasab
الرؤاسي nasab
الراذانى    nasab
الراذاني    nasab
الراذكانى   nasab
الراذكاني   nasab
الرازى  nasab
الرازي  nasab
الراسبى nasab
الراسبي nasab
الراسبية    nasab
الراسى  nasab
الراسي  nasab
الراعى  nasab
الراعي  nasab
الرافعى nasab
الرافعي nasab
الرافقى nasab
الرافقي nasab
الرام   nasab
الرامى  nasab
الرامي  nasab
الراهبى nasab
الراهبي nasab
الرباطى nasab
الرباطي nasab
الربالى nasab
الربالي nasab
الربذى  nasab
الربذي  nasab
الربضى  nasab
الربضي  nasab
الربعى  nasab
الربعي  nasab
الربيعى nasab
الربيعي nasab
الرحال  nasab
الرحبى  nasab
الرحبي  nasab
الرخامى nasab
الرخامي nasab
الردمانى    nasab
الردماني    nasab
الرزى   nasab
الرزي   nasab
الرستنى nasab
الرستني nasab
الرسعنى nasab
الرسعني nasab
الرصافى nasab
الرصافي nasab
الرعينى nasab
الرعيني nasab
الرفاعى nasab
الرفاعي nasab
الرقاشى nasab
الرقاشي nasab
الرقام  nasab
الرقى   nasab
الرقي   nasab
الرماح  nasab
الرمادى nasab
الرمادي nasab
الرمانى nasab
الرماني nasab
الرملى  nasab
الرملي  nasab
الرهاوى nasab
الرهاوي nasab
الرواجنى    nasab
الرواجني    nasab
الرواس  nasab
الرومى  nasab
الرومي  nasab
الرومية nasab
الرياحى nasab
الرياحي nasab
الرياشى nasab
الرياشي nasab
الريحانى    nasab
الريحاني    nasab
الزاهد  nasab
الزبيدى nasab
الزبيدي nasab
الزبيرى nasab
الزبيري nasab
الزجاج  nasab
الزراد  nasab
الزرقى  nasab
الزرقي  nasab
الزرقية nasab
الزعافرى    nasab
الزعافري    nasab
الزعفرانى   nasab
الزعفراني   nasab
الزمانى nasab
الزماني nasab
الزمعى  nasab
الزمعي  nasab
الزمى   nasab
الزمي   nasab
الزنبرى nasab
الزنبري nasab
الزنجارى    nasab
الزنجاري    nasab
الزهرانى    nasab
الزهراني    nasab
الزهرى  nasab
الزهري  nasab
الزهرية nasab
الزهريون    nasab
الزوفى  nasab
الزوفي  nasab
الزيات  nasab
الزيادى nasab
الزيادي nasab
الزيدية nasab
الساجى  nasab
الساجي  nasab
الساحلى nasab
الساحلي nasab
الساعدى nasab
الساعدي nasab
الساعدية    nasab
السالحينى   nasab
السالحيني   nasab
السالمى nasab
السالمي nasab
السامرى nasab
السامري nasab
السامى  nasab
السامي  nasab
الساوى  nasab
الساوي  nasab
السبأى  nasab
السبأي  nasab
السبئى  nasab
السبئي  nasab
السبائى nasab
السبائي nasab
السبخى  nasab
السبخي  nasab
السبرى  nasab
السبري  nasab
السبيعى nasab
السبيعي nasab
السجزى  nasab
السجزي  nasab
السجستانى   nasab
السجستاني   nasab
السحتنى nasab
السحتني nasab
السحولى nasab
السحولي nasab
السحيمى nasab
السحيمي nasab
السختيانى   nasab
السختياني   nasab
السدوسى nasab
السدوسي nasab
السدوسية    nasab
السدى   nasab
السدي   nasab
السراج  nasab
السراقى nasab
السراقي nasab
السرحى  nasab
السرحي  nasab
السرخسى nasab
السرخسي nasab
السرمارى    nasab
السرماري    nasab
السروجى nasab
السروجي nasab
السرى   nasab
السري   nasab
السعدى  nasab
السعدي  nasab
السعدية nasab
السعيدى nasab
السعيدي nasab
السغدى  nasab
السغدي  nasab
السقطى  nasab
السقطي  nasab
السكرى  nasab
السكري  nasab
السكسكى nasab
السكسكي nasab
السكونى nasab
السكوني nasab
السلامانى   nasab
السلاماني   nasab
السلامى nasab
السلامي nasab
السلعى  nasab
السلعي  nasab
السلفى  nasab
السلفي  nasab
السلمانى    nasab
السلماني    nasab
السلمسينى   nasab
السلمسيني   nasab
السلمى  nasab
السلمي  nasab
السلمية nasab
السلهمى nasab
السلهمي nasab
السلولى nasab
السلولي nasab
السلى   nasab
السلي   nasab
السليحى nasab
السليحي nasab
السليطى nasab
السليطي nasab
السليمى nasab
السليمي nasab
السماعى nasab
السماعي nasab
السماك  nasab
السمان  nasab
السمتى  nasab
السمتي  nasab
السمرقندى   nasab
السمرقندي   nasab
السمرى  nasab
السمري  nasab
السمسار nasab
السمعى  nasab
السمعي  nasab
السمنانى    nasab
السمناني    nasab
السنبسى nasab
السنبسي nasab
السنجارى    nasab
السنجاري    nasab
السنجى  nasab
السنجي  nasab
السندى  nasab
السندي  nasab
السهمى  nasab
السهمي  nasab
السهمية nasab
السوائى nasab
السوائي nasab
السوارقى    nasab
السوارقي    nasab
السواق  nasab
السوسى  nasab
السوسي  nasab
السويقى nasab
السويقي nasab
السيارى nasab
السياري nasab
السيبانى    nasab
السيباني    nasab
السيلحونى   nasab
السيلحوني   nasab
السيلحى nasab
السيلحي nasab
السيلحينى   nasab
السيلحيني   nasab
السينانى    nasab
السيناني    nasab
الشاعر  nasab
الشافعى nasab
الشافعي nasab
الشامى  nasab
الشامي  nasab
الشبامى nasab
الشبامي nasab
الشجرى  nasab
الشجري  nasab
الشحام  nasab
الشرعبى nasab
الشرعبي nasab
الشروى  nasab
الشروي  nasab
الشطوى  nasab
الشطوي  nasab
الشطى   nasab
الشطي   nasab
الشعبانى    nasab
الشعباني    nasab
الشعبى  nasab
الشعبي  nasab
الشعرانى    nasab
الشعراني    nasab
الشعيثى nasab
الشعيثي nasab
الشعيرى nasab
الشعيري nasab
الشقرى  nasab
الشقري  nasab
الشقيقى nasab
الشقيقي nasab
الشلاثائى   nasab
الشلاثائي   nasab
الشنائى nasab
الشنائي nasab
الشنى   nasab
الشني   nasab
الشهيدى nasab
الشهيدي nasab
الشيبانى    nasab
الشيباني    nasab
الشيرازى    nasab
الشيرازي    nasab
الشيعى  nasab
الشيعي  nasab
الشيلمانى   nasab
الشيلماني   nasab
الصائدى nasab
الصائدي nasab
الصائغ  nasab
الصاغانى    nasab
الصاغاني    nasab
الصالحى nasab
الصالحي nasab
الصباغ  nasab
الصبيحى nasab
الصبيحي nasab
الصدائى nasab
الصدائي nasab
الصدفى  nasab
الصدفي  nasab
الصراف  nasab
الصريفينى   nasab
الصريفيني   nasab
الصريمية    nasab
الصغانى nasab
الصغاني nasab
الصغير  nasab
الصفار  nasab
الصنابحى    nasab
الصنابحي    nasab
الصنعانى    nasab
الصنعاني    nasab
الصنمى  nasab
الصنمي  nasab
الصهبانى    nasab
الصهباني    nasab
الصواف  nasab
الصورى  nasab
الصوري  nasab
الصوفى  nasab
الصوفي  nasab
الصومعى nasab
الصومعي nasab
الصياد  nasab
الصيداوى    nasab
الصيداوي    nasab
الصيدلانى   nasab
الصيدلاني   nasab
الصيرفى nasab
الصيرفي nasab
الصيقل  nasab
الصينى  nasab
الصيني  nasab
الضبابى nasab
الضبابي nasab
الضبعى  nasab
الضبعي  nasab
الضبى   nasab
الضبي   nasab
الضبية  nasab
الضجيعى nasab
الضجيعي nasab
الضرارى nasab
الضراري nasab
الضرير  nasab
الضمرى  nasab
الضمري  nasab
الضنى   nasab
الضني   nasab
الطائفى nasab
الطائفي nasab
الطائى  nasab
الطائي  nasab
الطائى‏السليحى  nasab
الطائى‏السليحي  nasab
الطابخى nasab
الطابخي nasab
الطاحى  nasab
الطاحي  nasab
الطاطرى nasab
الطاطري nasab
الطالقانى   nasab
الطالقاني   nasab
الطانجى nasab
الطانجي nasab
الطبرانى    nasab
الطبراني    nasab
الطبرى  nasab
الطبري  nasab
الطبيب  nasab
‏الطحان nasab
الطرائفى    nasab
الطرائفي    nasab
الطرابلسى   nasab
الطرابلسي   nasab
الطرسوسى    nasab
الطرسوسي    nasab
الطريثيثى   nasab
الطريثيثي   nasab
الطريقى nasab
الطريقي nasab
الطفاوى nasab
الطفاوي nasab
الطلاس  nasab
الطلحى  nasab
الطلحي  nasab
الطنافسى    nasab
الطنافسي    nasab
الطنبذى nasab
الطنبذي nasab
الطهرانى    nasab
الطهراني    nasab
الطهوى  nasab
الطهوي  nasab
الطوسانى    nasab
الطوساني    nasab
الطوسى  nasab
الطوسي  nasab
الطويل  nasab
الطيالسى    nasab
الطيالسي    nasab
الظفرى  nasab
الظفري  nasab
الظهرى  nasab
الظهري  nasab
العائذى nasab
العائذي nasab
العائشى nasab
العائشي nasab
العابد  nasab
العابدى nasab
العابدي nasab
العامرى nasab
العامري nasab
العامرية    nasab
العاملى nasab
العاملي nasab
العبادانى   nasab
العباداني   nasab
العبادى nasab
العبادي nasab
العباسى nasab
العباسي nasab
العبدرى nasab
العبدري nasab
العبدرية    nasab
العبدى  nasab
العبدي  nasab
العبسى  nasab
العبسي  nasab
العبسية nasab
العبشمى nasab
العبشمي nasab
العبشمية    nasab
العتابى nasab
العتابي nasab
العتقى  nasab
العتقي  nasab
العتكى  nasab
العتكي  nasab
العتكية nasab
العتوارى    nasab
العتواري    nasab
العثمانى    nasab
العثماني    nasab
العجلانى    nasab
العجلاني    nasab
العجلى  nasab
العجلي  nasab
العجلىالتميمى   nasab
العجلىالتميمي   nasab
العجمى  nasab
العجمي  nasab
العجيفى nasab
العجيفي nasab
العدنى  nasab
العدني  nasab
العدوانى    nasab
العدواني    nasab
العدوى  nasab
العدوي  nasab
العدوية nasab
العذرى  nasab
العذري  nasab
العراقى nasab
العراقي nasab
العرجى  nasab
العرجي  nasab
العرزمى nasab
العرزمي nasab
العرضى  nasab
العرضي  nasab
العرعرى nasab
العرعري nasab
العرفى  nasab
العرفي  nasab
العرنى  nasab
العرني  nasab
العروقى nasab
العروقي nasab
العريانى    nasab
العرياني    nasab
العريجى nasab
العريجي nasab
العزربى nasab
العزربي nasab
العسال  nasab
العسقلانى   nasab
العسقلاني   nasab
العسكرى nasab
العسكري nasab
العصاب  nasab
العصار  nasab
العصرى  nasab
العصري  nasab
العصفرى nasab
العصفري nasab
العطار  nasab
العطاردى    nasab
العطاردي    nasab
العفانى nasab
العفاني nasab
العفيفى nasab
العفيفي nasab
العقدى  nasab
العقدي  nasab
العقيلى nasab
العقيلي nasab
العقيلى‏العبدى  nasab
العقيلى‏العبدي  nasab
العكاشى nasab
العكاشي nasab
العكبرى nasab
العكبري nasab
العكلى  nasab
العكلي  nasab
العكى   nasab
العكي   nasab
العلاف  nasab
العلقى  nasab
العلقي  nasab
العلوى  nasab
العلوي  nasab
العمانى nasab
العماني nasab
العمرى  nasab
العمري  nasab
العمى   nasab
العمي   nasab
العميرى nasab
العميري nasab
العنبرى nasab
العنبري nasab
العنبرية    nasab
العنزى  nasab
العنزي  nasab
العنسى  nasab
العنسي  nasab
العنقزى nasab
العنقزي nasab
‏العنى  nasab
‏العني  nasab
العوذى  nasab
العوذي  nasab
العوصى  nasab
العوصي  nasab
العوفى  nasab
العوفي  nasab
العوقى  nasab
العوقي  nasab
العوهى  nasab
العوهي  nasab
العيذى  nasab
العيذي  nasab
العيشى  nasab
العيشي  nasab
الغازى  nasab
الغازي  nasab
الغاضرى nasab
الغاضري nasab
الغاضرية    nasab
الغافقى nasab
الغافقي nasab
الغامدى nasab
الغامدي nasab
الغبرى  nasab
الغبري  nasab
الغبيرى nasab
الغبيري nasab
الغدانى nasab
الغداني nasab
الغريرى nasab
الغريري nasab
الغزال  nasab
الغزى   nasab
الغزي   nasab
الغسانى nasab
الغساني nasab
الغطفان nasab
الغطفانى    nasab
الغطفاني    nasab
الغطيفى nasab
الغطيفي nasab
الغفارى nasab
الغفاري nasab
الغفارية    nasab
الغنوى  nasab
الغنوي  nasab
الغنوية nasab
الغوثى  nasab
الغوثي  nasab
الغيلانى    nasab
الغيلاني    nasab
الفاخورى    nasab
الفاخوري    nasab
الفارسى nasab
الفارسي nasab
‏الفاكندى   nasab
‏الفاكندي   nasab
الفتيانى    nasab
الفتياني    nasab
الفحام  nasab
الفدكى  nasab
الفدكي  nasab
الفراء  nasab
الفرائضى    nasab
الفرائضي    nasab
الفراديسى   nasab
الفراديسي   nasab
الفراسى nasab
الفراسي nasab
الفراسية    nasab
الفراهيدى   nasab
الفراهيدي   nasab
الفرسى  nasab
الفرسي  nasab
الفروى  nasab
الفروي  nasab
الفريابى    nasab
الفريابي    nasab
الفزارى nasab
الفزاري nasab
الفزارية    nasab
الفساطيطى   nasab
الفساطيطي   nasab
الفسوى  nasab
الفسوي  nasab
الفطرى  nasab
الفطري  nasab
الفقعسى nasab
الفقعسي nasab
الفقير  nasab
الفقيمى nasab
الفقيمي nasab
الفقيه  nasab
الفلاس  nasab
الفلسطينى   nasab
الفلسطيني   nasab
الفهرى  nasab
الفهري  nasab
الفهرية nasab
الفهمى  nasab
الفهمي  nasab
الفوزى  nasab
الفوزي  nasab
الفيدى  nasab
الفيدي  nasab
القارظى nasab
القارظي nasab
القارى  nasab
القاري  nasab
القارىء nasab
القاص   nasab
القاضى  nasab
القاضي  nasab
القافلائى   nasab
القافلائي   nasab
القبائى nasab
القبائي nasab
القبانى nasab
القباني nasab
القبضى  nasab
القبضي  nasab
القبطى  nasab
القبطي  nasab
القبطية nasab
القبى   nasab
القبي   nasab
القتاب  nasab
القتات  nasab
القتبانى    nasab
القتباني    nasab
القتيرى nasab
القتيري nasab
القحطانى    nasab
القحطاني    nasab
القدرى  nasab
القدري  nasab
القدسى  nasab
القدسي  nasab
القرادى nasab
القرادي nasab
القرارى nasab
القراري nasab
القراطيسى   nasab
القراطيسي   nasab
القراظ  nasab
القربى  nasab
القربي  nasab
القردوانى   nasab
القردواني   nasab
القردوسى    nasab
القردوسي    nasab
القرش   nasab
القرشى  nasab
القرشي  nasab
القرشية nasab
القرطبى nasab
القرطبي nasab
القرظى  nasab
القرظي  nasab
القرقسانى   nasab
القرقساني   nasab
القرنى  nasab
القرني  nasab
القرى   nasab
القري   nasab
القزاز  nasab
القزوينى    nasab
القزويني    nasab
القسام  nasab
القسرى  nasab
القسري  nasab
القسملى nasab
القسملي nasab
القشيرى nasab
القشيري nasab
القصاب  nasab
‏القصار nasab
القصرى  nasab
القصري  nasab
القصير  nasab
القضاعى nasab
القضاعي nasab
القطان  nasab
القطربلى    nasab
القطربلي    nasab
القطعى  nasab
القطعي  nasab
القطوانى    nasab
القطواني    nasab
القطيعى nasab
القطيعي nasab
القعنبى nasab
القعنبي nasab
القلاء  nasab
القلانسى    nasab
القلانسي    nasab
القلورى nasab
القلوري nasab
القماح  nasab
القمى   nasab
القمي   nasab
القناد  nasab
القنبارى    nasab
القنباري    nasab
القنسرينى   nasab
القنسريني   nasab
القنطرى nasab
القنطري nasab
القنوى  nasab
القنوي  nasab
القهستانى   nasab
القهستاني   nasab
القهندزى    nasab
القهندزي    nasab
القواريرى   nasab
القواريري   nasab
القواس  nasab
القومسى nasab
القومسي nasab
القيسرانى   nasab
القيسراني   nasab
القيسى  nasab
القيسي  nasab
القيسية nasab
القينى  nasab
القيني  nasab
الكابلى nasab
الكابلي nasab
الكاتب  nasab
الكاهلى nasab
الكاهلي nasab
الكحال  nasab
الكديمى nasab
الكديمي nasab
الكرابيسى   nasab
الكرابيسي   nasab
الكراجكى    nasab
الكراجكي    nasab
الكراشكى    nasab
الكراشكي    nasab
الكردى  nasab
الكردي  nasab
الكرمانى    nasab
الكرماني    nasab
الكريزى nasab
الكريزي nasab
الكسائى nasab
الكسائي nasab
الكسى   nasab
الكسي   nasab
الكشميهنى   nasab
الكشميهني   nasab
الكعبى  nasab
الكعبي  nasab
الكعبية nasab
الكفرسوسى   nasab
الكفرسوسي   nasab
الكلابى nasab
الكلابي nasab
الكلاعى nasab
الكلاعي nasab
الكلبى  nasab
الكلبي  nasab
الكلفى  nasab
الكلفي  nasab
الكلوذانى   nasab
الكلوذاني   nasab
الكلينى nasab
الكليني nasab
الكناسى nasab
الكناسي nasab
الكنانى nasab
الكناني nasab
الكندى  nasab
الكندي  nasab
الكندية nasab
الكهيلى nasab
الكهيلي nasab
الكوخارانى  nasab
الكوخاراني  nasab
الكوسج  nasab
الكوفى  nasab
الكوفي  nasab
الكوفية nasab
الكيخارانى  nasab
الكيخاراني  nasab
اللآل   nasab
اللؤلؤى nasab
اللؤلؤي nasab
اللاحونى    nasab
اللاحوني    nasab
اللاذقى nasab
اللاذقي nasab
اللانى  nasab
اللاني  nasab
اللبقى  nasab
اللبقي  nasab
اللحام  nasab
اللخمى  nasab
اللخمي  nasab
اللخمية nasab
اللغوى  nasab
اللغوي  nasab
اللقيطى nasab
اللقيطي nasab
اللهبى  nasab
اللهبي  nasab
الليثى  nasab
الليثي  nasab
الليثية nasab
المؤدب  nasab
المأربى nasab
المأربي nasab
الماجشون    nasab
الماخونى    nasab
الماخوني    nasab
المازنى nasab
المازني nasab
المازنية    nasab
الماسرجسى   nasab
الماسرجسي   nasab
الماصر  nasab
الماكيانى   nasab
الماكياني   nasab
المالكى nasab
المالكي nasab
المباركى    nasab
المباركي    nasab
المتعى  nasab
المتعي  nasab
المثرودى    nasab
المثرودي    nasab
المجاشعى    nasab
المجاشعي    nasab
المجاشعية   nasab
المجالدى    nasab
المجالدي    nasab
المجمر  nasab
المحاربى    nasab
‎المحاربي   nasab
المحاسبى    nasab
المحاسبي    nasab
المحاملى    nasab
المحاملي    nasab
المحتسب nasab
المحرى  nasab
المحري  nasab
المحلمى nasab
المحلمي nasab
المخدجى nasab
المخدجي nasab
المخرمى nasab
المخرمي nasab
المخزومى    nasab
المخزومي    nasab
المخزومية   nasab
المدائنى    nasab
المدائني    nasab
المدرى  nasab
المدري  nasab
المدعى  nasab
المدعي  nasab
المدلجى nasab
المدلجي nasab
المدنى  nasab
المدني  nasab
‏المدنى‏المصرى  nasab
‏المدنى‏المصري  nasab
المدنية nasab
المديبرى    nasab
المديبري    nasab
المدينى nasab
المديني nasab
المذحجى nasab
المذحجي nasab
المرئى  nasab
المرئي  nasab
المرادى nasab
المرادي nasab
المراغى nasab
المراغي nasab
المربدى nasab
المربدي nasab
المرهبى nasab
المرهبي nasab
المروذى nasab
المروذي nasab
المروزى nasab
المروزي nasab
المرى   nasab
المري   nasab
المرية  nasab
المزرفى nasab
المزرفي nasab
المزنى  nasab
المزني  nasab
المزنية nasab
المستملى    nasab
المستملي    nasab
المسروقى    nasab
المسروقي    nasab
المسعودى    nasab
المسعودي    nasab
المسلى  nasab
المسلي  nasab
المسمعى nasab
المسمعي nasab
المسندى nasab
المسندي nasab
المسورى nasab
المسوري nasab
المسيبى nasab
المسيبي nasab
المشرقى nasab
المشرقي nasab
المشقى  nasab
المشقي  nasab
المصاحفى    nasab
المصاحفي    nasab
المصرى  nasab
المصري  nasab
المصريان    nasab
المصطلقى    nasab
المصطلقي    nasab
المصطلقية   nasab
المصيصى nasab
المصيصي nasab
المطرز  nasab
المطرفى nasab
المطرفي nasab
المطرقى nasab
المطرقي nasab
المطرى  nasab
المطري  nasab
المطلبى nasab
المطلبي nasab
المطوعى nasab
المطوعي nasab
المعافرى    nasab
المعافري    nasab
المعافرية   nasab
المعاوى nasab
المعاوي nasab
المعبر  nasab
المعدل  nasab
المعشارى    nasab
المعشاري    nasab
المعقرى nasab
المعقري nasab
المعقلى nasab
المعقلي nasab
المعلم  nasab
المعمرى nasab
المعمري nasab
المعنى  nasab
المعني  nasab
المعولى nasab
المعولي nasab
المعيطى nasab
المعيطي nasab
المغربى nasab
المغربي nasab
المفلوج nasab
المقابرى    nasab
المقابري    nasab
المقبرى nasab
المقبري nasab
المقدسى nasab
المقدسي nasab
المقدمى nasab
المقدمي nasab
المقرائى    nasab
المقرائي    nasab
المقرىء nasab
المقسمى nasab
المقسمي nasab
المقوم  nasab
المقومى nasab
المقومي nasab
المكتب  nasab
المكحولى    nasab
المكحولي    nasab
المكفوف nasab
المكى   nasab
المكي   nasab
المكية  nasab
الملائى nasab
الملائي nasab
الملجكانى   nasab
الملجكاني   nasab
الملطى  nasab
الملطي  nasab
المليكى nasab
المليكي nasab
المنارى nasab
المناري nasab
المنبجى nasab
المنبجي nasab
المنبهى nasab
المنبهي nasab
المنجنيقى   nasab
المنجنيقي   nasab
المنجوفى    nasab
المنجوفي    nasab
المنقرى nasab
المنقري nasab
المنكدرى    nasab
المنكدري    nasab
المهرقانى   nasab
المهرقاني   nasab
المهرى  nasab
المهري  nasab
المهلبى nasab
المهلبي nasab
الموصلى nasab
الموصلي nasab
الموقرى nasab
الموقري nasab
الميتمى nasab
الميتمي nasab
الميسرى nasab
الميسري nasab
الميمونى    nasab
الميموني    nasab
الناجى  nasab
الناجي  nasab
الناشرى nasab
الناشري nasab
الناعطى nasab
الناعطي nasab
الناقد  nasab
الناقط  nasab
النبال  nasab
النبطى  nasab
النبطي  nasab
النبهانى    nasab
النبهاني    nasab
النجار  nasab
النجارى nasab
النجاري nasab
النجارية    nasab
النجرانى    nasab
النجراني    nasab
النحاس  nasab
النحوى  nasab
النحوي  nasab
النخاس  nasab
النخعى  nasab
النخعي  nasab
الندبى  nasab
الندبي  nasab
النرسى  nasab
النرسي  nasab
النرمقى nasab
النرمقي nasab
النسائى nasab
النسائي nasab
النسابة nasab
النسوى  nasab
النسوي  nasab
النشائى nasab
النشائي nasab
النشاستجى   nasab
النشاستجي   nasab
النشيطى nasab
النشيطي nasab
النصرى  nasab
النصري  nasab
النصيبى nasab
النصيبي nasab
النضرويى    nasab
النضرويي    nasab
النضرى  nasab
النضري  nasab
النضيرية    nasab
النفيلى nasab
النفيلي nasab
النقاش  nasab
النكرى  nasab
النكري  nasab
النمرى  nasab
النمري  nasab
النميرى nasab
النميري nasab
النهاوندى   nasab
النهاوندي   nasab
النهدى  nasab
النهدي  nasab
النهروانى   nasab
النهرواني   nasab
النهشلى nasab
النهشلي nasab
النهمى  nasab
النهمي  nasab
النواء  nasab
النوبى  nasab
النوبي  nasab
النوفلى nasab
النوفلي nasab
النوفلية    nasab
النيزكى nasab
النيزكي nasab
النيسابورى  nasab
النيسابوري  nasab
النيلى  nasab
النيلي  nasab
الهاشمى nasab
الهاشمي nasab
الهاشمية    nasab
الهبارى nasab
الهباري nasab
الهجرى  nasab
الهجري  nasab
الهجيمى nasab
الهجيمي nasab
الهدادى nasab
الهدادي nasab
الهديرى nasab
الهديري nasab
الهذلى  nasab
الهذلي  nasab
الهذلية nasab
الهرثمى nasab
الهرثمي nasab
الهروى  nasab
الهروي  nasab
الهسنجانى   nasab
الهسنجاني   nasab
الهفانى nasab
الهفاني nasab
الهلالى nasab
الهلالي nasab
الهلالية    nasab
الهمدانى    nasab
الهمداني    nasab
الهمذانى    nasab
الهمذاني    nasab
الهنائى nasab
الهنائي nasab
الهوزنى nasab
الهوزني nasab
الهياجى nasab
الهياجي nasab
الوائلى nasab
الوائلي nasab
الوابصى nasab
الوابصي nasab
الواثلى nasab
الواثلي nasab
الوادعى nasab
الوادعي nasab
الوادى  nasab
الوادي  nasab
الواسطى nasab
الواسطي nasab
الواشحى nasab
الواشحي nasab
الواقدى nasab
الواقدي nasab
الواقفى nasab
الواقفي nasab
الوالبى nasab
الوالبي nasab
الوحاظى nasab
الوحاظي nasab
الوحيدى nasab
الوحيدي nasab
الوراق  nasab
الورتنيسى   nasab
الورتنيسي   nasab
الوردانى    nasab
الورداني    nasab
الوركانى    nasab
الوركاني    nasab
الوزان  nasab
الوشاء  nasab
الوشقية nasab
الوصابى nasab
الوصابي nasab
الوصابية    nasab
الوصافى nasab
الوصافي nasab
الوضاحى nasab
الوضاحي nasab
الوعلانى    nasab
الوعلاني    nasab
الوقاصى nasab
الوقاصي nasab
الوكيعى nasab
الوكيعي nasab
الوهبى  nasab
الوهبي  nasab
الوهبيلى    nasab
الوهبيلي    nasab
اليافعى nasab
اليافعي nasab
اليامى  nasab
اليامي  nasab
اليحصبى nasab
اليحصبي nasab
اليحمدى nasab
اليحمدي nasab
اليربوعى    nasab
اليربوعي    nasab
اليزنى  nasab
اليزني  nasab
اليسارى nasab
اليساري nasab
اليسارية    nasab
اليشكرى nasab
اليشكري nasab
اليعمرى nasab
اليعمري nasab
اليمامى nasab
اليمامي nasab
اليمانى nasab
اليماني nasab
اليمني  nasab
بن البخترى  nasab
بن البختري  nasab
بن الجارودى nasab
بن الجارودي nasab
بن الحضرمى  nasab
بن الحضرمي  nasab
بن الحوارى  nasab
بن الحواري  nasab
بن السرى    nasab
بن السري    nasab
بني أسد بن خزيمة    nasab
بني النجار  nasab
بني زريق    nasab
حليف الأنصار    nasab
حليف بنى    nasab
حليف بني    nasab
قاضيها  nasab
مزينة   nasab
أبان    nom
إبراهيم nom
أبرة    nom
أبي الزناد  nom
أبي بكر nom
أبي ذئب nom
أبي نمر nom
أبيض    nom
آثال    nom
أثال    nom
أجلح    nom
أحزاب   nom
أحمد    nom
أحمر    nom
أخضر    nom
أدرع    nom
إدريس   nom
آدم nom
أربد    nom
أربدة   nom
أرطاة   nom
أرقم    nom
أزداد   nom
أزهر    nom
إساف    nom
أسامة   nom
أسباط   nom
إسحاق   nom
أسد nom
إسرائيل nom
أسعد    nom
أسلم    nom
أسماء   nom
إسماعيل nom
أسمر    nom
أسيد    nom
أسير    nom
أسيرة   nom
أشجع    nom
أشعث    nom
أشكاب   nom
إشكاب   nom
أشهل    nom
أصبغ    nom
أصله من دمشق    nom
أصيهب   nom
أعرابى  nom
أعرابي  nom
أعين    nom
أفلت    nom
أفلح    nom
أقرع    nom
أقرم    nom
أكيمة   nom
أمامة   nom
أمة nom
أمة الله    nom
أمة الواحد  nom
أمية    nom
أميمة   nom
أمينة   nom
أنس nom
أنسا    nom
أنيس    nom
أنيسة   nom
إهاب    nom
أهبان   nom
أوس nom
أوسط    nom
أوفى    nom
أوفي    nom
أويس    nom
إياد    nom
إياس    nom
أيفع    nom
أيمن    nom
أيوب    nom
ا الفارعة   nom
ا لنضر  nom
احمد    nom
ازداذبنداذ  nom
اسلم    nom
اسماعيل nom
ال دخشن nom
الأحوص  nom
الأحول  nom
الأخضر  nom
الأخنس  nom
الأدرع  nom
الأردنى nom
الأردني nom
الأزدى  nom
الأزدي  nom
الأزرق  nom
الأزهر  nom
الأسدى  nom
الأسدي  nom
الأسقع  nom
الأسلمى nom
الأسلمي nom
الأسود  nom
الأشج   nom
الأشعث  nom
الأصغر  nom
الأعرج  nom
الأعرج أبو زكريا    nom
الأعمش  nom
الأعمى  nom
الأعمي  nom
الأعمى أبو عبد الرحمن   nom
الأعور  nom
الأغر   nom
الأفطس  nom
الأكبر  nom
الألهانى أبو سلام   nom
الأمير  nom
الأمير أبو سعيد nom
الأنبارى    nom
الأنباري    nom
الأنصارى    nom
الأنصاري    nom
الأودى  nom
الأودي  nom
الأوزاعي    nom
الأوسط  nom
الإيادى nom
الإيادي nom
الاحنف  nom
البجلى  nom
البجلي  nom
البحترى nom
البحتري nom
البخترى nom
البختري nom
البدى أبو أسيد  nom
البراء  nom
البراز  nom
البريد  Nom
البصرى  nom
البصري  nom
البهبذان    nom
البهرانى    nom
البهراني    nom
البية   nom
البير   nom
# التاجر    nom
التجيبى nom
التجيبي nom
التلب   nom
التميمى nom
التميمي nom
التيمى  nom
التيمي  nom
الثعلبى nom
الثعلبي nom
الجارود nom
الجراح  nom
الجعد   nom
الجعفى  nom
الجعفي  nom
الجلاح  nom
الجلاس  nom
الجهدمة nom
الحارث  nom
الحارثى nom
الحارثي nom
الحاسب  nom
الحباب  nom
الحجاج  nom
الحجازى nom
الحجازي nom
الحداد  nom
الحر    nom
الحرث   nom
الحسن   nom
الحسين  nom
الحصين  nom
الحكم   nom
الحكيم  nom
الحميد  nom
الحنفى  nom
الحنفي  nom
الحويرث nom
الخزاعى nom
الخزاعي nom
الخزرج  nom
الخشخاش nom
الخصيب  nom
الخضر   nom
الخليل  nom
الدارقطني   nom
الدخيشن nom
الدخيل  nom
الدمشقى nom
الدمشقي nom
الدوسى  nom
الدوسي  nom
الذارع  nom
الذهلى  nom
الذهلي  nom
الرباب  nom
الربيع  nom
الرحبى  nom
الرحبي  nom
الرقى   nom
الرقي   nom
الرماح  nom
الرميصاء خالة أنس   nom
الزبرقان    nom
الزبير  nom
الزنجى  nom
الزنجي  nom
الزهري  nom
السائب  nom
السائح  nom
السحماء سهيل    nom
السرى   nom
السري   nom
السعدى  nom
السعدي  nom
السفاح  nom
السكن   nom
السكين  Nom
السليحى الحمصى  nom
السليحى الحمصي  nom
السمط   nom
السميدع nom
الشامى  nom
الشامي  nom
الشريد  nom
الشفاء  nom
الصائغ  nom
الصامت  nom
الصباح  nom
الصباغ  nom
الصديق  nom
الصعب   nom
الصعق   nom
الصغرى  nom
الصغري  nom
الصغير  nom
الصغير يزيد nom
الصقعب  nom
الصلت   nom
الصماء  nom
الصنابح nom
الصواب أبو اليسر    nom
الصيدنانى   nom
الصيدناني   nom
الضحاك  nom
الضرير  nom
الضريس  nom
الطحان  nom
الطفيل  nom
العائشى nom
العائشي nom
العاص   nom
العالية nom
العامرى nom
العامري nom
العباس  nom
العجلى  nom
العجلي  nom
العداء  nom
العرس   nom
العريان nom
العطار  nom
العكلى أبو إسحاق التمار nom
العلاء  nom
العلاف  nom
العمرى  nom
العمري  nom
العنزى  nom
العنزي  nom
العنى   nom
العني   nom
العوام  nom
العيزار nom
العيشى  nom
العيشي  nom
الغريف  nom
الغميصاء    nom
الفأفاء nom
الفاكه  nom
الفريعة nom
الفضل   nom
القارىء nom
القاسم  nom
القاص   nom
القرد   nom
القرشى  nom
القرشي  nom
القرظ   nom
القصاب  nom
القعقاع nom
الكاتب  nom
الكاهن  nom
الكشى   nom
الكشي   nom
الكنانى nom
الكناني nom
اللآل   nom
اللحام  nom
الليث   nom
الماضى  nom
الماضي  nom
المتصر  nom
المثنى  nom
المثني  nom
المجاشعى    nom
المجاشعي    nom
المجبر  nom
المختار nom
المدنى  nom
المدني  nom
المرجى  nom
المرزبان    nom
المروزى nom
المروزي nom
المزي   nom
المستمر nom
المستنير    nom
المستورد    nom
المسور  nom
المسيب  nom
المشمعل nom
المصرى  nom
المصري  nom
المطلب  nom
المطوس  nom
المعافى nom
المعافي nom
المعتمر nom
المعرور nom
المعلم  nom
المعنى  nom
المعني  nom
المغلس  nom
المغيرة nom
المفتى  nom
المفتي  nom
المفضل  nom
المقداد nom
المقدام nom
المقرىء nom
المنذر  nom
المنذر أبو يحيى nom
المنذر أبو يحيي nom
المنكدر nom
المنهال nom
المنيب  nom
المهاجر nom
المهلب  nom
الموفق  nom
النباش  nom
النجاشي nom
النزال  nom
النسوى  nom
النسوي  nom
النضر   nom
النعمان nom
النمر   nom
النميرى nom
النميري nom
النهاس  nom
النواس  nom
الهاد   nom
الهذلى  nom
الهذلي  nom
الهرماس nom
الهرمزان    nom
الهيثم  nom
الوراق  nom
الوصابى nom
الوصابي nom
الوضاح  nom
الوضين  nom
الوليد  nom
اليحمدى أبو غسان    nom
اليسع   nom
اليشكرى nom
اليشكري nom
اليمانى nom
اليماني nom
امرأة من بنى غفار   nom
انس nom
باذام   nom
باذان   nom
بجير    nom
بجينة   nom
بحر nom
بحير    nom
بدر nom
بدرة    nom
بدية    nom
بديل    nom
برد nom
بردان   nom
برقان   nom
بركان   nom
بركة    nom
برمة    nom
بريد    nom
بريدة   nom
بريرة   nom
بزيع    nom
بسام    nom
بسر nom
بسرة    nom
بسطام   nom
بشار    nom
بشر nom
بشير    nom
بصرة    nom
بعجة    nom
بقية    nom
بكار    nom
بكر nom
بكرة    nom
بكير    nom
بلاد    nom
بلال    nom
بلالا   nom
بلج nom
بليل    nom
بنانة   nom
بنانة مولاة عبد الرحمن  nom
بنة nom
بهدلة   nom
بهز nom
بهلول   nom
بهية    nom
بهية مولاة عائشة    nom
بهيسة   nom
بهيمة   nom
بور nom
بياع الأقتاب    nom
بيان    nom
بيهس    nom
تبيع    nom
تليد    nom
تميم    nom
توبة    nom
تيم الرباب  nom
ثابت    nom
ثابتا   nom
ثبات    nom
ثعلبة   nom
ثمامة   nom
ثواب    nom
ثوبان   nom
ثور nom
ثوير    nom
جابان   nom
جابر    nom
جابرا   nom
جارية   nom
جالة    nom
جامع    nom
جبارة   nom
جبر nom
جبريل   nom
جبلة    nom
جبير    nom
جبيرة   nom
جحادة   nom
جحش nom
جدامة   nom
جدته    nom
جدتها   nom
جده nom
جرهد    nom
جرول    nom
جرى nom
جري nom
جريج    nom
جريح    nom
جرير    nom
جريرا   nom
جسر nom
جسرة    nom
جشم nom
جعثل    nom
جعدة    nom
جعفر    nom
جعيل    nom
جمهان   nom
جميع    nom
جميل    nom
جميلة   nom
جنادة   nom
جنبذ    nom
جندب    nom
جندب الخير  nom
جندرة   nom
جندل    nom
جنيد    nom
جهضم    nom
جهم nom
جهيمة   nom
جواب    nom
جودان   nom
جون nom
جويرية  nom
حابس    nom
حاتم    nom
حاجب    nom
حارثة   nom
حازم    nom
حاضر    nom
حاطب    nom
حامد    nom
حبابة   nom
حبان    nom
حبة nom
حبشى    nom
حبشي    nom
حبيب    nom
حبيبة   nom
حبيش    nom
حجاج    nom
حجر nom
حجز nom
حجية    nom
حجير    nom
حجين    nom
حدرد    nom
حديج    nom
حدير    nom
حذافة   nom
حذلم    nom
حذيفة   nom
حذيم    nom
حرام    nom
حرب nom
حرة nom
حرملة   nom
حرمى    nom
حرمي    nom
حريث    nom
حريز    nom
حريش    nom
حريف    nom
حزام    nom
حزم nom
حزن nom
حزور    nom
حسام    nom
حسان    nom
حسل nom
حسن nom
حسناء   nom
حسيل    nom
حسين    nom
حشرج    nom
حصن nom
حصين    nom
حضرمى   nom
حضرمي   nom
حضين    nom
حطان    nom
حفص nom
حفصة    nom
حكام    nom
حكيم    nom
حكيمة   nom
حماد    nom
حمادا   nom
حمان    nom
حمران   nom
حمزة    nom
حمل nom
حمنة    nom
حميدا   nom
حميدة   nom
حمير    nom
حميرى   nom
حميري   nom
حميضة   nom
حميل    nom
حميمة   nom
حنان    nom
حنبل    nom
حنش nom
حنطب    nom
حنظلة   nom
حنيف    nom
حنيفة   nom
حنين    nom
حواء    nom
حوثرة   nom
حوشب    nom
حوى nom
حوي nom
حويطب   nom
حى  nom
حياش    nom
حيان    nom
حية nom
حيوان   nom
حيوة    nom
حيى nom
حيي nom
خارجة   nom
خازم    nom
خالد    nom
خالدة   nom
خباب    nom
خبيب    nom
خثيم    nom
خداش    nom
خدرة    nom
خديج    nom
خرشة    nom
خريم    nom
خزيمة   nom
خشرم    nom
خشف nom
خشيش    nom
خصيف    nom
خصيفة   nom
خطاب    nom
خفاف    nom
خلاد    nom
خلاس    nom
خليد    nom
خليفة   nom
خميل    nom
خنساء   nom
خوات    nom
خولة    nom
خويلة   nom
خويلد   nom
خيار    nom
خيثمة   nom
خيرة    nom
خيرة مولاة  nom
خيوان   nom
دارج    nom
دارم    nom
داود    nom
دثار    nom
دحيبة   nom
دحية    nom
دخين    nom
درست    nom
درع nom
دغفل    nom
دفاع    nom
دقرة    nom
دكين    nom
دلهم    nom
دهثم    nom
دويد    nom
ديسم    nom
ديلم    nom
دينار   nom
ذؤيب    nom
ذر  nom
ذرع nom
ذريح    nom
ذكوان   nom
ذهيل    nom
ذو الغرة    nom
ذو اللحية   nom
ذو مخبر nom
ذو مخمر nom
ذواد    nom
ذى الرمحين  nom
ذيال    nom
ذيخ nom
رؤبة    nom
رؤيبة   nom
رائطة   nom
راشد    nom
رافع    nom
رباح    nom
ربعى    nom
ربعي    nom
ربيع    nom
ربيعة   nom
رجاء    nom
رحيل    nom
رداد    nom
رديح    nom
رزام    nom
رزيق    nom
رزين    nom
رشدين   nom
رشيد    nom
رفاعة   nom
رفدة    nom
رفيدة   nom
رفيع    nom
رقبة    nom
رقية    nom
ركانة   nom
ركين    nom
رمح nom
رملة    nom
رميثة   nom
رميح    nom
رميلة   nom
رهم nom
رواد    nom
روح nom
رويفع   nom
رى  nom
ري  nom
رياح    nom
ريحان   nom
ريطة    nom
زائدة   nom
زاذان   nom
زارع    nom
زافر    nom
زاهر    nom
زبان    nom
زبيب    nom
زبيد    nom
زر  nom
زرارة   nom
زربى    nom
زربي    nom
زرعة    nom
زريع    nom
زريق    nom
زفر nom
زكريا   nom
زكرياء  nom
زمعة    nom
زميل    nom
زنباع   nom
زنفل    nom
زهدم    nom
زهرة    nom
زهره    nom
زهير    nom
زوجته   nom
زياد    nom
زيادة   nom
زيد nom
زيد مناة    nom
زينب    nom
سائبة   nom
سابط    nom
سابق    nom
سابور   nom
سارة    nom
سالم    nom
سالما   nom
سباع    nom
سبرة    nom
سبيع    nom
سبيعة   nom
سحامة   nom
سحيم    nom
سخبرة   nom
سراء    nom
سراج    nom
سرار    nom
سراقة   nom
سريج    nom
سريع    nom
سس  nom
سعاد    nom
سعد nom
سعدان   nom
سعدى    nom
سعدي    nom
سعر nom
سعوة    nom
سعيد    nom
سعيد سعيد   nom
سعيدا   nom
سعير    nom
سفيان   nom
سكين    nom
سلام    nom
سلامة   nom
سلمان   nom
سلمة    nom
سلمى    nom
سلمي    nom
سليط    nom
سليم    nom
سليمان  nom
سليمان الأسود   nom
سماك    nom
سمرة    nom
سمعان   nom
سملى    nom
سمى nom
سمي nom
سمية    nom
سمير    nom
سميط    nom
سميع    nom
سنان    nom
سنبر    nom
سنين    nom
سهاب    nom
سهل nom
سهلة    nom
سهم nom
سهيل    nom
سواء    nom
سواد    nom
سوادة   nom
سوار    nom
سودة    nom
سويد    nom
سويدة   nom
سيار    nom
سياه    nom
سيدان   nom
سيرين   nom
سيف nom
شاذ nom
شبابة   nom
شباك    nom
شبة nom
شبث nom
شبل nom
شبيب    nom
شبيل    nom
شتير    nom
شجاع    nom
شداد    nom
شراحيل  nom
شرحبيل  nom
شرقى    nom
شرقي    nom
شريح    nom
شريق    nom
شريك    nom
شعبة    nom
شعثاء   nom
شعيب    nom
شعيث    nom
شفعة    nom
شفى nom
شفي nom
شقيق    nom
شكل nom
شمر nom
شمعون   nom
شمغون   nom
شمير    nom
شميسة   nom
شميط    nom
شميل    nom
شنتم    nom
شهاب    nom
شهر nom
شونير   nom
شويس    nom
شيبان   nom
شيبة    nom
شيرزاد  nom
شييم    nom
صاعد    nom
صالح    nom
صبيح    nom
صخر nom
صدقة    nom
صدى nom
صدي nom
صرد nom
صعصعة   nom
صفوان   nom
صفية    nom
صلة nom
صليح    nom
صميتة   nom
صهبان   nom
صهبة    nom
صهيب    nom
صهيبة   nom
صيفى    nom
صيفي    nom
ضبارة   nom
ضباعة   nom
ضبة nom
ضبيعة   nom
ضرار    nom
ضريب    nom
ضمام    nom
ضمرة    nom
ضمضم    nom
ضمعج    nom
ضميرة   nom
طارق    nom
طالب    nom
طاوس    nom
طحلاء   nom
طخفة    nom
طرفة    nom
طريف    nom
طعمة    nom
طلحة    nom
طلحة الطلحات    nom
طلق nom
طليق    nom
طهمان   nom
طود nom
طيسلة   nom
ظالم    nom
ظليم    nom
ظهير    nom
عائذ    nom
عائذ الله   nom
عائش    nom
عائشة   nom
عابس    nom
عاتكة   nom
عازب    nom
عاصم    nom
عافية   nom
عامر    nom
عباءة   nom
عبادة   nom
عباس    nom
عباية   nom
عبثر    nom
عبد الأسد   nom
عبد الأعلى  nom
عبد الأعلي  nom
عبد الأكبر  nom
عبد الأكرم  nom
عبد البر    nom
عبد الجبار  nom
عبد الجليل  nom
عبد الحكم   nom
عبد الحكيم  nom
عبد الحميد  nom
عبد الحى    nom
عبد الحي    nom
عبد الخالق  nom
عبد الخبير  nom
عبد الرحمن  nom
عبد الرحيم  nom
عبد الرزاق  nom
عبد السلام  nom
عبد الصمد   nom
عبد العزيز  nom
عبد العظيم  nom
عبد الغفار  nom
عبد الغنى   nom
عبد الغني   nom
عبد القاهر  nom
عبد القدوس  nom
عبد الكبير  nom
عبد الكريم  nom
عبد الله    nom
عبد المؤمن  nom
عبد المتعال nom
عبد المجيد  nom
عبد المطلب  nom
عبد الملك   nom
عبد المنعم  nom
عبد المهيمن nom
عبد النور   nom
عبد الواحد  nom
عبد الوارث  nom
عبد الوهاب  nom
عبد خير nom
عبد ربه nom
عبد شمس nom
عبد مناف    nom
عبد ويه nom
عبدة    nom
عبده    nom
عبيد    nom
عبيد الله   nom
عبيدة   nom
عتاب    nom
عتبان   nom
عتبة    nom
عتى nom
عتي nom
عتيبة الضرير    nom
عتيك    nom
عثام    nom
عثمان   nom
عثيم    nom
عجرة    nom
عجلان   nom
عجير    nom
عدى nom
عدي nom
عديسة   nom
عذافر   nom
عراك    nom
عرباض   nom
عربى    nom
عربي    nom
عرزم    nom
عرعرة   nom
عرفجة   nom
عروة    nom
عريب    nom
عزرة    nom
عسل nom
عصام    nom
عصمة    nom
عطاء    nom
عطارد   nom
عطاف    nom
عطية    nom
عفان    nom
عفير    nom
عفيف    nom
عقار    nom
عقبة    nom
عقيل    nom
عقيلة   nom
عكراش   nom
عكرمة   nom
علاج    nom
علاق    nom
علاقة   nom
علباء   nom
علقمة   nom
علقمى   nom
علي nom
عليا    nom
علية    nom
عمار    nom
عمارة   nom
عمة له  nom
عمر nom
عمران   nom
عمرة    nom
عمرو    nom
عمش nom
عمير    nom
عميرة   nom
عنبر    nom
عنبسة   nom
عنترة   nom
عوان    nom
عوسجة   nom
عوف nom
عون nom
عويج    nom
عويم    nom
عويمر   nom
عياش    nom
عياض    nom
عيذ الله    nom
عيسى    nom
عيسي    nom
عيينة   nom
غالب    nom
غانم    nom
غبطة    nom
غرفة    nom
غرية    nom
غزوان   nom
غزية    nom
غزيلة   nom
غسان    nom
غضيف    nom
غطيف    nom
غلاق    nom
غنام    nom
غنيم    nom
غياث    nom
غيلان   nom
فائد    nom
فاتك    nom
فاختة   nom
فاطمة   nom
فجيع    nom
فديك    nom
فرات    nom
فراس    nom
فرج nom
فرقد    nom
فروة    nom
فروخ    nom
فسيلة   nom
فضاء    nom
فضالة   nom
فضة nom
فضيل    nom
فطر nom
فلفل    nom
فلفلة   nom
فليت    nom
فيروز   nom
قابوس   nom
قارظ    nom
قباث    nom
قبيصة   nom
قتاد ة  nom
قتادة   nom
قتيبة   nom
قتيلة   nom
قثم nom
قحافة   nom
قدامة   nom
قران    nom
قرة nom
قرثع    nom
قرصافة  nom
قرظة    nom
قرفة    nom
قريبة   nom
قزعة    nom
قزمان   nom
قسامة   nom
قسيم    nom
قشير    nom
قضاعة   nom
قطبة    nom
قطن nom
قعنب    nom
قليب    nom
قمير    nom
قنان    nom
قهزاذ   nom
قهيد    nom
قيس nom
قيلة    nom
كاسب    nom
كامل    nom
كبشة    nom
كبير    nom
كبيشة   nom
كدام    nom
كرب nom
كردوس   nom
كرز nom
كريب    nom
كريم    nom
كريمة   nom
كعب nom
كلاب    nom
كلثم    nom
كلثوم   nom
كلدة    nom
كليب    nom
كميل    nom
كناز    nom
كنانة   nom
كهمس    nom
كهيل    nom
كيسان   nom
كيسة    nom
لؤلؤة   nom
لاحق    nom
لبابة   nom
لبيد    nom
لتميم   nom
لجلاج   nom
لقمان   nom
لقيط    nom
لمازة   nom
لهيعة   nom
ليث nom
ليلى    nom
ليلي    nom
ليلى مولاة  nom
مؤثر    nom
مؤمل    nom
مأمون   nom
مابنة   nom
ماجة    nom
ماعز    nom
مافنة   nom
مالك    nom
مالك الدار  nom
ماهان   nom
مبارك   nom
مبشر    nom
مجاشع   nom
مجاعة   nom
مجالد   nom
مجاهد   nom
مجزأة   nom
مجمع    nom
مجيبة   nom
محارب   nom
محاضر   nom
محبوب   nom
محجن    nom
محدوج   nom
محرر    nom
محرز    nom
محرش    nom
محرم    nom
محصن    nom
محفوظ   nom
محل nom
محمد    nom
محمود   nom
محيريز  nom
محيصة   nom
مخارق   nom
مخاشن   nom
مختار   nom
مخراق   nom
مخرش    nom
مخرمة   nom
مخزم    nom
مخلد    nom
مخمر    nom
مخنف    nom
مخول    nom
مدرك    nom
مدنى    nom
مدني    nom
مرار    nom
مرة nom
مرتثد   nom
مرثد    nom
مرجانة  nom
مرجى    nom
مرجي    nom
مرحب    nom
مرحوم   nom
مرداس   nom
مرزوق   nom
مرقع    nom
مروان   nom
مرى nom
مريم    nom
مزاحم   nom
مزيدة   nom
مسافر   nom
مسافع   nom
مساك    nom
مساور   nom
مسة nom
مستلم   nom
مستور   nom
مسحاج   nom
مسرة    nom
مسروح   nom
مسروق   nom
مسروقا  nom
مسعدة   nom
مسعر    nom
مسعود   nom
مسقلة   nom
مسكين   nom
مسلم    nom
مسلمة   nom
مسهر    nom
مسيكة   nom
مشاش    nom
مشرح    nom
مشعث    nom
مصبح    nom
مصدع    nom
مصدق    nom
مصرف    nom
مصعب    nom
مصفح    nom
مضارب   nom
مضر nom
مضرب    nom
مطر nom
مطرح    nom
مطرف    nom
مطعم    nom
مطهر    nom
مطير    nom
مطيع    nom
مظاهر   nom
مظفر    nom
معاذ    nom
معاذ بن جبل nom
معاذة   nom
معارك   nom
معان    nom
معاوية  nom
معبد    nom
معتب    nom
معتمر   nom
معدان   nom
معدى    nom
معدي    nom
معرف    nom
معروف   nom
معقل    nom
معلى    nom
معلي    nom
معمر    nom
معن nom
معيقيب  nom
معين    nom
مغراء   nom
مغراء العيذى    nom
مغراء العيذي    nom
مغفل    nom
مغول    nom
مغيث    nom
مغيرة   nom
مقاتل   nom
مقاعس   nom
مقدم    nom
مقسم    nom
مقلاص   nom
مكتوم   nom
مكحول   nom
مكحولا  nom
مكرم    nom
مكى nom
مكي nom
ملازم   nom
ملقام   nom
مليكة   nom
ممطور   nom
منبعث   nom
منبه    nom
منبوذ   nom
منجاب   nom
منجوف   nom
منذر    nom
منصور   nom
منظور   nom
منقذ    nom
منهال   nom
منية    nom
منير    nom
منيع    nom
مهاجر   nom
مهدى    nom
مهدي    nom
مهران   nom
مهنا    nom
مهند    nom
مورق    nom
موسى    nom
موسي    nom
موهب    nom
ميزان   nom
ميسر    nom
ميسرة   nom
ميمون   nom
ميمونة  nom
ميناء   nom
نائل    nom
نابت    nom
نابل    nom
ناتل    nom
ناجية   nom
ناشرة   nom
ناصح    nom
ناعم    nom
نافع    nom
نافعا   nom
ناهية   nom
نباتة   nom
نبهان   nom
نبيح    nom
نبيشة   nom
نبيط    nom
نبيه    nom
نجدة    nom
نجى nom
نجي nom
نجيح    nom
نجيد    nom
ندبة    nom
نذير    nom
نزار    nom
نسائى   nom
نسائي   nom
نسر nom
نسيب    nom
نسيبة   nom
نسير    nom
نشيط    nom
نصر nom
نصير    nom
نضربة   nom
نضرة    nom
نضلة    nom
نضير    nom
نعيم    nom
نفير    nom
نفيع    nom
نفيل    nom
نقادة   nom
نقيب    nom
نقيد    nom
نمران   nom
نملة    nom
نمير    nom
نميلة   nom
نهار    nom
نهشل    nom
نهيك    nom
نوح nom
نوف nom
نوفل    nom
نويفع   nom
نيار    nom
هارون   nom
هاشم    nom
هانىء   nom
هبيرة   nom
هجيمة   nom
هدبة    nom
هذيل    nom
هذيم    nom
هرقل    nom
هرم nom
هرمز    nom
هرمى    nom
هرمي    nom
هرير    nom
هريم    nom
هزال    nom
هزيل    nom
هشام    nom
هشيم    nom
هصان    nom
هلال    nom
هلقام   nom
همام    nom
هناد    nom
هنام    nom
هنان    nom
هند nom
هنى nom
هني nom
هنيدة   nom
هود nom
هوذة    nom
هولة    nom
هياج    nom
وائل    nom
وابصة   nom
واثلة   nom
وادع    nom
واسع    nom
واصل    nom
واقد    nom
واهب    nom
وبر nom
وبرة    nom
وحشى    nom
وحشي    nom
وراد    nom
ورازة   nom
ورد nom
ورقاء   nom
وزير    nom
وساج    nom
وعلة    nom
وفاء    nom
وقاء    nom
وقاص    nom
وقدان   nom
وكيع    nom
وليدة   nom
وهب nom
وهبان   nom
وهيب    nom
ياسين   nom
يحمد    nom
يحنس    nom
يحيى    nom
يحيي    nom
يريم    nom
يزداد   nom
يزيد    nom
يسار    nom
يساف    nom
يسرة    nom
يسير    nom
يسيرة   nom
يسيع    nom
يعقوب   nom
يعلى    nom
يعلي    nom
يعيش    nom
يقظان   nom
يمان    nom
يوسف    nom
يونس    nom
أبا القاسم صلى الله عليه و سلم  rasoul
أبا القاسم صلى الله عليه وسلم   rasoul
النبي   rasoul
النبي الصالح    rasoul
النبي صلى ا لله عليه و سلم  rasoul
النبي صلى ا لله عليه وسلم   rasoul
النبي صلى الله عليه و سلم   rasoul
النبي صلى الله عليه وسلم    rasoul
حبي صلى الله عليه و سلم rasoul
حبي صلى الله عليه وسلم  rasoul
رسول ا لله صلى الله عليه و سلم  rasoul
رسول ا لله صلى الله عليه وسلم   rasoul
رسول الله   rasoul
رسول الله صلى  الله عليه وسلم   rasoul
رسول الله صلى الله عليه rasoul
رسول الله صلى الله عليه و سلم   rasoul
رسول الله صلى الله عليه وسلم    rasoul
رسوله   rasoul
رسوله صلى الله عليه وسلم    rasoul
لنبي صلى الله عليه و سلم    rasoul
محمد صلى الله عليه وسلم rasoul
محمدا رسول الله rasoul
محمدا صلى الله عليه و سلم   rasoul
محمدا صلى الله عليه وسلم    rasoul
"""
TEXT1 = u"""
نبي الله    rasoul
نبي الله صلى الله عليه وسلم rasoul
نبيه صلى الله عليه وسلم rasoul
اسمه    Ma3rouf
اسمه :  Ma3rouf
اسمها   Ma3rouf
المعروف ب   Ma3rouf
قيل إنه Ma3rouf
قيل يقال له Ma3rouf
كان اسمه    Ma3rouf
لقبه    Ma3rouf
هو  Ma3rouf
هو :    Ma3rouf
هي  Ma3rouf
و اسمه  Ma3rouf
و لقبه  Ma3rouf
و هو    Ma3rouf
و يقال له   Ma3rouf
واسمه   Ma3rouf
وهو Ma3rouf
يعرف ب  Ma3rouf
يعنون   Ma3rouf
يعني    Ma3rouf
يقال له Ma3rouf
يقال لها    Ma3rouf
يلقب    Ma3rouf
يلقب ب  Ma3rouf

[ رضي الله عنه ]    Tardhia
[ رضي الله عنها ]   Tardhia
أم المؤمنين Tardhia
أم المؤمنين رضى الله تعالى عنها Tardhia
رضى الله   تعالى عنه    Tardhia
رضى الله تعالى عنه  Tardhia
رضى الله تعالى عنها Tardhia
رضى الله تعالى عنهم Tardhia
رضى الله تعالى عنهما    Tardhia
رضي الله عنه    Tardhia
رضي الله عنها   Tardhia
رضي الله عنهما  Tardhia
"""

TEXT2 = u"""
الأبيض  sea
الأبيض-المتوسط  sea
الأحساء city
الأحمدي city
الأحمر  sea
الأدرياتيكي sea
الأربعين    city
الأرجنتين   country
الأردن  country
الأزور  city
الأسود  sea
الأصفر  sea
الأطلسي ocean
الأطلنطي    ocean
الأغواس city
الأغواط city
الأقصر  city
الأمازون    river,region
الأمم-الجنوبية  city
الأنبار city
الأندلس city
الأنصارية   city
الأوسط  sea
الأيرلندي   sea
الأيوني sea
الإبراهيمية city
الإسكندرية  city
الإسماعيلية city
الإكوادور   country
الإمارات    country
الباب   city
البابلية    city
الباجور city
الباحة  city
الباريزو    city
البازورية   city
الباسك  city
الباطنة city
البالياري   sea
البترون city
البحر-الأحمر    city
البحرين country
البحيرة city
البداري city
البدرشين    city
البديع  city
البرازيل    country
البرتغال    country
البرغلية    city
البرلس  city
البرهامة    city
البريمي city
البساتين    city
البصرة  city
البطنان city
البطيشية    city
البعلية city
البقاع  city
البقيعة city
البلطيق sea
البلينا city
البندقية    city
البنغال sea
البهاما country
البوثنياني  sea
البوران sea
البوسنة-والهرسك country
البوكمال    city
البوليفار   city
البويرة city
البياض  city
البيسارية   city
البيض   city
البيضاء city
التبت   city
التبين  city
الترارزة    city
التشيك  country
التشيلي sea
التل-الكبير city
التليل  city
التيراني    sea
الجبل-الأسود - مونتينيغرو   country
الجبيل  city
الجبين  city
الجديدة city
الجزائر country,capital
الجفارة city
الجفرة  city
الجفير  city
الجلفة  city
الجمالية    city
الجمهورية-العربية-الصحراوية-الديمقراطية country
الجميجمة    city
الجميلية    city
الجناين city
الجنبية city
الجنينة city
الجهراء city
الجوف   city
الجيزة  city
الحاج   city
الحاصباني   river
الحاكور city
الحامول city
الحامي  city
الحجاز  city
الحجرية city
الحد    city
الحديدة city
الحرير  city
الحزم   city
الحسكة  city
الحسنة  city
الحسيمة city
الحسينية    river
الحفار  river
الحلوسية    city
الحمصية city
الحميرة city
الحنيّة city
الحورة  city
الحوش   city
الحوشب  city
الحويش  city
الخابور river
الخارجة city
الخازر  river
الخانكة city
الخبر   city
الخدرة  city
الخرايب city
الخربة  city
الخرسعة city
الخرطوم capital
الخريطيات   city
الخضيرة river,region
الخليفة city
الخليل  city
الخميسات    city
الخوخة  city
الخور   city
الخوصر  river
الخيام  city
الداخلة city
الدار-البيضاء   city
الدامر  city
الدامور city
الداودية    city
الدبابية    city
الدحيل  city
الدراز  city
الدريب  city
الدغلة  city
الدفنة  city
الدقهلية    city
الدقي   city
الدلب   city
الدلنجات    city
الدمازين    city
الدمام  city
الدنمارك    country
الدوحة  capital
الدور   city
الدوسة  city
الدومنيكان  country
الدوير  city
الدويم  city
الدير   city
الذخيرة city
الراشيدية   city
الرأس-الأخضر - كاب-فيردي    country
الرباط  capital
الرحمانية   city
الرفاع  city
الرقة   city
الرملة  city
الروضة  city
الرويس  city
الرياض  capital
الريان  city
الريحان city
الريحانية   city
الزاب   river
الزاوية city
الزاوية-الحمراء city
الزبارة city
الزرارية    city
الزرقا  city
الزرقاء city
الزقازيق    city
الزلاق  city
الزلوطية    city
الزنج   city
الزهراني    city
الزواريب    city
الزويرات    city
الزيتون city
الساحل  city
الساعد  city
الساقية city
السد    city
السراغنة    city
السعودية    country
السفيرة city
السقحة  river
السقية  city
السكسكية    city
السلام  city
السلط   city
السلطانية   city
السلفادور   country
السلمانية   city
السليمانية  city
السنبلاوين  city
السند   city
السنطة  city
السنغال country
السهل   city
السوباط river
السودان country
السويب  river
السويد  country
السويس  sea,region
السويسة city
السويفية    city
السيّاد city
السيدة-زينب city
السيف   city
السيم   city
الشارقة city
الشـحانية   city
الشحر   city
الشرابية    city
الشرقية city
الشعيتية    city
الشفت   city
الشلف   city
الشمال  sea,region
الشهابية    city
الشهداء city
الشوف   city
الشيخ-زويد  city
الشيخ-محمد  city
الصالحية    city
الصرفند city
الصف    city
الصنوبر city
الصواني city
الصومال country
الصويرة city
الصين   country
الضالع  city
الضعين  city
الضنية  city
الطائف  city
الطارف  city
الطفيلة city
الطور   city
الطيبة  city
الطيرة  city
الطيري  city
الظاهرة city
العاصي  river
العامرية    city
العبدة  city
العدلية city
العدوة  city
العرائش city
العراق  country
العرب   sea
العربي  sea,region
العريش  city
العزبة  city
العزيزية    city
العسيرات    city
العشار  river
العقبة  sea,region
العكر   city
العماير city
العمرة  city
العوابل city
العوجا  river
العوينات    city
العياط  city
العين-السخنة    city
العيون  capital,region
الغابون country
الغازية city
الغانج  river
الغراف  river
الغرافة city
الغربية city
الغردقة city
الغريفة city
الغرينادينز city
الغزيلة city
الغنايم city
الغندورية   city
الغويرية    city
الغيضة  city
الفاتح  city
الفاتيكان   country,capital
الفاشر  city
الفتح   city
الفجيرة city
الفحيحيل    city
الفرات  river
الفرافرة    city
الفرديس city
الفرض   city
الفروانية   city
الفشن   city
الفقيه-بنصالح   city
الفلبين country
الفنيدق city
الفيكة  city
الفيوم  city
القادسية    city
القامشلي    city
القاهرة capital
القبيات city
القدس   capital
القديس-توما city
القرقف  city
القرم   city
القرنة  city
القرية  city
القشلق  city
القصاصين    city
القصرين city
القصيبة city
القصير  city
القصيم  city
القضارف city
القضيبية    city
القعقور city
القفول  city
القلمون city
القليعة city
القليلة city
القليوبية   city
القناطر-الخيرية city
القنطرة city
القنيطرة    city
القوزح  city
القيروان    city
القيطع  city
الكاريبي    sea
الكاف   city
الكاميرون   country
الكحلاء river
الكرخة  river
الكرعانة    city
الكرك   city
الكرنتينا   city
الكسارة river
الكفرة  city
الكفور  city
الكفير  city
الكلخة  city
الكواشرة    city
الكورة  city
الكورنيش    city
الكوفة  city
الكونغو country
الكونغو-الديمقراطية - زائير country
الكويت  country,capital
اللؤلؤ  river
اللاذقية    city
اللحية  city
اللد    city
اللعويسية   river
الله-أباد   city
اللوبية city
الليغوري    sea
الليلكي city
الماحوز city
المالكية    city
المانش  sea
المباركية   city
المتن   city
المثنى  city
المجادل city
المجدل  city
المجر - هنغاريا country
المجيدل city
المحابشة    city
المحرق  city
المحطة  city
المحفد  city
المحلة-الكبرى   city
المحمدية    city
المحمرة city
المحمودية   city
المحويت city
المحيدلة    city
المدية  city
المدينة-المنورة city
المراغة city
المرة   city
المرج   city
المرجان sea
المرخ   city
المرخية city
المرقب  city
المروانية   city
المسيسبي    river
المشرح  river
المشهد  city
المطرفة city
المطرية city
المعادي city
المعامير    city
المعمرية    city
المغار  city
المغرب  country
المفرق  city
المقطم  city
المكسيك country
المكلا  city
المكنونية   city
المملكة-المتحدة - بريطانيا - إنجلترا    country
المناقل city
المنامة capital
المنزلة city
المنستير    city
المنشاة city
المنصورة    city
المنصوري    city
المنوفية    city
المنيا  city
المهدية city
المهرة  city
المهندسين   city
الموسكي city
الميت   sea
الميدان city
الميرة  city
الميسيسيبي  city
الناصرة city
الناصرية    city
الناظور city
الناقورة    city
النبطية city
النبي-شيت   city
النبيه-صالح city
النجارية    city
النجف   city
النرويج country
النريجات    city
النزهة  city
النصرانية   city
النعامة city
النعيم  city
النفاخية    city
النفيسة city
النمسا  country
النهر   city
النوارة city
النوبارية-الجديدة   city
النورة  city
النويدرات   city
النيجر  country
النيل   river
النيل-المندرس   river
الهبريدز    sea
الهد    city
الهرمل  city
الهضبات city
الهلالية    city
الهملة  city
الهند   country
الواحات city
الواحات-البحرية city
الوادي  city
الوادي-الجديد   city
الواسطى city
الوايلي city
الوزاني city
الوسطى  city
الوعب   city
الوقف   city
الوكرة  city
الولايات-المتحدة - أمريكا   country
اليابان country
اليرموك river
اليمن   country
اليوسفية    city
اليونان country
آبلدورن city
آبوي    city
آتشيه   city
آخال    city
آخن city
آرال    sea
آرتا    city
آرهوس   city
آزوف    sea
آسفي    city
آسيا    continent
آسيان   organization
آغلال   city
آقداش   city
آقدام   city
آقستافا city
آقسو    city
آكرن    city
آلبورغ  city
آمور    river
آن-لا-راي   city
آنا city
آنابار  city
آنسي    city
آنهوي   city
آوغسبورغ    city
آوموري  city
آيتشي   city
آيجا-إي-لي-تاي  city
آيراي   city
آيزنشتات    city
آيسلندا country
آيندهوفن    city
آيوا    city
آيوو    city
أباتو   city
أباكو   city
أبامبا  city
أبخ city
أبخازيا country
أبردين  city
أبروتسو city
أبشواي  city
أبشوران city
أبشى    city
أبلاهوي city
أبلاوا  city
أبنوب   city
أبها    city
أبو-المطامير    city
أبو-تشت city
أبو-تيج city
أبو-حماد    city
أبو-حمص city
أبو-شاش city
أبو-صوير    city
أبو-قرقاص   city
أبو-كبير    city
أبو-لحية    river
أبوجا   capital
أبوريماك    city
أبوظبي  capital
أبوفيان city
أبوليما city
أبومي   city
أبونخلة city
أبيا    capital
أبيدجان city
أبين    city
أبينزيل-أوسيرهودن   city
أبينزيل-إينرهودن    city
أتابيو  city
أتاكاما city
أتاكورا city
أتاكونغا    city
أتسينانانا  city
أتشر    city
أتلانتيدا   city
أتلانتيك    city
أتوا    city
أتيكا   city
أثيناآخايا  capital
أجا city
أجاديز  city
أجان    city
أجانتا  city
أجد-عبرين   city
أجينبي  city
أحمد-أباد   city
أحمد-بور-شرقية  city
أخالتسيخي   city
أخميم   city
أداماوا city
أدرار   city
أدرار-سطف   city
أدمور   city
أدو city
أديس-أبابا  capital
أديليد  city
أذربيجان    country
أذربيجان-الشرقية    city
أذربيجان-الغربية    city
أراتشينوفو  city
أراد    city
أرارات  city
أراس    city
أراغاتسوتن  city
أراغون  city
أرافورا sea
أراكاجو city
أراوكانيا   city
أربورغ  city
أربيل   city
أرتاشات city
أرتيبونيت   city
أرتيغاس city
أرتيك   city
أرجاو   city
أرجنتوي city
أرخبيل-غالاباغوس    city
أردبيل  city
أرده    city
أردوباد city
أردون   city
أرزون   city
أرزي    city
أرض-الصومال - صوماليلاند    country
أرعتا   city
أرغوستولي   city
أرغوليذا    city
أرغون   river
أرفيل   city
أركاديا city
أركنسو  city
أركونسكايا-موزدوك   city
أرلنغتون    city
أرلينغتون   city
أرمافير city
أرمينيا country
أرندال  city
أرنهيم  city
أرنون   city
أروزكان city
أروس    city
أروسا   city
أروشا   city
أرومية  sea
أرونجال-براديش  city
أريانة  city
أريحا   city
أريزونا city
أريكيبا city
أزوا    city
أزوا-دي-كومبوستيلا  city
أزواي   city
أزوف    sea
أسام    city
أساو    city
أسبرطة  city
أستارا  city
أستراخان-أوبلاست    city
أستراليا    country
أستلي   city
أسطانا  capital
أسطون   river
أسكيران city
أسلوت   city
أسماط   city
أسمرة   capital
أسن city
أسنابروك    city
أسواق-بيروت city
أسوان   city
أسونسيون    capital
أسيوط   city
أشتاراك city
أشمون   city
أشيرول  city
أضنة    city
أطار    city
أطسا    city
أطفيح   city
أطلانطس continent
أطلنطا  city
أغادير  city
أغواسكالينتس    city
أغوردات city
أغوز    city
أغيوس-نيكولاوس  city
أفابت   city
أفجويي  city
أفرو-أوراسيا    continent
أفريقيا continent
أفريقيا-الوسطى  country
أفغانستان   country
أفقا    city
أفيرو   city
أفيغا   city
أفينيون city
أقجه-ادي    city
أكادير  city
أكجوجت  city
أكرا    capital
أكرانيس city
أكرة    city
أكرشوس  city
أكروم   city
أكرون   city
أكري    city
أكسفورد city
أكلينز  city
أكوا    city
أكوافيفا    city
أكوريري city
أكيتا   city
ألاباما city
ألاسكا  city
ألاغير  city
ألاك    city
ألانيا  country
ألايباتا    city
ألبا-يوليا  city
ألباني  city
ألبانيا country
ألبختن  city
ألبرتا  city
ألبرز   city
ألبكركي city
ألبوكركه    city
ألبي    city
ألبيرفيل    city
ألتا    city
ألتا-فيراباز    city
ألتو-باراغواي   city
ألتو-بارانيا    city
ألطاي-كراي  city
ألكسو   organization
ألكمار  city
ألماطي  city
ألمانيا country
ألميري  city
ألوترا-مانغورو  city
ألور-سيتار  city
أليبوري city
أليتس   city
أليكساندروبولي  city
أليكساندريا city
أم-الأفاعي  city
أم-البواقي  city
أم-الجماجم  city
أم-الحصم    city
أم-الرشراش  city
أم-الزبار   city
أم-الفحم    city
أم-القيوين  city
أم-المرادم  city
أم-المقارين city
أم-النمل    city
أم-أعبيرية  city
أم-باب  city
أم-صلال-علي city
أم-صلال-محمد    city
أم-عوينة    city
أم-نخلة river
أمابا   city
أمازوناس    city
أمامبيا city
أمباتو  city
أمرسفورت    city
أمريكا-الجنوبية continent
أمريكا-الشمالية continent
أمستردام    capital
أمعين   city
أمفيسا  city
أمنات-تشاروين   city
أمهرة   city
أمهرست  city
أمور    river
أموروني-مانيا   city
أموندسن sea
أميان   city
أمية    city
أميون   city
أن-جيانج    city
أنابوليس    city
أنالامانجا  city
أنالانجيروفو    city
أناهايم city
أنتاركتيكا  continent
أنتاناناريفو    capital
أنتسيرانانا city
أنتوفاجاستا city
أنتويرب city
أنتيب   city
أنتيبوكا    city
أنتيبولو    city
أنتيغوا-وباربودا    country
أنجمينا capital
أنجوان  city
أنجولا  country
أندامان sea
أندرا-براديش    city
أندروس  city
أندلوسيا    city
أندمان-و-نيكوبار    city
أندورا  country
أندورا-لافيلا   capital
أنديجان city
أنسخدي  city
أنصار   city
أنطاكيا city
أنطاليا city
أنطلياس city
أنغ-ثونغ    city
أنغارا  river
أنغاور  city
أنغوليم city
أنقرة   capital
أنكاش   city
أنكوريج city
أنكونا  city
أنهالت  city
أنوبون  city
أنوسي   city
أنيبيريانوران   city
أنيتان  city
أهواشابان   city
أوابك   organization
أواكساكا    city
أوبانجي city
أوبرهاوزن   city
أوبسالا city
أوبك    organization
أوبلاند city
أوبولسكي    city
أوبولو  city
أوبي    river
أوت-أوجوي   city
أوتاجو  city
أوتار-أنتشال    city
أوتار-براديش    city
أوتاراديت   city
أوتاوا  capital
أوتحوزوندجوبا   city
أوترخت  city
أوتيم   city
أوجادين city
أوجار   city
أوجاين  city
أوجوي-أفيندو    city
أوجوي-لولو  city
أوجيلانغ    city
أوخريد  city
أوخوتسك sea
أودار-ميانتشياي city
أوداغست city
أودل    city
أودمورتيا   city
أودنسه  city
أودومكساي   city
أوديسا  city
أوراديا city
أوراسيا continent
أورانج-واك  city
أورتا-كور   city
أوردينو city
أورشوفا city
أورغانش city
أورغواي country
أورگنچ  city
أورلاندو    city
أورليون city
أوروبا  continent
أورورا  city
أوروميا city
أوريانا city
أوريبرو city
أوريسند sea
أوريغون city
أوريليا city
أورينبرغ-أوبلاست    city
أورينبورغ   city
أوزات-لو-كومبيلي    city
أوزبكستان   country
أوساكا  city
أوست-أغدار  city
أوستا   city
أوسترافا    city
أوسترغوتلاند    city
أوستفولد    city
أوستن   city
أوسلو   capital
أوسهيكوتو   city
أوسولوتان   city
أوسيتيا-الجنوبية    country
أوسير   city
أوسيما  city
أوش city
أوشانا  city
أوشاوا  city
أوغندا  country
أوغوستا city
أوفا    city
أوفرآيزل    city
أوقيانوسيا  continent
أوكافانغو   city
أوكايالي    city
أوكاياما    city
أوكتيبيك    city
أوكرانيا    country
أوكلاند city
أوكلاهوما   city
أوكوسي-أمبينو   city
أوكيناوا    city
أولاد-التايمة   city
أولاد-صقر   city
أولان-باتور capital
أولاند  city
أولانشو city
أولجي   city
أولدنبورغ   city
أولدهام city
أولستر  city
أولسن   city
أولم    city
أولو    city
أولوموتس    city
أوليسوند    city
أوليمبيا    city
أولينز  city
أوماها  city
أوماهيكي    city
أومبريا city
أومسك   city
أومسك-أوبلاست   city
أوموساتي    city
أونتاريو‏   city
أونجوجا city
أونروا  organization
أونس    city
أونو    city
أوهانغوينا  city
أوهايو  city
أوهريد  city
أويتا   city
أويدا   city
أويسا   city
أويغه   city
أويمي   city
أوين-ساوند  city
أياكوتشو    city
أيداهو  city
أيرلندا country
أيسلبن  city
أيطو    city
أيلو    city
أيميليك city
أينارو  city
أيهة    city
إب  city
إبسويتش city
إبفيل   city
إبنبورن city
إبيروس  city
إبينال  city
إتسيمو-اتسينانانا   city
إتسيمو-إندريفانا    city
إثيوبيا country
إجمياتسين   city
إجيفان  city
إدفو    city
إدكو    city
إدلب    city
إدمنتون city
إدنبرة  city
إده city
إذيسا   city
إربد    city
إرتريا  country
إرفورت  city
إركوتسك-أوبلاست city
إركي    city
إرلنجن  city
إرميرا  city
إرونغو  city
إريكوب  city
إزمير   city
إسبانيا country
إسبايات city
إسبو    city
إسبيريتو-سانتو  city
إستونيا country
إستوير  city
إستيفن  city
إسدود   city
إسرائيل country
إسطنبول city
إسكالدس-إنجوردنى    city
إسكتلندا    city
إسكندرونة   city
إسكيله  city
إسلام-أباد  capital
إسماعيلي    city
إسميرالداس  city
إسن city
إسوجياس city
إسيك-كول    sea
إشبيلية city
إصفهان  city
إفروس   city
إفريتانيا   city
إكسوما  city
إكسيانج-خوانج   city
إكسيتر  city
إكسينكورت   city
إل-إييرو    city
إل-باسو city
إل-بروغريسو city
إل-سيبو city
إلباسان city
إلغين   city
إلفسينا city
إلوكوس  city
إلياس-بينيا city
إليزي   city
إليس    city
إلينوي  city
إليوت-لايك  city
إليوثيرا    city
إمبابة  city
إمبابورا    city
إمبالمي city
إمدن    city
إميليا-رومانيا  city
إناغوا  city
إنتري-ريوس  city
إنجمينا city
إندبندنسيا  city
إندروي  city
إندونيسيا   country
إنديانا city
إنديانابوليس    city
إنسبروك city
إنسخيدي city
إنغا    city
إنغولشتات   city
إنفركارجل   city
إنفه    city
إنكامب  city
إنهامبين    city
إهدن    city
إهمج    city
إهناسيا city
إهيمه   city
إوسترسوند   city
إيبادان city
إيبارا  city
إيباراكي    city
إيبوه   city
إيبيزا  city
إيبين   city
إيتابوا city
إيتاسي  city
إيتاي-البارود   city
إيتوليا-أكارنانيا   city
إيجة    city
إيجوو   city
إيجيفسك city
إيدا-فيرو   city
إيراكليون   city
إيران   country
إيرتيش  river
إيردراي city
إيركوتسك    city
إيرينغا city
إيزابال city
إيزابيل city
إيزابيلا    city
إيسكينتلا   city
إيسه    city
إيسولاسيو-دي-فيوموربوت  city
إيسيسكو organization
إيسيك-كول   city
إيسيكويبو   city
إيشيكاوا    city
إيطاليا country
إيعات   city
إيعال   city
إيفانسفيل   city
إيفانوفارنكيفسك city
إيفورا  city
إيفيا   city
إيفيان  city
إيكا    city
إيكالويت    city
إيل-أورو    city
إيلات   city
إيلام   city
إيليا   city
إيلينجينا   city
إيماثيا city
إيميشلي city
إينا    organization
إينشيري city
إيوا    city
إيواته  city
إيورومبي    city
إييكولان    city
بئر-السبع   city
بئر-العبد   city
با  city
باب-الشعرية city
بابل    city
بابلية  city
بابوا-غينيا-الجديدة country
بابونو  city
بابيك   city
بات-يام city
باتامبانغ   city
باتر    city
باتراس  city
باتراي  city
باتشوكا city
باتكين  city
باتنا   city
باتنة   city
باتوليه city
باتومي  city
باتون-روج   city
باث city
باثوم-ثاني  city
باجة    city
باجندا  city
باخا-فيراباز    city
باخا-كاليفورنيا city
باد-هاغزبورغ    city
بادربورن    city
بادغيس  city
بادفايس city
بادن-بادن   city
بادن-فورتمبيرغ  city
بار-لو-دوك  city
بارا    city
باراغواري   city
باراغواي    country
باراكو  city
باراماريبو  capital
بارانا  river,region
باراهونا    city
بارايبا city
باربار  city
باردا   city
باركيفيل    city
بارنتس  sea
بارنتو  city
بارنزلي city
بارنو   city
بارنول  city
بارو    city
باروالي city
باروم   city
باري    city
باريا   city
باريس   capital
باريسال city
باريش   city
باريلوتشي   city
بازل    city
بازيليكاتا  city
باس sea
باس-ساسندرا city
باسارابياسكا    city
باساري  city
باستازا city
باستيا  city
باستير  capital
باسكو   city
باسوجا  city
باسي    city
باسيغ   city
باشقورتوستان    city
بافاريا city
بافليه  city
بافن    sea
بافوس   city
بافوسام city
بافينج  city
باقة    city
باقة-الغربية    city
باك city
باك-جيانج   city
باك-كان city
باك-ليو city
باكاو   city
باكس-كسكن   city
باكسان  city
باكستان country
باكسي   city
باكو    capital
باكول   city
باكيخانوف   city
بالاتينات   city
بالاكان city
بالاو   country
بالأولي city
بالتسي  city
بالحاف  city
بالك    sea
بالما-دي-مايوركا    city
بالمرستون   city
بالي    city
باليرمو city
باليزو  city
باليكير capital
بالينكي city
باليني  city
باماكو  capital
باماندزي    city
بامبرغ  city
بامندا  city
باميان  city
بان-هوايكساي    city
بانتو   city
بانتياي-مينتشي  city
بانجول  capital
باندا   sea
باندرابوا   city
باندريلي    city
بانسكا-بيستريتسا    city
بانغي   capital
بانكوك  capital
بانلونج city
باني    city
باهوروكو    city
باهيا   city
باي city
بايا-ماري   city
بايات-هامي  city
بايامون city
بايتي   city
بايرويت city
بايسانديو   city
بايكال  sea
بايلين  city
بايمي   city
بايو    city
بايون   city
ببا city
ببنين   city
بتاح-تكفا   city
بتاحي   city
بتخني   city
بتدين-اللقش city
بترومين city
بترون   city
بتعبورا city
بتغرين  city
بتوراتج city
بتول    city
بتوي    city
بتيو    city
بجاية   city
بجه city
بجورا   sea
بحبوش   city
بحرصاف  city
بحصاص   city
بحمدون  city
بحيرة-تنجانيقا  city
بخارى   city
بدبهون  city
بدخشان  city
بدياس   city
بديبا   city
بر-إلياس    city
برابنت  city
براتشواب-خيري-خان   city
براتيسلافا  capital
برادفورد    city
برازافيل    capital
برازيليا    capital
براسلين city
براشوف  city
براشينبوري  city
براغ    capital
براغا   city
براغانسا    city
برافا   city
براق    city
برامبتون    city
براندنبورغ  city
برانيا  city
براوناو-آم-إن   city
براونشفايغ  city
برايا   capital
برايتون city
برايلا  city
بربادوس country
بربارة  city
بربر    city
بربرة   city
بربودا  city
برج-العرب   city
برج-الملوك  city
برج-بو-عريريج   city
برج-حمود    city
برج-رحال    city
برج-قلاويه  city
برجن    city
برجين   city
برحليون city
بردع    city
برستون  city
برشتينا capital
برشلونة city
برشيد   city
برصة    city
برعشيت  city
برعو    city
برغن    city
برفينيتسا   city
برقايل  city
بركاما  city
بركان   city
بركة    city
بركة-السبع  city
برليس   city
برلين   capital
برمانا  city
برمبال-القديمة  city
برمينغهام   city
برن capital
برنغ    sea
برنو    city
بروان   city
برود    city
بروسار  city
بروفيدنس    city
بروكس   city
بروكسل  capital
بروكوبوندو  city
بروناي  country
بروناي-وموارا   city
بري-فينغ    city
بريا-فيار   city
بريتوريا    capital
برّيخ   city
بريدا   city
بريدة   city
بريدج-تاون  capital
بريزبين city
بريزرن  city
بريزي   city
بريزيدنت-هايس   city
بريست   city
بريستول‏    city
بريشوف  city
بريغنز  city
بريفيزا city
بريقع   city
بريليب  city
بريمن   city
بريمورسكي-كراي  city
برينس-ألبرت city
برينسيبي    city
بزبدين  city
بزعون   city
بزمار   city
بزيزا   city
بسابا   city
بستان   city
بسكاي   city
بسكرة   city
بسكنتا  city
بسلان   city
بسمارك  sea,region
بسيتين  city
بسيون   city
بشار    city
بشاور   city
بشتلدا  city
بشري    city
بشكيك   capital
بشمزين  city
بشنوماتي    river
بشنين   city
بصرما   city
بطاران  city
بطحا    city
بطرام   city
بطرماز  city
بطشي    city
بطمة    city
بعاصير  city
بعبدا   city
بعبدات  city
بعذران  city
بعقلين  city
بعلبك   city
بعلول   city
بغداد   capital
بغلان   city
بفالو   city
بفروة   city
بقاع-صفرين  city
بقرقاش  city
بقسطة   city
بقسميّا city
بقعتات  city
بقعكفرا city
بقنايا  city
بكا city
بكاسين  city
بكتيا   city
بكتيكا  city
بكركي   city
بكفتين  city
بكيفا   city
بكين    capital
بلاتيك  city
بلاط    city
بلاغويفغراد city
بلاك-بوينت  city
بلاكبول city
بلانتيري    city
بلانفيل city
بلاوايو city
بلباو   city
بلبيس   city
بلتيمور city
بلجيكا  country
بلخ city
بلخاش   sea
بلد-وين city
بلطيق   sea
بلغاريا country
بلغراد  capital
بلفاست  city
بلفن    city
بلفور   city
بلقاس   city
بلقان   city
بلقان-آباد  city
بلمس    city
بلموبان capital
بلنتي   city
بلنسية  city
بلنغهاوزن   sea
بلوشستان    city
بلوفديف city
بلومفونتين  city
بلومنقتون   city
بلونة   city
بلويشت  city
بلويمفونتاين    city
بليتيو  city
بليدا   city
بليز - هندوراس-البريطانية   country
بليموث  city
بلينو   city
بمحرين  city
بمريم   city
بن-عروس city
بنابل   city
بنادر   city
بنانج   city
بنت-جبيل    city
بنجاب   city
بنجرير  city
بنجشير  city
بندر-سري-بكاوان capital
بنزرت   city
بنسونفيل    city
بنسيلفانيا  city
بنشعي   city
بنعفول  city
بنغازي  city
بنغال   city
بنغالور city
بنغلاديش    country
بنغو    city
بنغيلا  city
بنفورا  city
بنما    country,capital
بنها    city
بنهران  city
بنواتي  city
بنوم-بنه    capital
بنون    city
بنى-عبيد    city
بني-براك    city
بني-جمرة    city
بني-حسن river
بني-حيان    city
بني-سويف    city
بني-شنقول   city
بني-مزار    city
بني-ملال    city
بنيالوكا    city
بنين    country,region
بهاولبور    city
بهنج    city
بهوبال  city
بهيرهوا city
بو-عشيرة    city
بو-غزال city
بو-كواره    city
بو-ماهر city
بوا-فيستا   city
بواتييه city
بوادا   city
بوار    city
بوانت-نوار  city
بواني   city
بوبريسك city
بوبودية-لاسو    city
بوبولو  city
بوبونارو    city
بوبيان  city
بوبيه   city
بوتان   country
بوتراجايا   city
بوتسدام city
بوتسوانا    country
بوتنسا  city
بوتوسيي city
بوتوشاني    city
بوتي    city
بوثا-بوث    city
بوثنيا  sea
بوجمبورا    capital
بوخارست capital
بوخوم   city
بودابست capital
بودغوريتشا  capital
بودلسكي city
بودو    city
بور city
بور-لويس    capital
بوربندر city
بورت-أو-برانس   capital
بورت-أوف-سبين   capital
بورت-إليزابيث   city
بورت-بابكس  city
بورت-فيكتوريا   capital
بورت-فيلا   capital
بورت-مودي   city
بورت-مورسبي capital
بورتاليجري  city
بورتسموث    city
بورتسودان   city
بورتلاند    city
بورتو   city
بورتو-أليغري    city
بورتو-ريكو  city
بورتو-فاليو city
بورتو-نوفو  capital
بورتوفيجو   city
بورجو-ماجيوري   city
بوردو   city
بورسات  city
بورسد-أباوج-زمبلن   city
بورسعيد city
بورصة   city
بورغ-أتشارد city
بورغاس  city
بورغنلاند   city
بورغو   city
بورغوان-جاليو   city
بورفؤاد city
بوركينا-فاسو    country
بورما   country,region
بورنموث city
بورنيو  city
بوروندي country
بوري    city
بوريرام city
بوزاو   city
بوزنان  city
بوساسو  city
بوسان   city
بوسطن   city
بوسكيرود    city
بوسيلوفو    city
بوشانان city
بوشرية  city
بوشهر   city
بوضاي   city
بوغدانتسي   city
بوغوتا  capital
بوغوفينيي   city
بوغوميلا    city
بوفور   sea
بوكاس-ديل-تورو  city
بوكاكا  city
بوكَان-فيل  city
بوكهرا  city
بوكي    city
بوكيت   city
بوكيرون city
بوكيو   city
بول city
بولتافا city
بولتون  city
بولتيمور    city
بولفا   city
بولندا  country
بولوكوان    city
بولون-بيانكور   city
بولوني-سور-مير  city
بولونيا city
بوليا   city
بوليخاماسي  city
بوليفيا country
بولييروس    city
بومتانغ city
بومرداس city
بومرسكي city
بومرن   city
بومي    city
بون city
بوناخا  city
بوناو   city
بونجولافا   city
بونديتشيري  city
بونغ    city
بونو    city
بوني    city
بوهاي   sea
بوهنباي city
بوهول   sea
بوهيانما    city
بووا    city
بوي city
بويا    city
بويبلا  city
بويرتو-بكويريزو-مورينو  city
بويرتو-بلاتا    city
بويرتو-جواسيو   city
بويرتو-فرانسيسكو-دي-ا-أوريانا   city
بويسي   city
بوينس-آيريس capital
بويني   city
بياترا-نيامتس   city
بياقوت  city
بيانكور city
بياوي   city
بيت-الحاج   city
بيت-الدين   city
بيت-الفقس   city
بيت-الكيكو  city
بيت-أيوب    city
بيت-حانون   city
بيت-شباب    city
بيت-شعار    city
بيت-غطاس    city
بيت-لاهيا   city
بيت-لحم city
بيت-لهيا    city
بيت-ليف city
بيت-مري city
بيت-ملات    city
بيت-ياحون   city
بيت-يونس    city
بيترماريزبيرغ   city
بيتروشاني   city
بيتسبرغ city
بيتسوندا    city
بيتسيبوكا   city
بيتولا  city
بيتيشت  city
بيتين   city
بيخا    city
بيدبورغ city
بيدرو-خوان-كاباليرو city
بيدوا   city
بيديرنالس   city
بير city
بير-السناسل city
بير-غنج city
بيرات   city
بيرات-نغر   city
بيرافيا city
بيراك   city
بيراميد sea
بيرايوس city
بيربيس  city
بيربينيا    city
بيرة-   city
بيرتوا  city
بيرث    city
بيرجو   city
بيرغوس  city
بيركانما    city
بيركيركارا  city
بيرلس   city
بيرم    city
بيرم-كراي   city
بيرمينغهام  city
بيرنامبوكو  city
بيرناي  city
بيرنغ   sea
بيرنيك  city
بيرو    country
بيروت   capital
بيروجيا city
بيروفو  city
بيري    city
بيريا   city
بيريستيريون city
بيزانسون    city
بيزيرز  city
بيسان   city
بيساو   capital
بيسايا  city
بيست    city
بيستريتسا   city
بيستريكا    city
بيشو    city
بيشوات  city
بيشينشا city
بيضا-القاع  city
بيكار   city
بيكانور city
بيكاو   city
بيكرزفيلد   city
بيكورا  river
بيكول   city
بيكيس   city
بيكيني  city
بيلا    city
بيلار   city
بيلاروسيا - روسيا-البيضاء   country
بيلاقان city
بيلزن   city
بيلسيستا    city
بيلكينغه    city
بيله-جري    city
بيله-سوار   city
بيلو-هوروزنتي   city
بيلوبونيز   city
بيليت   city
بيليفيل city
بيليفيلد    city
بيليليو city
بيليم   city
بيماغاتشيل  city
بيمبا   city
بيميني  city
بينار-دل-ريو    city
بيناما  city
بينانج  city
بيندر   city
بينغ-تانغ   city
بينغ-وو city
بينو    river
بيهار   city
بيو-بيو city
بيوا    city
بيوتيا  city
بيورا   city
بيوكو-سور   city
بيوكو-نورته city
بيونغ-يانغ  capital
بيونوس-آيرس city
بيي city
بييريا  city
بييمونتي    city
پخنونخوا    city
پشاور   city
تاباجوس river
تاباسكو city
تابورا  city
تاجورة  city
تاخماو-تا   city
تاراباكا    city
تاراناكي    city
تاراوا  capital
تارتار  city
تارتو   city
تارغوفيشته  city
تارودانت    city
تازة    city
تازمان  sea
تازمانيا    city
تاسواريمبو  city
تاغويغ  city
تافوش   city
تافووا  city
تافيا   city
تاقلعي  city
تاك city
تاكنا   city
تاكورادي    city
تاكوما  city
تاكيو   city
تالاهاسي    city
تاليا-  city
تالين   capital
تامالي  city
تاماوليباس  city
تامبا   city
تامباكوندا  city
تامبيري city
تامبيكو city
تاميل-نادو  city
تانغا   city
تاهلة   city
تاهوا   city
تاو-يوان    city
تاورانغا    city
تاوريرت city
تاي-تانغ    city
تاي-شانغ    city
تاي-نن  city
تايبي   capital
تايبيه  city
تايلاند country
تايليفو city
تاينان  city
تايوان  country
تايين-جيانج city
تبسة    city
تبليسي  capital
تبنا    city
تبنين   city
تبوك    city
تتارستان    city
تجكجة   city
تحويطة-الغدير   city
تحويطة-النهر    city
تخار    city
ترا-فين city
ترات    city
تراشيايانغتسي   city
تراشيغانغ   city
تراقيا  city
ترانسدانوبيا    city
ترانسنيستريا    country
ترانغ   city
ترتيج   city
ترجو-جيو    city
ترجو-موريش  city
ترجوفيشت    city
ترشيش   city
تركمان-آباد city
تركمانستان  country
تركيا   country
ترمذ    city
ترنافا  city
ترنتون  city
ترنجانو city
تروا    city
تروا-ريفيير city
تروبردج city
ترومسو  city
تروندهايم   city
ترونغسا city
تريبورا city
تريبولي city
ترير    city
تريكالا city
تريكومو city
تريلاوني    city
تريم    city
ترينتا-إي-تري   city
ترينتشين    city
ترينتو  city
ترينتينو-ألتو-أديجي city
ترينيتي-بالميتو-بوينت   city
ترينيداد    city
ترينيداد-وتوباغو    country
ترييستي city
تزنيت   city
تسخينفالي   capital
تسمبيو  city
تسني    city
تسيرانغ city
تسيل-أم-زيه city
تسيليه  city
تسيمغانغ    city
تسينغوني    city
تشاد    country
تشارلستون   city
تشارلوت city
تشامباساك   city
تشامبيري    city
تشانثابوري  city
تشانجوون    city
تشاندلر city
تشانديكار   city
تشايافوم    city
تشاينات city
تشبنهام city
تشسابيك sea
تشستر   city
تشهاتيسغار  city
تشوبو   city
تشوبوت  city
تشوخا   city
تشوغوكو city
تشوك    city
تشوكشي  sea
تشولا-فيستا city
تشولوتيكا   city
تشومفون city
تشونبوري    city
تشونغتشينغ  city
تشونغزين    city
تشوي    city
تشويسيول    city
تشياباس city
تشيبا   city
تشيباتا city
تشيركاسي    city
تشيرنيفتسي  city
تشيريكي city
تشيرينيهيف  city
تشيسابيك    city
تشيكيمولا   city
تشيلبانسينغو    city
تشيلي   country
تشيليابينسك city
تشيليابينسك-أوبلاست city
تشيلينا city
تشيمالتيناغو    city
تشيناي  city
تشينشيبي    city
تشيواوا city
تصرونا  city
تطاوين  city
تطوان   city
تعز city
تفاحتا  city
تكانت   city
تكساس   city
تل-الربيع   city
تل-أبيب capital
تلا city
تلاكسكالا   city
تلبرغ   city
تلسا    city
تلمسان  city
تلنا    city
تلودي   city
تمارة   city
تمبكتو  city
تمنراست city
تمنين-التحتا    city
تمنين-الفوقا    city
تمى-الأمديد city
تناناريف    city
تندوف   city
تنريف   city
تنزانيا country
تنسي    city
تنورة-  city
تنورين  city
تنيكي   city
تواماساغا   city
تواماسينا   city
توباجو  city
توبلى   city
توبمانبورغ  city
توبيكا  city
توتشيغي city
توتوري  city
توتونغ  city
توتونيكابان city
توجدير  city
تور city
توربا   city
توركانا sea
توركو   city
توركوينغ    city
تورنغن  city
تورونتو city
تورينغيا    city
تورينو  city
توزر    city
توزولا  city
توسكانا city
توسن    city
توغو    country
توفالو  country
توفول   city
توكانتينس   city
توكاي   city
توكستلا-غوتييريز    city
توكوشيما    city
توكومان city
توكي    city
تول city
تولا    city
تولتشا  city
تولسا   city
تولكان  city
تولوز   city
تولوكا  city
تولون   city
تولياتي city
توليارا city
توليدو  city
تولين   city
تومبا   city
تومبكتو city
تومبيس  city
تونجا - تونغا   country
تونجاتابو   city
تونس    country,capital
تونسبيرغ    city
تونغوراهوا  city
تونكين  sea
تونله-ساب‏‏ sea
توهوكو  city
تووز    city
توياما  city
توين-كانج   city
تيار-كوروشيو    sea
تيارت   city
تيانجين city
تيبازة  city
تيبيك   city
تيتي    city
تيجراي  city
تيجوسي-جالبا    capital
تيراسبول    capital
تيرانا  capital
تيربون  city
تيرس    city
تيرس-زمور   city
تيرنوبيل    city
تيرول   city
تيريسينا    city
تيزي-وزو    city
تيسمسيلت    city
تيشيت   city
تيفلت   city
تيكيلا  city
تيلابيري    city
تيلافي  city
تيلبورخ city
تيليمارك    city
تيما    city
تيمبورونغ   city
تيمفو   capital
تيموتو  city
تيمور   sea
تيمور-الشرقية   country
تيميشوارا   city
تينا    city
تيناينانو   city
تيوتيهواكان city
تيومين  city
تيومين-أوبلاست  city
تييرا-ديل-فويغو city
ثابا-تسيكا  city
ثاخيك   city
ثانترال city
ثاي-بن  city
ثاي-نوجوين  city
ثراسيا  sea
ثلا city
ثمود    city
ثو-ثاين-هاو city
ثيساليا city
ثيسبروتيا   city
ثييس    city
جابوروني    city
جاج city
جارخند  city
جاردوني city
جازا    city
جازان   city
جاس-ناغيكن-زلنوك    city
جافار   city
جاكرتا  capital
جاكسون  city
جاكسونفيل   city
جالكعيو city
جام-بور city
جامايكا country
جامبلا  city
جامو-وكشمير city
جانجانبوريه city
جاهلية  city
جاوا    city
جاوة    sea
جب-جنين city
جباع    city
جبال-البطم  city
جباليا  city
جبراييل city
جبشيت   city
جبل-القديس-ميشيل    city
جبل-أكروم   city
جبلة    city
جبيل    city
جبيه    city
جدة city
جدرا    city
جدو city
جديدة   city
جديدة-القيطع    city
جديدة-مرجعيون   city
جراسياس-أديوس   city
جراند-آنسي  city
جرجا    city
جرجوع   city
جرداب   city
جرسيف   city
جرش city
جرمق    city
جرناي   city
جرنايا  city
جرنة-أرصون  city
جروس    city
جرينادا country
جزاخ    city
جزر-البليار city
جزر-القمر   country
جزر-الكناري city
جزر-المالديف    country
جزر-سليمان  country
جزر-مارشال  country
جزين    city
جعيتا   city
جفرسون-سيتي city
جل-الديب    city
جلال-أباد   city
جلجدود  city
جلفا    city
جلكافا  city
جليل-أباد   city
جمامة   city
جمصة    city
جمهورية-مقدونيا country
جميجمة  city
جناتا   city
جنت city
جنتا    city
جنجلاية city
جنجن    river
جندوبة  city
جنكفور-دهام city
جنوب-السودان    country
جنوب-أفريقيا    country
جنوب-بانداما    city
جنوب-كوميه  city
جنوة    city
جنيف    city
جنين    city
جهينة   city
جو  city
جوادالكانال city
جوادر   city
جوار-الحشيش city
جوار-الحوز  city
جواو-بيسوا  city
جوبا    capital
جوباو   city
جوتنجن  city
جورا    city
جورة-الحص   city
جورة-بدران  city
جورة-ترمس   city
جورة-محاد   city
جورج-تاون   capital
جورجتون city
جورجيا  country,region
جورجيو  city
جورمالا city
جوزجان  city
جون city
جونقلي‏ city
جونو    city
جونيه   city
جوهانسبورغ/جوهانسبيرغ   city
جوهر    city
جوهور   city
جوهور-بارو  city
جويّا   city
جيا-لي  city
جيارندا city
جيانغسو city
جيانغشي city
جيبوتي  country,capital
جيتشيد  city
جيجل    city
جيجو    city
جيجيانغ city
جيحون   river
جيراردوف    city
جيرزي-سيتي  city
جيكابلس city
جيلان   city
جيلفورد city
جيلين   city
جيلينا  city
جيلينو  city
جيمس    sea
جيمو    city
جينغ-هاي    sea
جيواننج city
جيونجو  city
چهار-محال-وبختياري  city
حائل    city
حاجي-قبول   city
حارة-البلانة    city
حارة-الخاصة city
حارة-الست   city
حارة-الفاعور    city
حارة-حريك   city
حارة-حمزة   city
حارة-صيدا   city
حارتيه  city
حاروف   city
حاريص   city
حاريصا  city
حازمية  city
حاصبيا  city
حالات   city
حامات   city
حامول   city
حانين   city
حبابة   city
حبان    city
حبوس    city
حبوش    city
حتى city
حجة city
حجولا   city
حدائق-القبة city
حداثا   city
حدث-الجبة   city
حدشيت   city
حراجل   city
حران    city
حرحراي  city
حرف-سياد    city
حرفيش   city
حريصا   city
حصرايل  city
حصرون   city
حصون    city
حصين    city
حضرات   city
حضرموت  city
حقّاز   city
حلب city
حلبا    city
حلحل    city
حلفا    city
حلوان   city
حلوة    city
حماة    city
حمانا   city
حمد city
حمص city
حميس    city
حميلة   city
حناويه  city
حنيدر   city
حوران   river
حورة    city
حوش city
حوش-سنيد    city
حوش-عيسى    city
حوض-ميلن    city
حوطة-لحج    city
حولا    city
حولون   city
حولي    city
حومين-التحتا    city
حومين-الفوقا    city
حي-الفوقاني city
حيات    city
حيداب   city
حيدر-أباد   city
حيران   city
حيزوق   city
حيطورة  city
حيفا    city
خاباروفسك   city
خاباروفسك-كراي  city
خاركوف  city
خاشماز  city
خاقماز  city
خالابا  city
خالكيذا city
خالكيذيكي   city
خاليسكو city
خامواني city
خانكندي city
خانه-هوا    city
خانيا   city
خانيونس city
خباري   city
خبي city
ختلان   city
خراسان-الجنوبية city
خراسان-الرضوية  city
خراسان-الشمالية city
خربة-البصل  city
خربة-الجرد  city
خربة-الدوير city
خربة-داوود  city
خربة-روحه   city
خربة-سلم    city
خرونينغن    city
خريبة   city
خريبة-الجندي    city
خريبكة  city
خسماتشال-براديش city
خصب city
خط-البترول  city
خليج    sea
خليفة   city
خملنيتسكي   city
خنان    city
خنشارة  city
خنشلة   city
خنيفرة  city
خوارزم  city
خوتيابا city
خوجالي  city
خوجاوند city
خوخوي   city
خوزستان city
خوست    city
خولنا   city
خوماس   city
خون-كاين    city
خيرسون  city
خيزي    city
خيلدرلند    city
خيماني  city
خيوا    city
خيوس    city
دا-نانج city
داخابون city
داخلة-نواذيبو   city
دادرا-ونكار-هاويلي  city
دار-السلام  city
دار-بعشتار  city
دار-شنزين   city
دار-كليب    city
دارفور  city
دارلنغ  river
دارمشتات    city
داروِن  city
داريا   city
داريا-زغرتا city
دارين   city
داشكاسان    city
داشوغوز city
داغانا  city
داغستان city
دافاشي  city
دافاو   city
داك-لاك city
داك-نونج    city
داكار   capital
داكوتا  city
دالارنا city
دالاس   city
دالهوندين   city
دامان-وديو  city
دامبيني city
داوجافبلس   city
دايتن   city
دايجيون city
دايکندي city
دبا-روا city
دبعال   city
دبل city
دبلن    capital
دبوباوي-مبراغ   city
دبوباوي-معراب   city
دبي city
دبين    city
دترويت  city
دجلة    river
دجوغو   city
دخان    city
دخيل    city
ددلي    city
دده city
درامن   city
دراو    city
درب-السيم   city
دردغيا  city
درعا    city
درنة    city
درهام   city
دروبيتا-تورنو-سيفيرين   city
دروغوفو city
درومونفيل   city
دريسدن  city
دزودزي  city
دساو-روسلاو city
دسوق    city
دشنا    city
دغيمحاري    city
دفن city
دقّيه   city
دكا capital
دكرنس   city
دكوانة  city
دلحون   city
دلهي    city
دمازين  city
دمبارتون    city
دمستان  city
دمشق    capital
دمفرلين city
دمنهور  city
دمياط   city
دميت    city
دنبو    city
دنجيلا  city
دندي    city
دنفر    city
دنقلا   city
دنكاليا city
دنيبروبيتروفسك  city
دنيستر  river
دهب city
دهران   city
دهلك    city
دهوك    city
دوالا   city
دوبروسيفو   city
دوبروفنيك   city
دوبلون  city
دوبيه   city
دوبيونكي    city
دودلينغن    city
دودوما  capital
دوديكانيسيا city
دوراتي  city
دورازنو city
دورام   city
دورانجو city
دورتموند    city
دوروغ   city
دوريس   city
دوسلدورف    city
دوسن-كريك   city
دوسو    city
دوشنبه  capital
دوفان   city
دوفر    city
دولنا-بانجيكا   city
دولنوشلنسكي city
دولنيني city
دوما    city
دومانيانو   city
دومبيير-سور-شالارون city
دوموني  city
دومينيكا    country
دون river
دوناوشينغن  city
دونتشيري    city
دونج-ثاب    city
دونج-ناي    city
دونسدين city
دونغا   city
دونكيرك city
دونيتسك city
دونيدين city
دوير    city
دوير-عدوية  city
دويسبورغ    city
دويه    city
دي-أو-مونتيج    city
دي-لا-باهيا city
دي-موين city
ديار-بكر    city
ديالي   city
ديانا   city
ديبار   city
ديبر    city
ديترويت city
ديجون   city
دير-الأحمر  city
دير-البلح   city
دير-الحرف   city
دير-الزهراني    city
دير-الزور   city
دير-القمر   city
دير-انطار   city
دير-جنين    city
دير-دلوم    city
دير-دوريت   city
دير-سريان   city
دير-عامص    city
دير-عشاير   city
دير-قانون   city
دير-كوش city
دير-مواس    city
دير-ميماس   city
دير-نبوح    city
ديرا-غازي-خان   city
ديرب-نجم    city
ديربي   city
ديرة-داوا   city
ديرعمار city
ديروط   city
ديريامبا    city
ديستريتو-كابيتال    city
ديسين-شاربيو    city
ديشونية city
ديغورا  city
ديفا    city
ديفردينغن   city
ديفس    sea
ديفيس   sea
ديك-المحدي  city
ديكرش   city
ديلاوير city
ديلتشيفو    city
ديلوغوجدي   city
ديلي    capital
ديليجان city
ديمونة  city
ديميانكا    river
ديمير-كابيا city
ديمير-هيسار city
ديميرارا    city
دين-بين city
دينيري  city
دينيغومودو  city
ديوربيل city
ذراما   city
ذمار    city
ذوق-الحبالصة    city
ذوق-الحصنية city
ذوق-الخرب   city
ذوق-مصبح    city
ذوق-مكايل   city
ذي-قار  city
را  city
رابلا   city
رابية-  city
راتاناكيري  city
راتشابوري   city
راجستان city
راجشاهي city
راس-الحرف   city
راس-العين   city
راس-أوسطة   city
راس-بعلبك   city
راس-كيفا    city
راستات  city
راشيا   city
راشيا-الفخار    city
رافد    city
رافينيل city
رالي    city
رام city
رام-الله    city
رامية   city
راندستاد    city
رانس    city
رايخنبرغ    city
رايفيرا city
رايكيانسبير city
راينباخ city
راينلاند    city
راينه   city
رايونغ  city
رأس-الخيمة  city
رأس-المتن   city
رأس-سدر city
رأس-غارب    city
رأس-لفان    city
رب-ثلاثين   city
ربَك    city
رجم-بيت-حسين    city
رجم-بيت-خلف city
رجم-بيت-عيسى    city
رحوفوت  city
رحيت    city
رحيم-يار-خان    city
رد-دير  city
رسول-زاده   city
رشاف    city
رشعين   city
رشكنانيه    city
رشيد    city
رعشين   city
رعنانا  city
رفح city
رم-كاي  city
رمات-غان    city
رماح    city
رمادية  city
رموسكي  city
رميش    city
رميلة   city
رمينكو-فيلتشا   city
رنشون   city
رهط city
روالبندي    city
روان    city
رواندا  country
روبرتسبورت  city
روبيه   city
روتردام city
روتشيستر    city
روتوروا city
روجالاند    city
رود-آيلاند  city
رودس    city
روذوبي  city
رورايما city
روس sea
روستافي city
روستوف-أوبلاست  city
روستوف-نا-دونو  city
روستوك  city
روسكيلد city
روسكيلده    city
روسيا   country
روسياو  capital
روصو    city
روض-الفرج   city
روفانييمي   city
روفوما  city
روكا    city
روكوا   city
روكيسكيس    city
رولي    city
روما    capital
رومانيا country
رومية   city
رومين   city
رونجيرك city
روندونيا    city
روي-إت  city
رويتلينين   city
رويسات-البلوط   city
رياق    city
ريبنتينيي   city
ريبي    city
ريتالهوليو  city
ريتشموند    city
ريثيمنو city
ريجاينا city
ريدوندا city
ريدينغ  city
ريرسر   city
ريزيكني city
ريسيفي  city
ريشدبين city
ريشون-لتسيون    city
ريشيتسا city
ريغا    capital
ريغنسبورغ   city
ريفرسايد    city
ريفنه   city
ريكيافيك    capital
ريمات   city
ريمة    city
رين city
رينجكوبنج   city
رينو    city
رينيل-وبيلونا   city
ريو-برانكو  city
ريو-جراندي-دو-سول   city
ريو-دي-جانيرو   city
ريو-غراندي-دو-نورتي city
ريو-نيغرو   city
ريوا    city
ريوبامبا    city
ريوكيو  city
ريوم    city
زائير   city
زابل    city
زابورزيا    city
زاجاس   city
زاخودنيبومورسكي city
زاريا   city
زاغرب   capital
زاقاتالا    city
زاكابا  city
زاكاتيكاس   city
زاكارباتيا  city
زاكينثوس    city
زالا    city
زالاو   city
زالتسغيتر   city
زالنجي  city
زام-نو  city
زامبوانغا   city
زامبيا  country
زامبيزيا    city
زامورا  city
زان city
زان-زان city
زانستد  city
زبقين   city
زحلة    city
زحلتا   city
زرداب   city
زرعون   city
زعيتر   city
زغدريا  city
زغرتا   city
زغوان   city
زفتا    city
زفتى    city
زقزوق   city
زكرون   city
زكريت   city
زلقا    city
زليتوفو city
زمور    city
زنجان   city
زنجبار  city
زنجيلان city
زنيتسا  city
زهيرية  city
زو  city
زوترمير city
زوطر-الشرقية    city
زوطر-الغربية    city
زوغديدي city
زويدرو  city
زويندريخت   city
زي-مانزيني  city
زيتا    city
زيتوسي  city
زيتومير city
زيتون   city
زيجمالي city
زيري    river
زيغنشور city
زيلاند  city
زيلع    city
زيلينيكوفو  city
زيمبابوي - روديسيا-الجنوبية country
زيندر   city
سا-كايو city
ساباراغاموا city
سابوبان city
سابولكس-ساتمار-بيريغ    city
ساتاكونتا   city
ساتو-ماري   city
ساتوبايتيا  city
ساتون   city
ساحل-سليم   city
سادا-مايوطي city
سار city
سارابوري    city
ساراتوف city
ساراتوف-أوبلاست city
ساراماكا    city
ساربانغ city
ساربروكن    city
ساربسبورغ   city
سارجاسو sea
سارلاند city
ساره    city
ساسكاتشوان  city
ساسكاتون    city
ساعتلي  city
ساغا    city
ساغينيه city
سافا    city
سافالو  city
سافاناكيت   city
سافانخت city
سافاي   city
سافرة   city
سافنا   city
سافو    city
سافوتو  city
سافوتولافاي city
سافوسافو    city
ساقلتة  city
ساكاتيباكيز city
ساكرامنتو   city
ساكسونيا    city
ساكون-ناخون city
سال city
سالافان city
سالامومو    city
سالامومو-أوتو   city
سالتا   city
سالتو   city
سالتون‏‏    sea
سالتيو  city
سالزبورغ    city
سالسيدو city
سالفادو city
سالفاليون-دي-هيغواي city
سالونيك city
ساليان  city
سالياولا    city
ساليسبري    city
سالينوس city
سامارا  city
ساماميا city
سامانا  city
سامتريديا   city
سامتسي  city
سامدروب-جونغخار city
سامراونغ    city
ساموا   country
ساموت-براكان    city
ساموت-ساخون city
ساموت-سونغخرام  city
ساموخ   city
ساموس   city
سان-أغناسيو-دي-سابانيتا city
سان-أنطونيو city
سان-باول    city
سان-بيتر    city
سان-بيدرو   city
سان-بيدرو-دي-ماكونيس    city
سان-بيدرو-سولا  city
سان-تياغو   city
سان-جان-سور-ريشليو  city
سان-جورج    city
سان-جون city
سان-جيروم   city
سان-خوان    city
سان-خوان-دي-لا-ماغوانا  city
سان-خوسيه   capital
سان-خوسيه-دي-أوكوا  city
سان-خوسيه-دي-مايو   city
سان-دمنجو   capital
سان-دوني    city
سان-دينس    city
سان-دييغو   city
سان-سلفادور capital
سان-فرانسيسكو   city
سان-فرانسيسكو-دي-ماكوريس    city
سان-فرناندو-دي-مونتيكريستي  city
سان-فيسينتي city
سان-فيليب   city
سان-فيليبي-دي-بويرتو-بلاتا  city
سان-كريستوبال   city
سان-لورنزو  city
سان-لويس    city
سان-لويس-بوتوسي city
سان-مارتان-ديريس    city
سان-مارتن   city
سان-ماركوس  city
سان-ماري    city
سان-مارينو  country
سان-ميغيل   city
سان-هوان    city
سان-هوزيه   city
سانت-آن city
سانت-آن-ساندي-بوينت city
سانت-ألبرت  city
سانت-أندرو  city
سانت-أوستاش city
سانت-إتيان  city
سانت-إليزابيث   city
سانت-باتريك city
سانت-بريست  city
سانت-بريوك  city
سانت-بطرسبرغ    city
سانت-بول    city
سانت-بول-تشارلز-تاون    city
سانت-بول-كابستير    city
سانت-بيتر   city
سانت-بيتر-باستير    city
سانت-توماس  city
سانت-توماس-لولاند   city
سانت-توماس-مدل-آيلاند   city
سانت-جورج   city
سانت-جورج-باستير    city
سانت-جورج-جنجرلاند  city
سانت-جورجز  capital
سانت-جوزيف  city
سانت-جوليا-دي-لوريا city
سانت-جوليان-لابورس  city
سانت-جون    city
سانت-جون-فيغتري city
سانت-جون-كابستير    city
سانت-جونز   capital
سانت-جيمس   city
سانت-جيمس-ويندوارد  city
سانت-دافيد  city
سانت-ديفيد  city
سانت-رافاييل    city
سانت-سير-إكول   city
سانت-فالير  city
سانت-فنسنت  sea
سانت-فيليب  city
سانت-كاترين city
سانت-كيتس-ونيفيس    country
سانت-لورنس  sea
سانت-لوسي   city
سانت-لوسيا  country
سانت-لوقا   city
سانت-لويس   city
سانت-مارك   city
سانت-ماري   city
سانت-ماري-كايون city
سانت-مايكل  city
سانت-هيلانة city
سانتا-آنا   city
سانتا-باربارا-دي-سامانا city
سانتا-بربارا    city
سانتا-روزا  city
سانتا-فيه   city
سانتا-كاتارينا  city
سانتا-كروز  city
سانتا-كروز-دل-سيبو  city
سانتا-كروز-دي-باراهونا  city
سانتا-كروز-دي-لا-سييرا  city
سانتاريم    city
سانتاكروز   city
سانتس   city
سانتو-أنتاو city
سانتو-دومينجو-دي-غوزمان city
سانتو-دومينغو   city
سانتو-دومينغو-إيستي city
سانتو-دومينغو-دي-لوس-كولورادوس  city
سانتياغو    capital
سانتياغو-دي-كوبا    city
سانتياغو-دي-لوس-كاباييروس   city
سانتياغو-ديل-استيرو city
سانتياغو-رودريغز    city
ساندفيورد   city
سانشيز-راميريز  city
سانكت-بولتن city
سانكتي-سبيريتوس city
سانما   city
سانيكيلي    city
ساو-باولو   city
ساو-تومي    capital
ساو-تومي-وبرينسيبي  country
ساو-فيسونت  city
ساو-لويز    city
ساو-نيكولو  city
ساوث-كارولاينا  city
ساوثامبتون  city
ساوثند-أون-سي   city
ساوسيللو    city
سايتاما city
سايذيبولي   city
سايغون  city
سايلم   city
سبرنغفيلد   city
سبروس-غرووف city
سبرينج-فيلد city
سبعل    city
سبنسر   sea
سبها    city
سبيتاك  city
ستارازاغورا city
ستافانغر    city
ستان-كريك   city
ستاينشير    city
ستباناكيرت  capital
ستراسبورغ   city
سترة    city
ستروغا  city
ستروميكا    city
ستورستروم   city
ستوك-أون-ترنت   city
ستوكتن  city
ستوكهولم    capital
ستونغ-ترينغ city
ستيبانافان  city
ستيوردال    city
سخنين   city
سخومي   capital
سدرة    sea
سدرك    city
سرار    city
سرام    sea
سراوق   city
سراييفو capital
سربل    city
سرت city
سرجغا   city
سرجودها city
سرحد    city
سرداريا city
سردينيا city
سرس-الليان  city
سرعل    city
سرعين-التحتا    city
سرعين-الفوقا    city
سرغومين city
سرقسطة  city
سرقودة  city
سرمبان  city
سريلانكا    country
سريناغار    city
سطات    city
سطيف    city
سعيدة   city
سفاجا   city
سفاي-رينغ   city
سفنتو-جيورجي    city
سفيردلوفسك-أوبلاست  city
سفينة-الدريب    city
سفينة-القيطع    city
سقنيتي  city
سكاكا   city
سكرامنتو    city
سكسونيا-أنهالت  city
سكوبجي  city
سكوبيه  capital
سكوتسديل    city
سكوتشيا sea
سكيكدة  city
سكين    city
سلا city
سلاتينا city
سلانغور city
سلتيك‏‏     sea
سلطان-بتيري city
سلطان-بور   city
سلطان-يعقوب city
سلطنة-عمان  country
سلعا    city
سلعاتا  city
سلفاية  city
سلماباد city
سلمنكا  city
سلمية   city
سلنغا   river
سلوفاكيا    country
سلوفينيا    country
سليانة  city
سمارا-أوبلاست   city
سمالوط  city
سماهيج  city
سمرقند  city
سمسطا   city
سمقانية city
سمنان   city
سمنكان  city
سمنود   city
سموخة   city
سميلان  city
سن-الفيل    city
سنابس   city
سناج    city
سنار    city
سناق    city
سنجة    city
سنجليا  city
سند city
سندرلاند    city
سنسناتي city
سنغ-بوري    city
سنغافورة    country,capital
سنغوا   river
سنورس   city
سنيا    city
سهيلة   city
سوازيلاند   country
سواسون  city
سواكن   city
سوانزي  city
سوبكارباتيا city
سوبوتيكا    city
سوتشافا city
سوتشيتيبيكيز    city
سوخومي  city
سود city
سودرمانلاند city
سور-تروندلاغ    city
سورات   city
سورات-ثاني  city
سوردس   city
سورو    city
سوريا   country
سوريانو city
سورين   city
سورينام country
سوسة    city
سوفا    capital
سوفالا  city
سوفانبوري   city
سوفريير city
سوق-الغرب   city
سوق-أهراس   city
سوكسكسارغن  city
سوكوتاي city
سوكوده  city
سوكومبيوس   city
سوكوى   city
سول city
سولاوسي city
سولاويسي    sea
سولت-ليك-سيتي   city
سولو    sea
سولولا  city
سولينا  city
سولينغن city
سومطرة  city
سومقاييت    city
سوموغي  city
سومي    city
سوميدا  river
سون-وفيوردان    city
سونجكلا city
سوندرلاند   city
سونسورول    city
سونسوناته   city
سونورا  city
سوهاج   city
سويري   city
سويسرا  country
سويفت-كورنت city
سويندون city
سي-سا-كت    city
سيئون   city
سياتل   city
سيارا   city
سيازان  city
سيال-كوت    city
سيام-ريب    city
سيانوكفيل   city
سيباتاك     city
سيباليويني  city
سيبريا  sea
سيبوس   river
سيبون   city
سيبويان sea
سيبيك   city
سيبيو   city
سيتباناكيرت city
سيتو    sea
سيتوبال city
سيتيكي  city
سيحون   river
سيدادي دي مابوتو    city
سيدني   city
سيدي-بلعباس city
سيدي-بوزيد  city
سيدي-سالم   city
سيدي-سليمان city
سيدي-قاسم   city
سير-الضنية  city
سير-الغربية city
سيرافالـي   city
سيراليون - رومادونج country
سيرجبيل city
سيرجيبي city
سيرس    city
سيرو-لارغو  city
سيروا   city
سيستان-وبلوتشستان   city
سيسوفون city
سيسوق   city
سيسيان  city
سيشوان  city
سيشيل   country
سيغن    city
سيغو    city
سيغو-دي-أفيلا   city
سيغيشوارا   city
سيفاستوبول  city
سيفان   city
سيكَاتوكا   city
سيكاسو  city
سيكونغ  city
سيكيم   city
سيلهت   city
سيليبابي    city
سيليبي-بيكوي    city
سيلييه  city
سيمبو   city
سيميشليا    city
سيميناوي-مبراغ  city
سيميناوي-معراب  city
سين-شو  city
سيناء   city
سيناكي  city
سينالوا city
سيناي   city
سينايا  city
سينت-بول    city
سينت-بيترسبرغ   city
سينت-دي city
سينت-لويس   city
سينترو-سور  city
سينجيدا city
سينسيناتي   city
سينفويغوس   city
سينمونوروم  city
سينوي   city
سينويجو city
سينيق   river
سيوداد-خواريز   city
سيوداد-دي-بوينس-آيرس-الاتحادية  city
سيوداد-ديل-إستي city
سيول    capital
سيونغنام    city
سيونيك  city
شاتو-بيلير  city
شارلوت  city
شارلوروا    city
شارينتاسافان    city
شاشوينجساو  city
شاكو    city
شاكي-زاقاتالا   city
شالا    city
شالاتينانغو city
شاله    city
شاما    city
شاماخي  city
شامبيشي river
شامبيني-سور-مارني   city
شان city
شاندونغ city
شانغ-هوا    city
شانكشي  city
شاه-بوز city
شاه-علم city
شاهوميان    city
شاوينيغان   city
شايان   city
شبانية  city
شبرا    city
شبرا-الخيمة city
شبراخيت city
شبعا    city
شبلي    city
شبوة    city
شبيلي   city
شبين-القناطر    city
شبين-الكوم  city
شتاتشن  city
شتاده   city
شتايرمارك   city
شتوتغارت    city
شتورا   city
شحتول   city
شحور    city
شحيم    city
شخلار   city
شربين   city
شرم-الشيخ   city
شرور    city
شط-العرب    river
شط-الكوفة   river
شط-ملغيغ    sea
شعب city
شفا-عمرو    city
شفاعمرو city
شفيرين  city
شفيلد   city
شفينتوكشيسكي    city
شقاديف  city
شقرا    city
شقيب-السلام city
شكودر   city
شكي city
شلاتين  city
شلتنهام‏    city
شلنسكي  city
شليزين  city
شليسفغ  city
شليفا   city
شمال-الراين city
شمال-قبرص-التركية - قبرص-الشمالية   country
شمبقّو  city
شمبورازو    city
شمسطار  city
شمكير   city
شناعير  city
شنشي    city
شنغهاي  city
شنقولا  city
شنقيط   city
شهارة   city
شهركان  city
شواسول  city
شواغير-التحتا   city
شواغير-الفوقا   city
شوشا    city
شوشي    city
شوكية   city
شوكين   city
شومن    city
شونشيون city
شونين   city
شويا    city
شويت    city
شويفات  city
شياح    city
شيانج-ري    city
شيانج-ماي   city
شيبيلي  river
شيتاجونج    city
شيتومال city
شيحين   city
شيرا    city
شيراك   city
شيربروك city
شيروان  city
شيرونغي city
شيزوكا  city
شيغا    city
شيكاغو  city
شيكوكو  city
شيكوني  city
شيمانه  city
شيملا   city
شين city
شين-سو  city
شينجيانغ    city
شينيانغا    city
شيواوا  city
شييزانوفا   city
شييفا   city
صابر-أباد   city
صاليما  city
صباح    city
صحار    city
صخور-ليانكورت   sea
صدد city
صدفا    city
صديقين  city
صربا    city
صربيا   country
صربين   city
صُرخُنْداريا    city
صرواح   city
صريفا   city
صعدة    city
صغبين   city
صغد city
صفاريه  city
صفاقس   city
صفد city
صفد-البطيخ  city
صفرو    city
صقلية   city
صلالة   city
صنعاء   capital
صنعفي   city
صوانة   city
صور city
صوفر    city
صوفيا   city
صوفيا-أنتيبوليس city
صول city
صيدا    city
صيدون   city
ضبيه    city
ضهر-الأحمر  city
ضهر-الحسين  city
ضهر-الصوان  city
ضهر-العوادة city
ضهر-العين   city
ضهر-المغارة city
ضهر-حدارة   city
ضهور-الشوير city
طابا    city
طاجيكستان   country
طاريا   city
طامية   city
طانطان  city
طاووق-صو    river
طبرجا   city
طبرق    city
طبرقة   city
طبريا   city
طرابلس  capital,region
طرطوس   city
طرعان   city
طشقند   capital
طلاس    city
طلخا    city
طلوسة   city
طما city
طنبوريت city
طنجة    city
طنطا    city
طهران   capital
طهطا    city
طوخ city
طورا    city
طورزا   city
طوكيو   capital
طولكرم  city
طيبة    city
طير-حرفا    city
طير-دبا city
طيرفلسيه    city
ظفار    city
ظهيرة   city
عابا    city
عابدين  city
عاريا   city
عازور   city
عاقورة  city
عالي    city
عاليه   city
عانوت   city
عبا city
عبادية  city
عباسيّة city
عبدين   city
عبرا    city
عبري    city
عبرين   city
عتاقة   city
عتق city
عجلتون  city
عجلون   city
عجمان   city
عدبل    city
عدشيت   city
عدشيت-الشقيف    city
عدل city
عدلون   city
عدن city
عدوسية  city
عدي-تكليزان city
عدي-خوالا   city
عدي-قيّح    city
عديسة   city
عراد    city
عرب-الجل    city
عرب-سكر city
عرب-طبايا   city
عربانية city
عربصاليم    city
عرتا    city
عرجابو  city
عرجس    city
عــرّزا city
عرزال   city
عرسال   city
عرضة    city
عرعر    city
عرقا    river
عرمون   city
عزة city
عزر city
عزقي    city
عزور    city
عسقلان  city
عسكر    city
عسير    city
عشق-آباد    capital
عشقوت   city
عصب city
عطار    city
عطبرة   city
عطرين   city
عفار    city
عفرين   city
عقتنيت  city
عقيبة   city
عكا city
عكار    city
عكفا    city
عكيكة   river
علالية  city
علما-الشعب  city
علمات   city
علمان   city
على-سبح city
علي-الطاهر  city
عمار-البيكات    city
عمارة-شلهوب city
عماطور  city
عمان    sea
عمّان   capital
عمران   city
عمشيت   city
عميق    city
عنا city
عنابة   city
عنتاب   city
عنجر    city
عندقت   city
عنقون   city
عوالي   city
عوكر    city
عوهة    city
عيتا-الجبل  city
عيتا-الشعب  city
عيتا-الفخار city
عيتانيت city
عيترون  city
عيتيت   city
عيدمون  city
عيرون   city
عيسى    city
عيلا-برعد   city
عيما    city
عين city
عين-التينة  city
عين-الدفلى  city
عين-الرمانة city
عين-الريحانة    city
عين-الزيت   city
عين-السنديانة   city
عين-الصفصاف city
عين-أبو-عبدالله city
عين-إبل city
عين-بعال    city
عين-بوسوار  city
عين-تنتا    city
عين-تيموشنت city
عين-حرشا    city
عين-خالد    city
عين-زبدة    city
عين-زحلتا   city
عين-سعادة   city
عين-شمس city
عين-عار city
عين-عرب city
عين-عطا city
عين-عكرين   city
عين-قانا    city
عين-قاني    city
عين-قنيا    city
عين-كفرزبد  city
عين-وزين    city
عينات   city
عيناتا  city
عينبال  city
عينطورة city
عينطورين    city
عيون    city
عيون-الغزلان    city
غابة-بولونيا    city
غابورون capital
غابون-قماطية    city
غات city
غاردابير    city
غاردان  city
غارلاند city
غارميش-بارتنكيرخن   city
غاروا   city
غاروي‎  city
غاسا    city
غاغايفوماوغا    city
غاغايماوغا  city
غاغرا   city
غالاتس  city
غالواي  city
غامبيا  country
غانا    country
غانزي   city
غانغان  city
غاو city
غاوتينج city
غباربولو    city
غبارنغا city
غبالة   city
غبيري   city
غدانسك  city
غدراس   city
غراتس   city
غرادسكو city
غرانبي  city
غراند-باسا  city
غراند-براري city
غراند-غيدي  city
غراند-كاي   city
غراند-كرو   city
غرانما  city
غراوبوندن   city
غربي-بعلبك  city
غرداية  city
غرفنماخر    city
غرودنو  city
غرونوبل city
غريان   city
غريفة   city
غريفين  city
غريفينا city
غرينزبورو   city
غرينفيل city
غرينلاند    sea
غزة city
غزني    city
غلاروس  city
غلاسغو  city
غلاسكو  city
غلستان  city
غلوستر  city
غلوكسبورغ   city
غليزان  city
غلينديل city
غليوين  river
غندوانا continent
غوا city
غواتيمالا   country
غواتيمالا-سيتي  capital
غوادالاخارا city
غوام    city
غواناخواتو  city
غوانتانامو  city
غوانغجو city
غواياس  city
غواياكيل    city
غوتلند  city
غوتنبرغ city
غودش    city
غور city
غورنو-باداخشان  city
غوري    city
غوريس   city
غوزيليورت   city
غوستيفار    city
غوسطا   city
غومل    city
غونافيس city
غونما   city
غوياس   city
غويانا  country
غويانغ  city
غويانيا city
غويغل   city
غويلف   city
غيديماغا    city
غيروكاستر   city
غيريرو  city
غيسن    city
غيغاركونيك  city
غيفغليا city
غيفلبورغ    city
غيفو    city
غيفورز  city
غيكيدو  city
غيلان   city
غيلسنكيرشن  city
غينيا   country
غينيا-الاستوائية    country
غينيا-بيساو country
غينيه   city
غيور-موسون-سبرون    city
غيومري  city
فاتالونغ    city
فاتر    city
فاتس    city
فاتوفافي-فيتوفيناني city
فاتيك   city
فاثي    city
فادسو   city
فادوز   capital
فارس    city
فارسكور city
فارسينايس-سوومي city
فارمينسكو-مازورسكي  city
فارنا   city
فارو    city
فاريا   city
فارياب  city
فاس city
فاستيراس    city
فاسلوي  city
فاسيليفو    city
فاغارشابات  city
فافاو   city
فاقوس   city
فاك city
فاكينانكارترا   city
فالاندوفو   city
فالباريسو   city
فالغا   city
فالفيردي    city
فالميرا city
فالنسيا city
فالوغا  city
فالي    city
فاليتا  capital
فاليز   city
فالينزويلا  city
فالينس  city
فاماغوستا   city
فانادزور    city
فانانو  city
فانتا   city
فانج-تاو    city
فانسين  city
فانغ-فينغ   city
فانغ-نغا    city
فانكوفر city
فانواتو country
فاو organization
فاياو   city
فايتانو city
فايد    city
فايسيجانو   city
فايله   city
فايلوا  city
فايمر   city
فآساليليغا  city
فآو-فونوتي  city
فتسلار  city
فتقة    city
فثيوتيس city
فخش river
فرا-ناخون-سي-أيوتثايا   city
فرابسيستي   city
فراتنيكا    city
فراكسرن city
فرانسيستاون city
فرانسيسكو-مورازان   city
فرانكفورت   city
فرانيستيكا  city
فراه    city
فراي    city
فراي-بينتوس city
فرايبورغ    city
فرجينيا-بيتش    city
فرزل    city
فرزنو   city
فرساي   city
فرشوط   city
فرغانة? city
فرن-الشباك  city
فرناندو-دي-لا-مورا  city
فرنسا   country
فروتسلاو    city
فروتوك  city
فرون    city
فري-ستيت    city
فريبورت city
فريبورغ city
فريتاون capital
فريدريكتون  city
فريدريكسبورج    city
فريدريكستاد city
فريدس   city
فريديس  city
فريسنو  city
فريمونت city
فريولي-فينيتسيا-جوليا   city
فزبرم   city
فسايا   sea
فستفولد city
فضولي   city
فطاني   city
فكتوريا city
فلاديفوستوك city
فلاديقوقاز  capital
فلاندرز city
فلسطين  country
فلنسبورغ    city
فلورس   sea
فلورنسا city
فلوري   city
فلوريانوبوليس   city
فلوريدا city
فلوريس  city
فلورينا city
فليفولند    city
فليوه   city
فن-فوك  city
فن-لونج city
فنار    city
فندرانج city
فندى    sea
فنزويلا country
فنلندا  country
فنلو    city
فنمارك  city
فنيدق   city
فو-ثو   city
فو-ين   city
فوارون  city
فوبرتال city
فوجيان  city
فور-دو-فرانس    city
فورامجيه    city
فورآرلبرغ   city
فوربومرن    city
فورت-ساسكاتشوان city
فورت-ورث    city
فورت-وورث   city
فورت-وين    city
فورتاليزا   city
فورتسبورغ   city
فورتو   city
فوردا   city
فورمس   city
فورمنتيرا   city
فورموسا city
فورو    city
فورونيج city
فورونيج-أوبلاست city
فوعارة  city
فوغو    city
فوكشاني city
فوكوشيما    city
فوكوكا  city
فوكوي   city
فوكيت   city
فوكيس   city
فولدا   city
فولغا   river
فولغوغراد   city
فولغوغراد-أوبلاست   city
فولفسبورغ   city
فولوس   city
فولين   city
فومبوني city
فونافوتي    capital
فونتين  city
فونسافان    city
فونغسالي    city
فوه city
فويرتيفنتورا    city
فويرط   city
فويفودينا   city
فوينجاما    city
في-في   city
في-ناخيتشيفان   city
فياردابيغد  city
فيانا-دو-كاستيلو    city
فيانارانتسوا    city
فيبورغ  city
فيتري   city
فيتسانولوك  city
فيتسبك  city
فيتشابون    city
فيتشيت  city
فيتن    city
فيتنام  country
فيتنبرغ city
فيتوريا city
فيتوليستي   city
فيجاياوادا  city
فيجل    city
فيجي    country
فيجير   city
فيدار   city
فيدزمي  city
فيراغواس    city
فيراكروز    city
فيرجينيا    city
فيرجينيا-الغربية    city
فيرجينيا-بيتش   city
فيردان  city
فيرملاند    city
فيرمونت city
فيريا   city
فيسان   city
فيسبادن city
فيسبي   city
فيست-أغدار  city
فيسترا-غوتالاند city
فيستربوتن   city
فيسترنورلاند    city
فيستسجلاند  city
فيستمانلاند city
فيسيو   city
فيش-تاون    city
فيشي    city
فيصل-آباد   city
فيطرون  city
فيع city
فيفتشاني    city
فيفيرز  city
فيكتوريا    city
فيكيكي  city
فيلا-ريال   city
فيلا-كلارا  city
فيلادلفيا   city
فيلاريكا    city
فيلاهيرموسا city
فيلبينتي    city
فيلفرانش-سور-مير    city
فيلفونتين   city
فيلكا   city
فيلنيوس capital
فيلهلمسهافن city
فيلوربان    city
فيلياندي    city
فيليس   city
فيليشتا city
فيليكو-ترنوفو   city
فيلينيه city
فين city
فينالي  river
فينتسبلس    city
فينكس   city
فينو    city
فينيتسا city
فينيتسيا    city
فينيتو  city
فينيكا  city
فينيكس  city
فيو-فورت    city
فيورنتينو   city
فيير    city
فيين    city
فيينا   capital
فيينتيان    capital
قابس    city
قاخ city
قاخاز-نك    city
قاراجوخور   city
قاروه   city
قازاخ   city
قازان   city
قاع-الريم   city
قالّا-نفحي  city
قالمة   city
قالويه  city
قانا    city
قانسو   city
قب-الياس    city
قبادلي  city
قبة-بشمرا   city
قبرص    country
قبريخا  city
قبله    city
قبلي    city
قبوستان city
قبيع    city
قدابيك  city
قدح     city
قراقورم city
قرة-باغ country
قرحة    city
قردحو   city
قرشي    city
قرصون   city
قرصيتا  city
قرطاجنة city
قرطاضة  city
قرطبا   city
قرطبة   city
قرعون   city
قرغيزستان   country
قرقشونه city
قُرَقَل-باغستان city
قرنايل  city
قرنة-شهوان  city
قره-باش city
قرورة   city
قرية    city
قرية-الحجة  city
قرية-بعبدا  city
قزوين   sea,region
قسنطينة city
قشقدار  city
قشن city
قصير    city
قضاء-الضنية city
قطر country
قطمون   city
قطور    city
قطين    city
قعطبة   city
قعقعية  city
قعقعية-الجسر    city
قعقعية-الصنوبر  city
قعقعية-للجسر    city
قفصة    city
قفط city
قلالي   city
قلاويه  city
قلب city
قلحات   city
قلعالو  city
قلعة-بعبدا  city
قلقيلية city
قلنسوة  city
قلوج    city
قلود-الباقية    city
قليعات  city
قلين    city
قليوب   city
قم  city
قماز    city
قنا city
قناة-   city
قناريت  city
قنبات-برمانا    city
قندع    city
قندهار  city
قنية    city
قنيطرة  city
قوانغشي city
قوبا    city
قوبا-خاشماز city
قوثنغ   city
قوريولي‎    city
قوسايا  city
قوسقو   city
قوص city
قوصية   city
قوقند   city
قونية   city
قويتشو  city
قويجاي  city
قويسنا  city
قيتولي  city
قيرنا   city
كا  city
كابان   city
كابانياس    city
كابريفي city
كابو-دلجادجو    city
كابول   capital
كابوي   city
كابيسا  city
كابيندا city
كات city
كاتاماركا   city
كاتريني city
كاتفنج  city
كاتماندو    capital
كاتنزارو    city
كاتي    city
كاثابا  city
كاجيرا  city
كاخاماركا   city
كادافو  city
كارا    sea
كارازو  city
كاراس   city
كاراغا  city
كارانسيبيش  city
كارباز  city
كاربنتاريا  sea
كاربنيسي    city
كارتشى  city
كارديف  city
كارذيتسا    city
كارسون-سيتي city
كارلسروه    city
كارناتاكا   city
كارنوليس    city
كارون   river
كارياكو city
كاريليا city
كازاخستان   country
كاساما  city
كاستريس capital
كاستوريا    city
كاستيلو-برانكو  city
كاسل    city
كاشاتاغ city
كاغاوا  city
كاغايان city
كاغواثو city
كاغوشيما    city
كافالا  city
كافرين  city
كاكاتا  city
كاكاودروف   city
كالابارزون  city
كالابريا    city
كالاسين city
كالاماتا    city
كالاو   city
كالغاري city
كالمار  city
كالوكان city
كالي    city
كالياري city
كاليفورنيا  city
كاليه   city
كاما    river
كاماغوي city
كامبانيا    city
كامبتشه sea
كامبراي city
كامبريدج    city
كامبو-غراندي    city
كامبوباسو   city
كامبوت  city
كامبونغ-تشام    city
كامبونغ-تشينانغ city
كامبونغ-توم city
كامبونغ-سبو city
كامبيتشي    city
كامد-اللوز  city
كامروز  city
كامفاينغ-فيت    city
كاموتس  sea
كان city
كاناغاوا    city
كانبرا  capital
كانتا-هامي  city
كانتربري    city
كانتربيري   city
كانتشانابوري    city
كانتن   city
كانتو   city
كاندال  city
كاندهلة city
كاندي   city
كاندية  city
كانزاس-سيتي city
كانزس-سيتي  city
كانساس  city
كانساي  city
كانغار  city
كانكان  city
كانكون  city
كاني-كيلي   city
كانيلو  city
كانينديو    city
كاوناس  city
كايانغيل    city
كايس    city
كايسونج city
كاينو   city
كايو    city
كبر city
كترة    city
كترمايا city
كتلونيا city
كجاتلينج    city
كجالاجادي   city
كجرات   city
كح  city
كحلونية city
كرابوبو city
كرابي   city
كراتشي  city
كراتييه city
كراجوي  city
كراسنودار   city
كراسنودار-كراي  city
كراسنويارسك city
كراسنويارسك-كراي    city
كراكاس  capital
كراكاو  city
كرانيي  city
كرايست-تشرتش    city
كرايستشيرش  city
كرايوفا city
كرباباد city
كربلاء  city
كرخا    city
كردامير city
كردستان city
كردستان-العراق  city
كردفان  city
كرزكان  city
كركبت   city
كركوك   city
كرم-زبدين   city
كرم-سدة city
كرمة-بني-سعيد   river
كرمة-علي    river
كرن city
كرواتيا country
كروز    city
كروسيفو city
كروم-عرب    city
كرونوبيرغ   city
كريات-آتا   city
كريات-شمونة city
كريات-موصقين    city
كريت    city
كريتر   city
كريتيل  city
كريستيان-سان    city
كريفلد  city
كسانثي  city
كسرنبا  city
كسروان  city
كسلا    city
كسليك   city
كسونغراد    city
كشمير   city
كفار-سابا   city
كفتون   city
كفر city
كفر-الدوار  city
كفر-الزيات  city
كفر-الزيت   city
كفر-الشيخ   city
كفر-بيت city
كفر-جرة city
كفر-حتى city
كفر-حرة city
كفر-حزير    city
كفر-دنيس    city
كفر-دونين   city
كفر-سعد city
كفر-شكر city
كفر-شيما    city
كفر-صقر city
كفر-عقاب    city
كفر-فوق city
كفر-مشكي    city
كفرا    city
كفربدا  city
كفربعل  city
كفربنين city
كفرتاي  city
كفرتبنيت    city
كفرتون  city
كفرجوز  city
كفرحاتا city
كفرحبو  city
كفرحتى  city
كفرحمام city
كفردبيان    city
كفردجال city
كفردلاقوس   city
كفررمان city
كفرزبد  city
كفرزينا city
كفرسرون city
كفرسلوان    city
كفرسير  city
كفرشلال city
كفرشلان city
كفرصارون    city
كفرصغاب city
كفرعقا  city
كفرعميه city
كفرفاقود    city
كفرفالوس    city
كفرفو   city
كفرفيلا city
كفرقاهل city
كفركحيل city
كفركلا  city
كفرملكي city
كفرنبرخ city
كفرنيس  city
كفروة   city
كفريا   city
كفرياسين    city
كفرياشيت    city
كفلاقطرة    city
كفور    city
كلارندون    city
كلاغنفورت   city
كلانتان city
كلباتا  city
كلبجر   city
كلكتا   city
كلوج-نابوكا city
كلوني   city
كليرمون-فيران   city
كليفلاند    city
كليمنجارو   city
كمبالا  capital
كمبهات  sea
كمبوديا country
كمونة   city
كمينز   city
كنار    city
كناريا-الكبرى   city
كنتاكي  city
كنجة    city
كنجة-قازاخ  city
كنجرلي  city
كندا    country
كندز    city
كنر city
كو-تابو city
كو-في-في-لي city
كو-كونغ city
كواخ    city
كوازولو-ناتال   city
كواسي-يونغ  city
كوالا-ترنجانو   city
كوالا-ترنغانو   city
كوالالمبور  capital
كوانتان city
كوانج-بن    city
كوانج-نام   city
كواندو-كوبانغو  city
كوانزا  city
كواهويلا    city
كوبا    country
كوبافوغور   city
كوبان   city
كوبر    city
كوبلنس  city
كوبنهاغن/كوبنهاجن   capital
كوبورغ  city
كوت-ديفوار - ساحل-العاج country
كوتا-بارو   city
كوتا-كينابالو   city
كوتايسي city
كوتايك  city
كوتبوس  city
كوتش    sea
كوتشابامبا  city
كوتشاني city
كوتشوسون    city
كوتشي   city
كوتشينغ city
كوتنجبرن    city
كوتوباكسي   city
كوتونو  city
كوتوي   city
كوثرية  city
كورال   sea
كورانبوي    city
كوربس-كريستي    city
كوربفوا city
كورة    city
كورتا-دي-أرجيش  city
كورتشي  city
كورتيز  city
كوردوبا city
كورديليرا   city
كورزيمي city
كورفو   city
كورك    city
كوركول  city
كورنث   city
كورو    sea
كورور   city
كوروزال city
كوروني  city
كورونيل-أوفيدو  city
كوريا-الجنوبية  country
كوريا-الشمالية  country
كوريتيبا    city
كورينثيا    city
كوريينتس    city
كوزاني  city
كوسار   city
كوسبا   city
كوسبيكو city
كوستاريكا   country
كوستي   city
كوسراي  city
كوسكاتلان   city
كوسوفا  city
كوسوفو  country
كوشا    city
كوشيتسه city
كوفا-ليما   city
كوفاسنا city
كوفنتري city
كوفو    city
كوفولا  city
كوكبا   city
كوكسهافن    city
كوكلي   city
كوكيس   city
كوكيمبو city
كولاك   city
كولاينيس    city
كولتشاك sea
كولد-لايك   city
كولدا   city
كولشيستر    city
كولمار  city
كولمبوس city
كولمبيا city
كولورادو    city
كولورادو-سبرينغس    city
كولومبو capital
كولومبوس    city
كولومبيا    country
كولومبيا-البريطانية city
كولون   city
كولونيا city
كولونيا-بوهنباي city
كولونيا-ديل-ساكرمينتو   city
كولونيا-ياب city
كولياكن city
كوليكورو    city
كوليما  city
كوم-أمبو    city
كوم-حمادة   city
كوماروم-إزترغون city
كوماسي  city
كوماموتو    city
كوماياجوا   city
كوماياغوا   city
كومبي-صالح  city
كومرات  city
كومنلاكسو   city
كومنولث organization
كوموتيني    city
كوميكون organization
كوميندادور  city
كوميويجني   city
كون-توم city
كوناكت  city
كوناكري capital
كونتيكت city
كونسبثيون   city
كونستانتسا  city
كونستانس    city
كونسيبسيون-لا-فيغا  city
كونغدنغ city
كونغسبيرغ   city
كونغو   city
كونكورد city
كونين   city
كوه-تشانغ   city
كوه-ساموي   city
كوه-سميت    city
كووبيو  city
كويابا  city
كَويارا city
كويافسكو-بومورسكي   city
كويتا   city
كويته   city
كويدو   city
كويرنافاكا  city
كويريتارو   city
كويست   city
كويمبرا city
كوينزلاند   city
كوينكا  city
كوينينج city
كي-لانغ city
كيب city
كيب-تاون    city
كيب-هابيتان city
كيبك    city
كيت city
كيتا    city
كيتزالتينانغو   city
كيتو    capital
كيتوي   city
كيدا    city
كيدال   city
كيدوغو  city
كيرالا  city
كيرام   city
كيرنتن  city
كيروفوغراد  city
كيرونا  city
كيريباتي - كيريباس  country
كيرينيا city
كيريوان city
كيزون   city
كيزيمو  city
كيسمايو city
كيسيفو  city
كيشي    city
كيشيناو capital
كيغالي  capital
كيغوما  city
كيفالونيا   city
كيفة    city
كيكلادس city
كيل city
كيلانتان    city
كيلكيس  city
كيلونا  city
كيما    city
كيمبيرلي    city
كيمنتس  city
كيميروفو    city
كيميروفو-أوبلاست    city
كين-جيانج   city
كين-مين city
كينتانا-رو  city
كينجستون    city
كينديا  city
كينشاسا capital
كينغستاون   capital
كينغستن city
كينغستون    capital
كينغستون-أبون-هل    city
كينكي   city
كينيا   country
كيه-نتيم    city
كيهيدي  city
كيوتو   city
كيوشو   city
كيونزير city
كييف    capital
كييل    city
کرمان   city
کرمانشاه    city
کهکيلويه-وبوير-أحمد city
گولستان city
لا-التاغراسيا   city
لا-بالما    city
لا-خوفينتود city
لا-روشيل    city
لا-رومانا   city
لا-غراسيوسا city
لا-غوميرا   city
لا-فيغا city
لا-ليبرتاد  city
لا-ليبرتاد  city
لا-يونيون   city
لاباز   capital
لاباسا  city
لابتف   sea
لابرادور    sea
لابوان  city
لابوري  city
لابي    city
لابينرنتا   city
لاتجالي city
لاتسيو  city
لاتفيا  country
لاجونيه city
لاجين   city
لاديغو  city
لارنكا  city
لاريدو  city
لاريسا  city
لاريوخا city
لاس-بالماس  city
لاس-بالماس-دي-جران-كناريا   city
لاس-توناس   city
لاس-فيغاس   city
لاسا    city
لاسيثي  city
لاصعانود    city
لاغوس   city
لافال   city
لافيليا city
لاك city
لاكشادويب   city
لاكومب  city
لاكونيا city
لاكويلا city
لالا    city
لام-دونج    city
لامبانغ city
لامسانا city
لامفون  city
لامي    city
لاميا   city
لانج-سون    city
لاندسهوت    city
لانزاروته   city
لانسينغ city
لانكاران    city
لانكاران-أستارا city
لانه    city
لانه-فيرو   city
لانيون  city
لاهاي   city
لاهور   city
لاو city
لاو-كاي city
لاوس - لاو  country
لاي-شو  city
لايبزيغ city
لايك-بلاسيد city
لايكود  city
لاينستر city
لايو    city
لباب    city
لبايا   city
لبراكنة city
لبعا    city
لبك city
لبنان   country
لبوة    city
لجرات   city
لحج city
لحفد    city
لرستان  city
لريب    city
لريك    city
لستر    city
لشبونة  capital
لعت city
لعصابة  city
لعلاي-قاش   city
لعيون   city
لغمان   city
لفيف    city
لقلوق   city
لقّو-عنسبا  city
لكديف   sea
لكنو    city
لمباييكه    city
لمبوبو  river
لندن    capital
لنس city
لنكولن  sea
لهتي    city
لو-مان  city
لو-هافر city
لواندا  capital
لوانغ-برابانغ   city
لوباتسي city
لوبامبا city
لوبلانا capital
لوبوري  city
لوبوسكي city
لوبيك   city
لوبيلسكي    city
لوتون   city
لودفيغسهافن city
لوراسيا continent
لوراين  city
لورد    city
لوردز   city
لوري    city
لوريتو  city
لورينسكوغ   city
لوزون   city
لوس-أنجلس   city
لوس-ريوس    city
لوس-سانتوس  city
لوس-لاجوس   city
لوساكا  capital
لوسيرن  city
لوغا    city
لوغانسك city
لوغوج   city
لوفا    city
لوفيلوفي    city
لوقا    city
لوكر    city
لوكربي  city
لوكسمبورغ   country,capital
لوكوتو  city
لوكوسا  city
لومايفيتي   city
لومبارديا   city
لومي    capital
لونتسي  city
لونج-آن city
لونغ    city
لونغ-بيتش   city
لونغوي  city
لونغياربيين city
لونيبورغ    city
لوه river
لويدمنستر   city
لويزيانا    city
لويفيل  city
لويي    city
لوييفيل city
لي-ين-شيانغ city
لياوفا  city
لياونينغ    city
ليباجا  city
ليبراتادور-جنرال-بيرناردو-أوهيجينز  city
ليبرفيل capital
ليبيا   country
ليبيريا country
ليبيريتس    city
ليتل-روك    city
ليتوانيا    country
ليتورال city
ليثبريدج    city
ليختنشتاين  country
ليدز    city
ليدن    city
ليدوك   city
ليريا   city
ليزهي   city
ليسبوس  city
ليستر   city
ليسوتو  country
ليغوريا city
ليفاذيا city
ليفربول city
ليفركوزن    city
ليفكاذا city
ليفكوشا city
ليفوكا  city
ليفيس   city
ليفينغستون  city
ليكانجر city
ليكسينغتون  city
ليكويسا city
ليل city
ليلهامر city
ليلو    city
ليلونغوي    capital
ليما    capital
ليماسول city
ليمبوبو city
ليمبورغ city
ليموج   city
ليموريا continent
ليميريك city
لينا    river
لينتز   city
ليندي   city
لينس    city
لينشيا  city
لينكون  city
ليولومويغا  city
ليون    city
ليوواردن    city
لييج    city
مابوتو  capital
ماتام   city
ماتانزاس    city
ماتشالا city
ماتو-غروسو  city
ماتو-غروسو-دو-سول   city
ماجلان-دي-لا-أنتركتيكا  city
ماجنكا  city
ماجورو  city
مادبا   city
مادري-دي-ديوس   city
مادستو  city
ماديا-براديش    city
ماديرا  city
ماديسون city
مار-روكز    city
مار-مخايل   city
مار-موسى    city
مارا    city
مارادي  city
مارانهاو    city
ماربورغ city
مارتاكيرت   city
مارتن   city
مارتوما city
مارتوني city
ماردة   city
ماردة   city
مارغاو  city
مارغي   city
ماركي   city
مارنون  river
ماروا   city
مارون-الراس city
مارويجيني   city
مارويه  city
ماري    city
ماريا-ترينيداد-سانشيز   city
ماريانا city
ماريانو-روكي-ألونسو city
ماريبور city
ماريلاند    city
مازندران    city
مازوفيتسكي  city
ماسا    city
ماساتشوستس  city
ماسالي  city
ماسايو  city
ماسترخت‏    city
ماسن    city
ماسياس  city
ماسيرو  capital
ماسينو  city
ماغديبورغ   city
ماغنيسيا    city
ماغورو  capital
مافتنغ  city
مافيكينج    city
ماكابا  city
ماكاو   city
ماكواتا city
ماكون   city
ماكيرا-ولوا city
ماكينزي river
مالابو  capital
مالاكا  city
مالامبا city
مالانجي city
مالاوي  country
مالدونادو   city
مالطا   country
مالكشم  city
مالكية-الساحل   city
مالمو   city
مالوكو  city
مالي    country
ماليتا  city
ماليزيا country
ماليندي city
ماليه   capital
مامو    city
مامودزو city
مانابى  city
ماناتوتو    city
ماناغوا capital
ماناواتو    city
ماناوس  city
مانسا-كونكو city
مانسفيلد    city
مانشستر‏    city
مانشيستر    city
مانغلور city
مانكونكو    city
مانهايم city
مانوس   city
مانوفاهي    city
مانونو  city
مانيبور city
مانيتوبا‏   city
مانيكا  city
مانيلا  capital
ماها-ساراخام    city
ماهاجانغا   city
ماهاراشترا  city
ماهي    city
ماو city
ماي-عيني    city
ماي-منيه    city
ماي-هونج-سون    city
ماياغوانا   city
مايدوغوري   city
مايسور  city
ماينتس  city
مايو    city
مايوت   city
مأرب    city
مبابان  capital
مبومالانجا  city
مبيا    city
مبيريك  city
متريت   city
متز city
متسامبورو   city
متسامودو    city
متسانغاموجي city
متوارا  city
متين    city
مجدل    city
مجدل-بلحيس  city
مجدل-ترشيش  city
مجدل-زون    city
مجدل-عنجر   city
مجدل-معوش   city
مجدلا   city
مجدلون  city
مجدليا  city
مجزوب   city
مجيدية  city
محج-قلعة    city
محرونة  city
محيبيب  city
محيدش   city
مختارة  city
مدانك   city
مدريد   capital
مدسين-هات   city
مدغشقر  country
مدق city
مدلين   city
مدنين   city
مدوخة   city
مذيخرة  city
مراح-الخوخ  city
مراح-السراج city
مراكش   city
مرج-الزهور  city
مرجبا   city
مرجعيون city
مرزق    city
مرسته   city
مرسى-علم    city
مرسى-مطروح  city
مرسية   city
مرسيليا city
مرسين   city
مركبا   city
مركة    city
مركزي   city
مركيبو  city
مرمرة   sea
مرو city
مروج    city
مروحين  city
مرياطة  city
مريجات  city
مريجة   city
مزبود   city
مزرعة-الاوساميات    city
مزرعة-البويضة   city
مزرعة-التفاح    city
مزرعة-الجرين    city
مزرعة-الحسينية  city
مزرعة-الحمرا    city
مزرعة-الخريبة   city
مزرعة-السيد city
مزرعة-الشوف city
مزرعة-الضهر city
مزرعة-المصيلح   city
مزرعة-الواسطة   city
مزرعة-بصفور city
مزرعة-بلدة  city
مزرعة-بوراشد    city
مزرعة-تولا  city
مزرعة-جميجم city
مزرعة-دمول  city
مزرعة-دير-تقلا  city
مزرعة-زقية  city
مزرعة-سردة  city
مزرعة-سنيبر city
مزرعة-شلبعل city
مزرعة-طير-سمحات city
مزرعة-عية   city
مزرعة-مشرف  city
مزرعة-يشوع  city
مزكة    city
مزهر    city
مزوزو   city
مزيارة  city
مستغانم city
مسقط    capital
مسكان   city
مسندم   city
مسيعيد  city
مسيلة   city
مشتاغا  city
مشتول-السوق city
مشتى-حسن    city
مشتى-حمود   city
مشحة    city
مشرف    city
مشغرة   city
مشمش    city
مشموشة  city
مشيخا   city
مصر country
مصراتة  city
مصوع    city
مطاي    city
مطروح   city
مطرية-الشومر    city
مطماطة  city
مطوبس   city
معاد    city
معاصر-الشوف city
معاصر-بيت-الدين city
معافر   city
معاليه-أدوميم   city
معان    city
معركة   city
معروب   city
معسكر   city
معلقة   city
معيذر   city
معيصرة  city
مغاغة   city
مغدوشة  city
مغيرية  city
مقابة   city
مقدونيا city
مقديشو  capital
مقوسا   city
مقولو   city
مقيبلة  city
مكة-المكرمة city
مكسي    city
مكسيكالي    city
مكسيكو  city
مكسيكو-سيتي capital
مكلس    city
مكنا    city
مكناس   city
مِلبورن city
ملتان   city
ملقا    sea
ملقة    city
ملكوال  city
ملكي    city
ملوي    city
مليحة   city
ممفيس   city
منارة   city
منتون   city
منجز    city
مندفرا  city
مندن    city
مندناو  city
مندوسا  city
منروفيا capital
منشأة-ناصر  city
منصف    city
منصورة  city
منصوريه city
منغروف-كاي  city
منغوليا country,region
منفلوط  city
منوبة   city
منورقة  city
منوف    city
منيا-القمح  city
منيابوليس   city
منيارة  city
منية-النصر  city
موانزا  city
موانغ-خاي   city
موانغ-فون-هونغ  city
موبتي   city
موخوتلنغ    city
مودوغ   city
مور city
مورا-ورومسدال   city
مورازان city
موراي   river
مورتس   city
مورفو   city
موروب   city
موروغورو    city
مورونا-سانتياغو city
موروني  capital
موريتانيا   country
موريشيوس    country
موريلوس city
موريليا city
موزمبيق country
موسجاو  city
موسفلسبير   city
موسكوأستراخان   capital
موسكوفسكاجا-أوبلاست city
موسيا   city
موغيليوف    city
موكا    city
موكداهان    city
موكسيكو city
موكيوا  city
مولدا   city
مولدوفا country
مولدوفا-نوا city
مولقي   city
مولهاوزن    city
مولهايم city
مولي    city
موليزي  city
موليفانوا   city
مومباسا city
مومباي  city
موناكو  country
موناكو-فيل  capital
مونبيلييه   city
مونتارغيس   city
مونتانا city
مونتبليير   city
مونتريال    city
مونتسيرادو  city
مونتغومري   city
مونتفيرميل  city
مونتي-بلاتا city
مونتيبيليارد    city
مونتيجياردينو   city
مونتيري city
مونتيفيديو  capital
مونتيكريستي city
موندولكيري  city
مونروي  city
مونسة   city
مونستر  city
مونسترمايفلد    city
مونسنيور-نويل   city
مونشنغلادباخ    city
مونغار  city
مونكتون city
مونمورانسي  city
مونو    city
موهون   city
موهيلز-هوك  city
موهيلي  city
موين-أوجوي  city
موين-سافالي city
موين-كوميه  city
ميازاكي city
مياغي   city
ميامي   city
مياو-لي city
ميت-سلسيل   city
ميت-غمر city
ميتز    city
ميتشواكان   city
ميتيليني    city
ميدلزبره    city
ميرتون  sea
ميرسيديس    city
ميركورا-تشيوك   city
ميروبا  city
ميريامبولي  city
ميريدا  city
ميزورام city
ميزوري  city
ميزون-ألفور city
ميزيوناس    city
ميس-الجبل   city
ميسا    city
ميسان   city
ميسن    city
ميسوري  river
ميسولونغي   city
ميسيساغا    city
ميسينيا city
ميسيونس city
ميشيغان city
ميغالايا    city
ميفدون  city
ميفلارا city
ميفوق   city
ميكرونيسيا  country
ميكلينبورغ  city
ميكو    city
ميكوليف city
ميكونغ  river
ميلاكي  city
ميلانو  city
ميلة    city
ميلكيوك capital
ميلو    city
ميلواكي city
ميلوز   city
ميلووكي city
ميماروبا    city
ميمس    city
ميمفس   city
مين city
مينا    city
مينابي  city
ميناس   city
ميناس-جيرايس    city
مينسك   capital
مينشي-تبينج city
مينغا-جوير  city
مينغه-شوير  city
مينيابوليس  city
مينيسوتا    city
مينينغ  city
ميه city
ميورقة  city
ميونخ   city
نابل    city
نابلس   city
نابو    city
نابولي  city
نابيه   city
نابيير-هاستينغ  city
ناتال   city
ناتيتانغو   city
ناجالاند    city
ناخون-باتوم city
ناخون-راتشاسيما city
ناخون-ساوان city
ناخون-سي-تاممارات   city
ناخون-فانوم city
ناخون-نايوك city
ناخيتشيفان  city
نادروكَا-نافوسا city
نادي    city
ناديكادك    city
نارا    city
ناراتيوات   city
نارين   city
نازينو  city
ناساو   capital
ناشفيل  city
ناعمة   city
ناغاساكي    city
ناغانو  city
ناغبور  city
ناغوا   city
نافبليو city
نالوت   city
نام-دن  city
نامبولا city
نامتسو  sea
ناموزي  city
ناميبي  city
ناميبيا country
نان city
نانت    city
نانتو   city
نانتير  city
نانسي   city
ناورو   country
ناوزوري city
ناياريت city
نايبيدو capital
نايتاسيري   city
نايميخين    city
نبراسكا city
نبروه   city
نبع-الصفا   city
نبي-أيلا    city
نبي-شيت city
نبي-عثمان   city
نتانيا  city
نجد city
نجد-عكار    city
نجران   city
نجري-سمبيلن city
نجع-حمادي   city
نجي-آن  city
نجيري-سمبيلن    city
نخل city
نخلة    city
ندولا   city
نزوى    city
نزيريكوري   city
نصر-النوبة  city
نغاتبانغ    city
نغارأرد city
نغارتشيلونغ city
نغاردماو    city
نغاريملينغوي    city
نغاونديري   city
نغونيه  city
نغيوال  city
نفتالان city
نفتجالا city
نقادة   city
نقفة    city
نكازيدجا    city
نكوص    city
نمرين   city
نمنغان  city
نمنگان  city
نمور    city
نميرية  city
نن-بن   city
نن-ثوان city
ننكرهار city
نهاريا  city
نهر-إبراهيم city
نهر-إيراوادي    city
نهر-حلوان   river
نهر-سيس city
نهر-غي  city
نواذيبو city
نواكشوط capital
نواوي   city
نوتنغهام    city
نوربوتن city
نورث-باتلفورد   city
نورث-كارولاينا  city
نورثامبتون  city
نورثلاند    city
نورد    city
نورد-تروندلاغ   city
نوردلاند    city
نورستان city
نورشوبينغ   city
نورفولك city
نورويتش city
نوسا    city
نوغال   city
نوغراد  city
نوفا-سكوشيا city
نوفو-ميستو  city
نوفوسيبيرسك city
نوفوسيبيرسك-أوبلاست city
نوفوكوزنتسك city
نوفي-ساد    city
نوكافيتاو   city
نوكو-ألوفا  capital
نونثابوري   city
نونغ-خاي    city
نونغبوا-لامفو   city
نوني    river
نووسافي city
نوولوبا city
نويبع   city
نويس    city
نويفا-وخا   city
نويفو-ليون  city
نياسا   city
نيالا   city
نيامي   capital
نيانزا  city
نيانغا  city
نيبا    city
نيبال   country
نيبس    city
نيبوك   city
نيترا   city
نيتزي-كوميه city
نيجني-نوفغورود  city
نيجني-نوفغورود-أوبلاست  city
نيجيريا country
نيحا    city
نيروبي  capital
نيس city
نيغتشيسار   city
نيفادا  city
نيفاشا  city
نيقوسيا capital
نيكاراجوا   country
نيكارسولم   city
نيكولا-تاون city
نيكيري  city
نيلسون  city
نيم city
نيمبا   city
نيمبوكو city
نيمروز  city
نين city
نينغشيا city
نينوى   city
نيو-ساوث-ويلز   city
نيواس   city
نيوأورلينز  city
نيوبليموث   city
نيوجرسي city
نيودلهي capital
نيور    city
نيورك   city
نيوزيلندا - أوتياروا - ماوري    country
نيوشاتل city
نيوكاسل-أبون-تاين   city
نيوكوين city
نيومكسيكو   city
نيوهامبشير  city
نيويلي-سور-مارني    city
نيويورك city
نييغاتا city
ها  city
ها-ألف  city
ها-تينا city
ها-جيانج    city
ها-دال  city
ها-نام  city
هاباي   city
هاتو-مايور  city
هاتو-مايور-دل-راي   city
هاتوهوبي    city
هاجدو-بيهار city
هادروت  city
هاربر   city
هارتفورد    city
هارداب  city
هاردرفيك    city
هارلم   city
هاروغيت city
هاريانا city
هاريسبرغ    city
هاريو   city
هاغن    city
هافانا  capital
هافنارفيوردور   city
هالاند  city
هالفيرده    city
هاله    city
هاليفاكس    city
هام city
هامار   city
هامبورغ city
هامشي   sea
هاميلتون    city
هامينلينا   city
هانج-ين city
هانوفر  city
هانوي   capital
هاو-جينج    city
هاواي   city
هاي-دونج    city
هاي-فونج    city
هاياليا city
هايتي   country
هايدلبرغ    city
هايدنهايم   city
هايفونغ city
هايلبرون    city
هبارية  city
هبرو    city
هدرسفيلد    city
هدسون   sea
هرات    city
هراري   capital
هرازدان city
هرتزيلية    city
هرجيسا  capital
هرري    city
هرلمرمير    city
هرمزکان city
هرموبوليس   city
هري city
هسن city
هلسنجبورج   city
هلسنكي  capital
هلماهرا sea
هلمند   city
هلينا   city
همدان   city
هندوراس country
هنلي-أون-تيمز   city
ههيا    city
هو-ساسندار  city
هوا-بن  city
هوا-فان city
هوالي-ين    city
هوامبو  city
هوب-تاون    city
هوبارت  city
هوباي   city
هوبستن  city
هوت-ماتسياترا   city
هورالاند    city
هورة    city
هوسان   city
هوشاي   city
هوشي-منه    city
هوف city
هوك باي city
هوكايدو city
هولسشتاين   city
هولغوين city
هولندا  country
هومبورج city
هومنباد city
هونان   city
هونغ-كونغ   city
هونغ-هي river
هونغتشون    city
هونولولو    city
هونيارا capital
هونيدوارا   city
هونين   city
هويلا   city
هويهويتينانغو   city
هيتلا   city
هيدالجو city
هيدمارك city
هيرماناس-ميرابال    city
هيرموسيلو   city
هيرنه   city
هيروشيما    city
هيريرا  city
هيرينفين    city
هيستنغس city
هيفيز   city
هيكوتة  city
هيلدسهايم   city
هيلفرسوم    city
هيلونغجيانغ city
هيليرود city
هيما    city
هينان   city
هيندرسن city
هينسشتي city
هيو city
هيوستن  city
هيوغو   city
هيومان-رايتس-ووتش   organization
هييريس  city
واترفورد    city
واترلو  city
وادان   city
وادي-الحور  city
وادي-الدلم  city
وادي-الست   city
وادي-النطرون    city
وادي-بانداما    city
وادي-جاموس  city
وادي-جزين   city
وادي-جيلو   city
وادي-خالد   city
وادي-زم city
وادي-شحرور  city
وادي-فعرا   city
واراب   city
وارسو   capital
وارن    city
واري    city
واسط    city
واشنطن  capital
واشنطن-دي-سي    city
واغادوغو    capital
واكاياما    city
والونيا city
وان     sea
وانجانوي    city
وانغ-نامثا  city
وانغاري city
وانغاني city
وانغدو-فودرانغ  city
وانكافيليكا city
وانوكو  city
وانيكا  city
وايكاتو city
واينر-نوستادت   city
وايومينغ    city
وبون-راتشاثاني  city
وتاسكوين    city
وجدة    city
ودتش    city
ودزكي   city
ودل sea
ودمدني  city
ودون-تاني   city
وربة    city
ورحانية city
وردانية city
وردك    city
ورزازات city
ورقلة   city
ورودكو  city
وزامورا city
وزان    city
وستفاليا    city
وصاب-السافل city
وطى-الجوز   city
وطى-المروج  city
وطى-فارس    city
وقويي-غلبيد city
ولاتة   city
ولسينج  city
ولكرل   city
ونسان   city
وهاي    sea
وهران   city
ووريك   city
وولسول  city
وولف    city
وولفرهامبتون    city
ووليو-نتام  city
ويبرن   city
ويتشيتا city
ويسبري  city
ويست-أورنج  city
ويستمورلاند city
ويسكنسن city
ويكيبيديا   organization
ويكيليكس    organization
ويل-نزاس    city
ويلتشير city
ويلز‏   city
ويلينغتون   capital
ويندزر  city
ويندهوك capital
وينو    city
وينيبيغ city
ويورسلن city
ياب city
يارديملي    city
يارفا   city
ياروسلافل   city
ياروسلافل-أوبلاست   city
يارون   city
يارين   capital
ياسوثون city
ياش city
ياطر    city
يافا    city
يالا    city
يالو    river
ياماغاتا    city
ياماغوتشي   city
ياماناشي    city
ياموسوكرو   capital
يانطا   city
يانغتسي river
يانوح   city
يانينة  city
ياوندي  capital
يحشوش   city
يحمر    city
يحمر-الشقيف city
يريفان  capital
يزد city
يلسبرويت    city
يلونايف city
يمتلاند city
يمونة   city
ين-باي  city
ينسي    river
ينغستاون    city
يني city
يهودية  city
يو  city
يوتا    city
يوثاي-ثاني  city
يوجياكرتا   city
يوخاري-قره-باغ  city
يوراسيك organization
يورك    city
يوركتن  city
يورو    city
يوغفا   city
يوفا    city
يوفاسكولا   city
يوكاتان city
يولاخ   city
يولاند  city
يون-لين city
يونسكو‏ organization
يونسيف  organization
يونشوبينغ   city
يونكتاد organization
يونكوبينغ   city
يونيسيف organization
يونين   city
يوينسو  city
يي  river
يي-لان  city
ييكاتيرينبرغ    city
"""


def _read_lexicon(text):
    """Return a {lexeme: label} dict from "lexeme label" lines,
    where the label is the last word of the line"""
    lexicon = {}
    for line in text.split('\n'):
        if not line.startswith('#'):
            line = line.rsplit(None, 1)
            if len(line) >= 2:
                lexicon[line[0]] = line[1]
    return lexicon


PROPER_NOUNS = _read_lexicon(TEXT)

# Phrases found around names, they are not names themselves:
# Ma3rouf: before a name (اسمه, يلقب ب), Tardhia: after a companion's
# name (رضي الله عنه), rasoul: titles of the Prophet (نبي الله)
NAME_CLUES = _read_lexicon(TEXT1)

# Place names, each with one or more labels, such as ("country", "capital"):
# country, capital, city (city, province or region), region (province or
# region), sea (sea, gulf or strait), river (river or lake), ocean,
# continent and organization (international organization)
PLACE_NOUNS = dict((name, tuple(labels.split(',')))
                   for name, labels in _read_lexicon(TEXT2).items())
