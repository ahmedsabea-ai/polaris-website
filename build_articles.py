#!/usr/bin/env python3
"""Builds /articles/ (index + one page per article) and sitemap.xml. Run: python3 build_articles.py"""
import html, json, os, re

SITE = "https://polarishd.co"
DATE = "2026-11-23"

PROG = {
    "skills": ("Skills in Action", "/ar/skills/", "برنامج Skills in Action من Polaris: تدريب مهارات ناعمة للمشرفين وقادة الفرق، مع تقرير بعد 90 يومًا بما تغيّر. وأول نصف يوم تجريبي مجاني."),
    "lss": ("Lean Six Sigma Green Belt", "/#programmes", "برنامج Lean Six Sigma Green Belt من Polaris: سبعة أيام (56 ساعة) مع التحضير لامتحان IASSC."),
    "sc": ("Supply Chain", "/#programmes", "برامج سلاسل الإمداد من Polaris تُنفَّذ داخل شركتك وتُبنى على منتجاتك ومورديك وعملياتك."),
    "sim": ("Challenge of Egypt", "/#simulation", "Challenge of Egypt: محاكاة ليوم واحد (8 ساعات) من تصميم GamingWorks، يبني فيها الفريق هرمًا كمشروع كامل."),
}
TOPIC = {"skills": "قياس أثر التدريب", "lss": "Lean Six Sigma", "sc": "سلاسل الإمداد", "sim": "التعلم بالمحاكاة"}

