# بيانات التطبيقات العشرة: إعدادات البناء، ونصوص المتجر، وممارسات البيانات
APPS = {
 "ajdad": dict(
  package="net.drimad.ajdad", host="ajdad.murshiduk.com", startPath="/", themeColor="#14306B", bgColor="#F5EEDF",
  shortName="أجداد", title_ar="أجداد - سير وأنساب", title_en="Ajdad - Ancestors' Stories",
  category="Social", category_ar="التواصل الاجتماعي", slogan_ar="سِيَرٌ تُروى وأنسابٌ تُحفظ",
  short_ar="انشر حكايات أجدادك واحفظ سيرهم وأنسابهم للأجيال القادمة",
  short_en="Share your ancestors' stories and preserve your family lineage",
  full_ar="""🌴 «أجداد»: شبكة عراقية تحفظ حكايات الأجداد وسيرهم وأنسابهم.

في كل بيت حكاية جدّ تستحق أن تُروى، وأنساب يخشى الكبار ضياعها. «أجداد» مساحة آمنة لكتابة هذه الحكايات ونشرها، يعرف بها الأبناء أصولهم ويتعلمون من سير من سبقوهم، بعيدًا عن النزاعات العشائرية والقانونية.

✨ ما يقدّمه التطبيق
• اكتب حكاية جدك أو جدتك مع سنة الوفاة وصورة إن وُجدت.
• سجّل نسبك حتى الجد الخامس أو أبعد.
• حدّد صلة القرابة: أب، جد أول، جد ثانٍ، وهكذا.
• علّق على حكايات الآخرين واقرأ سير الأجداد من مدن العراق المختلفة.
• صفحة لكل راوٍ تجمع ما نشره.
• بحث في الحكايات والأسماء.
• تحكّم في خصوصية نسبك وما يظهر منه للآخرين.

🔒 الدخول بحساب جوجل فقط، وتستطيع تعديل حكاياتك أو حذفها، أو حذف حسابك كاملًا من داخل التطبيق.

«وَجَعَلْنَاكُمْ شُعُوبًا وَقَبَائِلَ لِتَعَارَفُوا»""",
  full_en="""Ajdad is an Iraqi community for preserving the stories, biographies and lineages of our grandparents. Write your grandfather's or grandmother's story with the year of death and a photo, record your lineage up to the fifth grandfather or beyond, read and comment on other families' stories, and control the privacy of your lineage. Sign in with Google; edit or delete your stories, or delete your whole account, from inside the app.""",
  data=["name","email","userid","photos","ugc","location"], account=True, deletion_in_app=True,
  reviewer="سجّل الدخول بأي حساب جوجل، ثم اكتب نسبك وانشر حكاية تجريبية.",
 ),
 "sinara": dict(
  package="iq.sinara.app", host="sinara.murshiduk.com", startPath="/", themeColor="#023c3c", bgColor="#faf9f5",
  shortName="سِينارة", title_ar="سِينارة - فن السؤال", title_en="Sinara - The Art of Asking",
  category="Education", category_ar="التعليم", slogan_ar="شنو ببالك؟ خلّيه سؤال",
  short_ar="تعلّم مهارات التعامل مع الذكاء الاصطناعي وفن السؤال، بلهجة عراقية قريبة",
  short_en="Learn to work with AI and the art of asking good questions, in Iraqi Arabic",
  full_ar="""💡 «سِينارة»: منصة عراقية لتعلّم مهارات التعامل مع الذكاء الاصطناعي.

السؤال الجيد نصف الجواب. في «سِينارة» يتعلّم الصغير والكبير كيف يصوغ سؤاله للذكاء الاصطناعي حتى يحصل على أفضل نتيجة، ومع كل تفصيل مفيد يضيفه تضيء علامة الاستفهام أمامه أكثر.

✨ ما يقدّمه التطبيق
• مسار «فنّ السؤال»: أكاديمية بسبعة مستويات متدرجة.
• «فَطين» المرشد الآلي يدرّبك في أدوار ومواقف حياتية.
• مسارات لكل الأعمار: ألعاب لعمر ٤–٦، وموضوعات مدرسية لعمر ٧–١٢، ومشروعات لليافعين.
• اثنا عشر مجالًا مهنيًّا فيها عشرات التخصصات.
• مختبر البرومبتات ومكتبة جاهزة منها.
• صفحة إنجازاتي لمتابعة تقدّمك.
• يعمل دون إنترنت بعد أول تحميل.

لا يتطلب حسابًا، وتبقى بياناتك وتقدّمك محفوظة على جهازك.""",
  full_en="""Sinara is an Iraqi platform for learning how to work with AI. The "Art of Asking" path is a seven-level academy; Fateen, the robot guide, trains you through real-life roles. Paths for every age, twelve career fields, a prompt lab and library, and an achievements page. Works offline after first load. No account needed; your progress stays on your device.""",
  data=[], account=False, deletion_in_app=False,
  reviewer="لا يحتاج تسجيل دخول.",
 ),
 "allawh": dict(
  package="net.drimad.allawh", host="allawh.murshiduk.com", startPath="/", themeColor="#1b2a4a", bgColor="#f7f4ec",
  shortName="اللوح المحاور", title_ar="اللوح المحاور - المنهج العراقي", title_en="Allawh - Iraqi Textbooks",
  category="Education", category_ar="التعليم", slogan_ar="كتب المنهج العراقي دروسًا تفاعلية",
  short_ar="كتب المنهج العراقي دروسًا تفاعلية وتمارين واختبارات وأسئلة وزارية",
  short_en="Iraqi curriculum textbooks as interactive lessons, exercises and exams",
  full_ar="""📚 «اللوح المحاور»: كتب المنهج العراقي دروسًا تفاعلية، من الأول الابتدائي إلى السادس الإعدادي.

يحوّل «اللوح المحاور» الكتاب المدرسي إلى تجربة حية: دروس مشروحة، ونماذج ثلاثية الأبعاد، وتمارين متنوعة، واختبارات تشبه أسئلة الكتاب والأسئلة الوزارية، دون تغيير في المنهج.

✨ ما يقدّمه التطبيق
• كل المراحل: الابتدائية، والمتوسطة، والإعدادية بفرعيها العلمي والأدبي.
• المرحلة الابتدائية بأسلوب الألعاب: مراحل ونجوم وشخصية يختارها الطفل.
• المتوسطة والإعدادية بأسلوب المختبر: شرح، وأمثلة، واختبار في نهاية كل فصل.
• بنك أسئلة وزارية ومحاكي امتحانات للصفوف المنتهية.
• زر «لم أفهم» ودفتر للأخطاء يعيد عليك ما أخطأت فيه.
• تلاوة الآيات بصوت الشيخ عبد الباسط عبد الصمد في كتب التربية الإسلامية.

💚 المرحلة الابتدائية مجانية بالكامل، والفصل الأول من كل كتاب في المتوسطة والإعدادية مجاني.""",
  full_en="""Allawh turns Iraqi curriculum textbooks, from grade 1 to grade 12, into interactive lessons with explanations, 3D models, varied exercises and exams modeled on ministerial questions, without changing the curriculum. Primary grades are game-like; secondary grades are lab-style with chapter tests, a ministerial question bank and exam simulator, an "I didn't understand" button and a mistakes notebook. The whole primary stage is free, and the first chapter of every secondary book is free.""",
  data=["deviceid","purchase"], account=False, deletion_in_app=False,
  reviewer="كل الكتب مفتوحة حاليًّا دون رمز اشتراك؛ اختر مرحلة ثم صفًّا ثم كتابًا.",
 ),
 "rafdates": dict(
  package="net.drimad.rafdates", host="rafdates.murshiduk.com", startPath="/", themeColor="#2f6b3a", bgColor="#fbf5e8",
  shortName="رافديت", title_ar="رافديت - تمور عراقية", title_en="Rafdates - Iraqi Dates Store",
  category="Shopping", category_ar="التسوّق", slogan_ar="تمور الرافدين إلى باب بيتك",
  short_ar="متجر التمور العراقية: برحي، خستاوي، زهدي، دبس وكليجة، توصيل لكل المحافظات",
  short_en="Iraqi dates store: Barhi, Khastawi, date syrup and gift boxes, delivered",
  full_ar="""🌴 «رافديت»: تمور الرافدين من البستان إلى باب بيتك.

متجر إلكتروني للتمور العراقية الأصيلة ومنتجاتها، صُمّم للهاتف بأيقونات كبيرة وواضحة تناسب الكبار والصغار.

✨ ما يقدّمه التطبيق
• أصناف التمور العراقية: البرحي، والخستاوي، والزهدي، والمكتوم، وغيرها.
• الدبس والكليجة وعلب الهدايا.
• سلة مشتريات وتتبّع للطلبات.
• التوصيل إلى كل المحافظات العراقية.
• الدفع عند الاستلام.
• الدخول بحساب جوجل ورقم هاتف عراقي للتواصل بشأن الطلب.""",
  full_en="""Rafdates is an online store for authentic Iraqi dates and date products: Barhi, Khastawi, Zahdi and more, date syrup, klecha and gift boxes. Mobile-first with large clear icons, a shopping cart and order tracking, delivery to every Iraqi governorate and cash on delivery. Sign in with Google and an Iraqi phone number for order contact.""",
  data=["name","email","userid","phone","address","purchase"], account=True, deletion_in_app=False,
  reviewer="سجّل الدخول بأي حساب جوجل، واكتب رقمًا يبدأ بـ 07 (مثل 07700000000) لتصفح المتجر.",
 ),
 "ustadh": dict(
  package="net.drimad.ustadh", host="ustadh.murshiduk.com", startPath="/ar", themeColor="#12213f", bgColor="#fbf8f2",
  shortName="الأستاذ الذكي", title_ar="الأستاذ الجامعي الذكي", title_en="Smart University Professor",
  category="Productivity", category_ar="الإنتاجية", slogan_ar="مساحة عمل رقمية لأستاذ الجامعة",
  short_ar="أدوات وحاسبات وتعليمات لأساتذة الجامعات العراقية: التقييم والترقية والبحث",
  short_en="Tools, calculators and regulations for Iraqi university faculty members",
  full_ar="""🎓 «الأستاذ الجامعي الذكي»: مساحة عمل رقمية موحّدة لأعضاء الهيئة التدريسية في الجامعات العراقية الحكومية والأهلية.

✨ ما يقدّمه التطبيق
• حاسبة التقييم السنوي (استمارة ٢١) بمحاورها وأوزانها.
• حاسبة نقاط الترقية العلمية وفق التعليمات النافذة.
• مكتبة التعليمات والضوابط الجامعية.
• توليد الكتب الرسمية والمراسلات.
• تلخيص المحاضرات وتوليد الأسئلة وتصحيح الاختيار من متعدد آليًّا.
• إعداد الملازم والأدلة الدراسية.
• ملف أكاديمي يحفظ نشاطك البحثي والتدريسي.
• واجهة عربية مع خيار الإنجليزية.""",
  full_en="""Smart University Professor is a unified digital workspace for faculty members at Iraqi public and private universities: annual evaluation (Form 21) and promotion-points calculators, a library of university regulations, official letters, lecture summaries, question generation, automatic MCQ marking, study guides and an academic profile. Arabic interface with English option.""",
  data=["name","email","userid","files"], account=True, deletion_in_app=True,
  reviewer="أنشئ حسابًا جديدًا بأي بريد من صفحة «تسجيل الدخول».",
 ),
 "inbiq": dict(
  package="net.drimad.inbiq", host="inbiq.murshiduk.com", startPath="/", themeColor="#0d1b2a", bgColor="#0d1b2a",
  shortName="الإنبيق", title_ar="الإنبيق - المختبر الافتراضي", title_en="Inbiq - Virtual Biology Lab",
  category="Education", category_ar="التعليم", slogan_ar="جرّب التجربة قبل أن تدخل المختبر",
  short_ar="مختبر أحياء افتراضي ثلاثي الأبعاد: جرّب التجربة قبل أن تدخل المختبر الحقيقي",
  short_en="A realistic 3D virtual biology lab: try experiments before the real lab",
  full_ar="""🧪 «الإنبيق»: مختبر أحياء افتراضي يحاكي التجارب الحقيقية بدقة.

يتيح «الإنبيق» للطالب والباحث أن يجري تجربة المختبر خطوة خطوة على هاتفه قبل دخول المختبر الحقيقي، فيفهم الأدوات والخطوات والنتائج ويتجنّب الأخطاء.

✨ ما يقدّمه التطبيق
• محاكاة واقعية ثلاثية الأبعاد للأدوات والعينات.
• مستويان: الإعدادية العراقية والجامعة.
• تجارب في الخلية، والانقسام، والإنزيمات، والتنفس، والنبات، والكيمياء الحيوية.
• واجهة عربية مع المصطلحات العلمية بالإنجليزية.
• خمس تجارب مجانية، والباقي باشتراك.
• يعمل على الهاتف دون حاجة إلى حساب.""",
  full_en="""Inbiq is a realistic 3D virtual biology lab. Students and researchers perform lab experiments step by step on their phone before entering the real lab: cells, mitosis, enzymes, respiration, plants and biochemistry, at secondary-school and university levels. Arabic interface with English scientific terms. Five experiments are free; the rest need a subscription code. No account needed.""",
  data=[], account=False, deletion_in_app=False,
  reviewer="لا يحتاج تسجيل دخول؛ التجارب الخمس الأولى مفتوحة.",
 ),
 "naseebi": dict(
  package="com.naseebi.app", host="naseebi.murshiduk.com", startPath="/", themeColor="#1e2a4a", bgColor="#1e2a4a",
  shortName="نصيبي", title_ar="نصيبي - مستشارك قبل الزواج", title_en="Naseebi - Pre-Marriage Advisor",
  category="Lifestyle", category_ar="أسلوب الحياة", slogan_ar="اعرف نفسك أولًا",
  short_ar="استبيان وتحليل نفسي واجتماعي يساعدك على فهم نفسك واستعدادك للزواج",
  short_en="Understand yourself and your readiness for marriage with a guided analysis",
  full_ar="""💍 «نصيبي»: مستشارك قبل الزواج.

قبل البحث عن شريك الحياة، اعرف نفسك أولًا. يقدّم «نصيبي» استبيانًا مدروسًا للشباب العراقي يحلّل جوانب شخصيتك وأولوياتك واستعدادك للزواج، ثم يقدّم لك تقريرًا واضحًا وصريحًا.

✨ ما يقدّمه التطبيق
• أسئلة مصممة للمجتمع العراقي تكشف النضج العاطفي والاستقرار النفسي والجاهزية الحقيقية للزواج.
• تحليل ذكي ودقيق لإجاباتك.
• تقرير مفصّل بمؤشرات التوافق ونقاط القوة وما يحتاج إلى عناية.
• سجل لتقاريرك السابقة.
• وضع فاتح وغامق.

🔒 إجاباتك وتقاريرك محفوظة على جهازك فقط، ولا تُرسل إلى أي خادم، وتستطيع حذفها متى شئت.

تنبيه: التقرير للاسترشاد ولا يحل محل الاستشارة المتخصصة.""",
  full_en="""Naseebi is a pre-marriage advisor for Iraqi youth. A carefully designed questionnaire analyzes your personality, priorities and readiness for marriage, then gives you a clear, detailed report with compatibility indicators, strengths and areas to work on, plus a history of past reports. Your answers and reports stay on your device only. The report is guidance, not a substitute for professional counseling.""",
  data=[], account=False, deletion_in_app=False,
  reviewer="لا يحتاج تسجيل دخول؛ اختر «متابعة بدون حساب».",
 ),
 "muamalaty": dict(
  package="net.drimad.muamalaty", host="muamalaty.murshiduk.com", startPath="/", themeColor="#0A0C10", bgColor="#0A0C10",
  shortName="معاملاتي", title_ar="معاملاتي - دليل المعاملات", title_en="Muamalaty - Iraqi Paperwork",
  category="Tools", category_ar="الأدوات", slogan_ar="دليلك الذكي للمعاملات الحكومية",
  short_ar="دليلك الذكي للمعاملات الحكومية العراقية: المستمسكات والخطوات والرسوم والتذكير",
  short_en="Smart guide to Iraqi government paperwork: documents, steps, fees, reminders",
  full_ar="""📄 «معاملاتي»: دليلك الذكي لإنجاز المعاملات الحكومية العراقية.

✨ ما يقدّمه التطبيق
• المساعد «موسى»: اكتب ما تريد بلغتك («أريد أجدد الجواز») فيحدد المعاملة ويعرض المستمسكات والخطوات والرسوم والدائرة المختصة.
• دليل لأكثر من خمسين معاملة حكومية مصنّفة بحسب الوزارة.
• محرّك المسار الإجرائي: يرتّب لك خطوات المعاملات المترابطة ويقدّر المدة.
• «مستمسكاتي»: بيانات العائلة وتواريخ انتهاء الوثائق، مشفّرة على جهازك.
• تذكير قبل انتهاء الوثائق، ومواعيد لقاحات الأطفال، والتسجيل المدرسي، وجرعات الأدوية.
• قفل التطبيق برمز PIN.

🔒 لا يملك التطبيق خادمًا، وكل بياناتك تبقى مشفّرة على جهازك.

تنبيه: «معاملاتي» دليل مستقل غير تابع لأي جهة حكومية، والمعلومات للاسترشاد؛ تحقّق من الدائرة المختصة قبل المراجعة.""",
  full_en="""Muamalaty is a smart guide to Iraqi government paperwork. The assistant Musa understands plain requests and shows the required documents, steps, fees and the responsible office; a catalogue of 50+ procedures; a planner that orders dependent procedures; encrypted on-device family document records with expiry reminders, child vaccination and medicine reminders; PIN lock. No server: all data stays encrypted on your device. Independent guide, not affiliated with any government entity.""",
  data=[], account=False, deletion_in_app=False,
  reviewer="لا يحتاج تسجيل دخول.",
 ),
 "tarbawi": dict(
  package="net.drimad.tarbawi", host="tarbawi.murshiduk.com", startPath="/", themeColor="#0a3f31", bgColor="#f7f5ef",
  shortName="المرشد التربوي", title_ar="المرشد التربوي الإسلامي", title_en="Islamic School Counselor",
  category="Education", category_ar="التعليم", slogan_ar="ثانوية الحضرة المحمدية الإسلامية",
  short_ar="منصة الإرشاد التربوي لثانوية الحضرة المحمدية الإسلامية: بلاغات سرية ودعم نفسي",
  short_en="School counseling: confidential reports, wellbeing support and resources",
  full_ar="""🕌 «المرشد التربوي الإسلامي»: منصة الإرشاد التربوي لثانوية الحضرة المحمدية الإسلامية في الفلوجة.

تقرّب المنصة المرشد التربوي من الطلبة وأولياء الأمور، وتتيح لهم التواصل معه بسهولة وسرية.

✨ ما يقدّمه التطبيق
• صندوق بلاغات سري يصل إلى المرشد مباشرة، ويمكن إرساله دون ذكر الاسم.
• متابعة البلاغ برقم خاص.
• أسئلة نفسية وتربوية شائعة مع إجاباتها.
• «كيف حالك اليوم؟» وركن الطمأنينة للدعم المعنوي.
• المساعد الذكي للإجابة عن أسئلة المدرسة والنظام الدراسي.
• روابط كتب المنهج الرسمية، ومواعيد المرشد، ومهارات الدراسة.
• تواصل مباشر مع المرشد عبر واتساب.""",
  full_en="""The official counseling platform of Al-Hadhra Al-Muhammadiya Islamic Secondary School in Fallujah. A confidential reporting box that reaches the school counselor directly (anonymous reporting supported), report follow-up by code, common psychological and educational questions, wellbeing corner, a school Q&A assistant, links to official curriculum books, study skills, and direct WhatsApp contact with the counselor.""",
  data=["ugc_optional_contact"], account=False, deletion_in_app=False,
  reviewer="لا يحتاج تسجيل دخول.",
 ),
}
