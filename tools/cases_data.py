"""Case studies (EN + AR): /work/, /work/<slug>/, /ar/work/, /ar/work/<slug>/ (pages built by tools/build_content.py).

Rules (same as the rest of the site): no made-up numbers, quotes or reviews.
Every case below only states what can be seen in the video or is already on the site (client list, work titles).
The optional fields stay None until io2 supplies real material; a section is only shown when its field is filled:
  "brief":   EN/AR paragraph shown as "The idea": what the piece sets out to do, described only from what is visible in the work
  "results": [(figure, EN label, AR label), ...]: real numbers from the client's reports, with "source" (EN, AR) saying where they come from
  "quote":   {"en": ..., "ar": ..., "name": ..., "role_en": ..., "role_ar": ...}: a client quote you have written permission to publish
             (it is also published as a schema.org Review of io2, so only use real, approved quotes)
"business" (the "What this means for your business" list) and "faq" (FAQPage schema) only restate what the page already says:
no new numbers, no client names, no promises about results. UI[lang]["faq_common"] adds the two questions every case page shares.
"published" / "updated" (YYYY-MM-DD) are shown on the page and used as datePublished / dateModified: change "updated"
whenever the visible copy of a case changes.
Every case page also shows io2's combined totals (results_data.render_combined), labelled as agency totals and not as results of that case.
Videos are in assets/work/<video>.mp4 with a <video>.webp poster (see tools/work_videos.sh).
"""

# /work/ hub: "published" is the day it went live. "updated" is the last change to the hub's own copy; the page shows
# the newer of this and the latest case update (see hub_dates in tools/home_content.py).
HUB_DATES = {"published": "2026-12-05", "updated": "2026-12-26"}

# Sector/technique labels
TAGS = {
    "cgi": ("CGI", "CGI"),
    "holo": ("Hologram and CGI", "هولوغرام وCGI"),
    "reel": ("Trend reel, CGI", "ريل ترند، CGI"),
}