ARTICLES = [
dict(slug="six-sigma-terms", prog="lss",
 title="أربعة مصطلحات في Six Sigma يجب أن تعرفها",
 desc="DPMO ومستوى سيجما وCTQ وقدرة العملية: أربعة مصطلحات تتكرر في أي مشروع Six Sigma، بشرح بسيط ومثال لكل واحد.",
 body="""
من يدخل عالم Six Sigma لأول مرة يصطدم بالاختصارات قبل أن يصل إلى الفكرة. الخبر الجيد أن أغلب النقاش يدور حول عدد قليل من المصطلحات، وإذا فهمت هذه الأربعة ستتابع أي اجتماع تحسين بسهولة.

## 1. DPMO: العيوب لكل مليون فرصة
هو المقياس الأساسي في Six Sigma. لا يسأل «كم منتجًا معيبًا خرج؟» بل «كم مرة أخطأنا من بين كل الفرص التي كان يمكن أن نخطئ فيها؟».
مثال: فاتورة فيها خمسة حقول يمكن أن يقع الخطأ في أي منها. إذا راجعت 1,000 فاتورة ووجدت 25 خطأ، فعدد الفرص 5,000 والنتيجة 5,000 عيب لكل مليون فرصة.

## 2. مستوى سيجما (Sigma level)
رقم واحد يلخص أداء العملية: كلما ارتفع قلّت العيوب. المستوى السادس، الذي أخذت المنهجية اسمها منه، يعني 3.4 عيب فقط لكل مليون فرصة. أغلب العمليات غير المحسّنة تقف عند المستوى الثالث أو الرابع، أي آلاف العيوب لكل مليون.

## 3. CTQ: الخصائص الحرجة للجودة
العميل لا يقول «أريد انحرافًا معياريًا أقل»، بل يقول «أريد طلبي في موعده». CTQ هي ترجمة صوت العميل إلى شيء يمكن قياسه: التسليم خلال 48 ساعة، أو نسبة خطأ في الفاتورة أقل من 1%. بدونها يتحسن ما لا يهم العميل.

## 4. قدرة العملية (Cp و Cpk)
تقارن بين ما يسمح به العميل (حدود المواصفة) وما تنتجه العملية فعلًا (تشتتها الطبيعي). Cp يقيس اتساع التشتت فقط، و Cpk يضيف سؤالًا ثانيًا: هل العملية متمركزة في المنتصف؟ القيمة 1.33 أو أكثر تعد في العادة علامة على عملية قادرة.

## كيف ترتبط الأربعة معًا؟
تبدأ من CTQ لتعرف ما يهم العميل، تقيس الوضع الحالي بـ DPMO، تعبّر عنه بمستوى سيجما، ثم تستخدم Cp و Cpk لتعرف هل المشكلة في التشتت أم في التمركز. هذا هو المسار الذي يتدرب عليه حامل الـ Green Belt في مرحلتي Measure و Analyze.
"""),
dict(slug="six-sigma-facts", prog="lss",
 title="خمس معلومات عن Six Sigma قد تسمعها لأول مرة",
 desc="من أين جاءت Six Sigma، ولماذا الرقم 3.4، وما علاقة الأحزمة بالفنون القتالية؟ خمس حقائق قصيرة عن المنهجية.",
 body="""
Six Sigma اسم يتردد كثيرًا في إعلانات الوظائف والدورات، لكن قصتها نفسها أقل شهرة. هذه خمس معلومات تساعدك على فهم المنهجية وليس فقط حفظ اسمها.

## 1. بدأت في مصنع إلكترونيات
ظهرت المنهجية في شركة Motorola في منتصف الثمانينيات على يد المهندس Bill Smith، ثم انتشرت عالميًا بعد أن اعتمدتها General Electric في التسعينيات وجعلتها جزءًا من طريقة إدارة الشركة كلها.

## 2. الرقم 3.4 ليس عشوائيًا
الهدف المعروف هو 3.4 عيب لكل مليون فرصة. هذا الرقم يفترض أن أي عملية تنحرف قليلًا مع الوقت عن مركزها، فتُحسب النتيجة مع هامش أمان لهذا الانحراف. أي أنه هدف واقعي لعملية تعمل لسنوات، وليس لحظة مثالية في المعمل.

## 3. الأحزمة مأخوذة من الفنون القتالية
Yellow Belt و Green Belt و Black Belt ليست درجات علمية، بل أدوار داخل المشروع. حامل الـ Green Belt يقود مشروع تحسين في مجال عمله بجانب وظيفته، وحامل الـ Black Belt يتفرغ عادة لمشاريع أكبر ويدعم الآخرين.

## 4. ليست للمصانع فقط
أي عمل يتكرر يمكن قياسه وتحسينه: زمن فتح حساب في بنك، أخطاء صرف الدواء في مستشفى، دقة تجهيز الطلبات في مخزن، أو زمن الرد على العميل في مركز اتصال.

## 5. Lean و Six Sigma يكملان بعضهما
Lean يسأل: أين نضيّع الوقت والمجهود؟ و Six Sigma يسأل: لماذا تختلف النتيجة من مرة لأخرى؟ الجمع بينهما في Lean Six Sigma يعطي عملية أسرع وأدق في الوقت نفسه، وهذا سبب أن أغلب البرامج اليوم تدرّس الاثنين معًا.
"""),
dict(slug="lean-six-sigma-competitive-edge", prog="lss",
 title="كيف تخسر شركتك مكانها في السوق بدون Lean Six Sigma؟",
 desc="خمس طرق تخسر بها الشركات المال والعملاء دون أن تلاحظ، وكيف يعالجها Lean Six Sigma بالقياس لا بالانطباع.",
 body="""
الشركات لا تخسر مكانها في السوق بقرار واحد خاطئ في الغالب، بل بتسرّب صغير يتكرر كل يوم. Lean Six Sigma موجود ليجعل هذا التسرّب مرئيًا ثم يوقفه. هذه أشهر صوره.

## 1. تكلفة الجودة الرديئة لا تظهر في أي تقرير
إعادة الشغل، المرتجعات، الخصومات التعويضية، وساعات الموظفين في تصحيح الأخطاء: كلها تكاليف حقيقية لكنها موزعة على بنود كثيرة فلا يراها أحد مجتمعة.

## 2. الهدر يصبح «طريقة العمل»
Lean يحدد ثمانية أنواع من الهدر: العيوب، الإنتاج الزائد، الانتظار، المواهب غير المستغلة، النقل، المخزون الزائد، الحركة الزائدة، والمعالجة الزائدة. حين تعتاد عليها المؤسسة تتوقف عن رؤيتها.

## 3. القرارات تُبنى على الانطباع
«أظن أن المشكلة في المورد» جملة تكلف كثيرًا. منهجية DMAIC تفرض ترتيبًا واضحًا: عرّف المشكلة، قِس، حلّل السبب الجذري، ثم حسّن. فلا يُصرف مال على حل قبل التأكد من السبب.

## 4. المشكلة نفسها تعود كل ربع سنة
كثير من التحسينات ينجح أسابيع ثم يختفي. المرحلة الأخيرة في DMAIC، وهي Control، وظيفتها تثبيت النتيجة بمؤشرات ومسؤوليات واضحة حتى لا تعود العملية إلى ما كانت عليه.

## 5. المنافس يتعلم أسرع
حين يملك المنافس فريقًا يعرف كيف يحوّل شكوى عميل إلى مشروع تحسين له بداية ونهاية، فهو يخفض تكلفته ويرفع جودته في كل دورة، والفجوة تتسع مع الوقت.

## من أين تبدأ؟
لا تحتاج إلى برنامج ضخم. ابدأ بعملية واحدة تؤلم العميل أو تكلف كثيرًا، وشخص مدرَّب على مستوى Green Belt يقود مشروعًا واحدًا عليها. نتيجة مشروع واحد ناجح أقوى من أي عرض تقديمي في إقناع الإدارة.
"""),
dict(slug="supply-chain-crisis-management", prog="sc",
 title="كيف يتعامل مدير سلاسل الإمداد مع الأزمات المفاجئة؟",
 desc="ست خطوات عملية لمدير سلسلة الإمداد قبل الأزمة وأثناءها وبعدها: من خريطة المخاطر إلى مراجعة الدروس.",
 body="""
تأخر شحنة، توقف مورد رئيسي، ارتفاع مفاجئ في الطلب، أو قرار جمركي جديد: الأزمة في سلسلة الإمداد مسألة وقت. الفرق بين شركة تتعثر وأخرى تكمل العمل هو ما تم تجهيزه قبلها.

## قبل الأزمة
### 1. ارسم خريطة المخاطر
حدّد المواد والموردين والمسارات التي يتوقف عليها العمل، وقيّم كل واحد بسؤالين: ما احتمال تعطله؟ وما أثر ذلك؟ ركّز على ما يجمع الاحتمال والأثر معًا.

### 2. لا تعتمد على مصدر واحد
للمواد الحرجة، جهّز موردًا بديلًا معتمدًا ومجرَّبًا ولو بكميات صغيرة. تكلفة المورد الثاني أقل كثيرًا من تكلفة خط متوقف.

### 3. ضع مخزون الأمان في مكانه الصحيح
ليس المطلوب زيادة المخزون في كل شيء، بل في الأصناف التي تجمع بين أهمية عالية ومدة توريد طويلة أو غير مستقرة.

## أثناء الأزمة
### 4. اجمع الصورة الكاملة بسرعة
ما المخزون المتاح؟ ما الطلبات المفتوحة؟ ما الشحنات في الطريق؟ قرار يُتخذ ببيانات ناقصة قد يخلق أزمة ثانية.

### 5. فريق واحد وقناة تواصل واحدة
المشتريات والتخطيط والمبيعات والمالية في غرفة واحدة، ورسالة واحدة واضحة للعملاء والموردين. العميل يتقبل التأخير المعلن أكثر من الصمت.

## بعد الأزمة
### 6. راجع وسجّل
ما الذي نجح؟ ما الذي تأخر؟ ما الذي نغيّره في الخطة؟ الأزمة التي لا تُراجَع تتكرر بنفس تكلفتها.

هذه الموضوعات، من إدارة المخاطر إلى تخطيط المخزون والعلاقة مع الموردين، جزء أساسي من أي برنامج تدريبي في سلاسل الإمداد.
"""),
dict(slug="supply-chain-trends", prog="sc",
 title="ما الذي يتغير في سلاسل الإمداد؟ خمسة اتجاهات تستحق المتابعة",
 desc="المرونة قبل التكلفة، الرؤية اللحظية، التوريد القريب، الاستدامة، ومهارات التحليل: خمسة اتجاهات تعيد تشكيل سلاسل الإمداد.",
 body="""
لسنوات طويلة كان السؤال الأول في سلاسل الإمداد: كيف نخفض التكلفة؟ الاضطرابات المتتالية في السنوات الأخيرة أضافت أسئلة أخرى بالأهمية نفسها. هذه خمسة اتجاهات تظهر في أغلب الشركات مهما كان حجمها.

## 1. المرونة قبل أقل تكلفة
سلسلة مصممة لأقل تكلفة فقط تنكسر عند أول صدمة. الشركات تقبل اليوم تكلفة أعلى قليلًا مقابل بدائل جاهزة: مورد ثانٍ، مسار شحن بديل، أو مخزون أمان مدروس.

## 2. الرؤية اللحظية
معرفة مكان الشحنة وحالة المخزون وطلبات العملاء في الوقت نفسه لم تعد رفاهية. الجداول المتفرقة تُستبدل بأنظمة تربط التخطيط بالمشتريات والمخازن.

## 3. التوريد القريب
تقصير المسافة بين المورد والمصنع والعميل يقلل مدة التوريد ومخاطر الشحن الطويل. ليس مناسبًا لكل صنف، لكنه صار خيارًا يُدرس بجدية مع كل تعاقد جديد.

## 4. الاستدامة أصبحت مطلبًا
العملاء والجهات التنظيمية يسألون عن مصدر المواد وأثر النقل والتعبئة. مدير سلسلة الإمداد مطلوب منه أرقام عن هذا، وليس مجرد نوايا.

## 5. التحليل مهارة أساسية
التنبؤ بالطلب، تحديد مستويات المخزون، وتقييم الموردين كلها قرارات تعتمد على البيانات. المتخصص الذي يجمع فهم العمليات مع قراءة الأرقام هو الأكثر طلبًا.

## ماذا يعني ذلك لك؟
إذا كنت تعمل في المشتريات أو التخطيط أو المخازن، فالنظرة الشاملة للسلسلة من المورد إلى العميل هي ما يميزك. وهذه هي الزاوية التي نبني عليها برامجنا: السلسلة كلها، وليس وظيفة واحدة داخلها.
"""),
dict(slug="global-logistics-challenges", prog="sc",
 title="ستة تحديات لوجستية تواجهك عند دخول السوق العالمي",
 desc="الجمارك، Incoterms، مدد الشحن، التكلفة الكلية للوصول، العملة، والمرتجعات: ما يجب تجهيزه قبل أول شحنة تصدير أو استيراد.",
 body="""
البيع أو الشراء خارج بلدك يفتح سوقًا أكبر، لكنه يضيف طبقات لا تظهر في التجارة المحلية. معرفة هذه التحديات مبكرًا أرخص كثيرًا من اكتشافها مع أول شحنة محتجزة.

## 1. الجمارك والمستندات
كل بلد له قواعده في التصنيف الجمركي وشهادات المنشأ والمطابقة. خطأ في بند واحد قد يوقف الشحنة أيامًا. الحل: مخلّص جمركي موثوق، وقائمة مستندات ثابتة لكل وجهة.

## 2. من يتحمل ماذا؟ (Incoterms)
شروط مثل EXW و FOB و CIF و DAP و DDP تحدد أين تنتقل المسؤولية والتكلفة والمخاطر من البائع إلى المشتري. اختيار الشرط الخطأ قد يحمّلك شحنًا وتأمينًا لم تحسبهما في السعر.

## 3. مدد الشحن وتذبذبها
المشكلة ليست فقط أن الشحن الدولي أطول، بل أنه أقل انتظامًا. خطّط على المدة المتوقعة مع هامش، واحسب مخزون الأمان على أساس التذبذب لا المتوسط.

## 4. التكلفة الكلية للوصول (Landed cost)
سعر المنتج عند المورد جزء من القصة. أضف الشحن والتأمين والرسوم الجمركية والتخليص والنقل الداخلي والتخزين. المقارنة بين الموردين تكون على التكلفة عند باب مخزنك.

## 5. العملة وشروط الدفع
تغيّر سعر الصرف بين يوم الطلب ويوم السداد قد يمحو هامش الربح. اتفق على العملة وطريقة الدفع وتوقيته بوضوح، وراجع أثر ذلك على التدفق النقدي.

## 6. التوصيل الأخير والمرتجعات
تسليم العميل النهائي في بلد آخر وإرجاع منتج منه أعقد وأغلى مما تتوقع. حدّد سياسة المرتجعات وشريك التوصيل المحلي قبل أن تبدأ البيع، لا بعد أول شكوى.

## الخلاصة
اللوجستيات الدولية ليست وظيفة قسم الشحن وحده، بل قرار يشترك فيه المشتريات والمالية والمبيعات. وفهم الصورة الكاملة هو ما تبنيه دراسة سلاسل الإمداد بشكل منهجي.
"""),
dict(slug="inventory-management-tools", prog="sc",
 title="فئات الأدوات المستخدمة في إدارة المخزون",
 desc="خمس فئات من أدوات إدارة المخزون: التصنيف، تحديد الكميات، التخطيط، دقة السجلات، ومؤشرات الأداء، مع أشهر أداة في كل فئة.",
 body="""
إدارة المخزون توازن دائم بين خطرين: نفاد الصنف وخسارة البيع، أو تكدسه وتجميد المال. الأدوات كثيرة، لكن يمكن ترتيبها في خمس فئات، كل واحدة تجيب عن سؤال مختلف.

## 1. أدوات التصنيف: أين أركّز؟
- تحليل ABC: يرتب الأصناف حسب قيمتها. نسبة صغيرة من الأصناف (A) تمثل في العادة أغلب قيمة المخزون وتستحق أدق متابعة.
- تحليل XYZ: يرتبها حسب انتظام الطلب. X طلب مستقر، و Z طلب متقلب يصعب التنبؤ به.
الجمع بينهما يحدد سياسة مختلفة لكل مجموعة بدل قاعدة واحدة للجميع.

## 2. أدوات تحديد الكمية والتوقيت: كم أطلب ومتى؟
- الكمية الاقتصادية للطلب (EOQ): توازن بين تكلفة إصدار الطلب وتكلفة الاحتفاظ بالمخزون.
- نقطة إعادة الطلب (ROP): الاستهلاك المتوقع خلال مدة التوريد مضافًا إليه مخزون الأمان.
- مخزون الأمان (Safety stock): يغطي تذبذب الطلب وتأخر المورد.

## 3. أدوات التخطيط: ماذا سأحتاج لاحقًا؟
- MRP: يحسب احتياجات المواد الخام من خطة الإنتاج وقوائم المواد.
- DRP: يوزع المخزون على الفروع والمخازن حسب الطلب المتوقع في كل موقع.

## 4. أدوات دقة السجلات: هل الرقم في النظام صحيح؟
- الجرد الدوري (Cycle counting): عدّ جزء من الأصناف كل يوم بدل إيقاف العمل لجرد سنوي شامل.
- الباركود وتتبع المواقع: يقللان أخطاء الإدخال والصرف.

## 5. مؤشرات الأداء: هل أدير المخزون جيدًا؟
- معدل دوران المخزون (Inventory turnover).
- أيام التغطية (Days of supply).
- نسبة تلبية الطلب (Fill rate).

## كيف تختار؟
ابدأ بالتصنيف، لأنه يحدد أين يستحق المجهود. ثم طبّق أدوات الكمية والتوقيت على أصناف A أولًا، وتابع النتيجة بمؤشرين أو ثلاثة فقط. هذه الأدوات كلها جزء من تخطيط المخزون في أي برنامج لسلاسل الإمداد.
"""),
dict(slug="why-gamification-works", prog="sim",
 title="لماذا يعد التعلم بالمحاكاة واللعب مناسبًا لتطوير المهارات؟",
 desc="خمسة أسباب تجعل المحاكاة والـ Gamification أقوى من المحاضرة في تعليم المهارات العملية، ومتى لا تكون الاختيار المناسب.",
 body="""
أغلبنا حضر دورة ممتازة ثم عاد إلى مكتبه ولم يتغير شيء في طريقة عمله. المشكلة في الغالب ليست في المحتوى، بل في أن المهارة لا تُكتسب بالاستماع. هنا يأتي دور المحاكاة والـ Gamification.

## ما الفرق بين المصطلحين؟
الـ Gamification هو استخدام عناصر اللعب، مثل النقاط والأدوار والتحديات، في سياق تعليمي. والمحاكاة (Business simulation) تذهب أبعد: فريق يدير موقفًا يشبه الواقع ويتخذ قرارات لها نتائج. الاثنان يقومان على فكرة واحدة: التعلم بالتجربة.

## 1. تمارس بدل أن تسمع
حين تتخذ قرارًا بنفسك وترى نتيجته، ترتبط المعلومة بتجربة وليس بشريحة عرض. وهذا ما يبقى في الذاكرة بعد شهور.

## 2. النتيجة تظهر فورًا
في العمل الحقيقي قد تنتظر شهورًا لتعرف أثر قرارك. في المحاكاة ترى الأثر خلال دقائق، فتجرّب وتصحح أكثر من مرة في يوم واحد.

## 3. الخطأ آمن
مكان آمن للخطأ هو أفضل مكان للتعلم. فريق يفشل في الجولة الأولى ويفهم السبب يتعلم أكثر من فريق سمع قائمة نصائح.

## 4. الكل يشارك
لا يوجد مستمع في الصف الأخير. كل مشارك له دور، والفريق ينجح أو يتعثر معًا، فتظهر مهارات التواصل وتوزيع الأدوار كما هي في الواقع.

## 5. الربط بالعمل يحدث في النقاش
أهم جزء ليس اللعب نفسه بل جلسة النقاش بعده: ماذا حدث؟ لماذا؟ وأين نرى الشيء نفسه في شركتنا؟ هنا تتحول التجربة إلى خطوات تُطبق.

## متى لا تكون مناسبة؟
إذا كان الهدف حفظ معلومات أو اجتياز امتحان نظري، فالدراسة المنظمة أسرع. المحاكاة أقوى حين يكون الهدف تغيير سلوك: التخطيط، العمل كفريق، التواصل، واتخاذ القرار تحت ضغط.
"""),
dict(slug="choosing-simulation-training", prog="sim",
 title="خمسة أسئلة قبل أن تختار دورة تدريبية بالمحاكاة",
 desc="ليست كل دورة فيها لعبة تدريبًا بالمحاكاة. خمسة أسئلة تساعدك على اختيار برنامج يغيّر طريقة عمل فريقك فعلًا.",
 body="""
انتشرت الدورات التي تعلن أنها «تفاعلية» أو «بالألعاب»، لكن الفرق كبير بين نشاط ممتع في منتصف اليوم ومحاكاة مصممة لتغيير طريقة عمل الفريق. هذه خمسة أسئلة تكشف الفرق قبل أن تدفع.

## 1. هل اللعبة مرتبطة بأهداف تعلّم محددة؟
اسأل: ماذا سيفعل فريقي بشكل مختلف بعد هذا اليوم؟ المحاكاة الجيدة تُبنى حول مهارات واضحة، مثل التخطيط وإدارة المخاطر وتوزيع الأدوار، وليست فقرة ترفيهية.

## 2. من صمّم المحاكاة؟
المحاكاة التي طوّرتها جهة متخصصة وجُرّبت مع مئات الفرق تختلف عن لعبة ارتجلها المدرب. اسأل عن المصدر، وعن اعتماد المدرب لتقديمها.

## 3. هل هناك جولات متعددة؟
التعلم يحدث حين يجرّب الفريق، يرى النتيجة، يعدّل طريقته، ثم يجرّب مرة أخرى. جولة واحدة لا تكفي لرؤية أثر التغيير.

## 4. كم وقت النقاش بعد كل جولة؟
جلسة النقاش (Debrief) هي ما يحوّل اللعب إلى تعلّم. إذا كان البرنامج لعبًا متواصلًا بلا توقف للتحليل، فالفائدة ستبقى داخل القاعة.

## 5. هل تخرج بخطة للتطبيق؟
اليوم الناجح ينتهي بقائمة قصيرة: ما الذي سنبدأه، وما الذي سنوقفه، ومن المسؤول. بدونها يعود كل شيء كما كان يوم الأحد.

## مثال: Challenge of Egypt
في هذه المحاكاة من تصميم GamingWorks يعمل المشاركون كفريق مشروع مكلف ببناء هرم: يخططون، يوزعون الأدوار، يتعاملون مع المخاطر والتغييرات، ثم يتوقفون بعد كل مرحلة ليحللوا ما حدث ويحسّنوا طريقتهم. هي مناسبة للفرق التي تعمل معًا على مشاريع وتريد لغة مشتركة في التخطيط والتنفيذ.
"""),
dict(slug="measure-training-impact-90-days", prog="skills", date="2026-12-03", img="/assets/email/banner-skills.png",
 title="كيف تقيس أثر التدريب بعد 90 يومًا: دليل عملي لمسؤولي التدريب",
 desc="استمارة التقييم تقيس الرضا لا التغيير. سبع خطوات عملية لقياس أثر التدريب على السلوك والنتائج بعد 90 يومًا، مع مثال وقائمة ملاحظة.",
 body="""
تنتهي أغلب الدورات بالطريقة نفسها: استمارة تقييم، ودرجات مرتفعة، وصورة جماعية. ثم يعود الجميع إلى مكاتبهم، وبعد ثلاثة أشهر يسأل أحدهم: هل تغيّر شيء؟ لا أحد يعرف بالتحديد. المشكلة ليست في التدريب بالضرورة، بل في أننا لم نحدد مسبقًا ما الذي سنقيسه ومتى. يشرح هذا الدليل كيف تقيس أثر التدريب بعد 90 يومًا بأدوات بسيطة تناسب مسؤول التدريب في أي شركة، بدون برامج معقدة.

## ما الذي تقيسه استمارة التقييم فعلًا؟
استمارة نهاية الدورة تقيس رضا المشاركين: هل أعجبهم المدرب، وهل كانت القاعة مريحة، وهل شعروا أنهم تعلّموا. هذه معلومات مفيدة لتحسين الدورة نفسها، لكنها لا تقول شيئًا عن عمل الفريق بعد أسبوع أو شهر. يقسّم نموذج Kirkpatrick المعروف تقييم التدريب إلى أربعة مستويات:
- المستوى الأول، ردة الفعل: هل أعجب التدريب المشاركين؟
- المستوى الثاني، التعلّم: هل اكتسبوا معرفة أو مهارة؟
- المستوى الثالث، السلوك: هل يعملون بطريقة مختلفة في مكان العمل؟
- المستوى الرابع، النتائج: هل تحسّن مقياس في العمل بسبب ذلك؟
تتوقف أغلب الشركات عند المستويين الأول والثاني لأنهما سريعان وسهلان. أما ما يهم الإدارة فهو الثالث والرابع، وهما يحتاجان وقتًا وتخطيطًا مسبقًا. ويضيف نموذج Phillips مستوى خامسًا هو العائد المالي على الاستثمار، وهو مفيد لكنك لا تحتاجه في أول تجربة.

## لماذا 90 يومًا؟
السلوك الجديد يحتاج وقتًا ليظهر ويثبت. إذا قسّت بعد أسبوع فسترى حماس الدورة لا العادة الجديدة. وإذا انتظرت ستة أشهر تداخلت عوامل كثيرة وصعُب ربط التغيير بالتدريب. التسعون يومًا مدة معقولة: تكفي ليمارس المشرف السلوك عشرات المرات، وتقصر بما يكفي ليتذكر الجميع ما الذي تدرّبوا عليه. هذه ليست قاعدة علمية ثابتة بل اختيار عملي، والمهم أن تحدد الموعد قبل الدورة وليس بعدها.

[[fig]]

## سبع خطوات عملية
### 1. اختر سلوكًا واحدًا أو اثنين
لا تقِس «مهارات التواصل». اكتب جملة يمكن لشخص أن يلاحظها، مثل «المشرف يكرر التعليمات ويطلب من العامل أن يعيدها بكلماته» أو «المشرف يرفع المشكلة لمديره في اليوم نفسه». كلما كان السلوك أدق كان قياسه أسهل.
### 2. اربطه بمقياس موجود
اسأل: أي رقم نتابعه بالفعل يتأثر بهذا السلوك؟ قد يكون الأخطاء أو إعادة التشغيل أو التأخيرات أو الشكاوى أو دوران العمالة أو زمن الاستجابة. لا تخترع مقياسًا جديدًا إن كان لديك مقياس جاهز، فالرقم الموجود له تاريخ تقارن به.
### 3. سجّل قراءة الأساس قبل الدورة
خذ قيمة المقياس لآخر ثلاثة أشهر قبل التدريب، وسجّل نتيجة قائمة الملاحظة الأولى للفريق. بدون قراءة الأساس لن تستطيع أن تقول إن شيئًا تغيّر.
### 4. جهّز قائمة ملاحظة قصيرة
من ثلاثة إلى خمسة بنود، كل بند سلوك يُرى بالعين، ويجيب عنه المدير المباشر بـ «دائمًا» أو «أحيانًا» أو «أبدًا». تجد نموذجًا بعد قليل.
### 5. اجعل المدير المباشر شريكًا
التدريب وحده لا يغيّر السلوك إذا عاد المشرف إلى مدير لا يطلب هذا السلوك ولا يلاحظه. اطلب من المدير قبل الدورة أن يعرف السلوك المستهدف، وأن يخصص خمس دقائق أسبوعيًا لملاحظته.
### 6. قِس بعد 30 يومًا وبعد 90 يومًا
قراءة الثلاثين يومًا تنبّهك إن كان الفريق يتراجع، فتتدخل بتذكير أو جلسة قصيرة. قراءة التسعين يومًا هي التي تدخل التقرير.
### 7. انتبه للعوامل الأخرى
إذا تحسّن المقياس فقد يكون السبب موسمًا هادئًا أو نظامًا جديدًا. أبسط حل أن تقارن بفريق مشابه لم يتدرّب إن وُجد، وأن تكتب في التقرير أي تغييرات أخرى حدثت في الفترة نفسها. الصراحة هنا ترفع مصداقية التقرير ولا تضعفها.

## مثال توضيحي
هذا مثال افتراضي لتوضيح الفكرة، وليس نتيجة فعلية لعميل. فريق مشرفي مستودع يعاني من أخطاء في تجهيز الطلبات عند تغيير الورديات.
- السلوك المستهدف: تسليم الوردية بمذكرة مكتوبة من خمسة بنود.
- المقياس: عدد أخطاء التجهيز لكل ألف طلب.
- قراءة الأساس: متوسط الأشهر الثلاثة التي سبقت الدورة.
- بعد 30 يومًا: يراجع مدير المستودع نسبة الورديات التي سُلّمت بمذكرة.
- بعد 90 يومًا: نقارن أخطاء التجهيز بقراءة الأساس ونكتب التقرير.

## قائمة ملاحظة نموذجية لتسليم الوردية
يملؤها المدير المباشر مرة أسبوعيًا لمدة أسبوعين متتاليين.
- هل سلّم المشرف المهام المفتوحة بمذكرة مكتوبة؟
- هل ذكرت المذكرة المشكلات التي لم تُحل وما يلزم لإغلاقها؟
- هل طلب المشرف المستلم أن يعيد ما فهمه؟
- هل خُصص الوقت المتفق عليه للتسليم؟

## ماذا تكتب في تقرير الـ 90 يومًا؟
تقرير من صفحة أو صفحتين يكفي، ويضم خمسة أجزاء:
- السلوك المستهدف والمقياس، بالصيغة نفسها التي اتفقتم عليها قبل الدورة.
- قراءة الأساس وقراءة التسعين يومًا جنبًا إلى جنب.
- نتيجة قائمة الملاحظة عند 30 يومًا وعند 90 يومًا.
- أي عوامل أخرى قد تكون أثّرت في الرقم.
- توصية واضحة: نكمل كما هو، أو نقوّي المتابعة، أو نبحث عن سبب آخر غير التدريب.

## أخطاء شائعة
- الاكتفاء بقياس الرضا.
- اختيار مقياس لا يتأثر بالسلوك المستهدف.
- ترك المدير المباشر خارج الصورة.
- الوعد بنسبة تحسّن قبل معرفة قراءة الأساس.
- إخفاء النتائج التي لم تتحسّن، وهي غالبًا أكثر ما يفيد القرار التالي.

## وماذا لو لم يتغيّر شيء؟
قد يعني ذلك أن السلوك لم يترسخ بعد فتحتاج إلى متابعة أطول. وقد يعني أن المشكلة ليست في المهارة أصلًا، بل في الأدوات أو عبء العمل أو الحوافز أو الإجراءات. وهذا بالضبط ما يكشفه [تحليل الاحتياجات التدريبية](/ar/tna/) قبل التدريب، ولذلك نبدأ به. وإن أحببت أن تجربه بنفسك على ورقة، حمّل [قالب تحليل الاحتياجات المجاني بصيغة Excel](/ar/tna-template/).

## كيف نطبّق هذا في Polaris
في برنامج [Skills in Action](/ar/skills/) نتفق معكم على السلوك والمقياس قبل الجلسة الأولى، ونعمل على السلوك في محاكاة بحالات من عملياتكم، ثم نعود بعد 90 يومًا بتقرير يقول ما تغيّر وما لم يتغيّر. وأول نصف يوم تجريبي مع فريق واحد مجاني.
"""),
]

