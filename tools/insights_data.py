"""Insights blog (EN + AR): /insights/, /insights/<slug>/, /ar/insights/, /ar/insights/<slug>/ (built by tools/build_content.py).

Each article answers one question buyers ask, in both languages, with a short "In short" answer at the top
(the part AI answer engines quote), sections, an FAQ (FAQPage schema) and links to the matching services.

Writing rules: no made-up prices, statistics or quotes. Numbers about io2's own campaigns come from
tools/results_data.py (keep the two in step when the results are updated). No em dashes.
Paragraphs may contain simple HTML (<a>, <strong>); escape & as &amp;. A section item that is a list is ("ul", [...]);
a table is ("table", caption, [column headings], [[row heading, cell, ...], ...]).
"services" lists the matching service keys: the article shows them as related-service cards and each of those service pages
links back to the article. "all_services": True lists a general article on every service page.
"updated" is shown on the page as "Last updated" and used as dateModified: change it whenever the article's copy changes.

AUTHOR: set "author" to a real person on the io2 team (name, EN/AR job title, optional photo and profile URL)
to show a named author and Person schema. Until then articles are credited to the io2 team (Organization).
"""

# /insights/ hub: "published" is the day it went live. "updated" is the last change to the hub's own copy; the page shows
# the newer of this and the latest article update (see hub_dates in tools/home_content.py).
HUB_DATES = {"published": "2026-12-05", "updated": "2026-12-26"}

AUTHOR = None  # e.g. {"name": "...", "name_ar": "...", "role_en": "Head of Growth", "role_ar": "...", "url": "https://www.linkedin.com/in/..."}