CASES = [
    {
        "slug": "oman-national-day-cgi",
        "tag": "cgi",
        "services": ["content", "social"],
        "published": "2026-12-05", "updated": "2027-01-02",  # updated: date of the last change to this case's visible copy
        "videos": [("oman-national-day", 24, ("Oman National Day CGI video", "فيديو CGI لليوم الوطني العُماني"))],
        "client": None,
        "brief": {'en': 'Mark Oman National Day with a short piece people stop for and share. The national symbols (the embroidered kumma, the khanjar and the red, white and green of the flag) are shown at a scale only CGI makes possible, and placed on a real landmark so the video feels local. It is made in a vertical frame for social media.', 'ar': 'الاحتفاء باليوم الوطني العُماني بعمل قصير يتوقف عنده الناس ويشاركونه. تظهر الرموز الوطنية (الكمّة المطرزة والخنجر والأحمر والأبيض والأخضر من ألوان العلم) بحجم لا تتيحه إلا تقنية CGI، وتوضع على معلم حقيقي ليبدو الفيديو قريبًا من الناس. صُنع بإطار عمودي للسوشال ميديا.'},
        "results": None,  # needs the client's real campaign numbers
        "quote": None,  # needs a real, approved client quote
        "en": {
            "name": "Oman National Day",
            "title": "Oman National Day CGI Video | io2 Case Study",
            "desc": "How io2's Muscat studio used CGI to place a giant Omani kumma, a khanjar and national-colour balloons on a real landmark for a National Day video.",
            "h1": "Oman National Day: a CGI celebration video",
            "intro": "For Oman National Day, our studio made a short vertical video in which a giant embroidered kumma, a khanjar and balloons in the national colours appear on a real landmark, as if they had always been there. It is the kind of piece brands use to join a national moment on Instagram, TikTok and Snapchat.",
            "client_label": "io2 studio, Muscat",
            "made": [
                "The video starts as ordinary footage of a landmark on a clear day. The CGI elements are built in 3D, then lit and tracked to the real camera move, so the kumma, the khanjar and the red, white and green balloons sit in the scene with matching light and shadow.",
                "Every detail points to Oman: the embroidery on the kumma, the curved khanjar and the colours of the flag. The video is filmed and finished in a 9:16 frame for the platforms where National Day content is shared most.",
            ],
            "why": "National days are some of the most shared moments of the year in Oman and the GCC. A short CGI piece that shows something impossible in a familiar place gives people a reason to stop, watch again and share, without needing a long message.",
            "business": [
                'If your brand wants to join a national moment on Instagram, TikTok or Snapchat, a short vertical CGI video is one way to do it.',
                'The setting can be a place people know. The video starts with real footage of a landmark, and the 3D elements are lit and tracked to the camera so they look as if they had always been there.',
                'The idea does the work, not a long message: national symbols at a scale only CGI makes possible give people a reason to stop, watch again and share.',
            ],
            "faq": [
                ('What does the Oman National Day video show?', 'A giant embroidered kumma, a khanjar and balloons in the national colours on a real landmark, as if they had always been there.'),
                ('How was the CGI added to the real footage?', 'The video starts as ordinary footage of a landmark on a clear day. The CGI elements are built in 3D, then lit and tracked to the real camera move, so they sit in the scene with matching light and shadow.'),
                ('How long is the video, and where is it meant to be shown?', 'It is 24 seconds long, in a vertical 9:16 frame made for social media. It is the kind of piece brands use to join a national moment on Instagram, TikTok and Snapchat.'),
                ('Why use CGI for a national day video?', 'National days are some of the most shared moments of the year in Oman and the GCC. Showing something impossible in a familiar place gives people a reason to stop, watch again and share, without needing a long message.'),
            ],
        },
        "ar": {
            "name": "اليوم الوطني العُماني",
            "title": "فيديو CGI لليوم الوطني العُماني | دراسة حالة io2",
            "desc": "كيف استخدم استوديو io2 في مسقط تقنية CGI لوضع كمّة عُمانية عملاقة وخنجر وبالونات بألوان العلم على معلم حقيقي في فيديو لليوم الوطني.",
            "h1": "اليوم الوطني العُماني: فيديو احتفالي بتقنية CGI",
            "intro": "بمناسبة اليوم الوطني العُماني، أنتج فريقنا فيديو عموديًا قصيرًا تظهر فيه كمّة مطرزة عملاقة وخنجر وبالونات بألوان العلم على معلم حقيقي، وكأنها كانت هناك دائمًا. هذا النوع من الأعمال تستخدمه العلامات التجارية للمشاركة في المناسبات الوطنية على إنستغرام وتيك توك وسناب شات.",
            "client_label": "استوديو io2، مسقط",
            "made": [
                "يبدأ الفيديو بلقطات عادية لمعلم في يوم صافٍ. تُبنى عناصر CGI بتقنية ثلاثية الأبعاد، ثم تُضاء وتُتبَّع مع حركة الكاميرا الحقيقية، فتظهر الكمّة والخنجر والبالونات الحمراء والبيضاء والخضراء داخل المشهد بإضاءة وظلال متطابقة.",
                "كل تفصيلة تشير إلى عُمان: تطريز الكمّة والخنجر المعقوف وألوان العلم. صُوّر الفيديو وأُنجز بمقاس 9:16 للمنصات التي تنتشر فيها محتويات اليوم الوطني أكثر من غيرها.",
            ],
            "why": "الأيام الوطنية من أكثر المناسبات مشاركة في عُمان والخليج. فيديو CGI قصير يُظهر شيئًا مستحيلًا في مكان مألوف يمنح الناس سببًا للتوقف وإعادة المشاهدة والمشاركة، دون الحاجة إلى رسالة طويلة.",
            "business": [
                'إذا أرادت علامتك المشاركة في مناسبة وطنية على إنستغرام أو تيك توك أو سناب شات، ففيديو CGI عمودي قصير إحدى الطرق لذلك.',
                'يمكن أن يكون المشهد مكانًا يعرفه الناس. يبدأ الفيديو بلقطات حقيقية لمعلم، ثم تُضاء العناصر ثلاثية الأبعاد وتُتبَّع مع حركة الكاميرا لتبدو وكأنها كانت هناك دائمًا.',
                'الفكرة هي التي تعمل، لا الرسالة الطويلة: الرموز الوطنية بحجم لا تتيحه إلا تقنية CGI تمنح الناس سببًا للتوقف وإعادة المشاهدة والمشاركة.',
            ],
            "faq": [
                ('ماذا يُظهر فيديو اليوم الوطني العُماني؟', 'كمّة مطرزة عملاقة وخنجرًا وبالونات بألوان العلم على معلم حقيقي، وكأنها كانت هناك دائمًا.'),
                ('كيف أُضيفت عناصر CGI إلى اللقطات الحقيقية؟', 'يبدأ الفيديو بلقطات عادية لمعلم في يوم صافٍ. تُبنى عناصر CGI بتقنية ثلاثية الأبعاد، ثم تُضاء وتُتبَّع مع حركة الكاميرا الحقيقية، فتظهر داخل المشهد بإضاءة وظلال متطابقة.'),
                ('كم مدة الفيديو، وأين يُعرض؟', 'مدته 24 ثانية، بإطار عمودي 9:16 مصمم للسوشال ميديا. هذا النوع من الأعمال تستخدمه العلامات التجارية للمشاركة في المناسبات الوطنية على إنستغرام وتيك توك وسناب شات.'),
                ('لماذا تُستخدم تقنية CGI في فيديو لليوم الوطني؟', 'الأيام الوطنية من أكثر المناسبات مشاركة في عُمان والخليج. إظهار شيء مستحيل في مكان مألوف يمنح الناس سببًا للتوقف وإعادة المشاهدة والمشاركة، دون الحاجة إلى رسالة طويلة.'),
            ],
        },
    },
    {
        "slug": "ministry-of-commerce-hologram",
        "tag": "holo",
        "services": ["content", "social"],
        "published": "2026-12-05", "updated": "2027-01-02",  # updated: date of the last change to this case's visible copy
        "videos": [("moc-hologram", 19, ("Ministry of Commerce hologram video", "فيديو الهولوغرام لوزارة التجارة")),
                   ("moc-video", 16, ("Ministry of Commerce campaign video", "فيديو حملة وزارة التجارة"))],
        "client": ("Ministry of Commerce, Industry and Investment Promotion", "وزارة التجارة والصناعة وترويج الاستثمار"),
        "brief": {'en': "Present the Ministry's message and a digital service in a way that holds attention on social media. In the first video, a presenter is shown as a life-size hologram in a public square. In the second, the app appears as a giant floating screen that a visitor uses, so the service is explained with pictures rather than long text.", 'ar': 'تقديم رسالة الوزارة وخدمة رقمية بطريقة تشد الانتباه على السوشال ميديا. في الفيديو الأول تظهر مقدّمة كهولوغرام بالحجم الطبيعي في ساحة عامة، وفي الثاني يظهر التطبيق كشاشة عملاقة تطفو في الهواء ويستخدمها زائر، فتُشرح الخدمة بالصورة بدل النص الطويل.'},
        "results": None,  # needs the client's real campaign numbers
        "quote": None,  # needs a real, approved client quote
        "en": {
            "name": "Ministry of Commerce",
            "title": "Ministry of Commerce Hologram Video | io2 Case Study",
            "desc": "Two videos io2 made for Oman's Ministry of Commerce, Industry and Investment Promotion: a life-size hologram presenter and a CGI campaign video.",
            "h1": "Ministry of Commerce: a hologram presenter and a CGI campaign video",
            "intro": "Two pieces for the Ministry of Commerce, Industry and Investment Promotion: a life-size presenter shown as a hologram in a public square, and a campaign video in which a visitor uses a giant, floating mobile app screen.",
            "client_label": "Ministry of Commerce, Industry and Investment Promotion",
            "made": [
                "In the first video, a presenter in traditional dress appears as a blue, glowing hologram on a platform next to a clock tower, with the city and mountains behind her. The hologram look is created in post-production and matched to the real footage of the square.",
                "In the second video, a man in a dishdasha and kumma stands in an office atrium in front of a phone screen many times his size. He reaches out and moves through the app while light trails connect the screen to a model of the city on the table: a simple way to show a digital service without a long explanation.",
                "Both videos are vertical, made for social media, and run without needing sound to understand them.",
            ],
            "why": "Government messages compete for attention with everything else in the feed. A hologram or an oversized app screen turns an announcement into something people want to watch, while keeping the message clear and official.",
            "business": [
                'If you have an announcement or a digital service to present, it can be explained with pictures rather than long text.',
                'A hologram presenter or an oversized app screen is a way to turn an announcement into something people want to watch, while keeping the message clear and official.',
                'Both videos are vertical, made for social media, and can be understood without sound.',
            ],
            "faq": [
                ('What do the two videos show?', 'The first shows a life-size presenter as a hologram in a public square. In the second, a visitor uses a giant, floating mobile app screen.'),
                ('Was the hologram really in the square?', 'No. The hologram look is created in post-production and matched to the real footage of the square.'),
                ('How does the second video explain a digital service?', 'A man stands in front of a phone screen many times his size, reaches out and moves through the app, while light trails connect the screen to a model of the city on the table. It shows the service with pictures rather than a long explanation.'),
                ('How long are the videos, and do they need sound?', 'They are 19 and 16 seconds long, in a vertical 9:16 frame made for social media. Neither needs sound to be understood.'),
            ],
        },
        "ar": {
            "name": "وزارة التجارة",
            "title": "فيديو هولوغرام لوزارة التجارة | دراسة حالة io2",
            "desc": "فيديوهان أنتجتهما io2 لوزارة التجارة والصناعة وترويج الاستثمار في عُمان: مقدّمة بالحجم الطبيعي بتقنية الهولوغرام وفيديو حملة بتقنية CGI.",
            "h1": "وزارة التجارة: مقدّمة بتقنية الهولوغرام وفيديو حملة بتقنية CGI",
            "intro": "عملان لوزارة التجارة والصناعة وترويج الاستثمار: مقدّمة بالحجم الطبيعي تظهر كهولوغرام في ساحة عامة، وفيديو حملة يتفاعل فيه زائر مع شاشة تطبيق ضخمة تطفو في الهواء.",
            "client_label": "وزارة التجارة والصناعة وترويج الاستثمار",
            "made": [
                "في الفيديو الأول تظهر مقدّمة بالزي التقليدي كهولوغرام أزرق مضيء على منصة بجوار برج ساعة، وخلفها المدينة والجبال. يُصنع مظهر الهولوغرام في مرحلة ما بعد الإنتاج ويُطابَق مع اللقطات الحقيقية للساحة.",
                "في الفيديو الثاني يقف رجل بالدشداشة والكمّة في بهو مكتب أمام شاشة هاتف أكبر منه بأضعاف، يمد يده ويتنقل في التطبيق بينما تربط خطوط ضوئية الشاشة بمجسم للمدينة على الطاولة: طريقة بسيطة لعرض خدمة رقمية دون شرح طويل.",
                "الفيديوهان عموديان ومصممان للسوشال ميديا، ويمكن فهمهما دون صوت.",
            ],
            "why": "رسائل الجهات الحكومية تتنافس على الانتباه مع كل ما في صفحة المتابعة. الهولوغرام أو شاشة التطبيق العملاقة يحوّلان الإعلان إلى شيء يرغب الناس في مشاهدته، مع بقاء الرسالة واضحة ورسمية.",
            "business": [
                'إذا كان لديك إعلان أو خدمة رقمية تريد تقديمها، فيمكن شرحها بالصورة بدل النص الطويل.',
                'مقدّمة بتقنية الهولوغرام أو شاشة تطبيق عملاقة طريقة لتحويل الإعلان إلى شيء يرغب الناس في مشاهدته، مع بقاء الرسالة واضحة ورسمية.',
                'الفيديوهان عموديان ومصممان للسوشال ميديا، ويمكن فهمهما دون صوت.',
            ],
            "faq": [
                ('ماذا يُظهر الفيديوهان؟', 'يُظهر الأول مقدّمة بالحجم الطبيعي كهولوغرام في ساحة عامة. وفي الثاني يستخدم زائر شاشة تطبيق ضخمة تطفو في الهواء.'),
                ('هل كان الهولوغرام موجودًا فعلًا في الساحة؟', 'لا. يُصنع مظهر الهولوغرام في مرحلة ما بعد الإنتاج ويُطابَق مع اللقطات الحقيقية للساحة.'),
                ('كيف يشرح الفيديو الثاني خدمة رقمية؟', 'يقف رجل أمام شاشة هاتف أكبر منه بأضعاف، ويمد يده ويتنقل في التطبيق بينما تربط خطوط ضوئية الشاشة بمجسم للمدينة على الطاولة. هكذا تُعرض الخدمة بالصورة بدل الشرح الطويل.'),
                ('كم مدة الفيديوهين، وهل يحتاجان إلى الصوت؟', 'مدتهما 19 و16 ثانية، بإطار عمودي 9:16 مصمم للسوشال ميديا، ويمكن فهمهما دون صوت.'),
            ],
        },
    },
    {
        "slug": "avenues-mall-labubu-trend",
        "tag": "reel",
        "services": ["social", "content"],
        "published": "2026-12-05", "updated": "2027-01-02",  # updated: date of the last change to this case's visible copy
        "videos": [("avenues-labubu", 8, ("Avenues Mall Labubu trend reel", "ريل ترند لابوبو في أفنيوز مول"))],
        "client": None,
        "brief": {'en': 'Link a global collectibles trend to a place people in Muscat know. Two giant Labubu-style figures, with gift boxes and balloons, stand at the entrance of Avenues Mall. The reel is kept to eight seconds so it could go out quickly while the trend was being talked about.', 'ar': 'ربط ترند عالمي للمجسمات بمكان يعرفه الناس في مسقط. يقف مجسمان عملاقان على طراز لابوبو، مع صناديق الهدايا والبالونات، عند مدخل أفنيوز مول. اقتصر الريل على ثماني ثوانٍ ليُنشر بسرعة بينما كان الناس يتحدثون عن الترند.'},
        "results": None,  # needs the client's real campaign numbers
        "quote": None,  # needs a real, approved client quote
        "en": {
            "name": "Avenues Mall, Labubu trend",
            "title": "Avenues Mall Labubu Trend CGI Reel | io2 Case Study",
            "desc": "A short CGI reel by io2 that puts two giant Labubu-style figures at the entrance of Avenues Mall in Muscat, made to ride a global trend.",
            "h1": "Avenues Mall: riding the Labubu trend with CGI",
            "intro": "While Labubu collectibles were trending worldwide, we made a short CGI reel that places two giant Labubu-style figures, one pink and one green, at the entrance of Avenues Mall in Muscat.",
            "client_label": "Avenues Mall, Muscat",
            "made": [
                "The camera moves past a parking sign towards the mall entrance, where the two oversized figures stand with gift boxes and balloons. The figures are 3D models tracked into the real footage, so they keep their place and scale as the camera moves.",
                "The reel is eight seconds long: short enough to watch several times, and built to be posted while the trend was still at its peak.",
            ],
            "why": "Trends move fast on Instagram and TikTok. A reel that links a global trend to a place people in Muscat know gets attention because it is both familiar and surprising, and speed matters more than length.",
            "business": [
                'If you want to join a trend, speed matters more than length. This reel was kept to eight seconds so it could go out quickly while people were still talking about the trend.',
                'Linking a global trend to a place your customers know makes the piece both familiar and surprising, and that is what gets attention.',
                'The setting is real footage of the location. The figures are 3D models tracked into it, so they keep their place and scale as the camera moves.',
            ],
            "faq": [
                ('What does the reel show?', 'Two giant Labubu-style figures, one pink and one green, standing with gift boxes and balloons at the entrance of Avenues Mall in Muscat.'),
                ('Are the giant figures real?', 'No. They are 3D models tracked into the real footage, so they keep their place and scale as the camera moves.'),
                ('Why is the reel only eight seconds long?', 'It is short enough to watch several times, and it was built to be posted while the trend was still at its peak. With trends, speed matters more than length.'),
                ('Why link a global trend to a local place?', 'A reel that links a global trend to a place people in Muscat know gets attention because it is both familiar and surprising.'),
            ],
        },
        "ar": {
            "name": "أفنيوز مول، ترند لابوبو",
            "title": "ريل CGI لترند لابوبو في أفنيوز مول | دراسة حالة io2",
            "desc": "ريل CGI قصير من io2 يضع مجسمين عملاقين على طراز لابوبو عند مدخل أفنيوز مول في مسقط، صُنع لمواكبة ترند عالمي.",
            "h1": "أفنيوز مول: مواكبة ترند لابوبو بتقنية CGI",
            "intro": "حين كانت مجسمات لابوبو ترندًا عالميًا، أنتجنا ريل CGI قصيرًا يضع مجسمين عملاقين على طراز لابوبو، أحدهما وردي والآخر أخضر، عند مدخل أفنيوز مول في مسقط.",
            "client_label": "أفنيوز مول، مسقط",
            "made": [
                "تتحرك الكاميرا مرورًا بلافتة موقف السيارات نحو مدخل المول، حيث يقف المجسمان الضخمان مع صناديق الهدايا والبالونات. المجسمان نماذج ثلاثية الأبعاد مُتتبَّعة داخل اللقطات الحقيقية، فيحافظان على مكانهما وحجمهما مع حركة الكاميرا.",
                "مدة الريل ثماني ثوانٍ: قصير بما يكفي ليُشاهَد عدة مرات، وصُنع ليُنشر والترند في ذروته.",
            ],
            "why": "الترندات تتحرك بسرعة على إنستغرام وتيك توك. الريل الذي يربط ترندًا عالميًا بمكان يعرفه الناس في مسقط يجذب الانتباه لأنه مألوف ومفاجئ في الوقت نفسه، والسرعة هنا أهم من الطول.",
            "business": [
                'إذا أردت مواكبة ترند، فالسرعة أهم من الطول. اقتصر هذا الريل على ثماني ثوانٍ ليُنشر بسرعة بينما كان الناس يتحدثون عن الترند.',
                'ربط ترند عالمي بمكان يعرفه عملاؤك يجعل العمل مألوفًا ومفاجئًا في الوقت نفسه، وهذا ما يجذب الانتباه.',
                'المشهد لقطات حقيقية للموقع. أما المجسمان فنماذج ثلاثية الأبعاد مُتتبَّعة داخلها، فيحافظان على مكانهما وحجمهما مع حركة الكاميرا.',
            ],
            "faq": [
                ('ماذا يُظهر الريل؟', 'مجسمين عملاقين على طراز لابوبو، أحدهما وردي والآخر أخضر، يقفان مع صناديق الهدايا والبالونات عند مدخل أفنيوز مول في مسقط.'),
                ('هل المجسمان العملاقان حقيقيان؟', 'لا. هما نموذجان ثلاثيا الأبعاد مُتتبَّعان داخل اللقطات الحقيقية، فيحافظان على مكانهما وحجمهما مع حركة الكاميرا.'),
                ('لماذا مدة الريل ثماني ثوانٍ فقط؟', 'لأنه قصير بما يكفي ليُشاهَد عدة مرات، وصُنع ليُنشر والترند في ذروته. مع الترندات، السرعة أهم من الطول.'),
                ('لماذا يُربط ترند عالمي بمكان محلي؟', 'الريل الذي يربط ترندًا عالميًا بمكان يعرفه الناس في مسقط يجذب الانتباه لأنه مألوف ومفاجئ في الوقت نفسه.'),
            ],
        },
    },
]