CSS = """
:root{--night:#0B4F82;--nile:#0672BA;--gold:#06AED2;--stone:#E3EEF8;--ink:#12263A;--muted:#4D6378;--paper:#fff;--wrap:1120px;
--body:"IBM Plex Sans Arabic","Source Sans 3",system-ui,-apple-system,"Segoe UI",Tahoma,sans-serif}
*{box-sizing:border-box}
body{margin:0;font-family:var(--body);font-size:18px;line-height:1.9;color:var(--ink);background:var(--paper)}
img,svg{max-width:100%;display:block}
a{color:var(--nile)}
:focus-visible{outline:3px solid var(--gold);outline-offset:3px;border-radius:4px}
.wrap{max-width:var(--wrap);margin:0 auto;padding:0 24px}
.site-header{border-bottom:1px solid var(--stone);background:#fff;position:sticky;top:0;z-index:10}
.site-header .wrap{display:flex;align-items:center;gap:24px;min-height:68px}
.brand img{height:46px;width:auto}
.nav{display:flex;gap:22px;margin-inline-start:auto;flex-wrap:wrap}
.nav a{text-decoration:none;font-weight:500;font-size:.98rem;color:var(--ink)}
.nav a:hover,.nav a[aria-current]{color:var(--nile)}
.btn{display:inline-block;white-space:nowrap;text-decoration:none;font-weight:600;font-size:1rem;padding:.6em 1.2em;border-radius:6px;background:var(--night);color:#fff}
h1,h2,h3{line-height:1.45;margin:0;font-weight:700;color:var(--night)}
h1{font-size:clamp(1.8rem,4.2vw,2.7rem)}
.lead{background:var(--night);color:#fff;padding:56px 0 48px}
.lead h1{color:#fff;max-width:22em}
.lead p{color:#C9D5E2;max-width:40em;margin:.8em 0 0;font-size:1.08rem}
.crumb{font-size:.92rem;color:#A9CCE8;margin:0 0 1em}
.crumb a{color:#DCE6F0}
.topic{display:inline-block;color:var(--gold);font-weight:600;font-size:.98rem;margin-bottom:.5em}
article{max-width:44em;margin:0 auto;padding:44px 24px 20px}
article p{margin:0 0 1.15em}
article h2{font-size:1.45rem;margin:1.7em 0 .5em}
article h3{font-size:1.15rem;margin:1.3em 0 .3em;color:var(--nile)}
article ul{margin:0 0 1.2em;padding-inline-start:1.3em}
article li{margin-bottom:.45em}
.cta{max-width:44em;margin:10px auto 60px;padding:0 24px}
.cta div{border:1px solid var(--stone);border-inline-start:6px solid var(--gold);border-radius:8px;padding:24px 26px;background:#FAFBFC}
.cta p{margin:0 0 .9em}
.more{max-width:44em;margin:0 auto 70px;padding:0 24px}
.more h2{font-size:1.2rem;margin-bottom:.6em}
.more ul{list-style:none;margin:0;padding:0}
.more li{border-top:1px solid var(--stone);padding:.7em 0}
.more a{text-decoration:none;font-weight:500}
.group{padding:44px 0 6px}
.group h2{font-size:1.5rem;margin-bottom:.9em}
.cards{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px}
.cards li{border:1px solid var(--stone);border-radius:8px;padding:22px 22px 18px}
.cards h3{font-size:1.14rem;margin-bottom:.45em}
.cards h3 a{color:var(--night);text-decoration:none}
.cards h3 a:hover{color:var(--nile)}
.cards p{margin:0;color:var(--muted);font-size:.98rem;line-height:1.75}
footer{border-top:1px solid var(--stone);padding:26px 0;margin-top:50px;font-size:.95rem;color:var(--muted)}
footer .wrap{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap}
footer a{color:inherit}
.fig{margin:1.6em 0}.fig svg{width:100%;height:auto;border-radius:10px}
.en{direction:ltr;unicode-bidi:isolate;font-family:"Source Sans 3","IBM Plex Sans Arabic",sans-serif}
html[lang=en]{--body:"Source Sans 3",system-ui,-apple-system,"Segoe UI",sans-serif}
html[lang=en] body{line-height:1.7;font-size:18px}
html[lang=en] h1,html[lang=en] h2,html[lang=en] h3{line-height:1.25}
@media (max-width:720px){.site-header .wrap{flex-wrap:wrap;padding-top:10px;padding-bottom:10px;gap:10px 18px}.nav{margin-inline-start:0;width:100%;order:3;gap:14px}.nav a{font-size:.9rem}.btn{margin-inline-start:auto}}
"""