ARTICLES = [
    {
        "slug": "how-to-choose-marketing-agency-oman",
        "published": "2026-12-12", "updated": "2027-01-02",
        "services": ["strategy", "social", "ads"],
        "all_services": True,  # a general buying guide: listed on every service page, and its first section links to all nine
        "en": {
            "title": "How to Choose a Marketing Agency in Oman: 7 Questions",
            "desc": "Choosing a marketing agency in Oman? Seven questions to ask about services, Arabic content, reporting, ad budgets, ownership, contract terms and proof.",
            "h1": "How to choose a marketing agency in Oman: 7 questions to ask",
            "kicker": "Buyer's guide",
            "short": [
                "Before you compare prices, compare answers. Ask every agency the same seven questions: what they do in-house, who writes your Arabic, how they measure results, how the ad budget is handled, who owns your accounts, what the scope and terms are, and what real work and numbers they can show.",
                "Good answers are specific and in writing. Vague answers on reporting, ownership or the ad budget are the ones that cause problems later.",
                "Judge an agency on the leads and sales its work brings and what each one costs, not on reach or likes alone.",
            ],
            "sections": [
                ("1. Does the agency do the work you actually need?", [
                    "Start with your goal (more enquiries, more online sales, a new launch) and check that the agency covers every step it needs. If content, ads and the website sit with three different suppliers, nobody owns the result across all three.",
                    "Ask which of these the agency does with its own team, and which it passes to someone else:",
                    ("ul", [
                        "<a href=\"/services/social-media-marketing/\">Social media marketing</a>: strategy, content calendars and community management.",
                        "<a href=\"/services/performance-marketing/\">Performance marketing and paid ads</a> on Google, Meta, TikTok and Snapchat.",
                        "<a href=\"/services/seo/\">SEO and AI search</a>, in Arabic and English.",
                        "<a href=\"/services/content-production/\">Content and video production</a>, including shoots and CGI.",
                        "<a href=\"/services/branding/\">Branding and identity</a>.",
                        "<a href=\"/services/web-design/\">Website design and development</a>.",
                        "<a href=\"/services/email-crm-automation/\">Email, CRM and marketing automation</a>.",
                        "<a href=\"/services/marketing-strategy/\">Marketing strategy and analytics</a>.",
                        "<a href=\"/services/ai-agents/\">AI agents</a> that answer customers on WhatsApp, chat and phone.",
                    ]),
                ]),
                ("2. Who writes your Arabic content, and is it written natively?", [
                    "If your customers read Arabic and English, ask who writes the Arabic: a native writer, or a translation of the English. Copy written natively for each audience reads naturally; a word-for-word translation usually does not.",
                    "The same applies to your website (proper right-to-left Arabic pages, not an automatic translation) and to SEO, because people search differently in Arabic and the keywords need their own research.",
                ]),
                ("3. How will results be measured and reported?", [
                    "Ask to see a sample report before you sign. Reach, views and likes are useful signals, but they are not the goal. A useful report shows enquiries, WhatsApp conversations, leads and sales, and what each one cost.",
                    "Ask when tracking is set up. It should be in place before the first rial of ad budget is spent (analytics, pixels and conversion tracking), otherwise nobody can say which campaigns brought the sales.",
                ]),
                ("4. Is the ad budget separate from the fee, and will you see the platform reports?", [
                    "An agency quote usually has two parts: the agency fee for strategy, content and management, and the ad budget that is spent on Meta, Google, TikTok or Snapchat. Ask for them as separate lines.",
                    "Ask whether you will have access to the ad platforms' own reports, so you can see exactly where the budget went. Our guide <a href=\"/insights/social-media-marketing-cost-oman/\">How much does social media marketing cost in Oman?</a> explains what drives the fee and how to compare quotes.",
                ]),
                ("5. Who owns the ad accounts, pages, website and content files?", [
                    "Your ad accounts, social pages, website, domain, tracking and content files are business assets. Ask who owns each one, who has admin access, and what you receive if you stop working with the agency. Get the answer in writing.",
                ]),
                ("6. What exactly is in the scope, and what are the terms?", [
                    "A clear scope makes quotes comparable. Ask for it in writing:",
                    ("ul", [
                        "Which platforms and channels are included.",
                        "How many posts, reels, videos or pages each month, and of what type.",
                        "Which languages, and who writes each one.",
                        "Response hours for comments and messages, and who handles them after hours (a person or an <a href=\"/insights/whatsapp-ai-agent-business-oman/\">AI agent</a>).",
                        "Whether ad management is included, and how often campaigns are reviewed.",
                        "Which report you receive, and how often.",
                        "The notice period if you want to stop.",
                    ]),
                ]),
                ("7. Can they show real work and real numbers?", [
                    "Ask to see work the agency made itself, and ask where any numbers come from. Results that come from the ad platforms' reports or from analytics, with the period they cover, are worth more than round figures with no source.",
                    "Be careful with guarantees. Cost per lead and sales depend on the sector, the offer, the season, the creative and the audience, so an agency that promises a fixed result before it has seen your data is guessing.",
                ]),
                ("The seven questions at a glance", [
                    "Use this table to compare what each agency tells you. It sums up the seven sections above.",
                    ("table", "Seven questions to ask a marketing agency in Oman, with good answers and warning signs", ["Question", "A good answer looks like", "A warning sign looks like"], [
                        ["1. Does the agency do the work you actually need?", "It covers every step your goal needs, and says which services its own team does and which it passes to someone else.", "Content, ads and the website sit with different suppliers, and nobody owns the result across all of them."],
                        ["2. Who writes your Arabic content, and is it written natively?", "A native writer writes the Arabic, your website has proper right-to-left pages, and Arabic keywords get their own research.", "The Arabic is a word-for-word or automatic translation of the English."],
                        ["3. How will results be measured and reported?", "You see a sample report before you sign. It shows enquiries, WhatsApp conversations, leads and sales, and what each one cost. Tracking is in place before any ad budget is spent.", "The report stops at reach, views and likes, or nobody can say when tracking will be set up."],
                        ["4. Is the ad budget separate from the fee, and will you see the platform reports?", "The fee and the ad budget are separate lines, and you have access to the ad platforms' own reports.", "You get one combined figure and cannot see where the ad budget went."],
                        ["5. Who owns the ad accounts, pages, website and content files?", "It is in writing: who owns each one, who has admin access, and what you receive if you stop.", "The answer on ownership is vague, or the agency will not put it in writing."],
                        ["6. What exactly is in the scope, and what are the terms?", "A written scope covers platforms, monthly content, languages, response hours, ad management, reports and the notice period.", "You get a price without a written scope, so you cannot compare it with other quotes."],
                        ["7. Can they show real work and real numbers?", "It shows work it made itself, and numbers that come with a source and the period they cover.", "Round figures with no source, or a fixed result promised before it has seen your data."],
                    ]),
                ]),
                ('What this means for your business', [
                    ("ul", [
                        'Put the same seven questions to every agency before you compare prices, and ask for the answers in writing.',
                        'Ask for the agency fee and the ad budget as separate lines, and have tracking in place before the first rial of ad budget is spent.',
                        'Treat your ad accounts, pages, website and content files as business assets: know who owns each one, and what you receive if you stop.',
                        'Judge the work on the leads and sales it brings and what each one costs, not on reach or likes alone.',
                    ]),
                ]),
                ("How io2 answers these questions", [
                    "io2 is a growth marketing agency in Muscat serving businesses across Oman and the GCC. Our <a href=\"/services/\">nine services</a> are delivered by one team, in Arabic and English, with copy written natively in each language. We agree the scope before any price, report monthly on leads and sales, and publish combined results from our clients' ad accounts, taken from the ad platforms' own reports, on our <a href=\"/work/\">case studies and results</a> page.",
                    "For question seven, you can watch the work itself in our three case studies:",
                    ("ul", [
                        "<a href=\"/work/oman-national-day-cgi/\">Oman National Day: a CGI celebration video</a>.",
                        "<a href=\"/work/ministry-of-commerce-hologram/\">Ministry of Commerce: a hologram presenter and a CGI campaign video</a>.",
                        "<a href=\"/work/avenues-mall-labubu-trend/\">Avenues Mall: riding the Labubu trend with CGI</a>.",
                    ]),
                    "You can put all seven questions to us in a <a href=\"/#consultation\">free 30-minute consultation</a>, online or in Muscat, in Arabic or English, with no obligation to work with us.",
                ]),
            ],
            "faq": [
                ("Should I choose one agency for everything or a specialist for each channel?", "Either can work. One team keeps strategy, content, ads and reporting connected; specialists can go deeper in a single channel. What matters is that someone is responsible for results across all your channels, and that the reporting brings them together."),
                ("What should I prepare before talking to agencies?", "Your goals, the channels you use today, what has and has not worked, a rough budget range, and access to your analytics and ad accounts if you have them. The more an agency can see, the more specific its answers can be."),
                ("Is it a warning sign if an agency guarantees results?", "Be careful. Results depend on the sector, the offer, the season, the creative and the audience. An agency can commit to a clear plan, tracking and honest reporting; a fixed cost per lead or a ranking promised before it has seen your data is a guess."),
                ("Does io2 offer a free consultation?", "Yes. Every business can book one free 30-minute consultation with io2's marketing and business experts, online or in Muscat, in Arabic or English, with no obligation."),
            ],
        },
        "ar": {
            "title": "كيف تختار وكالة تسويق في عُمان: 7 أسئلة تطرحها",
            "desc": "تبحث عن وكالة تسويق في عُمان؟ سبعة أسئلة تطرحها عن الخدمات والمحتوى العربي والتقارير وميزانية الإعلانات والملكية وشروط التعاقد والأعمال الحقيقية.",
            "h1": "كيف تختار وكالة تسويق في عُمان: 7 أسئلة تطرحها قبل التعاقد",
            "kicker": "دليل الاختيار",
            "short": [
                "قبل أن تقارن الأسعار، قارن الإجابات. اطرح على كل وكالة الأسئلة السبعة نفسها: ماذا تنفذ بفريقها، ومن يكتب محتواك العربي، وكيف تقيس النتائج، وكيف تُدار ميزانية الإعلانات، ومن يملك حساباتك، وما النطاق والشروط، وما الأعمال والأرقام الحقيقية التي تستطيع أن تريك إياها.",
                "الإجابات الجيدة محددة ومكتوبة. أما الإجابات المبهمة عن التقارير أو الملكية أو ميزانية الإعلانات فهي التي تسبب المشاكل لاحقًا.",
                "احكم على الوكالة بالعملاء المحتملين والمبيعات التي يجلبها عملها وتكلفة كل منها، لا بالوصول والإعجابات وحدها.",
            ],
            "sections": [
                ("1. هل تقدّم الوكالة العمل الذي تحتاجه فعلًا؟", [
                    "ابدأ بهدفك (استفسارات أكثر، أو مبيعات إلكترونية أكثر، أو إطلاق جديد) وتأكد أن الوكالة تغطي كل خطوة يحتاجها. إذا كان المحتوى عند مورّد والإعلانات عند آخر والموقع عند ثالث، فلا أحد مسؤول عن النتيجة عبر الثلاثة.",
                    "اسأل أيًا من هذه الخدمات تنفذه الوكالة بفريقها، وأيها تسلّمه لجهة أخرى:",
                    ("ul", [
                        "<a href=\"/ar/services/social-media-marketing/\">التسويق عبر السوشال ميديا</a>: الاستراتيجية وتقويم المحتوى وإدارة المجتمع.",
                        "<a href=\"/ar/services/performance-marketing/\">التسويق بالأداء والإعلانات المدفوعة</a> على Google وMeta وTikTok وSnapchat.",
                        "<a href=\"/ar/services/seo/\">تحسين محركات البحث والبحث بالذكاء الاصطناعي</a>، بالعربية والإنجليزية.",
                        "<a href=\"/ar/services/content-production/\">صناعة المحتوى والفيديو</a>، بما في ذلك التصوير وCGI.",
                        "<a href=\"/ar/services/branding/\">الهوية التجارية</a>.",
                        "<a href=\"/ar/services/web-design/\">تصميم المواقع وتطويرها</a>.",
                        "<a href=\"/ar/services/email-crm-automation/\">التسويق بالبريد وCRM والأتمتة</a>.",
                        "<a href=\"/ar/services/marketing-strategy/\">الاستراتيجية التسويقية والتحليلات</a>.",
                        "<a href=\"/ar/services/ai-agents/\">وكلاء الذكاء الاصطناعي</a> الذين يردون على العملاء عبر واتساب والدردشة والهاتف.",
                    ]),
                ]),
                ("2. من يكتب محتواك العربي، وهل يُكتب أصلًا بالعربية؟", [
                    "إذا كان عملاؤك يقرؤون العربية والإنجليزية، فاسأل من يكتب المحتوى العربي: كاتب عربي أصيل، أم ترجمة للنص الإنجليزي؟ النص المكتوب أصلًا لكل جمهور يُقرأ بشكل طبيعي، أما الترجمة الحرفية فغالبًا لا.",
                    "ينطبق الأمر نفسه على موقعك (صفحات عربية حقيقية من اليمين إلى اليسار، لا ترجمة آلية) وعلى SEO، لأن الناس يبحثون بالعربية بطريقة مختلفة وتحتاج الكلمات المفتاحية العربية إلى بحث خاص بها.",
                ]),
                ("3. كيف ستُقاس النتائج ويُرفع التقرير عنها؟", [
                    "اطلب نموذج تقرير قبل التوقيع. الوصول والمشاهدات والإعجابات مؤشرات مفيدة، لكنها ليست الهدف. التقرير المفيد يعرض الاستفسارات ومحادثات واتساب والعملاء المحتملين والمبيعات، وتكلفة كل منها.",
                    "اسأل متى يُعدّ التتبع. يجب أن يكون جاهزًا قبل صرف أول ريال من ميزانية الإعلانات (التحليلات والبكسل وتتبع التحويلات)، وإلا فلن يستطيع أحد أن يعرف أي الحملات جلبت المبيعات.",
                ]),
                ("4. هل ميزانية الإعلانات منفصلة عن الرسوم، وهل سترى تقارير المنصات؟", [
                    "عرض سعر الوكالة يتكون عادة من جزأين: رسوم الوكالة مقابل الاستراتيجية والمحتوى والإدارة، وميزانية الإعلانات التي تُصرف على Meta وGoogle وTikTok وSnapchat. اطلب كلًا منهما كبند منفصل.",
                    "اسأل هل ستتمكن من الاطلاع على تقارير المنصات الإعلانية نفسها، لترى أين صُرفت الميزانية بالضبط. يشرح دليلنا <a href=\"/ar/insights/social-media-marketing-cost-oman/\">كم تكلفة التسويق عبر السوشال ميديا في عُمان؟</a> ما الذي يحدد الرسوم وكيف تقارن العروض.",
                ]),
                ("5. من يملك الحسابات الإعلانية والصفحات والموقع وملفات المحتوى؟", [
                    "حساباتك الإعلانية وصفحاتك على السوشال ميديا وموقعك ونطاقه وأدوات التتبع وملفات المحتوى أصول تخص نشاطك. اسأل من يملك كلًا منها، ومن لديه صلاحية المدير، وماذا تستلم إن توقفت عن العمل مع الوكالة. واطلب الإجابة مكتوبة.",
                ]),
                ("6. ما الذي يشمله النطاق بالضبط، وما الشروط؟", [
                    "النطاق الواضح يجعل العروض قابلة للمقارنة. اطلبه مكتوبًا:",
                    ("ul", [
                        "المنصات والقنوات المشمولة.",
                        "عدد المنشورات أو الريلز أو الفيديوهات أو الصفحات شهريًا، ونوعها.",
                        "اللغات، ومن يكتب كل لغة.",
                        "ساعات الرد على التعليقات والرسائل، ومن يتولاها خارج ساعات العمل (شخص أو <a href=\"/ar/insights/whatsapp-ai-agent-business-oman/\">وكيل ذكاء اصطناعي</a>).",
                        "هل تشمل الخدمة إدارة الإعلانات، وكم مرة تُراجع الحملات.",
                        "التقرير الذي ستستلمه، وكم مرة.",
                        "مدة الإشعار إن أردت التوقف.",
                    ]),
                ]),
                ("7. هل تستطيع أن تريك أعمالًا وأرقامًا حقيقية؟", [
                    "اطلب رؤية أعمال صنعتها الوكالة بنفسها، واسأل من أين تأتي الأرقام. النتائج المأخوذة من تقارير المنصات الإعلانية أو من أدوات التحليل، مع الفترة التي تغطيها، أهم من أرقام مدوّرة بلا مصدر.",
                    "احذر من الضمانات. تكلفة العميل المحتمل والمبيعات تعتمد على القطاع والعرض والموسم والإبداع والجمهور، فالوكالة التي تعد بنتيجة ثابتة قبل أن ترى بياناتك تخمّن.",
                ]),
                ("الأسئلة السبعة في جدول واحد", [
                    "استخدم هذا الجدول لمقارنة ما تقوله لك كل وكالة. وهو يلخّص الأقسام السبعة أعلاه.",
                    ("table", "سبعة أسئلة تطرحها على وكالة التسويق في عُمان، مع الإجابات الجيدة وعلامات التحذير", ["السؤال", "كيف تبدو الإجابة الجيدة", "كيف تبدو علامة التحذير"], [
                        ["1. هل تقدّم الوكالة العمل الذي تحتاجه فعلًا؟", "تغطي كل خطوة يحتاجها هدفك، وتوضح أي الخدمات ينفذها فريقها وأيها تسلّمه لجهة أخرى.", "المحتوى والإعلانات والموقع عند مورّدين مختلفين، ولا أحد مسؤول عن النتيجة عبرها كلها."],
                        ["2. من يكتب محتواك العربي، وهل يُكتب أصلًا بالعربية؟", "يكتب المحتوى العربي كاتب عربي أصيل، ولموقعك صفحات عربية حقيقية من اليمين إلى اليسار، وللكلمات المفتاحية العربية بحث خاص بها.", "النص العربي ترجمة حرفية أو آلية للنص الإنجليزي."],
                        ["3. كيف ستُقاس النتائج ويُرفع التقرير عنها؟", "ترى نموذج تقرير قبل التوقيع، يعرض الاستفسارات ومحادثات واتساب والعملاء المحتملين والمبيعات وتكلفة كل منها. ويكون التتبع جاهزًا قبل صرف أي مبلغ من ميزانية الإعلانات.", "يتوقف التقرير عند الوصول والمشاهدات والإعجابات، أو لا أحد يعرف متى سيُعدّ التتبع."],
                        ["4. هل ميزانية الإعلانات منفصلة عن الرسوم، وهل سترى تقارير المنصات؟", "الرسوم وميزانية الإعلانات بندان منفصلان، ويمكنك الاطلاع على تقارير المنصات الإعلانية نفسها.", "تحصل على رقم واحد يجمع الاثنين، ولا تستطيع أن ترى أين صُرفت ميزانية الإعلانات."],
                        ["5. من يملك الحسابات الإعلانية والصفحات والموقع وملفات المحتوى؟", "الإجابة مكتوبة: من يملك كلًا منها، ومن لديه صلاحية المدير، وماذا تستلم إن توقفت.", "الإجابة عن الملكية مبهمة، أو ترفض الوكالة كتابتها."],
                        ["6. ما الذي يشمله النطاق بالضبط، وما الشروط؟", "نطاق مكتوب يشمل المنصات والمحتوى الشهري واللغات وساعات الرد وإدارة الإعلانات والتقارير ومدة الإشعار.", "تحصل على سعر بلا نطاق مكتوب، فلا تستطيع مقارنته بالعروض الأخرى."],
                        ["7. هل تستطيع أن تريك أعمالًا وأرقامًا حقيقية؟", "تريك أعمالًا صنعتها بنفسها، وأرقامًا مع مصدرها والفترة التي تغطيها.", "أرقام مدوّرة بلا مصدر، أو وعد بنتيجة ثابتة قبل أن ترى بياناتك."],
                    ]),
                ]),
                ('ماذا يعني هذا لنشاطك التجاري', [
                    ("ul", [
                        'اطرح الأسئلة السبعة نفسها على كل وكالة قبل أن تقارن الأسعار، واطلب الإجابات مكتوبة.',
                        'اطلب رسوم الوكالة وميزانية الإعلانات كبندين منفصلين، وتأكد أن التتبع جاهز قبل صرف أول ريال من ميزانية الإعلانات.',
                        'تعامل مع حساباتك الإعلانية وصفحاتك وموقعك وملفات المحتوى على أنها أصول تخص نشاطك: اعرف من يملك كلًا منها، وماذا تستلم إن توقفت.',
                        'احكم على العمل بالعملاء المحتملين والمبيعات التي يجلبها وتكلفة كل منها، لا بالوصول والإعجابات وحدها.',
                    ]),
                ]),
                ("كيف تجيب io2 عن هذه الأسئلة", [
                    "io2 وكالة تسويق للنمو في مسقط تخدم الشركات في عُمان والخليج. يقدّم <a href=\"/ar/services/\">خدماتنا التسع</a> فريق واحد بالعربية والإنجليزية، ويُكتب المحتوى أصلًا بكل لغة. نتفق على النطاق قبل أي سعر، ونرفع تقارير شهرية مرتبطة بالعملاء المحتملين والمبيعات، وننشر نتائج مجمّعة من حسابات إعلانات عملائنا، مأخوذة من تقارير المنصات الإعلانية نفسها، في صفحة <a href=\"/ar/work/\">دراسات الحالة والنتائج</a>.",
                    "أما السؤال السابع، فيمكنك مشاهدة العمل نفسه في دراسات الحالة الثلاث:",
                    ("ul", [
                        "<a href=\"/ar/work/oman-national-day-cgi/\">اليوم الوطني العُماني: فيديو احتفالي بتقنية CGI</a>.",
                        "<a href=\"/ar/work/ministry-of-commerce-hologram/\">وزارة التجارة: مقدّمة بتقنية الهولوغرام وفيديو حملة بتقنية CGI</a>.",
                        "<a href=\"/ar/work/avenues-mall-labubu-trend/\">أفنيوز مول: مواكبة ترند لابوبو بتقنية CGI</a>.",
                    ]),
                    "يمكنك أن تطرح علينا الأسئلة السبعة كلها في <a href=\"/ar/#consultation\">استشارة مجانية مدتها 30 دقيقة</a>، عبر الإنترنت أو في مسقط، بالعربية أو الإنجليزية، دون أي التزام بالعمل معنا.",
                ]),
            ],
            "faq": [
                ("هل أختار وكالة واحدة لكل شيء أم متخصصًا لكل قناة؟", "كلاهما قد ينجح. الفريق الواحد يربط الاستراتيجية والمحتوى والإعلانات والتقارير، والمتخصصون قد يتعمقون أكثر في قناة واحدة. المهم أن يكون هناك من هو مسؤول عن النتائج عبر كل قنواتك، وأن تجمعها التقارير في مكان واحد."),
                ("ماذا أجهّز قبل التحدث مع الوكالات؟", "أهدافك، والقنوات التي تستخدمها اليوم، وما نجح وما لم ينجح، ونطاقًا تقريبيًا للميزانية، وصلاحية الاطلاع على أدوات التحليل والحسابات الإعلانية إن وُجدت. كلما رأت الوكالة أكثر، كانت إجاباتها أدق."),
                ("هل ضمان النتائج علامة تحذير؟", "كن حذرًا. النتائج تعتمد على القطاع والعرض والموسم والإبداع والجمهور. تستطيع الوكالة أن تلتزم بخطة واضحة وتتبع دقيق وتقارير صادقة، أما تكلفة ثابتة للعميل المحتمل أو ترتيب مضمون قبل رؤية بياناتك فهو تخمين."),
                ("هل تقدّم io2 استشارة مجانية؟", "نعم. يمكن لكل نشاط تجاري حجز استشارة مجانية واحدة مدتها 30 دقيقة مع خبراء التسويق والأعمال في io2، عبر الإنترنت أو في مسقط، بالعربية أو الإنجليزية، دون أي التزام."),
            ],
        },
    },
    {
        "slug": "social-media-marketing-cost-oman",
        "published": "2026-12-05", "updated": "2026-12-05",
        "services": ["social", "ads", "content"],
        "en": {
            "title": "Social Media Marketing Cost in Oman: What Drives the Price",
            "desc": "What social media marketing costs in Oman: what agency fees cover, what drives the price, cost-per-result figures from io2 campaigns and how to compare quotes.",
            "h1": "How much does social media marketing cost in Oman?",
            "kicker": "Pricing guide",
            "short": [
                "Social media marketing in Oman has two separate costs: the <strong>agency or team fee</strong> (strategy, content, community management and reporting) and the <strong>ad budget</strong> you pay to Meta, TikTok, Snapchat or LinkedIn.",
                "The fee depends mostly on how many platforms you need, how much content you post each month, the type of production (design, video or CGI) and whether you need Arabic and English.",
                "In io2's own campaigns across the GCC, a WhatsApp conversation from an ad has cost between $0.61 and $1.72, and a link click as little as $0.03. Your numbers depend on your sector, offer and targeting.",
            ],
            "sections": [
                ("What you are paying for", [
                    "A social media quote usually bundles several jobs. Knowing them makes quotes easier to compare:",
                    ("ul", [
                        "<strong>Strategy and planning:</strong> audience, positioning, content pillars and a monthly calendar.",
                        "<strong>Content production:</strong> designs, reels, photo and video shoots, and sometimes CGI.",
                        "<strong>Copywriting:</strong> captions and ad copy, in Arabic, English or both.",
                        "<strong>Community management:</strong> replying to comments and messages and passing sales enquiries to your team.",
                        "<strong>Paid social management:</strong> setting up, testing and optimising ads.",
                        "<strong>Reporting:</strong> reach and engagement, and ideally leads and sales.",
                    ]),
                    "The ad budget itself is a separate line. It is spent on the platforms and should be reported to you in full, so you can see exactly where it went.",
                ]),
                ("What makes the price go up or down", [
                    ("ul", [
                        "<strong>Number of platforms.</strong> Running Instagram, TikTok and Snapchat is more work than one channel, because each needs its own formats.",
                        "<strong>Content volume.</strong> The number of posts, reels and stories per month is the biggest driver of production cost.",
                        "<strong>Type of production.</strong> Designed posts cost less than filmed reels, and filmed reels cost less than CGI or 3D.",
                        "<strong>Languages.</strong> Content written natively in Arabic and English is more work than one language or a word-for-word translation.",
                        "<strong>Response time.</strong> Replying to messages within minutes, every day, needs more people (or an <a href=\"/services/ai-agents/\">AI agent</a>) than a daily check.",
                        "<strong>Ads management.</strong> Running and testing paid campaigns adds specialist time on top of organic content.",
                    ]),
                ]),
                ("What results cost: real numbers from io2 campaigns", [
                    "Fees are only half of the picture. What matters is what you pay for each result. These figures come from campaigns io2 runs for clients across the GCC, taken from the ad platforms' own reports (lifetime totals to December 2026):",
                    ("ul", [
                        "<strong>$0.61 per WhatsApp conversation</strong> across 3,766 chats for a toy retailer.",
                        "<strong>$1.72 per WhatsApp conversation</strong> across 7,238 chats from one vehicle-arrival campaign in automotive.",
                        "<strong>$0.03 per link click</strong> across 224,235 clicks for a marketplace, with a 3.30% click-through rate.",
                        "<strong>$0.17 per 1,000 impressions</strong> for an awareness campaign that reached 1.69 million people.",
                        "<strong>$0.02 per swipe</strong> on Snapchat across 118,944 swipes in one automotive campaign.",
                    ]),
                    "These are real but not guaranteed: cost per result changes with the sector, the offer, the season, the creative and the audience. They do show why a good campaign is judged on cost per lead or sale, not on the monthly fee alone. See more on our <a href=\"/work/\">case studies and results</a> page.",
                ]),
                ("Common ways agencies charge", [
                    ("ul", [
                        "<strong>Monthly retainer:</strong> an agreed scope of platforms, content and reporting each month. The most common model for ongoing social media.",
                        "<strong>Project fee:</strong> a fixed price for a launch, a campaign or a batch of content.",
                        "<strong>Ads management only:</strong> a fee to run paid campaigns when you already produce your own content.",
                    ]),
                    "Whichever model you choose, ask for the scope in writing: platforms, number of posts and reels, languages, response hours, ad management and the report you will receive.",
                ]),
                ("How to compare quotes", [
                    ("ul", [
                        "Is the ad budget included or separate, and will you see the platform reports?",
                        "How many pieces of content per month, and of what type?",
                        "Who writes the Arabic copy, and is it written natively or translated?",
                        "What is reported each month: likes and reach only, or leads and sales too?",
                        "Who owns the ad accounts, pages and content files?",
                        "What is the notice period if you want to stop?",
                    ]),
                ]),
                ("How io2 prices social media", [
                    "We agree the scope before any price: the platforms, the number of videos, photos and posts each month, the languages and whether paid ads are included. It starts with a <a href=\"/#consultation\">free 30-minute consultation</a>, where we look at your goals and current channels and suggest a starting plan and ad budget before you commit.",
                ]),
            ],
            "faq": [
                ("Is the ad budget included in the agency fee?", "Usually not. The agency fee pays for strategy, content and management; the ad budget is spent on the platforms. Ask for both as separate lines and for access to the platform reports."),
                ("What is the minimum budget for social media ads in Oman?", "The platforms allow small daily budgets, but a useful test needs enough spend to collect results for each ad and audience. The right starting budget depends on your goals and sector; io2 suggests one in the free consultation."),
                ("Why does content in Arabic and English cost more?", "Each language needs its own copy, and often its own versions of designs and videos. Content written natively for each audience performs better than a word-for-word translation, but it is more work."),
                ("How do I know if social media marketing is worth the cost?", "Track results that matter to the business: enquiries, WhatsApp conversations, leads and sales, and the cost of each. Reach and likes are useful signals but not the goal."),
            ],
        },
        "ar": {
            "title": "تكلفة التسويق عبر السوشال ميديا في عُمان: ما الذي يحدد السعر",
            "desc": "تكلفة التسويق عبر السوشال ميديا في عُمان: ماذا تشمل رسوم الوكالة، وما الذي يحدد السعر، وأرقام حقيقية لتكلفة النتيجة من حملات io2، وكيف تقارن العروض.",
            "h1": "كم تكلفة التسويق عبر السوشال ميديا في عُمان؟",
            "kicker": "دليل الأسعار",
            "short": [
                "للتسويق عبر السوشال ميديا في عُمان تكلفتان منفصلتان: <strong>رسوم الوكالة أو الفريق</strong> (الاستراتيجية والمحتوى وإدارة المجتمع والتقارير) و<strong>ميزانية الإعلانات</strong> التي تُدفع لمنصات Meta وTikTok وSnapchat وLinkedIn.",
                "تعتمد الرسوم أساسًا على عدد المنصات، وكمية المحتوى الشهري، ونوع الإنتاج (تصميم أو فيديو أو CGI)، وهل تحتاج إلى العربية والإنجليزية معًا.",
                "في حملات io2 في الخليج، تراوحت تكلفة محادثة واتساب من الإعلان بين 0.61$ و1.72$، ووصلت تكلفة النقرة إلى 0.03$ فقط. أرقامك تعتمد على قطاعك وعرضك واستهدافك.",
            ],
            "sections": [
                ("على ماذا تدفع", [
                    "عرض السعر للسوشال ميديا يجمع عادة عدة مهام. معرفتها تسهّل مقارنة العروض:",
                    ("ul", [
                        "<strong>الاستراتيجية والتخطيط:</strong> الجمهور والتموضع ومحاور المحتوى وتقويم شهري.",
                        "<strong>إنتاج المحتوى:</strong> التصاميم والريلز وجلسات التصوير وأحيانًا CGI.",
                        "<strong>كتابة المحتوى:</strong> النصوص والإعلانات بالعربية أو الإنجليزية أو كلتيهما.",
                        "<strong>إدارة المجتمع:</strong> الرد على التعليقات والرسائل وتحويل استفسارات البيع إلى فريقك.",
                        "<strong>إدارة الإعلانات المدفوعة:</strong> الإعداد والاختبار والتحسين.",
                        "<strong>التقارير:</strong> الوصول والتفاعل، والأفضل أن تشمل العملاء المحتملين والمبيعات.",
                    ]),
                    "ميزانية الإعلانات بند منفصل، تُصرف على المنصات ويجب أن تُعرض عليك كاملة لترى أين ذهبت بالضبط.",
                ]),
                ("ما الذي يرفع السعر أو يخفضه", [
                    ("ul", [
                        "<strong>عدد المنصات.</strong> إدارة إنستغرام وتيك توك وسناب شات معًا تتطلب جهدًا أكبر من قناة واحدة، لأن لكل منصة صيغها.",
                        "<strong>كمية المحتوى.</strong> عدد المنشورات والريلز والستوريز شهريًا هو العامل الأكبر في تكلفة الإنتاج.",
                        "<strong>نوع الإنتاج.</strong> التصاميم أقل تكلفة من الريلز المصوّرة، والريلز المصوّرة أقل تكلفة من CGI والمجسمات ثلاثية الأبعاد.",
                        "<strong>اللغات.</strong> المحتوى المكتوب أصلًا بالعربية والإنجليزية يتطلب جهدًا أكبر من لغة واحدة أو ترجمة حرفية.",
                        "<strong>سرعة الرد.</strong> الرد على الرسائل خلال دقائق يوميًا يحتاج إلى أشخاص أكثر (أو <a href=\"/ar/services/ai-agents/\">وكيل ذكاء اصطناعي</a>) من المراجعة مرة في اليوم.",
                        "<strong>إدارة الإعلانات.</strong> تشغيل الحملات المدفوعة واختبارها يضيف وقت متخصصين فوق المحتوى العادي.",
                    ]),
                ]),
                ("كم تكلف النتائج: أرقام حقيقية من حملات io2", [
                    "الرسوم نصف الصورة فقط، والأهم هو ما تدفعه مقابل كل نتيجة. هذه الأرقام من حملات تديرها io2 لعملاء في الخليج، مأخوذة من تقارير المنصات الإعلانية نفسها (إجماليات كاملة حتى ديسمبر 2026):",
                    ("ul", [
                        "<strong>0.61$ لكل محادثة واتساب</strong> عبر 3,766 محادثة لمتجر ألعاب.",
                        "<strong>1.72$ لكل محادثة واتساب</strong> عبر 7,238 محادثة من حملة واحدة لوصول سيارات.",
                        "<strong>0.03$ لكل نقرة</strong> عبر 224,235 نقرة لمنصة سوق إلكتروني، بنسبة نقر 3.30%.",
                        "<strong>0.17$ لكل 1,000 ظهور</strong> في حملة وعي وصلت إلى 1.69 مليون شخص.",
                        "<strong>0.02$ لكل سحبة</strong> على Snapchat عبر 118,944 سحبة في حملة واحدة لقطاع السيارات.",
                    ]),
                    "هذه أرقام حقيقية لكنها ليست مضمونة: تكلفة النتيجة تتغير بحسب القطاع والعرض والموسم والإبداع والجمهور. لكنها توضح لماذا تُقاس الحملة الجيدة بتكلفة العميل المحتمل أو البيع، لا بالرسوم الشهرية وحدها. المزيد في صفحة <a href=\"/ar/work/\">دراسات الحالة والنتائج</a>.",
                ]),
                ("الطرق الشائعة لتسعير الوكالات", [
                    ("ul", [
                        "<strong>اشتراك شهري:</strong> نطاق متفق عليه من المنصات والمحتوى والتقارير كل شهر، وهو النموذج الأكثر شيوعًا للسوشال ميديا المستمرة.",
                        "<strong>رسوم مشروع:</strong> سعر ثابت لإطلاق أو حملة أو دفعة من المحتوى.",
                        "<strong>إدارة الإعلانات فقط:</strong> رسوم لتشغيل الحملات المدفوعة إن كنت تنتج محتواك بنفسك.",
                    ]),
                    "أيًا كان النموذج، اطلب النطاق مكتوبًا: المنصات، وعدد المنشورات والريلز، واللغات، وساعات الرد، وإدارة الإعلانات، والتقرير الذي ستستلمه.",
                ]),
                ("كيف تقارن العروض", [
                    ("ul", [
                        "هل ميزانية الإعلانات مشمولة أم منفصلة، وهل سترى تقارير المنصات؟",
                        "كم قطعة محتوى شهريًا، ومن أي نوع؟",
                        "من يكتب المحتوى العربي، وهل يُكتب أصلًا بالعربية أم يُترجم؟",
                        "ماذا يتضمن التقرير الشهري: الإعجابات والوصول فقط، أم العملاء المحتملين والمبيعات أيضًا؟",
                        "من يملك الحسابات الإعلانية والصفحات وملفات المحتوى؟",
                        "ما مدة الإشعار إن أردت التوقف؟",
                    ]),
                ]),
                ("كيف تسعّر io2 خدمات السوشال ميديا", [
                    "نتفق على النطاق قبل أي سعر: المنصات، وعدد الفيديوهات والصور والمنشورات شهريًا، واللغات، وهل تشمل الخدمة الإعلانات المدفوعة. نبدأ <a href=\"/ar/#consultation\">باستشارة مجانية مدتها 30 دقيقة</a> نراجع فيها أهدافك وقنواتك الحالية ونقترح خطة بداية وميزانية إعلانية قبل أي التزام.",
                ]),
            ],
            "faq": [
                ("هل ميزانية الإعلانات مشمولة في رسوم الوكالة؟", "عادة لا. رسوم الوكالة مقابل الاستراتيجية والمحتوى والإدارة، أما ميزانية الإعلانات فتُصرف على المنصات. اطلب كلًا منهما كبند منفصل مع إمكانية الاطلاع على تقارير المنصات."),
                ("ما الحد الأدنى لميزانية إعلانات السوشال ميديا في عُمان؟", "تسمح المنصات بميزانيات يومية صغيرة، لكن الاختبار المفيد يحتاج إلى إنفاق كافٍ لجمع نتائج لكل إعلان وجمهور. الميزانية المناسبة للبداية تعتمد على أهدافك وقطاعك، وتقترحها io2 في الاستشارة المجانية."),
                ("لماذا يكلف المحتوى بالعربية والإنجليزية أكثر؟", "كل لغة تحتاج إلى نصوصها الخاصة، وغالبًا إلى نسخ خاصة من التصاميم والفيديوهات. المحتوى المكتوب أصلًا لكل جمهور يحقق نتائج أفضل من الترجمة الحرفية، لكنه يتطلب جهدًا أكبر."),
                ("كيف أعرف أن التسويق عبر السوشال ميديا يستحق التكلفة؟", "تابع النتائج المهمة للعمل: الاستفسارات ومحادثات واتساب والعملاء المحتملين والمبيعات، وتكلفة كل منها. الوصول والإعجابات مؤشرات مفيدة لكنها ليست الهدف."),
            ],
        },
    },
    {
        "slug": "whatsapp-ai-agent-business-oman",
        "published": "2026-12-05", "updated": "2026-12-05",
        "services": ["ai", "email", "social"],
        "en": {
            "title": "WhatsApp AI Agent for Business in Oman: A Guide",
            "desc": "What a WhatsApp AI agent does for a business in Oman, what you need to launch one, how it hands over to your team and how to measure it.",
            "h1": "WhatsApp AI agents for businesses in Oman: what they do and how to start",
            "kicker": "AI agents guide",
            "short": [
                "A WhatsApp AI agent answers customers on your business WhatsApp number at any hour, in Arabic and English. It can answer questions, share prices, take bookings and capture leads into your CRM.",
                "It works from your own information (products, prices, policies and FAQs) and passes the conversation to a person on your team when it should.",
                "To launch one you need a WhatsApp Business Platform account connected to Meta, the information the agent will use, clear handover rules and, ideally, a link to your CRM or booking system.",
            ],
            "sections": [
                ("Why WhatsApp matters for businesses in Oman", [
                    "For many customers in Oman and the GCC, WhatsApp is the first way they contact a business, often straight from an Instagram, Facebook or Snapchat ad. Across the campaigns io2 runs, ads have started more than 105,000 WhatsApp and Messenger conversations. Every one of them needs a fast, accurate reply, including evenings, weekends and holidays.",
                    "When replies are slow, enquiries go cold. An AI agent makes sure every message gets an answer within seconds, and that the ones ready to buy reach your team quickly.",
                ]),
                ("What a WhatsApp AI agent can do", [
                    ("ul", [
                        "<strong>Answer common questions</strong> about products, services, prices, opening hours and locations.",
                        "<strong>Take bookings and appointments</strong> and send confirmations.",
                        "<strong>Qualify leads</strong> by asking the questions your sales team would ask, then save the answers.",
                        "<strong>Capture leads in your CRM</strong> with tags, so follow-up happens without manual data entry.",
                        "<strong>Help shoppers</strong> find products and check order status.",
                        "<strong>Hand over to a person</strong> when the customer asks for one, or when the question is outside the agent's rules.",
                    ]),
                    "The same agent can also answer on your website chat and social media inbox, so customers get consistent answers everywhere.",
                ]),
                ("What you need before launch", [
                    ("ul", [
                        "<strong>A WhatsApp Business Platform account.</strong> AI agents connect through Meta's WhatsApp Business Platform (the API), not the regular WhatsApp Business app on a phone. Meta may ask you to verify your business.",
                        "<strong>Your knowledge base.</strong> Products or services, prices, policies, delivery or booking rules and your most common questions, in Arabic and English.",
                        "<strong>Tone of voice.</strong> How formal the agent should be, and how it greets and signs off.",
                        "<strong>Handover rules.</strong> When the agent passes to a person, who receives it, and what happens outside working hours.",
                        "<strong>Integrations.</strong> Your CRM, booking calendar or online store, if the agent should read or write data there.",
                    ]),
                    "WhatsApp also has its own rules: for example, messages a business starts outside an open conversation use pre-approved templates. A good setup plans for these from day one.",
                ]),
                ("How a launch works with io2", [
                    ("ul", [
                        "<strong>Diagnosis:</strong> we review the questions you get, your sales process and your tools.",
                        "<strong>Design:</strong> we agree with you what the agent answers, what it collects and when it hands over.",
                        "<strong>Phased launch:</strong> the agent starts with the most common questions, then takes on bookings, lead capture and CRM updates, so you see value early.",
                        "<strong>Training and review:</strong> we review conversations and improve the answers and rules over time.",
                    ]),
                    "Our AI agent <a href=\"/#packages\">packages</a> range from a Starter chat agent with FAQ automation and basic CRM integration, to Growth (lead capture and appointment booking) and Enterprise (voice sales agent, speech-to-text and custom integrations).",
                ]),
                ("How to measure a WhatsApp AI agent", [
                    ("ul", [
                        "Time to first reply, especially outside working hours.",
                        "Share of conversations answered without a handover.",
                        "Leads captured and bookings made by the agent.",
                        "Conversations handed to your team, and how fast they were picked up.",
                        "Customer feedback and the questions the agent could not answer (these become new answers).",
                    ]),
                ]),
            ],
            "faq": [
                ("Can a WhatsApp AI agent reply in Arabic?", "Yes. io2's agents are set up for Arabic and English conversations and trained on your products, policies and tone of voice."),
                ("Will an AI agent replace my customer service team?", "No. It handles routine questions and bookings so your team can focus on sales and service. Conversations that need a person are passed to your staff."),
                ("How long does it take to launch a WhatsApp AI agent?", "It depends on the integrations and scope. io2 starts with a diagnosis, agrees the design with you, then launches in phases so you see value early."),
                ("Can the agent work with my CRM?", "Yes. Leads can be captured, tagged and followed up in your CRM automatically, which is part of io2's Growth and Enterprise packages."),
            ],
        },
        "ar": {
            "title": "وكيل ذكاء اصطناعي على واتساب للأعمال في عُمان: دليل",
            "desc": "ماذا يقدّم وكيل الذكاء الاصطناعي على واتساب للشركات في عُمان، وما تحتاجه لإطلاقه، وكيف يحوّل المحادثة لفريقك، وكيف تقيس نتائجه.",
            "h1": "وكلاء الذكاء الاصطناعي على واتساب للشركات في عُمان: ماذا يقدّمون وكيف تبدأ",
            "kicker": "دليل الوكلاء الأذكياء",
            "short": [
                "وكيل الذكاء الاصطناعي على واتساب يرد على عملائك عبر رقم واتساب الخاص بنشاطك في أي ساعة، بالعربية والإنجليزية. يجيب عن الأسئلة ويرسل الأسعار ويأخذ الحجوزات ويسجّل العملاء المحتملين في نظام CRM.",
                "يعمل من معلوماتك أنت (المنتجات والأسعار والسياسات والأسئلة الشائعة) ويحوّل المحادثة إلى شخص من فريقك عند الحاجة.",
                "لإطلاقه تحتاج إلى حساب على منصة WhatsApp Business مربوط بـ Meta، والمعلومات التي سيستخدمها الوكيل، وقواعد واضحة للتحويل، ويُفضَّل ربطه بنظام CRM أو الحجز لديك.",
            ],
            "sections": [
                ("لماذا واتساب مهم للشركات في عُمان", [
                    "بالنسبة لكثير من العملاء في عُمان والخليج، واتساب هو أول وسيلة للتواصل مع النشاط التجاري، وغالبًا مباشرة من إعلان على إنستغرام أو فيسبوك أو سناب شات. في الحملات التي تديرها io2، بدأت الإعلانات أكثر من 105,000 محادثة على واتساب وماسنجر، وكل واحدة منها تحتاج إلى رد سريع ودقيق، بما في ذلك المساء وعطلات نهاية الأسبوع والإجازات.",
                    "عندما يتأخر الرد يفقد الاستفسار حماسه. وكيل الذكاء الاصطناعي يضمن أن كل رسالة تحصل على رد خلال ثوانٍ، وأن الجاهزين للشراء يصلون إلى فريقك بسرعة.",
                ]),
                ("ماذا يستطيع وكيل واتساب أن يفعل", [
                    ("ul", [
                        "<strong>الإجابة عن الأسئلة الشائعة</strong> حول المنتجات والخدمات والأسعار وساعات العمل والفروع.",
                        "<strong>أخذ الحجوزات والمواعيد</strong> وإرسال التأكيدات.",
                        "<strong>تأهيل العملاء المحتملين</strong> بطرح الأسئلة التي يطرحها فريق المبيعات وحفظ الإجابات.",
                        "<strong>تسجيل العملاء المحتملين في CRM</strong> مع التصنيفات، ليتم التواصل اللاحق دون إدخال يدوي.",
                        "<strong>مساعدة المتسوقين</strong> في إيجاد المنتجات ومتابعة حالة الطلبات.",
                        "<strong>التحويل إلى شخص</strong> عندما يطلب العميل ذلك، أو عندما يكون السؤال خارج قواعد الوكيل.",
                    ]),
                    "ويمكن للوكيل نفسه الرد في دردشة موقعك وصناديق رسائل السوشال ميديا، فيحصل العملاء على إجابات متسقة في كل مكان.",
                ]),
                ("ما تحتاجه قبل الإطلاق", [
                    ("ul", [
                        "<strong>حساب على منصة WhatsApp Business.</strong> يتصل وكلاء الذكاء الاصطناعي عبر منصة WhatsApp Business من Meta (الـ API)، لا عبر تطبيق واتساب للأعمال العادي على الهاتف. قد تطلب Meta توثيق نشاطك التجاري.",
                        "<strong>قاعدة المعرفة.</strong> المنتجات أو الخدمات والأسعار والسياسات وقواعد التوصيل أو الحجز وأكثر الأسئلة شيوعًا، بالعربية والإنجليزية.",
                        "<strong>أسلوب الحديث.</strong> مدى رسمية الوكيل، وكيف يرحّب ويختم المحادثة.",
                        "<strong>قواعد التحويل.</strong> متى يحوّل الوكيل المحادثة إلى شخص، ومن يستلمها، وماذا يحدث خارج ساعات العمل.",
                        "<strong>الربط مع أنظمتك.</strong> نظام CRM أو تقويم الحجز أو المتجر الإلكتروني، إن كان الوكيل سيقرأ منها أو يكتب فيها.",
                    ]),
                    "ولواتساب قواعده الخاصة أيضًا: مثلًا، الرسائل التي يبدأها النشاط التجاري خارج محادثة مفتوحة تستخدم قوالب معتمدة مسبقًا. الإعداد الجيد يأخذ ذلك في الحسبان من اليوم الأول.",
                ]),
                ("كيف يتم الإطلاق مع io2", [
                    ("ul", [
                        "<strong>التشخيص:</strong> نراجع الأسئلة التي تصلك وعملية البيع لديك وأدواتك.",
                        "<strong>التصميم:</strong> نتفق معك على ما يجيب عنه الوكيل وما يجمعه من معلومات ومتى يحوّل المحادثة.",
                        "<strong>إطلاق على مراحل:</strong> يبدأ الوكيل بأكثر الأسئلة شيوعًا، ثم يتولى الحجوزات وتسجيل العملاء المحتملين وتحديث CRM، لترى القيمة مبكرًا.",
                        "<strong>التدريب والمراجعة:</strong> نراجع المحادثات ونحسّن الإجابات والقواعد مع الوقت.",
                    ]),
                    "تتدرج <a href=\"/ar/#packages\">باقات</a> وكلاء الذكاء الاصطناعي لدينا من باقة البداية (وكيل دردشة مع أتمتة الأسئلة الشائعة وربط أساسي بـ CRM)، إلى باقة النمو (تسجيل العملاء المحتملين وحجز المواعيد) وباقة المؤسسات (وكيل مبيعات صوتي وتحويل الكلام إلى نص وتكاملات مخصصة).",
                ]),
                ("كيف تقيس أداء وكيل واتساب", [
                    ("ul", [
                        "الوقت حتى أول رد، خاصة خارج ساعات العمل.",
                        "نسبة المحادثات التي أُنجزت دون تحويل إلى شخص.",
                        "العملاء المحتملون الذين سجّلهم الوكيل والحجوزات التي أخذها.",
                        "المحادثات المحوّلة إلى فريقك وسرعة استلامها.",
                        "آراء العملاء والأسئلة التي لم يستطع الوكيل الإجابة عنها (وتصبح إجابات جديدة).",
                    ]),
                ]),
            ],
            "faq": [
                ("هل يستطيع وكيل واتساب الرد بالعربية؟", "نعم. وكلاء io2 مهيّؤون للمحادثة بالعربية والإنجليزية ومدرَّبون على منتجاتك وسياساتك وأسلوبك."),
                ("هل سيحل وكيل الذكاء الاصطناعي محل فريق خدمة العملاء؟", "لا. يتولى الأسئلة المتكررة والحجوزات ليتفرغ فريقك للمبيعات والخدمة، والمحادثات التي تحتاج إلى شخص تُحوَّل إلى موظفيك."),
                ("كم يستغرق إطلاق وكيل ذكاء اصطناعي على واتساب؟", "يعتمد ذلك على التكاملات والنطاق. تبدأ io2 بالتشخيص، ثم تتفق معك على التصميم، ثم تطلق الوكيل على مراحل لترى القيمة مبكرًا."),
                ("هل يعمل الوكيل مع نظام CRM لدي؟", "نعم. يمكن تسجيل العملاء المحتملين وتصنيفهم ومتابعتهم في نظام CRM تلقائيًا، وهذا جزء من باقتي النمو والمؤسسات لدى io2."),
            ],
        },
    },
]