UI = {
    "en": {
        "work": "Case studies", "home": "Home",
        "eyebrow": "Case study", "client": "Client", "format": "Format", "services": "Services",
        "format_v": "Vertical video, 9:16", "seconds": "{n} seconds",
        "watch": "Watch the work", "made_h2": "What we made", "why_h2": "Why it works",
        "business_h2": "What this means for your business",
        "brief_h2": "The idea", "results_h2": "Results", "quote_h2": "What the client says",
        "combined_h2": "Combined campaign results",
        "combined_scope": "These are io2's combined totals across client ad accounts, not the results of this case study.",
        "how_eyebrow": "How we make it", "how_h2": "From idea to finished video",
        "how": [
            ("Idea", "A concept tied to a moment people already care about: a national day, a launch or a trend."),
            ("Shoot", "Real footage of the location, filmed with the CGI or hologram in mind."),
            ("Build", "3D elements modelled, lit and tracked to the camera so they belong in the scene."),
            ("Finish", "Edited for vertical platforms, with versions for Instagram, TikTok and Snapchat."),
        ],
        "faq_h2": 'Questions about this case study',
        "faq_common": [
            ('Are the combined campaign results on this page from this case study?', "No. They are io2's combined totals across client ad accounts, not the results of this case study."),
            ('How do I start a piece like this with io2?', 'Book a <a href="/#consultation">free 30-minute consultation</a> and tell us about your launch, season or campaign. We reply in Arabic or English. Pieces like this are part of our <a href="/services/content-production/">content production service</a>.'),
        ],
        "more_h2": "Related case studies", "all": "All case studies", "read": "Read the case study",
        "cta_h2": "Want a piece like this?",
        "cta_p": "Book a free 30-minute consultation and tell us about your launch, season or campaign. We reply in Arabic or English.",
        "book": "Book a free consultation", "service_link": "Content production service",
        "hub_title": "io2 Case Studies: CGI, Video and Campaign Results",
        "hub_desc": "Case studies from io2, the growth marketing agency in Muscat: CGI and hologram videos for Oman brands and combined campaign results across the GCC.",
        "hub_h1": "Case studies and results",
        "hub_intro": "Work our Muscat studio has made, and the combined numbers behind the campaigns we plan and run for clients across Oman and the GCC.",
        "hub_cases_h2": "Selected work", "hub_results_h2": "Campaign results",
        "hub_results_p": "Combined totals from every client ad account io2 runs. Client names and account details stay private.",
        "reviews_h2": "What clients say",
        "video_note": "Tap play to watch with sound.",
        # /work/ hub FAQ (FAQPage schema). Answers only restate what is already on the site.
        "hub_faq_h2": "Questions about our work",
        "hub_faq": [
            ("Where do the campaign results come from?", "From the ad platforms' own reports: the Meta, Google Ads, TikTok and Snapchat ad managers, plus Google Analytics 4. They are lifetime totals for every client account io2 runs, to December 2026, rounded down. Reach is summed per account, so one person reached by two clients counts twice."),
            ("Why don't you name the clients behind the results?", "Client names and account details stay private. That is why results are shown as combined totals and as single campaigns grouped by industry."),
            ("How much does a video or campaign like these cost?", "It depends on the scope: the number of videos, photos and posts, the type of production (design, filmed video or CGI), the languages and whether paid ads are included. We agree the scope before any price, and the ad budget is a separate line from the agency fee. Start with a <a href=\"/#consultation\">free 30-minute consultation</a>."),
            ("How long does a project take?", "It depends on the idea, the shoot and how much 3D work the piece needs. Every video goes through the same four stages (idea, shoot, build and finish), and the plan is agreed with you before production starts. For campaigns, ads start collecting data in the first weeks and improve over the following months as we keep testing."),
            ("Do you produce in Arabic and English, and outside Muscat?", "Yes. Copy is written by native speakers of each language rather than translated word for word. We plan and run photo and video shoots in Muscat and can arrange shoots elsewhere in Oman and the GCC when a project needs it."),
            ("What are your contract terms?", "Terms follow the scope we agree with you before any price: the services, platforms, content volume, languages, ad management and the reports you receive. You can go through them in the free consultation, which comes with no obligation to work with us."),
            ("How do AI agents fit in with campaigns like these?", "Ads in the campaigns io2 runs have started more than 105,000 WhatsApp and Messenger conversations. An AI agent answers those conversations at any hour in Arabic and English, captures the lead in your CRM and passes buyers to your team. See <a href=\"/services/ai-agents/\">AI Agents &amp; Automation</a>."),
        ],
    },
    "ar": {
        "work": "دراسات الحالة", "home": "الرئيسية",
        "eyebrow": "دراسة حالة", "client": "العميل", "format": "الصيغة", "services": "الخدمات",
        "format_v": "فيديو عمودي، 9:16", "seconds": "{n} ثانية",
        "watch": "شاهد العمل", "made_h2": "ماذا صنعنا", "why_h2": "لماذا ينجح",
        "business_h2": "ماذا يعني هذا لنشاطك التجاري",
        "brief_h2": "الفكرة", "results_h2": "النتائج", "quote_h2": "ماذا يقول العميل",
        "combined_h2": "نتائج الحملات المجمّعة",
        "combined_scope": "هذه إجماليات io2 المجمّعة عبر حسابات إعلانات العملاء، وليست نتائج دراسة الحالة هذه.",
        "how_eyebrow": "كيف نصنعه", "how_h2": "من الفكرة إلى الفيديو النهائي",
        "how": [
            ("الفكرة", "فكرة مرتبطة بلحظة يهتم بها الناس أصلًا: يوم وطني أو إطلاق أو ترند."),
            ("التصوير", "لقطات حقيقية للموقع، تُصوَّر مع مراعاة عناصر CGI أو الهولوغرام."),
            ("البناء", "عناصر ثلاثية الأبعاد تُصمَّم وتُضاء وتُتبَّع مع الكاميرا لتبدو جزءًا من المشهد."),
            ("الإنهاء", "مونتاج للمنصات العمودية، بنسخ لإنستغرام وتيك توك وسناب شات."),
        ],
        "faq_h2": 'أسئلة عن دراسة الحالة هذه',
        "faq_common": [
            ('هل نتائج الحملات المجمّعة في هذه الصفحة هي نتائج دراسة الحالة هذه؟', 'لا. هي إجماليات io2 المجمّعة عبر حسابات إعلانات العملاء، وليست نتائج دراسة الحالة هذه.'),
            ('كيف أبدأ عملًا مثل هذا مع io2؟', 'احجز <a href="/ar/#consultation">استشارة مجانية مدتها 30 دقيقة</a> وحدّثنا عن إطلاقك أو موسمك أو حملتك. نرد بالعربية أو الإنجليزية. هذا النوع من الأعمال جزء من <a href="/ar/services/content-production/">خدمة صناعة المحتوى</a>.'),
        ],
        "more_h2": "دراسات حالة ذات صلة", "all": "كل دراسات الحالة", "read": "اقرأ دراسة الحالة",
        "cta_h2": "تريد عملًا مثل هذا؟",
        "cta_p": "احجز استشارة مجانية مدتها 30 دقيقة وحدّثنا عن إطلاقك أو موسمك أو حملتك. نرد بالعربية أو الإنجليزية.",
        "book": "احجز استشارة مجانية", "service_link": "خدمة صناعة المحتوى",
        "hub_title": "دراسات حالة io2: فيديوهات CGI ونتائج الحملات",
        "hub_desc": "دراسات حالة من io2، وكالة التسويق للنمو في مسقط: فيديوهات CGI وهولوغرام لعلامات في عُمان، ونتائج مجمّعة لحملات في الخليج.",
        "hub_h1": "دراسات الحالة والنتائج",
        "hub_intro": "أعمال أنتجها فريقنا في مسقط، والأرقام المجمّعة خلف الحملات التي نخطط لها وندير تنفيذها لعملائنا في عُمان والخليج.",
        "hub_cases_h2": "أعمال مختارة", "hub_results_h2": "نتائج الحملات",
        "hub_results_p": "إجماليات مجمّعة من كل حسابات إعلانات العملاء التي تديرها io2. أسماء العملاء وتفاصيل الحسابات تبقى خاصة.",
        "reviews_h2": "ماذا يقول عملاؤنا",
        "video_note": "اضغط تشغيل للمشاهدة بالصوت.",
        "hub_faq_h2": "أسئلة عن أعمالنا",
        "hub_faq": [
            ("من أين تأتي نتائج الحملات؟", "من تقارير المنصات الإعلانية نفسها: مديرو إعلانات Meta وGoogle Ads وTikTok وSnapchat، إضافة إلى Google Analytics 4. وهي إجماليات كاملة لكل حسابات العملاء التي تديرها io2 حتى ديسمبر 2026، مقرّبة للأسفل. الوصول مجموع لكل حساب، فالشخص الذي وصلت إليه حملتان لعميلين مختلفين يُحسب مرتين."),
            ("لماذا لا تذكرون أسماء العملاء وراء النتائج؟", "أسماء العملاء وتفاصيل الحسابات تبقى خاصة، ولذلك نعرض النتائج كإجماليات مجمّعة وكحملات منفردة مصنّفة حسب القطاع."),
            ("كم تكلفة فيديو أو حملة مثل هذه؟", "يعتمد ذلك على النطاق: عدد الفيديوهات والصور والمنشورات، ونوع الإنتاج (تصميم أو فيديو مصوّر أو CGI)، واللغات، وهل تشمل الخدمة الإعلانات المدفوعة. نتفق على النطاق قبل أي سعر، وميزانية الإعلانات بند منفصل عن رسوم الوكالة. ابدأ <a href=\"/ar/#consultation\">باستشارة مجانية مدتها 30 دقيقة</a>."),
            ("كم يستغرق المشروع؟", "يعتمد ذلك على الفكرة والتصوير وحجم العمل ثلاثي الأبعاد الذي يحتاجه. كل فيديو يمر بالمراحل الأربع نفسها (الفكرة والتصوير والبناء والإنهاء)، ونتفق معك على الخطة قبل بدء الإنتاج. أما الحملات فتبدأ بجمع البيانات في الأسابيع الأولى وتتحسن في الأشهر التالية مع استمرار الاختبار."),
            ("هل تنتجون بالعربية والإنجليزية، وخارج مسقط؟", "نعم. يكتب النصوص متحدثون أصليون بكل لغة بدل الترجمة الحرفية. نخطط لجلسات التصوير وننفذها في مسقط، ويمكننا ترتيب التصوير في أماكن أخرى في عُمان والخليج عندما يحتاج المشروع ذلك."),
            ("ما شروط التعاقد لديكم؟", "تتبع الشروط النطاق الذي نتفق عليه معك قبل أي سعر: الخدمات والمنصات وكمية المحتوى واللغات وإدارة الإعلانات والتقارير التي تستلمها. يمكنك مراجعتها معنا في الاستشارة المجانية، دون أي التزام بالعمل معنا."),
            ("كيف يتكامل وكلاء الذكاء الاصطناعي مع حملات مثل هذه؟", "بدأت الإعلانات في الحملات التي تديرها io2 أكثر من 105,000 محادثة على واتساب وماسنجر. يرد وكيل الذكاء الاصطناعي على هذه المحادثات في أي ساعة بالعربية والإنجليزية، ويسجّل العميل المحتمل في نظام CRM، ويحوّل الجاهزين للشراء إلى فريقك. اطّلع على <a href=\"/ar/services/ai-agents/\">وكلاء الذكاء الاصطناعي والأتمتة</a>."),
        ],
    },
}