HEAD = """<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} | Polaris Human Development</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="{ogtype}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{site}{img}">
{alt}
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&family=Baskervville:wght@400;500;600&family=Source+Sans+3:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/articles/articles.css">
{jsonld}
</head>
<body>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="/" aria-label="Polaris Human Development، الصفحة الرئيسية"><img src="/assets/polaris-logo.png" alt="Polaris Human Development" width="1299" height="462"></a>
    <nav class="nav" aria-label="القائمة الرئيسية">
      <a href="/#programmes">البرامج</a>
      <a href="/#simulation"><span class="en">Challenge of Egypt</span></a>
      <a href="/articles/"{cur}>المقالات</a>
      <a href="/tna/">تحليل الاحتياجات مجانًا</a>
      <a href="/#contact">تواصل معنا</a>
    </nav>
    <a class="btn" href="https://wa.me/201028332844" rel="noopener">واتساب</a>
  </div>
</header>
<main>
"""
FOOT = """</main>
<footer>
  <div class="wrap">
    <span>© 2026 <span class="en">Polaris for Human Development</span></span>
    <span><a href="mailto:info@polarishd.co">info@polarishd.co</a> &nbsp; <a href="/">polarishd.co</a></span>
  </div>
</footer>
</body>
</html>
"""

LATIN = re.compile(r"[A-Za-z][A-Za-z0-9&.\-]*(?:[ /][A-Za-z0-9&.\-]+)*")
def esc(t):
    return html.escape(t, quote=False)