UI = {
    "en": {
        "home": "Home", "insights": "Insights", "short": "In short", "faq_h2": "Questions people also ask",
        "by": "By", "team": "the io2 team", "published": "Published", "updated": "Last updated",
        "related": "Related services", "more": "More insights", "read": "Read the article",
        "svc_related": "Related insights", "all": "All insights",
        "hub_title": "Marketing Insights for Oman and the GCC | io2",
        "hub_desc": "Practical answers on marketing in Oman and the GCC from io2 in Muscat: costs, AI agents, social media, SEO and paid ads, in English and Arabic.",
        "hub_h1": "Marketing insights for Oman and the GCC",
        "hub_intro": "Clear answers to the questions business owners in Oman and the Gulf ask us most: what marketing costs, what works and how to start. Every article is also in Arabic.",
        "cta_h2": "Have a question we haven't answered?",
        "cta_p": "Book a free 30-minute consultation with our marketing and business experts, online or in Muscat, in Arabic or English.",
        "book": "Book a free consultation", "minutes": "{n} min read",
        # /insights/ hub FAQ (FAQPage schema). Answers only restate copy already on the site: the hub intro,
        # each article's "In short" box and sources line, and the consultation CTA. No new numbers, no client names.
        "hub_faq_h2": "Questions about our insights",
        "hub_faq": [
            ("What do the io2 insights cover?", "Clear answers to the questions business owners in Oman and the Gulf ask us most: what marketing costs, what works and how to start. The articles cover <a href=\"/insights/social-media-marketing-cost-oman/\">what social media marketing costs in Oman</a>, <a href=\"/insights/whatsapp-ai-agent-business-oman/\">WhatsApp AI agents for businesses in Oman</a> and <a href=\"/insights/how-to-choose-marketing-agency-oman/\">how to choose a marketing agency in Oman</a>."),
            ("Are the articles available in Arabic?", "Yes. Every article is also in Arabic. Use the language switch at the top of any article, or start from the <a href=\"/ar/insights/\">Arabic insights page</a>."),
            ("Where do the numbers in the articles come from?", "Figures about io2's own campaigns come from the ad platforms' own reports (lifetime totals to December 2026), the same source as the combined results on our <a href=\"/work/\">case studies and results</a> page. They are real but not guaranteed: cost per result changes with the sector, the offer, the season, the creative and the audience."),
            ("How much does social media marketing cost in Oman?", "There are two separate costs: the agency or team fee (strategy, content, community management and reporting) and the ad budget you pay to Meta, TikTok, Snapchat or LinkedIn. The fee depends mostly on how many platforms you need, how much content you post each month, the type of production (design, video or CGI) and whether you need Arabic and English. Read the <a href=\"/insights/social-media-marketing-cost-oman/\">pricing guide</a>."),
            ("How do I choose a marketing agency in Oman?", "Before you compare prices, compare answers. Ask every agency the same seven questions: what they do in-house, who writes your Arabic, how they measure results, how the ad budget is handled, who owns your accounts, what the scope and terms are, and what real work and numbers they can show. Read the <a href=\"/insights/how-to-choose-marketing-agency-oman/\">buyer's guide</a>."),
            ("What does a WhatsApp AI agent do for a business?", "It answers customers on your business WhatsApp number at any hour, in Arabic and English. It can answer questions, share prices, take bookings and capture leads into your CRM, and it passes the conversation to a person on your team when it should. Read the <a href=\"/insights/whatsapp-ai-agent-business-oman/\">AI agents guide</a>."),
            ("Can I ask a question that isn't answered here?", "Yes. Book a <a href=\"/#consultation\">free 30-minute consultation</a> with our marketing and business experts, online or in Muscat, in Arabic or English."),
        ],
    },
    "ar": {
        "home": "الرئيسية", "insights": "مقالات", "short": "باختصار", "faq_h2": "أسئلة يطرحها الناس أيضًا",
        "by": "بقلم", "team": "فريق io2", "published": "نُشر في", "updated": "آخر تحديث",
        "related": "خدمات ذات صلة", "more": "مقالات أخرى", "read": "اقرأ المقال",
        "svc_related": "مقالات ذات صلة", "all": "كل المقالات",
        "hub_title": "مقالات تسويقية لعُمان والخليج | io2",
        "hub_desc": "إجابات عملية عن التسويق في عُمان والخليج من io2 في مسقط: التكاليف ووكلاء الذكاء الاصطناعي والسوشال ميديا وSEO والإعلانات، بالعربية والإنجليزية.",
        "hub_h1": "مقالات تسويقية لعُمان والخليج",
        "hub_intro": "إجابات واضحة عن أكثر الأسئلة التي يطرحها علينا أصحاب الأعمال في عُمان والخليج: كم يكلف التسويق، وما الذي ينجح، وكيف تبدأ. كل مقال متاح بالإنجليزية أيضًا.",
        "cta_h2": "لديك سؤال لم نجب عنه؟",
        "cta_p": "احجز استشارة مجانية مدتها 30 دقيقة مع خبراء التسويق والأعمال لدينا، عبر الإنترنت أو في مسقط، بالعربية أو الإنجليزية.",
        "book": "احجز استشارة مجانية", "minutes": "{n} دقائق للقراءة",
        "hub_faq_h2": "أسئلة عن مقالاتنا",
        "hub_faq": [
            ("ماذا تتناول مقالات io2؟", "إجابات واضحة عن أكثر الأسئلة التي يطرحها علينا أصحاب الأعمال في عُمان والخليج: كم يكلف التسويق، وما الذي ينجح، وكيف تبدأ. تتناول المقالات <a href=\"/ar/insights/social-media-marketing-cost-oman/\">تكلفة التسويق عبر السوشال ميديا في عُمان</a> و<a href=\"/ar/insights/whatsapp-ai-agent-business-oman/\">وكلاء الذكاء الاصطناعي على واتساب للشركات في عُمان</a> و<a href=\"/ar/insights/how-to-choose-marketing-agency-oman/\">كيف تختار وكالة تسويق في عُمان</a>."),
            ("هل المقالات متاحة بالإنجليزية؟", "نعم. كل مقال متاح بالإنجليزية أيضًا. استخدم زر تبديل اللغة أعلى أي مقال، أو ابدأ من <a href=\"/insights/\">صفحة المقالات بالإنجليزية</a>."),
            ("من أين تأتي الأرقام في المقالات؟", "الأرقام الخاصة بحملات io2 تأتي من تقارير المنصات الإعلانية نفسها (إجماليات كاملة حتى ديسمبر 2026)، وهو المصدر نفسه للنتائج المجمّعة في صفحة <a href=\"/ar/work/\">دراسات الحالة والنتائج</a>. هذه أرقام حقيقية لكنها ليست مضمونة: تكلفة النتيجة تتغير بحسب القطاع والعرض والموسم والإبداع والجمهور."),
            ("كم تكلفة التسويق عبر السوشال ميديا في عُمان؟", "هناك تكلفتان منفصلتان: رسوم الوكالة أو الفريق (الاستراتيجية والمحتوى وإدارة المجتمع والتقارير) وميزانية الإعلانات التي تُدفع لمنصات Meta وTikTok وSnapchat وLinkedIn. تعتمد الرسوم أساسًا على عدد المنصات، وكمية المحتوى الشهري، ونوع الإنتاج (تصميم أو فيديو أو CGI)، وهل تحتاج إلى العربية والإنجليزية معًا. اقرأ <a href=\"/ar/insights/social-media-marketing-cost-oman/\">دليل الأسعار</a>."),
            ("كيف أختار وكالة تسويق في عُمان؟", "قبل أن تقارن الأسعار، قارن الإجابات. اطرح على كل وكالة الأسئلة السبعة نفسها: ماذا تنفذ بفريقها، ومن يكتب محتواك العربي، وكيف تقيس النتائج، وكيف تُدار ميزانية الإعلانات، ومن يملك حساباتك، وما النطاق والشروط، وما الأعمال والأرقام الحقيقية التي تستطيع أن تريك إياها. اقرأ <a href=\"/ar/insights/how-to-choose-marketing-agency-oman/\">دليل الاختيار</a>."),
            ("ماذا يقدّم وكيل الذكاء الاصطناعي على واتساب للشركة؟", "يرد على عملائك عبر رقم واتساب الخاص بنشاطك في أي ساعة، بالعربية والإنجليزية. يجيب عن الأسئلة ويرسل الأسعار ويأخذ الحجوزات ويسجّل العملاء المحتملين في نظام CRM، ويحوّل المحادثة إلى شخص من فريقك عند الحاجة. اقرأ <a href=\"/ar/insights/whatsapp-ai-agent-business-oman/\">دليل الوكلاء الأذكياء</a>."),
            ("هل يمكنني طرح سؤال لم تجيبوا عنه هنا؟", "نعم. احجز <a href=\"/ar/#consultation\">استشارة مجانية مدتها 30 دقيقة</a> مع خبراء التسويق والأعمال لدينا، عبر الإنترنت أو في مسقط، بالعربية أو الإنجليزية."),
        ],
    },
}
