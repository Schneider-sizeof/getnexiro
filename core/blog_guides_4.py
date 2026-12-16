"""
getNexiro practical guides — batch 4 (posts 16–20).
Migration, multilingual UX, ERP, accessibility and market-opportunity topics.
"""

GUIDES_PART_4 = [
    # ── 16. Redesign without losing SEO ──
    {
        'slug': 'website-redesign-without-losing-seo-checklist',
        'category_slug': 'engineering',
        'published': '2026-11-07',
        'is_featured': False,
        'tags': 'Website Redesign, Website Migration, SEO, 301 Redirects, Technical SEO',
        'title_en': "How to Redesign Your Website Without Losing Google Rankings: The Migration Checklist",
        'title_fr': "Refonte de site web sans perdre son référencement : la checklist de migration",
        'title_ar': "كيف تعيد تصميم موقعك دون خسارة ترتيبك في Google: قائمة الترحيل",
        'meta_title_en': "Website Redesign Without Losing SEO",
        'meta_title_fr': "Refonte de site sans perdre son SEO",
        'meta_title_ar': "إعادة تصميم الموقع دون خسارة السيو",
        'meta_description_en': "A step-by-step website migration checklist: URL inventory, 301 redirect mapping, content parity, technical checks and post-launch monitoring.",
        'meta_description_fr': "Checklist de migration de site : inventaire des URL, plan de redirections 301, parité de contenu, contrôles techniques et suivi après la mise en ligne.",
        'meta_description_ar': "قائمة خطوة بخطوة لترحيل الموقع: جرد الروابط، خطة إعادة التوجيه 301، الحفاظ على المحتوى، الفحوصات التقنية والمتابعة بعد الإطلاق.",
        'excerpt_en': "A redesign can double your conversions or wipe out years of organic traffic overnight. The difference is rarely the design; it is whether URLs, content and technical signals were migrated carefully. This is the checklist we use on every redesign and platform change.",
        'excerpt_fr': "Une refonte peut doubler vos conversions ou effacer des années de trafic naturel du jour au lendemain. La différence tient rarement au design, mais à la migration des URL, du contenu et des signaux techniques.",
        'excerpt_ar': "قد تضاعف إعادة التصميم مبيعاتك أو تمحو سنوات من الزيارات المجانية بين ليلة وضحاها. الفرق نادراً ما يكون في التصميم، بل في ترحيل الروابط والمحتوى والإشارات التقنية بعناية.",
        'body_en': '''<h2>Why redesigns lose traffic</h2>
<p>Search engines rank <em>URLs</em> and the content on them. When a redesign changes URLs without redirects, removes text that was ranking, or blocks crawlers by mistake, Google sees pages disappear and rankings follow. The most common causes we see:</p>
<ul>
<li>Old URLs returning 404 instead of redirecting.</li>
<li>Content cut down for a "cleaner" design.</li>
<li>Staging settings (noindex, robots.txt Disallow) pushed to production.</li>
<li>Changed language URLs without updated hreflang.</li>
<li>Slower pages because of heavy new visuals.</li>
</ul>

<h2>Phase 1: Before you design</h2>
<ol>
<li><strong>Crawl the current site</strong> and export every URL, title, meta description, H1 and canonical.</li>
<li><strong>Export performance data</strong> from Google Search Console and analytics: top pages by clicks, impressions and conversions.</li>
<li><strong>Export backlinks</strong> to know which URLs other sites link to.</li>
<li><strong>Mark your "protected pages":</strong> the ones bringing traffic, links or leads. Their content and intent must survive.</li>
<li><strong>Benchmark speed</strong> (Core Web Vitals) so the new site is not slower.</li>
</ol>

<h2>Phase 2: During the build</h2>
<ol start="6">
<li><strong>Keep URLs if you can.</strong> The safest redirect is no redirect.</li>
<li><strong>Build a redirect map</strong>: every old URL → most relevant new URL, using permanent 301 redirects, one hop only. Do not redirect everything to the home page.</li>
<li><strong>Preserve content parity</strong> on protected pages: headings, key paragraphs, FAQs, internal links.</li>
<li><strong>Carry over metadata</strong>: titles, descriptions, structured data, Open Graph images.</li>
<li><strong>Protect staging</strong> with a password rather than relying only on noindex, so it cannot be indexed.</li>
<li><strong>Plan multilingual URLs</strong> and hreflang carefully; see our <a href="/en/blog/multilingual-website-arabic-french-english-seo/">multilingual SEO guide</a>.</li>
</ol>

<h2>Phase 3: Launch day</h2>
<ol start="12">
<li>Remove staging noindex and robots.txt blocks.</li>
<li>Deploy redirects and test a sample of old URLs, including the top 50 pages.</li>
<li>Check canonical tags point to the new URLs.</li>
<li>Submit the new XML sitemap in Search Console.</li>
<li>Verify analytics and conversion tracking still fire.</li>
</ol>

<h2>Phase 4: After launch</h2>
<ol start="17">
<li>Monitor 404 errors and fix missing redirects daily for the first two weeks.</li>
<li>Watch the Search Console coverage and performance reports weekly.</li>
<li>Update important backlinks to point directly to new URLs where possible.</li>
<li>Keep redirects in place for at least a year; many teams keep them permanently.</li>
</ol>
<p>A temporary fluctuation of rankings for a few weeks is normal. A sustained drop usually means a missed redirect, lost content or a technical block.</p>

<h2>Changing platform at the same time</h2>
<p>Moving from WordPress to a custom stack, or from Shopify to a custom store, adds risks: different URL patterns, product variants, pagination and image paths. Map these patterns explicitly. Our <a href="/en/blog/shopify-vs-woocommerce-vs-custom-ecommerce/">e-commerce platform comparison</a> explains when such a move is worth it.</p>

<h2>Frequently asked questions</h2>
<h3>301 or 302 redirects?</h3>
<p>Use 301 (permanent) for a migration. 302 means temporary and is meant for short-term changes.</p>
<h3>How long until rankings recover?</h3>
<p>For a well-executed migration, usually a few weeks. Large sites can take longer to be fully recrawled.</p>

<p>Planning a redesign? Our <a href="/en/services/uiux-design-systems/">UI/UX</a> and <a href="/en/services/web-development/">web development</a> teams handle the full migration, or <a href="/en/quote/">get a redesign estimate</a>.</p>''',
        'body_fr': '''<h2>Pourquoi une refonte fait perdre du trafic</h2>
<p>Google classe des <em>URL</em> et leur contenu. URL changées sans redirection, contenus supprimés, blocages de staging mis en production, hreflang oubliés, pages plus lentes : ce sont les causes les plus fréquentes.</p>

<h2>Avant le design</h2>
<ol>
<li>Crawler le site actuel et exporter URL, titres, descriptions, H1.</li>
<li>Exporter les données de la Search Console : pages qui génèrent clics et prospects.</li>
<li>Lister les backlinks et identifier les « pages protégées ».</li>
</ol>

<h2>Pendant la construction</h2>
<ol start="4">
<li>Conserver les URL quand c'est possible.</li>
<li>Établir un plan de redirections 301 page par page, en un seul saut.</li>
<li>Préserver le contenu des pages protégées et les métadonnées.</li>
<li>Protéger le staging par mot de passe.</li>
<li>Soigner les URL multilingues (voir notre <a href="/fr/blog/multilingual-website-arabic-french-english-seo/">guide SEO multilingue</a>).</li>
</ol>

<h2>Jour J et après</h2>
<ol start="9">
<li>Retirer les blocages, tester les redirections, vérifier les canoniques.</li>
<li>Soumettre le nouveau sitemap.</li>
<li>Surveiller les erreurs 404 chaque jour pendant deux semaines.</li>
<li>Garder les redirections au moins un an.</li>
</ol>

<p>Vous préparez une refonte ? <a href="/fr/quote/">Obtenez une estimation</a> ou découvrez notre <a href="/fr/services/web-development/">service de développement web</a>.</p>''',
        'body_ar': '''<h2>لماذا تفقد المواقع زياراتها بعد إعادة التصميم؟</h2>
<p>يرتب Google <em>الروابط</em> ومحتواها. تغيير الروابط دون إعادة توجيه، حذف المحتوى، نقل إعدادات منع الفهرسة إلى الموقع الحقيقي، أو بطء الصفحات الجديدة: هذه أكثر الأسباب شيوعاً.</p>

<h2>قبل التصميم</h2>
<ol>
<li>جرد جميع روابط الموقع الحالي وعناوينها.</li>
<li>تحديد الصفحات التي تجلب الزيارات والعملاء من Search Console.</li>
<li>معرفة الروابط الخارجية التي تشير إلى موقعك.</li>
</ol>

<h2>أثناء البناء ويوم الإطلاق</h2>
<ol start="4">
<li>الحفاظ على الروابط القديمة قدر الإمكان.</li>
<li>خطة إعادة توجيه 301 لكل رابط قديم.</li>
<li>الحفاظ على محتوى الصفحات المهمة.</li>
<li>العناية بروابط اللغات (اقرأ <a href="/ar/blog/multilingual-website-arabic-french-english-seo/">دليل السيو متعدد اللغات</a>).</li>
<li>إرسال خريطة الموقع الجديدة ومراقبة أخطاء 404 يومياً.</li>
</ol>

<p>تخطط لإعادة تصميم موقعك؟ <a href="/ar/quote/">احصل على تقدير للتكلفة</a>.</p>''',
    },

    # ── 17. Multilingual website: Arabic, French, English ──
    {
        'slug': 'multilingual-website-arabic-french-english-seo',
        'category_slug': 'design',
        'published': '2026-11-05',
        'is_featured': False,
        'tags': 'Multilingual Website, Arabic RTL, Hreflang, International SEO, Translation, UX',
        'title_en': "Building a Multilingual Website in Arabic, French and English: RTL Design and SEO Done Right",
        'title_fr': "Créer un site multilingue arabe, français et anglais : design RTL et SEO bien faits",
        'title_ar': "بناء موقع متعدد اللغات بالعربية والفرنسية والإنجليزية: تصميم RTL وسيو صحيح",
        'meta_title_en': "Multilingual Website: Arabic RTL, French & SEO",
        'meta_title_fr': "Site multilingue arabe et français : RTL et SEO",
        'meta_title_ar': "موقع متعدد اللغات: العربية RTL والسيو",
        'meta_description_en': "How to build a trilingual Arabic, French and English website: URL structure, hreflang, RTL layout, Arabic typography and translation workflow.",
        'meta_description_fr': "Comment créer un site trilingue arabe, français et anglais : structure d'URL, hreflang, mise en page RTL, typographie arabe et erreurs fréquentes.",
        'meta_description_ar': "كيف تبني موقعاً بثلاث لغات: هيكلة الروابط، وسوم hreflang، التصميم من اليمين إلى اليسار، الخطوط العربية وسير عمل الترجمة.",
        'excerpt_en': "In Morocco and the wider region, a serious website often needs French, Arabic and English. Doing it well means more than translating text: it requires an SEO-friendly URL structure, correct hreflang, a true right-to-left layout and a translation workflow that keeps languages in sync.",
        'excerpt_fr': "Au Maroc, un site sérieux doit souvent parler français, arabe et anglais. Bien le faire va au-delà de la traduction : structure d'URL, hreflang, véritable mise en page RTL et processus de traduction synchronisé.",
        'excerpt_ar': "في المغرب، يحتاج الموقع الجاد غالباً إلى الفرنسية والعربية والإنجليزية. والنجاح يتجاوز الترجمة: هيكلة روابط مناسبة للسيو، وسوم hreflang صحيحة، تصميم حقيقي من اليمين إلى اليسار وسير عمل منظم للترجمة.",
        'body_en': '''<h2>Why multilingual matters in Morocco</h2>
<p>Moroccan customers move between French, Arabic, Darija and English. B2B buyers often search in French, a large part of consumers prefer Arabic, and international partners and tourists use English. A single-language site leaves part of your market with a weaker experience, and leaves search traffic on the table.</p>

<h2>1. URL structure</h2>
<p>Use one URL per language version. The most common and robust pattern for a single domain is a subfolder per language:</p>
<pre><code>https://example.ma/fr/services/
https://example.ma/ar/services/
https://example.ma/en/services/</code></pre>
<p>Avoid switching language only with cookies or JavaScript on the same URL; search engines then see only one version. Keep slugs in ASCII where possible: some servers mishandle non-Latin characters in paths, which can create broken or duplicated URLs.</p>

<h2>2. Hreflang and canonicals</h2>
<ul>
<li>Each language version should list <strong>all</strong> versions (including itself) with <code>rel="alternate" hreflang="…"</code>, plus an <code>x-default</code>.</li>
<li>Hreflang must be <strong>reciprocal</strong>: if FR points to AR, AR must point back to FR.</li>
<li>Each version should have a <strong>self-referencing canonical</strong>. Never canonicalise the Arabic page to the French one.</li>
<li>Include alternates in your XML sitemap too.</li>
</ul>

<h2>3. Real RTL design for Arabic</h2>
<p>Setting <code>dir="rtl"</code> is the start, not the end:</p>
<ul>
<li>Use CSS logical properties (<code>margin-inline-start</code>, <code>padding-inline-end</code>) so layouts mirror automatically.</li>
<li>Mirror directional icons (arrows, "next" chevrons), but not logos, media controls or numbers.</li>
<li>Pick an Arabic font designed for screens, with adequate size and line height; Arabic usually needs a slightly larger size than Latin text at the same visual weight.</li>
<li>Test mixed content: Latin brand names and numbers inside Arabic sentences.</li>
<li>Check forms: phone and email fields often stay left-to-right even in an RTL page.</li>
</ul>

<h2>4. Translation and localisation workflow</h2>
<ul>
<li>Translate for meaning, not word by word. Marketing copy needs adaptation.</li>
<li>Research keywords separately in each language; people do not search with literal translations.</li>
<li>Translate metadata: titles, descriptions, image alt texts and structured data.</li>
<li>Store translations in your CMS by field, so editors can see which languages are missing or outdated.</li>
<li>Machine translation is a useful first draft; a native reviewer is essential for public pages.</li>
</ul>

<h2>5. Language switcher UX</h2>
<ul>
<li>Show language names in their own language: Français, العربية, English.</li>
<li>Link to the equivalent page, not the home page.</li>
<li>Do not force automatic redirects based on browser language; suggest instead, and remember the choice.</li>
</ul>

<h2>Common mistakes</h2>
<ol>
<li>Half-translated pages mixing two languages.</li>
<li>Arabic pages with left-aligned layouts and broken icons.</li>
<li>Missing or one-directional hreflang.</li>
<li>Identical meta descriptions across languages.</li>
<li>Translated content that is weeks behind the main language.</li>
</ol>

<p>This website itself runs in English, French and Arabic with full RTL support. If you plan a multilingual site, see our <a href="/en/services/uiux-design-systems/">UI/UX design service</a>, read about <a href="/en/blog/local-seo-google-business-profile-morocco/">local SEO in Morocco</a>, or <a href="/en/contact/">contact us</a>.</p>''',
        'body_fr': '''<h2>Pourquoi le multilingue compte au Maroc</h2>
<p>Les acheteurs B2B cherchent souvent en français, beaucoup de consommateurs préfèrent l'arabe, et les partenaires internationaux utilisent l'anglais. Un site monolingue laisse une partie du marché de côté.</p>

<h2>1. Structure d'URL</h2>
<p>Une URL par langue, idéalement en sous-dossiers : <code>/fr/</code>, <code>/ar/</code>, <code>/en/</code>. Évitez de changer la langue uniquement par cookie ou JavaScript, et privilégiez des slugs ASCII.</p>

<h2>2. Hreflang et canoniques</h2>
<ul>
<li>Chaque version liste toutes les versions plus un <code>x-default</code>.</li>
<li>Les liens hreflang doivent être réciproques.</li>
<li>Chaque version a sa propre balise canonique.</li>
</ul>

<h2>3. Un vrai design RTL</h2>
<ul>
<li>Propriétés CSS logiques pour un miroir automatique.</li>
<li>Icônes directionnelles inversées, mais pas les logos ni les chiffres.</li>
<li>Police arabe adaptée à l'écran, taille et interlignage suffisants.</li>
<li>Champs téléphone et e-mail en LTR.</li>
</ul>

<h2>4. Traduction et localisation</h2>
<p>Traduire le sens, rechercher des mots-clés par langue, traduire les métadonnées et faire relire par un natif.</p>

<h2>5. Sélecteur de langue</h2>
<p>Noms de langues dans leur propre langue, lien vers la page équivalente et pas de redirection forcée.</p>

<p>Ce site fonctionne lui-même en trois langues avec RTL complet. Découvrez notre <a href="/fr/services/uiux-design-systems/">service UI/UX</a> ou notre <a href="/fr/blog/local-seo-google-business-profile-morocco/">guide SEO local</a>.</p>''',
        'body_ar': '''<h2>لماذا تهم اللغات المتعددة في المغرب؟</h2>
<p>يبحث المشترون في قطاع الأعمال غالباً بالفرنسية، ويفضل كثير من المستهلكين العربية، ويستخدم الشركاء الدوليون الإنجليزية. الموقع بلغة واحدة يترك جزءاً من السوق دون تجربة جيدة.</p>

<h2>1. هيكلة الروابط</h2>
<p>رابط مستقل لكل لغة، ويفضل استخدام مجلدات فرعية مثل <code>/ar/</code> و<code>/fr/</code> و<code>/en/</code>، مع روابط بأحرف لاتينية لتفادي مشاكل الخوادم.</p>

<h2>2. وسوم hreflang</h2>
<ul>
<li>كل نسخة تشير إلى جميع النسخ مع x-default.</li>
<li>يجب أن تكون الإشارات متبادلة.</li>
<li>لكل نسخة رابط أساسي canonical خاص بها.</li>
</ul>

<h2>3. تصميم حقيقي من اليمين إلى اليسار</h2>
<ul>
<li>استخدام خصائص CSS المنطقية لعكس التخطيط تلقائياً.</li>
<li>عكس الأيقونات الاتجاهية دون الشعارات والأرقام.</li>
<li>خط عربي مناسب للشاشات بحجم ومسافة أسطر كافية.</li>
<li>إبقاء حقول الهاتف والبريد من اليسار إلى اليمين.</li>
</ul>

<h2>4. الترجمة والتوطين</h2>
<p>ترجمة المعنى لا الكلمات، والبحث عن الكلمات المفتاحية لكل لغة، وترجمة البيانات الوصفية، ومراجعة النصوص من متحدث أصلي.</p>

<p>هذا الموقع نفسه يعمل بثلاث لغات مع دعم كامل للعربية. اطلع على <a href="/ar/services/uiux-design-systems/">خدمة تصميم الواجهات</a> أو <a href="/ar/blog/local-seo-google-business-profile-morocco/">دليل السيو المحلي</a>.</p>''',
    },

    # ── 18. Odoo vs custom ERP/CRM ──
    {
        'slug': 'odoo-vs-custom-erp-crm-smes',
        'category_slug': 'business-strategy',
        'published': '2026-11-03',
        'is_featured': False,
        'tags': 'ERP, CRM, Odoo, Custom Software, Digital Transformation, SME',
        'title_en': "Odoo vs Custom ERP and CRM: What Should an SME Choose?",
        'title_fr': "Odoo ou ERP/CRM sur mesure : que doit choisir une PME ?",
        'title_ar': "Odoo أم نظام ERP وCRM مخصص: ماذا تختار المقاولة الصغيرة والمتوسطة؟",
        'meta_title_en': "Odoo vs Custom ERP & CRM for SMEs",
        'meta_title_fr': "Odoo ou ERP sur mesure pour PME ?",
        'meta_title_ar': "Odoo أم ERP مخصص للمقاولات؟",
        'meta_description_en': "Should your SME use Odoo or build a custom ERP or CRM? Compare cost, flexibility, implementation time and risks, plus the hybrid approach that often wins.",
        'meta_description_fr': "Votre PME doit-elle choisir Odoo ou un ERP/CRM sur mesure ? Coûts, flexibilité, délais, risques, et l'approche hybride qui l'emporte souvent.",
        'meta_description_ar': "هل تختار مقاولتك Odoo أم نظاماً مخصصاً لتخطيط الموارد وإدارة العملاء؟ مقارنة التكلفة والمرونة والمدة والمخاطر والحل الهجين.",
        'excerpt_en': "Off-the-shelf systems like Odoo cover standard processes such as accounting, invoicing, stock and sales quickly. Custom software wins when your processes are your competitive advantage. Most SMEs get the best result from a hybrid: a standard core plus custom apps around it.",
        'excerpt_fr': "Odoo couvre rapidement les processus standards : comptabilité, facturation, stock, ventes. Le sur mesure l'emporte quand vos processus font votre avantage concurrentiel. La plupart des PME gagnent avec une approche hybride.",
        'excerpt_ar': "تغطي الأنظمة الجاهزة مثل Odoo العمليات المعيارية كالمحاسبة والفوترة والمخزون بسرعة، بينما يتفوق النظام المخصص عندما تكون عملياتك هي ميزتك التنافسية. والحل الأفضل غالباً هو المزج بينهما.",
        'body_en': '''<h2>The real question</h2>
<p>The question is not "Odoo or custom?" but "<strong>which of our processes are standard, and which make us different?</strong>" Accounting, payroll and basic invoicing are similar in most companies. How you quote complex projects, manage export documentation or coordinate field teams may be unique, and that is where generic software creates friction.</p>

<h2>Comparison</h2>
<table>
<thead><tr><th>Criteria</th><th>Odoo (or similar ERP)</th><th>Custom ERP / CRM</th></tr></thead>
<tbody>
<tr><td>Time to first use</td><td>Weeks for standard modules</td><td>Months for a full system</td></tr>
<tr><td>Fit to your processes</td><td>You adapt to the software</td><td>Software adapts to you</td></tr>
<tr><td>Upfront cost</td><td>Licences + implementation</td><td>Development</td></tr>
<tr><td>Recurring cost</td><td>Per-user subscription + partner support</td><td>Hosting + maintenance</td></tr>
<tr><td>Upgrades</td><td>Major version upgrades can be heavy if heavily customised</td><td>Under your control</td></tr>
<tr><td>Local compliance</td><td>Depends on available localisation modules</td><td>Built to your requirements</td></tr>
</tbody>
</table>

<h2>When Odoo is the right choice</h2>
<ul>
<li>Your processes are fairly standard (trading, distribution, services).</li>
<li>You need accounting, invoicing, stock and CRM integrated quickly.</li>
<li>You accept adapting some habits to the software's logic.</li>
<li>You work with an experienced implementation partner and limit customisation.</li>
</ul>

<h2>When custom software is the right choice</h2>
<ul>
<li>Your workflow is your competitive advantage: complex quotes, specific production steps, regulated documentation.</li>
<li>You have many users, so per-user licences become very expensive.</li>
<li>You need a customer- or partner-facing portal deeply tied to operations.</li>
<li>Heavy customisation of a standard ERP would be needed anyway.</li>
</ul>
<p>An example from our work: a <a href="/en/projects/">customs and logistics SaaS</a> built around specific declaration workflows that standard tools did not handle well.</p>

<h2>The hybrid approach</h2>
<p>Often the best answer is both: a standard ERP for accounting and stock, plus custom applications (field app, client portal, quoting engine, dashboards) connected through APIs. You get compliance and stability where it matters and differentiation where it pays. This requires a clear integration design; our <a href="/en/services/api-microservices/">API and microservices service</a> is built for this.</p>

<h2>Hidden costs to anticipate</h2>
<ul>
<li>Data migration from Excel or old systems: cleaning always takes longer than expected.</li>
<li>Training and change management: the best software fails if teams do not adopt it.</li>
<li>Customisations that complicate future upgrades.</li>
<li>Integration with e-commerce, banking and the coming <a href="/en/blog/morocco-e-invoicing-2026-business-guide/">e-invoicing system</a>.</li>
</ul>

<h2>A decision process in five steps</h2>
<ol>
<li>Map your top ten processes and mark each standard or differentiating.</li>
<li>Run demos of a standard ERP on your real scenarios, not the vendor's.</li>
<li>Estimate five-year total cost for each option, including users and upgrades.</li>
<li>Identify integration points and data flows.</li>
<li>Start with the highest-pain process and deliver value in the first three months.</li>
</ol>

<h2>Frequently asked questions</h2>
<h3>Is Odoo free?</h3>
<p>Odoo has a free community edition and a paid enterprise edition with additional modules and support. Implementation work is a separate cost in both cases.</p>
<h3>Can a custom CRM grow with us?</h3>
<p>Yes, if it is built on a mainstream framework, documented, and owned by you.</p>

<p>Need help deciding? Our <a href="/en/services/technical-consulting/">technical consulting team</a> runs process audits, or <a href="/en/booking/">book a free call</a>.</p>''',
        'body_fr': '''<h2>La vraie question</h2>
<p>Ce n'est pas « Odoo ou sur mesure ? » mais « <strong>quels processus sont standards, et lesquels nous différencient ?</strong> ». La comptabilité et la facturation se ressemblent partout ; votre façon de chiffrer, de produire ou de gérer l'export peut être unique.</p>

<h2>Odoo convient si</h2>
<ul>
<li>Vos processus sont plutôt standards (négoce, distribution, services).</li>
<li>Vous voulez comptabilité, stock et CRM intégrés rapidement.</li>
<li>Vous limitez les personnalisations avec un intégrateur expérimenté.</li>
</ul>

<h2>Le sur mesure convient si</h2>
<ul>
<li>Vos processus sont votre avantage concurrentiel.</li>
<li>Le nombre d'utilisateurs rend les licences très coûteuses.</li>
<li>Vous avez besoin d'un portail client ou partenaire lié aux opérations.</li>
</ul>

<h2>L'approche hybride</h2>
<p>Un ERP standard pour la comptabilité et le stock, et des applications sur mesure (application terrain, portail client, moteur de devis) reliées par API. Voir notre <a href="/fr/services/api-microservices/">service API</a>.</p>

<h2>Coûts cachés</h2>
<p>Migration des données, formation, personnalisations qui compliquent les mises à jour, intégration à la <a href="/fr/blog/morocco-e-invoicing-2026-business-guide/">facturation électronique</a>.</p>

<p>Besoin d'aide pour décider ? <a href="/fr/booking/">Réservez un appel gratuit</a>.</p>''',
        'body_ar': '''<h2>السؤال الحقيقي</h2>
<p>السؤال ليس «Odoo أم نظام مخصص؟» بل «<strong>أي عملياتنا معيارية وأيها تميزنا؟</strong>». المحاسبة والفوترة متشابهة في معظم الشركات، أما طريقة التسعير أو الإنتاج أو التصدير فقد تكون فريدة.</p>

<h2>متى يناسبك Odoo؟</h2>
<ul>
<li>عندما تكون عملياتك معيارية نسبياً.</li>
<li>عندما تحتاج المحاسبة والمخزون وإدارة العملاء بسرعة.</li>
</ul>

<h2>متى يناسبك النظام المخصص؟</h2>
<ul>
<li>عندما تكون عملياتك ميزتك التنافسية.</li>
<li>عندما يجعل عدد المستخدمين التراخيص مكلفة جداً.</li>
<li>عندما تحتاج بوابة للعملاء أو الشركاء مرتبطة بالعمليات.</li>
</ul>

<h2>الحل الهجين</h2>
<p>نظام ERP معياري للمحاسبة والمخزون، مع تطبيقات مخصصة مرتبطة عبر API. اطلع على <a href="/ar/services/api-microservices/">خدمة الربط البرمجي</a>، ولا تنس الاستعداد لـ<a href="/ar/blog/morocco-e-invoicing-2026-business-guide/">الفوترة الإلكترونية</a>.</p>

<p><a href="/ar/booking/">احجز مكالمة مجانية</a> لمساعدتك على القرار.</p>''',
    },

    # ── 19. Accessibility: WCAG 2.2 and the EAA ──
    {
        'slug': 'web-accessibility-wcag-european-accessibility-act-guide',
        'category_slug': 'design',
        'published': '2026-10-31',
        'is_featured': False,
        'tags': 'Web Accessibility, WCAG 2.2, European Accessibility Act, Inclusive Design, UX',
        'title_en': "Web Accessibility in Practice: WCAG 2.2 and the European Accessibility Act Explained",
        'title_fr': "Accessibilité web en pratique : WCAG 2.2 et l'European Accessibility Act expliqués",
        'title_ar': "إتاحة المواقع عملياً: شرح معايير WCAG 2.2 وقانون الإتاحة الأوروبي",
        'meta_title_en': "Web Accessibility: WCAG 2.2 and the EAA",
        'meta_title_fr': "Accessibilité web : WCAG 2.2 et EAA",
        'meta_title_ar': "إتاحة المواقع: WCAG 2.2 والقانون الأوروبي",
        'meta_description_en': "A practical guide to web accessibility: what WCAG 2.2 requires, who the European Accessibility Act affects, quick wins and how to test your website.",
        'meta_description_fr': "Guide pratique de l'accessibilité web : exigences WCAG 2.2, entreprises concernées par l'European Accessibility Act, gains rapides et méthodes de test.",
        'meta_description_ar': "دليل عملي لإتاحة المواقع الإلكترونية: متطلبات WCAG 2.2، ومن يشمله قانون الإتاحة الأوروبي، وتحسينات سريعة وطرق اختبار موقعك.",
        'excerpt_en': "Accessible websites work for people with visual, motor, hearing and cognitive disabilities, and usually work better for everyone. Since June 2025 the European Accessibility Act makes accessibility a legal requirement for many digital services sold in the EU, including e-commerce.",
        'excerpt_fr': "Un site accessible fonctionne pour les personnes en situation de handicap, et souvent mieux pour tous. Depuis juin 2025, l'European Accessibility Act rend l'accessibilité obligatoire pour de nombreux services numériques vendus dans l'UE.",
        'excerpt_ar': "الموقع المتاح يعمل للأشخاص ذوي الإعاقة، وغالباً يعمل بشكل أفضل للجميع. ومنذ يونيو 2025 أصبح قانون الإتاحة الأوروبي يفرض ذلك على كثير من الخدمات الرقمية المقدمة في الاتحاد الأوروبي.",
        'body_en': '''<p><em>General information, not legal advice. Whether a specific law applies to your business depends on your products, customers and size.</em></p>

<h2>What web accessibility means</h2>
<p>An accessible website can be used by people who are blind or have low vision, who navigate with a keyboard or switch device, who are deaf or hard of hearing, or who have cognitive or attention difficulties. It also helps older users, people on small screens in bright sunlight and anyone with a temporary injury.</p>

<h2>WCAG 2.2 in brief</h2>
<p>The Web Content Accessibility Guidelines (WCAG), published by the W3C, are the reference standard. Version 2.2 was published in October 2023 and adds criteria focused on mobile and cognitive accessibility. Most laws and procurement rules target <strong>level AA</strong>. WCAG is organised around four principles:</p>
<ul>
<li><strong>Perceivable:</strong> text alternatives for images, captions, sufficient contrast.</li>
<li><strong>Operable:</strong> everything usable by keyboard, visible focus, enough time, no seizure-inducing flashes.</li>
<li><strong>Understandable:</strong> readable text, predictable navigation, helpful form errors.</li>
<li><strong>Robust:</strong> clean code that assistive technologies can interpret.</li>
</ul>
<p>Notable additions in 2.2 include a minimum target size for interactive elements, focus that must not be hidden by sticky headers, alternatives to dragging gestures, not asking users to re-enter information they already provided, and accessible authentication that does not rely on memory puzzles.</p>

<h2>The European Accessibility Act (EAA)</h2>
<p>The EAA (Directive (EU) 2019/882) has applied since <strong>28 June 2025</strong>. It covers a list of products and services, including <strong>e-commerce</strong>, consumer banking, e-books, electronic communications and parts of passenger transport services such as online ticketing. Micro-enterprises providing services (fewer than 10 employees and annual turnover or balance sheet under €2 million) are exempt from the service requirements.</p>
<p>Why it matters outside the EU: if your business sells covered services to consumers in EU countries, as many Moroccan e-commerce, tourism and service companies do, it can be concerned. Requirements are enforced by each member state, so check the rules in your target markets.</p>

<h2>Ten quick wins</h2>
<ol>
<li>Give every meaningful image a descriptive <code>alt</code> text; use empty alt for decorative ones.</li>
<li>Ensure text contrast of at least 4.5:1 (3:1 for large text).</li>
<li>Use real headings (H1–H3) in logical order.</li>
<li>Make every interactive element reachable and usable by keyboard, with a visible focus style.</li>
<li>Label every form field properly and explain errors in text, not only with colour.</li>
<li>Use buttons for actions and links for navigation.</li>
<li>Add captions to videos and transcripts to audio.</li>
<li>Set the page language (<code>lang</code>) and direction for Arabic (<code>dir="rtl"</code>).</li>
<li>Make touch targets large enough and well spaced.</li>
<li>Provide a "skip to main content" link.</li>
</ol>

<h2>How to test</h2>
<ul>
<li><strong>Automated tools</strong> (Lighthouse, axe) catch a part of the issues quickly.</li>
<li><strong>Keyboard test:</strong> put the mouse away and try to complete your main journey.</li>
<li><strong>Screen reader test</strong> with NVDA, VoiceOver or TalkBack on key pages.</li>
<li><strong>Zoom to 200%</strong> and check nothing breaks.</li>
<li><strong>Test with real users</strong> with disabilities for critical flows.</li>
</ul>

<h2>Accessibility and SEO</h2>
<p>Many accessibility practices, such as meaningful headings, alt texts, descriptive links, fast and clean HTML, also help search engines and <a href="/en/blog/generative-engine-optimization-geo-ai-search-guide/">AI assistants</a> understand your pages. Accessibility work rarely goes to waste.</p>

<h2>Frequently asked questions</h2>
<h3>Do accessibility overlay widgets make a site compliant?</h3>
<p>Generally no. Overlays cannot fix underlying code problems and can interfere with assistive technologies. Fix the source.</p>
<h3>Is it expensive?</h3>
<p>Building accessibility in from the design stage costs little. Retrofitting an old site costs more, so start with the most-used journeys.</p>

<p>Want an accessibility review or an accessible redesign? See our <a href="/en/services/uiux-design-systems/">UI/UX and design systems service</a> or <a href="/en/contact/">contact us</a>.</p>''',
        'body_fr': '''<p><em>Information générale, pas un conseil juridique.</em></p>

<h2>Ce qu'est l'accessibilité web</h2>
<p>Un site accessible est utilisable par les personnes aveugles ou malvoyantes, naviguant au clavier, sourdes ou ayant des difficultés cognitives. Il profite aussi aux seniors et aux utilisateurs mobiles.</p>

<h2>WCAG 2.2</h2>
<p>Publiées par le W3C en octobre 2023, les WCAG 2.2 visent généralement le <strong>niveau AA</strong> et reposent sur quatre principes : perceptible, utilisable, compréhensible, robuste. Nouveautés : taille minimale des cibles, focus non masqué, alternatives au glisser-déposer, authentification accessible.</p>

<h2>L'European Accessibility Act</h2>
<p>La directive (UE) 2019/882 s'applique depuis le <strong>28 juin 2025</strong> à plusieurs produits et services, dont le <strong>e-commerce</strong>, la banque et la billetterie. Les micro-entreprises de services (moins de 10 salariés et moins de 2 M€) sont exemptées. Une entreprise marocaine vendant ces services à des consommateurs européens peut être concernée.</p>

<h2>Dix gains rapides</h2>
<ol>
<li>Textes alternatifs pertinents.</li>
<li>Contraste suffisant (4,5:1).</li>
<li>Titres hiérarchisés.</li>
<li>Navigation complète au clavier avec focus visible.</li>
<li>Champs de formulaire étiquetés et erreurs explicites.</li>
<li>Boutons pour les actions, liens pour la navigation.</li>
<li>Sous-titres des vidéos.</li>
<li>Attributs <code>lang</code> et <code>dir="rtl"</code> pour l'arabe.</li>
<li>Cibles tactiles suffisamment grandes.</li>
<li>Lien d'évitement vers le contenu principal.</li>
</ol>

<p>L'accessibilité aide aussi le SEO et la <a href="/fr/blog/generative-engine-optimization-geo-ai-search-guide/">visibilité dans l'IA</a>. Découvrez notre <a href="/fr/services/uiux-design-systems/">service UI/UX</a>.</p>''',
        'body_ar': '''<p><em>معلومات عامة وليست استشارة قانونية.</em></p>

<h2>ما معنى إتاحة المواقع؟</h2>
<p>الموقع المتاح يمكن استخدامه من طرف المكفوفين وضعاف البصر ومن يتنقل بلوحة المفاتيح والصم ومن لديهم صعوبات إدراكية، وهو مفيد أيضاً لكبار السن ومستخدمي الهاتف.</p>

<h2>معايير WCAG 2.2</h2>
<p>نشرتها W3C في أكتوبر 2023، وتستهدف القوانين عادة <strong>المستوى AA</strong>. تقوم على أربعة مبادئ: قابلية الإدراك، قابلية التشغيل، قابلية الفهم، والمتانة.</p>

<h2>قانون الإتاحة الأوروبي</h2>
<p>يطبق التوجيه الأوروبي 2019/882 منذ <strong>28 يونيو 2025</strong> على خدمات منها <strong>التجارة الإلكترونية</strong> والخدمات البنكية وحجز التذاكر، مع استثناء المقاولات الصغيرة جداً. الشركات المغربية التي تبيع هذه الخدمات لمستهلكين أوروبيين قد تكون معنية.</p>

<h2>تحسينات سريعة</h2>
<ul>
<li>نص بديل وصفي للصور.</li>
<li>تباين كافٍ للألوان.</li>
<li>عناوين مرتبة منطقياً.</li>
<li>تصفح كامل بلوحة المفاتيح.</li>
<li>تسميات واضحة لحقول النماذج.</li>
<li>تحديد لغة الصفحة واتجاهها للعربية.</li>
</ul>

<p>الإتاحة تساعد أيضاً السيو و<a href="/ar/blog/generative-engine-optimization-geo-ai-search-guide/">الظهور في الذكاء الاصطناعي</a>. اطلع على <a href="/ar/services/uiux-design-systems/">خدمة تصميم الواجهات</a>.</p>''',
    },

    # ── 20. World Cup 2030 digital readiness ──
    {
        'slug': 'world-cup-2030-morocco-digital-readiness-businesses',
        'category_slug': 'business-strategy',
        'published': '2026-10-28',
        'is_featured': True,
        'tags': 'World Cup 2030, Morocco, Tourism, Hospitality, Booking Website, Digital Transformation',
        'title_en': "World Cup 2030: How Moroccan Businesses Can Get Digitally Ready for Millions of Visitors",
        'title_fr': "Coupe du monde 2030 : comment les entreprises marocaines peuvent se préparer au numérique",
        'title_ar': "كأس العالم 2030: كيف تستعد المقاولات المغربية رقمياً لاستقبال ملايين الزوار",
        'meta_title_en': "World Cup 2030: Digital Readiness in Morocco",
        'meta_title_fr': "Mondial 2030 : préparer son entreprise",
        'meta_title_ar': "كأس العالم 2030: الاستعداد الرقمي في المغرب",
        'meta_description_en': "How hotels, restaurants, transport and retail businesses in Morocco can prepare their websites, bookings, payments and languages for the 2030 World Cup.",
        'meta_description_fr': "Comment hôtels, restaurants, transport et commerces au Maroc peuvent préparer site, réservations, paiements et langues pour la Coupe du monde 2030.",
        'meta_description_ar': "كيف تجهز الفنادق والمطاعم وشركات النقل والمتاجر في المغرب مواقعها وأنظمة الحجز والدفع واللغات لاستقبال زوار كأس العالم 2030.",
        'excerpt_en': "Morocco will co-host the 2030 FIFA World Cup with Spain and Portugal. For hotels, restaurants, tour operators, transport companies and retailers, the opportunity will be won or lost online: in search results, maps, booking flows and payment pages. Preparation starts years before kick-off.",
        'excerpt_fr': "Le Maroc co-organisera la Coupe du monde 2030 avec l'Espagne et le Portugal. Pour l'hôtellerie, la restauration, le transport et le commerce, l'opportunité se jouera en ligne : recherche, cartes, réservation et paiement.",
        'excerpt_ar': "سيستضيف المغرب كأس العالم 2030 بشراكة مع إسبانيا والبرتغال. بالنسبة للفنادق والمطاعم والنقل والتجارة، ستُكسب الفرصة أو تضيع عبر الإنترنت: في نتائج البحث والخرائط والحجز والدفع.",
        'body_en': '''<h2>A once-in-a-generation opportunity</h2>
<p>Morocco is co-hosting the <strong>2030 FIFA World Cup</strong> alongside Spain and Portugal, after hosting the Africa Cup of Nations in 2025–2026. Major events bring visitors who discover, compare and book almost entirely on their phones, often in English, Spanish, French or Arabic. The businesses that capture this demand will be the ones that are easy to find, easy to understand and easy to pay online.</p>

<h2>What international visitors will expect</h2>
<ul>
<li><strong>Instant information</strong> in their language: prices, location, opening hours, availability.</li>
<li><strong>Online booking and payment</strong> with international cards and wallets, plus clear cancellation rules.</li>
<li><strong>Accurate maps listings</strong> with recent photos and reviews.</li>
<li><strong>Fast mobile pages</strong> that work on roaming connections.</li>
<li><strong>Messaging support</strong>, often WhatsApp, with quick answers.</li>
</ul>

<h2>A readiness plan by sector</h2>
<h3>Hotels, riads and guesthouses</h3>
<p>Reduce dependence on commission-based platforms with a direct booking engine on your own website, synced with channel managers. Publish rich room pages in several languages and highlight distance to stadiums, fan zones and train stations.</p>
<h3>Restaurants and cafés</h3>
<p>A fast multilingual menu page, online reservations for groups, and a complete Google Business Profile. See our <a href="/en/blog/local-seo-google-business-profile-morocco/">local SEO guide</a>.</p>
<h3>Transport and tour operators</h3>
<p>Online booking with real-time availability, automated confirmations and reminders by email or <a href="/en/blog/whatsapp-business-api-chatbot-morocco/">WhatsApp</a>, and capacity management for peak days.</p>
<h3>Retail and e-commerce</h3>
<p>Click-and-collect, delivery to hotels, multi-currency pricing and international payments. Our <a href="/en/blog/start-online-store-morocco-payments-delivery-guide/">online store guide</a> covers the foundations.</p>

<h2>The technical checklist</h2>
<ol>
<li><strong>Multilingual website</strong> with proper SEO in at least English, French and Arabic, ideally Spanish: see our <a href="/en/blog/multilingual-website-arabic-french-english-seo/">multilingual guide</a>.</li>
<li><strong>Scalable hosting</strong> that can handle traffic peaks, with a CDN and caching.</li>
<li><strong>Load testing</strong> of booking and payment flows before peak periods.</li>
<li><strong>International payments</strong> and multi-currency display (MAD, EUR, USD).</li>
<li><strong>Security and data protection</strong> for foreign customers, including GDPR considerations for EU visitors.</li>
<li><strong>Accessibility</strong> for visitors with disabilities; read our <a href="/en/blog/web-accessibility-wcag-european-accessibility-act-guide/">accessibility guide</a>.</li>
<li><strong>Monitoring and support plan</strong> during event weeks.</li>
</ol>

<h2>Timeline: why start now</h2>
<p>Search visibility takes months to build, booking systems need testing seasons, and teams need training. Businesses that launch improved websites one or two years before 2030 will have reviews, rankings and refined processes when demand peaks. Those that start in 2030 will compete for attention at the most expensive moment.</p>

<h2>Frequently asked questions</h2>
<h3>Which Moroccan cities will benefit?</h3>
<p>Host cities and their surroundings will see the most direct impact, but tourism flows usually spread to nearby destinations, transport hubs and cultural sites.</p>
<h3>Is a booking platform listing enough?</h3>
<p>Platforms bring visibility but take commissions and own the customer relationship. A strong direct channel complements them.</p>

<p>Preparing your business for 2030? Explore our <a href="/en/services/web-development/">web development</a> and <a href="/en/services/cloud-devops/">cloud services</a>, or <a href="/en/booking/">book a free strategy call</a> with our team in Tangier.</p>''',
        'body_fr': '''<h2>Une opportunité historique</h2>
<p>Le Maroc co-organise la <strong>Coupe du monde 2030</strong> avec l'Espagne et le Portugal, après avoir accueilli la CAN 2025. Les visiteurs découvriront, compareront et réserveront presque tout depuis leur téléphone.</p>

<h2>Ce qu'attendent les visiteurs</h2>
<ul>
<li>Informations instantanées dans leur langue.</li>
<li>Réservation et paiement en ligne par carte internationale.</li>
<li>Fiches Google Maps complètes et à jour.</li>
<li>Pages mobiles rapides.</li>
<li>Support par messagerie, souvent WhatsApp.</li>
</ul>

<h2>Plan par secteur</h2>
<ul>
<li><strong>Hôtels et riads :</strong> moteur de réservation directe synchronisé avec le channel manager.</li>
<li><strong>Restaurants :</strong> menu multilingue, réservation de groupes, <a href="/fr/blog/local-seo-google-business-profile-morocco/">SEO local</a>.</li>
<li><strong>Transport et excursions :</strong> disponibilités en temps réel et confirmations <a href="/fr/blog/whatsapp-business-api-chatbot-morocco/">WhatsApp</a>.</li>
<li><strong>Commerce :</strong> retrait en magasin, livraison à l'hôtel, paiements internationaux.</li>
</ul>

<h2>Checklist technique</h2>
<ol>
<li>Site <a href="/fr/blog/multilingual-website-arabic-french-english-seo/">multilingue</a> bien référencé.</li>
<li>Hébergement évolutif avec CDN.</li>
<li>Tests de charge des parcours de réservation.</li>
<li>Paiements multi-devises.</li>
<li>Sécurité, RGPD et accessibilité.</li>
</ol>

<p>La visibilité se construit en plusieurs mois : commencez maintenant. <a href="/fr/booking/">Réservez un appel stratégique</a> avec notre équipe à Tanger.</p>''',
        'body_ar': '''<h2>فرصة تاريخية</h2>
<p>يستضيف المغرب <strong>كأس العالم 2030</strong> بشراكة مع إسبانيا والبرتغال، بعد تنظيمه كأس أمم إفريقيا 2025. سيكتشف الزوار ويقارنون ويحجزون كل شيء تقريباً من هواتفهم.</p>

<h2>ما يتوقعه الزوار</h2>
<ul>
<li>معلومات فورية بلغتهم.</li>
<li>حجز ودفع عبر الإنترنت بالبطاقات الدولية.</li>
<li>بطاقات محدثة على خرائط Google.</li>
<li>صفحات سريعة على الهاتف ودعم عبر واتساب.</li>
</ul>

<h2>خطة حسب القطاع</h2>
<ul>
<li><strong>الفنادق والرياضات:</strong> محرك حجز مباشر على موقعك.</li>
<li><strong>المطاعم:</strong> قائمة طعام متعددة اللغات و<a href="/ar/blog/local-seo-google-business-profile-morocco/">سيو محلي</a>.</li>
<li><strong>النقل والرحلات:</strong> حجز فوري وتأكيدات عبر <a href="/ar/blog/whatsapp-business-api-chatbot-morocco/">واتساب</a>.</li>
<li><strong>التجارة:</strong> التوصيل إلى الفنادق والدفع الدولي.</li>
</ul>

<h2>القائمة التقنية</h2>
<ol>
<li>موقع <a href="/ar/blog/multilingual-website-arabic-french-english-seo/">متعدد اللغات</a> محسن لمحركات البحث.</li>
<li>استضافة قابلة للتوسع مع CDN.</li>
<li>اختبارات ضغط لمسارات الحجز والدفع.</li>
<li>الأمان وحماية المعطيات والإتاحة.</li>
</ol>

<p>بناء الظهور يحتاج أشهراً، فابدأ الآن. <a href="/ar/booking/">احجز مكالمة استراتيجية مجانية</a> مع فريقنا في طنجة.</p>''',
    },
]