FIG_LABELS = {
 "ar": ("قبل الدورة", "قراءة الأساس", "بعد 30 يومًا", "متابعة وتصحيح", "بعد 90 يومًا", "تقرير بما تغيّر", "الجدول الزمني لقياس أثر التدريب: قراءة الأساس قبل الدورة، ثم متابعة بعد 30 يومًا، ثم تقرير بعد 90 يومًا"),
 "en": ("Before the course", "Baseline reading", "Day 30", "Check and correct", "Day 90", "Report on what changed", "Timeline for measuring training impact: a baseline before the course, a check at 30 days, a report at 90 days"),
}
def figure(lang):
    a1,a2,b1,b2,c1,c2,alt = FIG_LABELS[lang]
    pts = [(110,a1,a2),(320,b1,b2),(530,c1,c2)]
    if lang == "ar":
        pts = [(530,a1,a2),(320,b1,b2),(110,c1,c2)]
    svg = '<svg viewBox="0 0 640 190" role="img" aria-label="%s" xmlns="http://www.w3.org/2000/svg"><rect width="640" height="190" rx="10" fill="#E3EEF8"/>' % html.escape(alt)
    svg += '<path d="M110 70 H530" stroke="#0672BA" stroke-width="3" stroke-dasharray="2 8" stroke-linecap="round"/>'
    for i,(x,t1,t2) in enumerate(pts):
        fill = "#06AED2" if i == 2 else "#0B4F82"
        svg += '<circle cx="%d" cy="70" r="14" fill="%s" stroke="#fff" stroke-width="3"/>' % (x, fill)
        svg += '<text x="%d" y="120" text-anchor="middle" font-family="IBM Plex Sans Arabic,Source Sans 3,sans-serif" font-size="17" font-weight="700" fill="#0B4F82">%s</text>' % (x, t1)
        svg += '<text x="%d" y="146" text-anchor="middle" font-family="IBM Plex Sans Arabic,Source Sans 3,sans-serif" font-size="15" fill="#4D6378">%s</text>' % (x, t2)
    svg += '</svg>'
    return '<figure class="fig">' + svg + '</figure>'

def inline(t):
    t = esc(t)
    return re.sub(r"\[([^\]]+)\]\((/[^)\s]*)\)", r'<a href="\2">\1</a>', t)

def render(body, lang="ar"):
    out, in_ul = [], False
    for raw in body.strip().split("\n"):
        line = raw.strip()
        if not line:
            continue
        if line.startswith("- "):
            if not in_ul:
                out.append("<ul>"); in_ul = True
            out.append("<li>" + inline(line[2:]) + "</li>"); continue
        if in_ul:
            out.append("</ul>"); in_ul = False
        if line.startswith("### "):
            out.append("<h3>" + esc(line[4:]) + "</h3>")
        elif line.startswith("## "):
            out.append("<h2>" + esc(line[3:]) + "</h2>")
        elif line == "[[fig]]":
            out.append(figure(lang))
        else:
            out.append("<p>" + inline(line) + "</p>")
    if in_ul:
        out.append("</ul>")
    return "\n".join(out)

def page_head(title, desc, url, ogtype, jsonld="", cur="", img="/assets/favicon-192.png", alt=""):
    return HEAD.format(title=html.escape(title), desc=html.escape(desc), url=url, ogtype=ogtype, site=SITE, jsonld=jsonld, cur=cur, img=img, alt=alt)

os.makedirs("articles", exist_ok=True)
open("articles/articles.css", "w", encoding="utf-8").write(CSS.strip() + "\n")
LASTMOD = {}
EN_PAGES = {"measure-training-impact-90-days"}
urls = [SITE + "/", SITE + "/tna/", SITE + "/articles/"]
for a in ARTICLES:
    url = f"{SITE}/articles/{a['slug']}/"
    urls.append(url)
    adate = a.get("date", DATE)
    LASTMOD[url] = adate
    pname, plink, ptext = PROG[a["prog"]]
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": a["title"], "description": a["desc"], "inLanguage": "ar",
          "datePublished": adate, "dateModified": adate, "mainEntityOfPage": url,
          "author": {"@type": "Organization", "name": "Polaris Human Development", "url": SITE},
          "publisher": {"@type": "Organization", "name": "Polaris Human Development", "logo": {"@type": "ImageObject", "url": SITE + "/assets/polaris-logo.png"}}}
    related = [b for b in ARTICLES if b["prog"] == a["prog"] and b is not a]
    alt = ""
    if a["slug"] in EN_PAGES:
        enurl = f"{SITE}/en/articles/{a['slug']}/"
        alt = f'<link rel="alternate" hreflang="ar" href="{url}">\n<link rel="alternate" hreflang="en" href="{enurl}">\n<link rel="alternate" hreflang="x-default" href="{enurl}">'
    h = page_head(a["title"], a["desc"], url, "article", '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>", img=a.get("img", "/assets/favicon-192.png"), alt=alt)
    h += f"""<section class="lead"><div class="wrap">
  <p class="crumb"><a href="/">الرئيسية</a> / <a href="/articles/">المقالات</a></p>
  <span class="topic">{esc(TOPIC[a['prog']])}</span>
  <h1>{esc(a['title'])}</h1>
  <p>{esc(a['desc'])}</p>
</div></section>
<article>
{render(a['body'])}
</article>
<aside class="cta"><div>
  <p>{esc(ptext)}</p>
  <a class="btn" href="{plink}">تفاصيل البرنامج</a> &nbsp; <a href="/ar/tna/">أو ابدأ بالتحليل المجاني</a>
</div></aside>
""" + ("""<nav class="more" aria-label="مقالات ذات صلة">
  <h2>اقرأ أيضًا</h2>
  <ul>
""" + "\n".join(f'    <li><a href="/articles/{b["slug"]}/">{esc(b["title"])}</a></li>' for b in related) + """
  </ul>
</nav>
""" if related else "") + FOOT
    os.makedirs(f"articles/{a['slug']}", exist_ok=True)
    open(f"articles/{a['slug']}/index.html", "w", encoding="utf-8").write(h)

idx = page_head("مقالات في سلاسل الإمداد و Lean Six Sigma والتعلم بالمحاكاة",
                "مقالات عملية قصيرة بالعربية من Polaris عن سلاسل الإمداد وإدارة المخزون و Lean Six Sigma والتدريب بالمحاكاة.",
                SITE + "/articles/", "website", cur=' aria-current="page"')
idx += """<section class="lead"><div class="wrap">
  <p class="crumb"><a href="/">الرئيسية</a></p>
  <h1>المقالات</h1>
  <p>شروحات عملية قصيرة في المجالات الثلاثة التي ندرّب عليها: سلاسل الإمداد، Lean Six Sigma، والتعلم بالمحاكاة.</p>
</div></section>
<div class="wrap">
"""
for key in ("skills", "lss", "sc", "sim"):
    idx += f'<section class="group"><h2>{esc(TOPIC[key])}</h2>\n<ul class="cards">\n'
    for a in ARTICLES:
        if a["prog"] == key:
            idx += f'  <li><h3><a href="/articles/{a["slug"]}/">{esc(a["title"])}</a></h3><p>{esc(a["desc"])}</p></li>\n'
    idx += "</ul></section>\n"
idx += "</div>\n" + FOOT
open("articles/index.html", "w", encoding="utf-8").write(idx)


EN_ARTICLES = {
 "measure-training-impact-90-days": dict(
  title="How to measure training impact after 90 days: a practical guide for training managers",
  desc="A feedback form measures satisfaction, not change. Seven practical steps to measure the effect of training on behaviour and results after 90 days, with an example and a checklist.",
  body=open("en_body.md", encoding="utf-8").read(), date="2026-12-03", img="/assets/email/banner-skills.png")}
EN_HEAD_FIX = [('<html lang="ar" dir="rtl">', '<html lang="en" dir="ltr">'), ("القائمة الرئيسية", "Main menu"), ("الصفحة الرئيسية", "home"),
 ('<a href="/#programmes">البرامج</a>', '<a href="/#programmes">Programmes</a>'), ('<a href="/articles/">المقالات</a>', '<a href="/articles/">Articles (Arabic)</a>'),
 ('<a href="/tna/">تحليل الاحتياجات مجانًا</a>', '<a href="/tna/">Free needs analysis</a>'), ('<a href="/#contact">تواصل معنا</a>', '<a href="/#contact">Contact</a>'), (">واتساب<", ">WhatsApp<")]
for slug, e in EN_ARTICLES.items():
    ar = [x for x in ARTICLES if x["slug"] == slug][0]
    url = f"{SITE}/en/articles/{slug}/"
    arurl = f"{SITE}/articles/{slug}/"
    urls.append(url); LASTMOD[url] = e["date"]
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": e["title"], "description": e["desc"], "inLanguage": "en",
          "datePublished": e["date"], "dateModified": e["date"], "mainEntityOfPage": url,
          "author": {"@type": "Organization", "name": "Polaris Human Development", "url": SITE},
          "publisher": {"@type": "Organization", "name": "Polaris Human Development", "logo": {"@type": "ImageObject", "url": SITE + "/assets/polaris-logo.png"}}}
    alt = f'<link rel="alternate" hreflang="en" href="{url}">\n<link rel="alternate" hreflang="ar" href="{arurl}">\n<link rel="alternate" hreflang="x-default" href="{url}">'
    h = page_head(e["title"], e["desc"], url, "article", '<script type="application/ld+json">' + json.dumps(ld) + "</script>", img=e["img"], alt=alt)
    h += f"""<section class="lead"><div class="wrap">
  <p class="crumb"><a href="/">Home</a> / Training impact</p>
  <span class="topic">Measuring training impact</span>
  <h1>{esc(e['title'])}</h1>
  <p>{esc(e['desc'])}</p>
  <p class="crumb"><a href="{arurl}" hreflang="ar" lang="ar">اقرأ بالعربية</a></p>
</div></section>
<article>
{render(e['body'], "en")}
</article>
<aside class="cta"><div>
  <p>Skills in Action from Polaris: soft skills training for supervisors and team leaders, with a report after 90 days on what changed. The first half-day pilot is free.</p>
  <a class="btn" href="/skills/">About the programme</a> &nbsp; <a href="/tna/">or start with the free analysis</a>
</div></aside>
""" + FOOT
    for a_, b_ in EN_HEAD_FIX:
        h = h.replace(a_, b_)
    os.makedirs(f"en/articles/{slug}", exist_ok=True)
    open(f"en/articles/{slug}/index.html", "w", encoding="utf-8").write(h)

EXTRA = [("/skills/", "2026-12-03"), ("/ar/skills/", "2026-12-03"), ("/ar/tna/", "2026-12-03"), ("/privacy/", "2026-11-23"), ("/tna-template/", "2026-12-03"), ("/ar/tna-template/", "2026-12-03")]
for p_, d_ in EXTRA:
    urls.append(SITE + p_); LASTMOD[SITE + p_] = d_
LASTMOD[SITE + "/tna/"] = "2026-12-03"; LASTMOD[SITE + "/articles/"] = "2026-12-03"

sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
    f"  <url><loc>{u}</loc><lastmod>{LASTMOD.get(u, DATE)}</lastmod></url>\n" for u in urls) + "</urlset>\n"
open("sitemap.xml", "w", encoding="utf-8").write(sm)
open("robots.txt", "w", encoding="utf-8").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
print(len(ARTICLES), "articles,", len(urls), "urls")
