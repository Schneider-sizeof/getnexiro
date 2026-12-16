"""
getNexiro practical guides — batch 2 (posts 6–10).
Automation, compliance, performance, local SEO and product topics.
"""

GUIDES_PART_2 = [
    # ── 6. WhatsApp Business API chatbot ──
    {
        'slug': 'whatsapp-business-api-chatbot-morocco',
        'category_slug': 'ai-automation',
        'published': '2026-12-01',
        'is_featured': False,
        'tags': 'WhatsApp Business API, Chatbot, Automation, Customer Service, AI',
        'title_en': "WhatsApp Business API for Moroccan Companies: Chatbots, Order Confirmation and Automation",
        'title_fr': "WhatsApp Business API pour les entreprises marocaines : chatbots, confirmation de commandes et automatisation",
        'title_ar': "واجهة WhatsApp Business API للشركات المغربية: روبوتات المحادثة وتأكيد الطلبات والأتمتة",
        'meta_title_en': "WhatsApp Business API & Chatbots Guide",
        'meta_title_fr': "WhatsApp Business API et chatbots : guide",
        'meta_title_ar': "دليل WhatsApp Business API وروبوتات المحادثة",
        'meta_description_en': "How Moroccan businesses use the WhatsApp Business API: the app vs the API, costs, AI chatbots, order confirmation flows and rules to avoid getting blocked.",
        'meta_description_fr': "Comment utiliser WhatsApp Business API au Maroc : application vs API, coûts, chatbots IA, confirmation de commandes et règles pour éviter les blocages.",
        'meta_description_ar': "كيف تستخدم الشركات المغربية WhatsApp Business API: الفرق بين التطبيق والواجهة، التكاليف، روبوتات الذكاء الاصطناعي وتأكيد الطلبات.",
        'excerpt_en': "WhatsApp is where Moroccan customers already talk. The Business API lets you automate order confirmations, appointment reminders and first-line support with an AI assistant, connected to your store or CRM. Here is how it works, what it costs and how to do it without spamming.",
        'excerpt_fr': "WhatsApp est déjà le canal préféré des clients marocains. L'API Business permet d'automatiser confirmations de commande, rappels de rendez-vous et support avec un assistant IA relié à votre boutique ou CRM.",
        'excerpt_ar': "واتساب هو المكان الذي يتواصل فيه الزبائن المغاربة أصلاً. تتيح واجهة WhatsApp Business API أتمتة تأكيد الطلبات وتذكير المواعيد والدعم الأولي بمساعد ذكي مرتبط بمتجرك أو نظام CRM.",
        'body_en': '''<h2>Why WhatsApp, and why now</h2>
<p>In Morocco, WhatsApp is often the first channel customers use to ask a price, confirm an order or follow a delivery. Many businesses handle this manually from a single phone, which does not scale: messages get lost, response times grow and nobody can measure anything. The <strong>WhatsApp Business Platform (API)</strong> solves this by connecting WhatsApp to your systems.</p>

<h2>WhatsApp Business app vs the API</h2>
<table>
<thead><tr><th></th><th>Business app</th><th>Business Platform (API)</th></tr></thead>
<tbody>
<tr><td>Users</td><td>One phone, a few linked devices</td><td>Whole team, shared inbox</td></tr>
<tr><td>Automation</td><td>Greeting and away messages</td><td>Full chatbots, AI, workflows</td></tr>
<tr><td>Integrations</td><td>None</td><td>Store, CRM, ERP, delivery APIs</td></tr>
<tr><td>Cost</td><td>Free</td><td>Per-message pricing set by Meta + provider fees</td></tr>
</tbody>
</table>
<p>Meta's pricing depends on the message category (marketing, utility, authentication, service) and the customer's country, and it changes over time, so check the current rates on Meta's official pricing page before budgeting.</p>

<h2>Five high-ROI use cases</h2>
<ol>
<li><strong>Cash-on-delivery order confirmation.</strong> Right after checkout, the customer receives a message with order details and two buttons: confirm or cancel. Confirmed orders go to shipping automatically. This is one of the most effective ways to reduce refused parcels; read our <a href="/en/blog/start-online-store-morocco-payments-delivery-guide/">online store guide</a>.</li>
<li><strong>Delivery tracking updates</strong> pulled from your delivery partner's API.</li>
<li><strong>Appointment reminders</strong> for clinics, salons, training centres and garages, with reschedule buttons.</li>
<li><strong>AI first-line support</strong> that answers questions about prices, opening hours and policies from your own documents, and hands over to a human when needed.</li>
<li><strong>Lead qualification</strong> for B2B: ask three or four questions, then book a call in your calendar.</li>
</ol>

<h2>Adding AI safely</h2>
<p>A modern assistant can answer in Darija, French, Arabic and English. To keep it reliable:</p>
<ul>
<li>Ground answers in your own knowledge base (see our <a href="/en/blog/rag-ai-assistant-company-documents-guide/">RAG guide</a>) instead of letting the model improvise.</li>
<li>Never let the bot grant refunds, discounts or make commitments on its own.</li>
<li>Always offer a clear "talk to a human" option.</li>
<li>Log conversations and review a sample every week.</li>
</ul>

<h2>Rules to avoid getting blocked</h2>
<ul>
<li>Only message customers who opted in.</li>
<li>Business-initiated messages must use approved templates.</li>
<li>Keep marketing messages relevant and infrequent; blocks and reports lower your quality rating.</li>
<li>Respect personal data rules under <a href="/en/blog/morocco-law-09-08-cndp-website-compliance/">law 09-08</a>.</li>
</ul>

<h2>How a typical integration is built</h2>
<p>You need a verified Meta business account, a phone number dedicated to the API, and either a Business Solution Provider or direct access to the Cloud API. Your developer then connects webhooks to your store or CRM so events (new order, shipment, appointment) trigger messages, and incoming replies update your system. For a store with COD, a first version usually takes two to four weeks.</p>

<h2>Frequently asked questions</h2>
<h3>Can I keep my current WhatsApp number?</h3>
<p>Often yes, but it must be migrated from the app to the API. Plan it carefully to avoid losing access.</p>
<h3>Is a chatbot annoying for customers?</h3>
<p>A bad one is. A good one answers instantly, stays short and escalates to a human quickly.</p>

<p>Want to automate WhatsApp for your business? See our <a href="/en/services/api-microservices/">API and integration service</a> or <a href="/en/contact/">contact us</a>.</p>''',
        'body_fr': '''<h2>Pourquoi WhatsApp</h2>
<p>Au Maroc, WhatsApp est souvent le premier canal pour demander un prix ou confirmer une commande. Géré à la main depuis un seul téléphone, il ne passe pas à l'échelle. La <strong>WhatsApp Business Platform (API)</strong> le relie à vos systèmes.</p>

<h2>Application vs API</h2>
<p>L'application est gratuite mais limitée à un téléphone et à des messages automatiques simples. L'API permet une boîte de réception partagée, des chatbots, l'IA et des intégrations avec votre boutique ou CRM, avec une tarification par message fixée par Meta (vérifiez les tarifs officiels en vigueur).</p>

<h2>Cinq usages rentables</h2>
<ol>
<li><strong>Confirmation des commandes COD</strong> avec boutons « confirmer » ou « annuler ».</li>
<li><strong>Suivi de livraison</strong> automatique.</li>
<li><strong>Rappels de rendez-vous</strong> pour cliniques, salons et centres de formation.</li>
<li><strong>Support IA de premier niveau</strong> basé sur vos documents (<a href="/fr/blog/rag-ai-assistant-company-documents-guide/">guide RAG</a>).</li>
<li><strong>Qualification de prospects B2B</strong> et prise de rendez-vous.</li>
</ol>

<h2>Règles à respecter</h2>
<ul>
<li>N'écrire qu'aux clients ayant donné leur accord.</li>
<li>Utiliser des modèles approuvés pour les messages initiés par l'entreprise.</li>
<li>Ne jamais laisser le bot accorder seul un remboursement.</li>
<li>Respecter la <a href="/fr/blog/morocco-law-09-08-cndp-website-compliance/">loi 09-08</a>.</li>
</ul>

<p>Une première intégration pour une boutique avec COD prend généralement deux à quatre semaines. Découvrez notre <a href="/fr/services/api-microservices/">service API et intégrations</a>.</p>''',
        'body_ar': '''<h2>لماذا واتساب؟</h2>
<p>في المغرب، يعد واتساب غالباً القناة الأولى للسؤال عن الأسعار وتأكيد الطلبات. إدارته يدوياً من هاتف واحد لا تواكب النمو، أما <strong>WhatsApp Business API</strong> فتربطه بأنظمتك.</p>

<h2>خمسة استخدامات مربحة</h2>
<ol>
<li><strong>تأكيد طلبات الدفع عند الاستلام</strong> بزرين: تأكيد أو إلغاء.</li>
<li><strong>تحديثات تتبع التوصيل</strong> بشكل آلي.</li>
<li><strong>تذكير المواعيد</strong> للعيادات ومراكز التكوين.</li>
<li><strong>دعم أولي بالذكاء الاصطناعي</strong> يعتمد على وثائقك (<a href="/ar/blog/rag-ai-assistant-company-documents-guide/">دليل RAG</a>).</li>
<li><strong>تأهيل العملاء المحتملين</strong> وحجز المكالمات.</li>
</ol>

<h2>قواعد مهمة</h2>
<ul>
<li>راسل فقط العملاء الذين وافقوا على ذلك.</li>
<li>استخدم قوالب رسائل معتمدة.</li>
<li>لا تسمح للروبوت بمنح استرداد مالي بمفرده.</li>
<li>احترم <a href="/ar/blog/morocco-law-09-08-cndp-website-compliance/">القانون 09-08</a> لحماية المعطيات الشخصية.</li>
</ul>

<p>اطلع على <a href="/ar/services/api-microservices/">خدمة الربط البرمجي API</a> أو <a href="/ar/contact/">تواصل معنا</a>.</p>''',
    },

    # ── 7. Morocco e-invoicing ──
    {
        'slug': 'morocco-e-invoicing-2026-business-guide',
        'category_slug': 'business-strategy',
        'published': '2026-11-28',
        'is_featured': True,
        'tags': 'E-Invoicing, Morocco, DGI, Electronic Invoice, Compliance, ERP',
        'title_en': "Electronic Invoicing in Morocco: What Businesses Need to Prepare Now",
        'title_fr': "Facturation électronique au Maroc : ce que les entreprises doivent préparer dès maintenant",
        'title_ar': "الفوترة الإلكترونية في المغرب: ما يجب على الشركات الاستعداد له الآن",
        'meta_title_en': "E-Invoicing in Morocco: How to Prepare",
        'meta_title_fr': "Facture électronique au Maroc : se préparer",
        'meta_title_ar': "الفوترة الإلكترونية في المغرب: كيف تستعد",
        'meta_description_en': "Morocco's DGI is rolling out mandatory electronic invoicing. What is known so far, who is concerned, and a practical checklist to get your systems ready.",
        'meta_description_fr': "La DGI déploie la facturation électronique obligatoire au Maroc. Ce que l'on sait, qui est concerné et une checklist pratique pour préparer vos outils.",
        'meta_description_ar': "تعمل المديرية العامة للضرائب على إلزامية الفوترة الإلكترونية في المغرب. ما نعرفه حتى الآن ومن المعني وقائمة عملية لتجهيز أنظمتك.",
        'excerpt_en': "Morocco's tax administration (DGI) has announced a phased move to mandatory electronic invoicing with real-time validation. Final dates and technical specifications are still being published, but the preparation work on your data, software and processes can start today.",
        'excerpt_fr': "La DGI a annoncé un passage progressif à la facturation électronique obligatoire avec validation en temps réel. Les dates et spécifications finales se précisent, mais la préparation de vos données et logiciels peut commencer.",
        'excerpt_ar': "أعلنت المديرية العامة للضرائب عن انتقال تدريجي نحو الفوترة الإلكترونية الإلزامية مع التحقق الفوري. التواريخ والمواصفات النهائية ما زالت قيد النشر، لكن الاستعداد يمكن أن يبدأ اليوم.",
        'body_en': '''<p><em>Important: this article is a general technical overview written in December 2026, not legal or tax advice. Rules and dates are set by the Direction Générale des Impôts (DGI); always check official DGI publications and your accountant for the current requirements.</em></p>

<h2>What has been announced</h2>
<p>Morocco is following many countries in moving from paper and PDF invoices to <strong>structured electronic invoices</strong> validated by the tax administration. Public statements by the DGI in 2026 describe:</p>
<ul>
<li>A <strong>phased rollout</strong>, starting with larger companies and extending to SMEs later.</li>
<li>A <strong>central role for the DGI</strong>, with invoices validated in near real time.</li>
<li>A <strong>structured data format</strong> (industry reports mention UBL, an international XML standard) rather than free-form PDFs.</li>
<li>A later role for <strong>certified service providers</strong> that connect business software to the DGI platform.</li>
</ul>
<p>Exact timelines, thresholds and technical specifications depend on the implementing texts. Treat any precise date you read online, including here, as something to verify.</p>

<h2>Why it matters for your business</h2>
<p>An electronic invoice is not a PDF sent by email. It is a data file with mandatory fields, validated before or as it is issued. If your invoices are produced in Word or Excel, or your software cannot export structured data, you will need to change tools or processes. Companies that prepare early avoid a rushed, expensive migration.</p>

<h2>A preparation checklist</h2>
<ol>
<li><strong>Inventory your invoicing sources.</strong> ERP, accounting software, e-commerce store, point of sale, manual invoices. Many businesses discover three or four.</li>
<li><strong>Clean your master data.</strong> Customer legal names, ICE numbers, addresses, tax rates and product codes must be correct and consistent.</li>
<li><strong>Ask your software vendors</strong> about their e-invoicing roadmap and DGI compatibility. Get the answer in writing.</li>
<li><strong>Map your invoice workflow:</strong> who creates, approves, sends and archives each invoice, and how credit notes are handled.</li>
<li><strong>Connect your online store.</strong> If you sell online, your store must generate compliant invoices automatically. Our <a href="/en/blog/start-online-store-morocco-payments-delivery-guide/">e-commerce guide</a> covers the business side.</li>
<li><strong>Plan archiving</strong> of invoices and validation receipts for the legal retention period.</li>
<li><strong>Budget for integration</strong> between your systems and the DGI platform or a certified provider.</li>
<li><strong>Train your finance team</strong> and run tests before your mandatory date.</li>
</ol>

<h2>Custom software and e-invoicing</h2>
<p>If you run custom business software (a platform, a SaaS, an ERP module), e-invoicing is mainly an integration project: generating the structured file, calling the validation API, storing the response and handling rejections. With clean data, this is very manageable. We build these integrations for clients through our <a href="/en/services/api-microservices/">API and microservices service</a>. If you are choosing between an off-the-shelf ERP and a custom system, read <a href="/en/blog/odoo-vs-custom-erp-crm-smes/">Odoo vs custom ERP</a>.</p>

<h2>Opportunities, not just obligations</h2>
<ul>
<li>Faster payment cycles once invoices are validated and undisputed.</li>
<li>Less manual data entry and fewer errors.</li>
<li>Better cash-flow visibility through structured data.</li>
<li>A good moment to modernise invoicing and accounting tools.</li>
</ul>

<h2>Frequently asked questions</h2>
<h3>Is a PDF invoice an electronic invoice?</h3>
<p>Under structured e-invoicing systems, generally no: the invoice must be a structured data file validated through the official channel.</p>
<h3>When does it apply to my company?</h3>
<p>It depends on the phasing and thresholds set by the DGI. Check official announcements and ask your accountant.</p>

<p>Need your invoicing software or store connected? <a href="/en/booking/">Book a technical discovery call</a>.</p>''',
        'body_fr': '''<p><em>Important : cet article est une présentation technique générale rédigée en décembre 2026, pas un conseil juridique ou fiscal. Vérifiez toujours les publications officielles de la DGI et consultez votre expert-comptable.</em></p>

<h2>Ce qui a été annoncé</h2>
<ul>
<li>Un <strong>déploiement progressif</strong>, d'abord pour les grandes entreprises puis pour les PME.</li>
<li>Un <strong>rôle central de la DGI</strong> avec validation des factures en temps quasi réel.</li>
<li>Un <strong>format de données structuré</strong> (UBL est cité par les spécialistes) plutôt que des PDF.</li>
<li>Un rôle ultérieur pour des <strong>prestataires certifiés</strong>.</li>
</ul>
<p>Les dates, seuils et spécifications exactes dépendent des textes d'application.</p>

<h2>Checklist de préparation</h2>
<ol>
<li>Recenser toutes vos sources de facturation (ERP, logiciel comptable, boutique en ligne, caisse).</li>
<li>Nettoyer vos données : raisons sociales, numéros ICE, adresses, taux de TVA.</li>
<li>Interroger vos éditeurs de logiciels sur leur feuille de route e-facturation.</li>
<li>Cartographier le circuit de validation et les avoirs.</li>
<li>Connecter votre <a href="/fr/blog/start-online-store-morocco-payments-delivery-guide/">boutique en ligne</a>.</li>
<li>Prévoir l'archivage et le budget d'intégration.</li>
<li>Former l'équipe finance et tester avant l'échéance.</li>
</ol>

<h2>Logiciels sur mesure</h2>
<p>Pour un logiciel métier, l'e-facturation est surtout un projet d'intégration : génération du fichier structuré, appel à l'API de validation, gestion des rejets. Découvrez notre <a href="/fr/services/api-microservices/">service API</a> ou lisez <a href="/fr/blog/odoo-vs-custom-erp-crm-smes/">Odoo vs ERP sur mesure</a>.</p>

<p><a href="/fr/booking/">Réservez un appel technique</a> pour préparer vos systèmes.</p>''',
        'body_ar': '''<p><em>تنبيه: هذا المقال عرض تقني عام كُتب في دجنبر 2026 وليس استشارة قانونية أو ضريبية. تحقق دائماً من المنشورات الرسمية للمديرية العامة للضرائب واستشر محاسبك.</em></p>

<h2>ما تم الإعلان عنه</h2>
<ul>
<li><strong>تطبيق تدريجي</strong> يبدأ بالشركات الكبرى ثم يشمل المقاولات الصغرى والمتوسطة.</li>
<li><strong>دور مركزي للمديرية العامة للضرائب</strong> مع التحقق من الفواتير بشكل شبه فوري.</li>
<li><strong>صيغة بيانات منظمة</strong> بدل ملفات PDF.</li>
</ul>

<h2>قائمة الاستعداد</h2>
<ol>
<li>حصر جميع مصادر الفوترة لديك.</li>
<li>تنقيح البيانات: الأسماء القانونية، رقم التعريف الموحد ICE، العناوين ونسب الضريبة.</li>
<li>سؤال مزودي البرامج عن خططهم للتوافق.</li>
<li>ربط <a href="/ar/blog/start-online-store-morocco-payments-delivery-guide/">متجرك الإلكتروني</a> بنظام الفوترة.</li>
<li>التخطيط للأرشفة وتكوين فريق المالية.</li>
</ol>

<p>تحتاج إلى ربط برامجك؟ اطلع على <a href="/ar/services/api-microservices/">خدمة الربط البرمجي</a> أو <a href="/ar/booking/">احجز مكالمة تقنية</a>.</p>''',
    },

    # ── 8. Core Web Vitals / INP ──
    {
        'slug': 'core-web-vitals-inp-speed-guide',
        'category_slug': 'engineering',
        'published': '2026-11-26',
        'is_featured': False,
        'tags': 'Core Web Vitals, INP, LCP, CLS, Page Speed, Performance, SEO',
        'title_en': "Core Web Vitals in 2027: A Practical Guide to LCP, INP and CLS for Faster Websites",
        'title_fr': "Core Web Vitals en 2027 : guide pratique LCP, INP et CLS pour un site plus rapide",
        'title_ar': "مؤشرات أداء الويب الأساسية في 2027: دليل عملي لـLCP وINP وCLS",
        'meta_title_en': "Core Web Vitals Guide: LCP, INP and CLS",
        'meta_title_fr': "Core Web Vitals : guide LCP, INP et CLS",
        'meta_title_ar': "دليل مؤشرات أداء الويب LCP وINP وCLS",
        'meta_description_en': "Understand and fix Core Web Vitals: what LCP, INP and CLS measure, the thresholds Google uses, how to diagnose problems and the fixes that work.",
        'meta_description_fr': "Comprendre et corriger les Core Web Vitals : ce que mesurent LCP, INP et CLS, les seuils de Google, le diagnostic et les correctifs efficaces.",
        'meta_description_ar': "افهم وأصلح مؤشرات أداء الويب الأساسية: ماذا تقيس LCP وINP وCLS، والعتبات التي يعتمدها Google، وكيف تشخص المشاكل وتعالجها بسرعة.",
        'excerpt_en': "Core Web Vitals measure how fast your main content appears (LCP), how quickly the page reacts to taps and clicks (INP) and how stable the layout is (CLS). Good scores help SEO and, more importantly, conversions. Here is how to measure and fix each one.",
        'excerpt_fr': "Les Core Web Vitals mesurent la vitesse d'affichage (LCP), la réactivité (INP) et la stabilité visuelle (CLS). De bons scores aident le SEO et surtout les conversions. Voici comment mesurer et corriger chacun.",
        'excerpt_ar': "تقيس مؤشرات أداء الويب سرعة ظهور المحتوى الرئيسي LCP، وسرعة استجابة الصفحة للنقرات INP، وثبات التخطيط CLS. النتائج الجيدة تفيد السيو والمبيعات معاً.",
        'body_en': '''<h2>The three metrics</h2>
<table>
<thead><tr><th>Metric</th><th>What it measures</th><th>"Good" threshold</th></tr></thead>
<tbody>
<tr><td><strong>LCP</strong> – Largest Contentful Paint</td><td>When the main content (hero image, headline) is visible</td><td>≤ 2.5 s</td></tr>
<tr><td><strong>INP</strong> – Interaction to Next Paint</td><td>How fast the page visually responds to clicks, taps and key presses</td><td>≤ 200 ms</td></tr>
<tr><td><strong>CLS</strong> – Cumulative Layout Shift</td><td>How much the layout jumps while loading</td><td>≤ 0.1</td></tr>
</tbody>
</table>
<p>Google evaluates these at the 75th percentile of real user visits, on mobile and desktop separately. INP replaced First Input Delay as a Core Web Vital in March 2024 and is the one most sites struggle with.</p>

<h2>How to measure properly</h2>
<ul>
<li><strong>Field data</strong> (real users): Google Search Console's Core Web Vitals report and PageSpeed Insights' "real users" section. This is what counts for search.</li>
<li><strong>Lab data</strong> (simulated): Lighthouse and the Chrome DevTools Performance panel. Use it to debug, not as a final verdict.</li>
<li><strong>Your own monitoring:</strong> the open-source <code>web-vitals</code> JavaScript library can send real-user metrics to your analytics.</li>
</ul>

<h2>Fixing LCP</h2>
<ol>
<li><strong>Serve fast HTML:</strong> server-side caching, a CDN, and a backend that answers in well under a second.</li>
<li><strong>Optimise the hero image:</strong> modern formats (WebP/AVIF), correct dimensions, and <code>fetchpriority="high"</code> on the LCP image. Never lazy-load it.</li>
<li><strong>Remove render-blocking resources:</strong> inline critical CSS, defer non-critical JavaScript, limit web font weights and use <code>font-display: swap</code>.</li>
<li><strong>Be careful with background videos</strong> on mobile; use a poster image and skip autoplay on small screens.</li>
</ol>

<h2>Fixing INP</h2>
<ol>
<li><strong>Break up long tasks.</strong> Any JavaScript task over 50 ms blocks the main thread. Split work and yield to the browser between chunks.</li>
<li><strong>Audit third-party scripts:</strong> chat widgets, tag managers, heatmaps and ad scripts are frequent INP killers. Remove what you do not use; load the rest after interaction.</li>
<li><strong>Give immediate visual feedback</strong> (button state, spinner) before running heavy logic.</li>
<li><strong>Reduce DOM size</strong> and avoid re-rendering large lists on every keystroke.</li>
<li><strong>Debounce input handlers</strong> such as search-as-you-type.</li>
</ol>

<h2>Fixing CLS</h2>
<ul>
<li>Always set <code>width</code> and <code>height</code> (or <code>aspect-ratio</code>) on images, videos and iframes.</li>
<li>Reserve space for banners, cookie bars and ads.</li>
<li>Avoid inserting content above existing content after load.</li>
<li>Preload key fonts to reduce font-swap shifts.</li>
</ul>

<h2>Does speed really affect rankings?</h2>
<p>Core Web Vitals are part of Google's page experience signals, but relevance and content quality matter more. The stronger argument is business: faster pages keep more visitors and convert better, especially on mobile networks. Speed is also a prerequisite for <a href="/en/blog/generative-engine-optimization-geo-ai-search-guide/">AI-search visibility</a>, since crawlers have limited time per page.</p>

<h2>A 30-minute speed audit</h2>
<ol>
<li>Run PageSpeed Insights on your home page, a key landing page and a product page.</li>
<li>Note which metric fails on mobile first.</li>
<li>Check the LCP element and the longest tasks in the diagnostics.</li>
<li>List all third-party scripts and their owner.</li>
<li>Fix the top three issues, deploy, and re-check field data after 28 days.</li>
</ol>

<h2>Frequently asked questions</h2>
<h3>My Lighthouse score is 95 but Search Console says "poor". Why?</h3>
<p>Lighthouse is a lab test on one simulated device; Search Console uses real visitors on real networks and phones.</p>
<h3>Is WordPress slow by default?</h3>
<p>No, but heavy themes and many plugins often make it slow. Good hosting and discipline make a big difference.</p>

<p>Want us to audit and speed up your website? See our <a href="/en/services/web-development/">web development service</a> or <a href="/en/contact/">get in touch</a>.</p>''',
        'body_fr': '''<h2>Les trois indicateurs</h2>
<table>
<thead><tr><th>Indicateur</th><th>Ce qu'il mesure</th><th>Seuil « bon »</th></tr></thead>
<tbody>
<tr><td><strong>LCP</strong></td><td>Affichage du contenu principal</td><td>≤ 2,5 s</td></tr>
<tr><td><strong>INP</strong></td><td>Réactivité aux clics et saisies</td><td>≤ 200 ms</td></tr>
<tr><td><strong>CLS</strong></td><td>Stabilité de la mise en page</td><td>≤ 0,1</td></tr>
</tbody>
</table>
<p>Google les évalue au 75e percentile des visites réelles. L'INP a remplacé le FID en mars 2024.</p>

<h2>Mesurer</h2>
<p>Utilisez les données terrain de la Search Console et de PageSpeed Insights ; Lighthouse sert au diagnostic.</p>

<h2>Corriger</h2>
<ul>
<li><strong>LCP :</strong> cache serveur, CDN, image principale en WebP/AVIF avec <code>fetchpriority="high"</code>, CSS critique en ligne.</li>
<li><strong>INP :</strong> découper les tâches JavaScript longues, alléger les scripts tiers, donner un retour visuel immédiat.</li>
<li><strong>CLS :</strong> dimensions explicites sur les images et iframes, espace réservé aux bannières.</li>
</ul>

<h2>Vitesse et référencement</h2>
<p>Les Core Web Vitals comptent, mais la pertinence du contenu compte davantage. Le vrai gain est commercial : des pages rapides convertissent mieux, et elles facilitent la <a href="/fr/blog/generative-engine-optimization-geo-ai-search-guide/">visibilité dans la recherche IA</a>.</p>

<p>Besoin d'un audit de performance ? Découvrez notre <a href="/fr/services/web-development/">service de développement web</a>.</p>''',
        'body_ar': '''<h2>المؤشرات الثلاثة</h2>
<table>
<thead><tr><th>المؤشر</th><th>ماذا يقيس</th><th>العتبة الجيدة</th></tr></thead>
<tbody>
<tr><td><strong>LCP</strong></td><td>ظهور المحتوى الرئيسي</td><td>2.5 ثانية أو أقل</td></tr>
<tr><td><strong>INP</strong></td><td>سرعة الاستجابة للنقرات</td><td>200 ملي ثانية أو أقل</td></tr>
<tr><td><strong>CLS</strong></td><td>ثبات تخطيط الصفحة</td><td>0.1 أو أقل</td></tr>
</tbody>
</table>

<h2>طرق الإصلاح</h2>
<ul>
<li><strong>LCP:</strong> التخزين المؤقت، شبكة CDN، صور حديثة بصيغة WebP وأولوية تحميل عالية للصورة الرئيسية.</li>
<li><strong>INP:</strong> تقسيم مهام JavaScript الطويلة وتقليل السكربتات الخارجية.</li>
<li><strong>CLS:</strong> تحديد أبعاد الصور والإطارات مسبقاً وحجز مساحة للإعلانات.</li>
</ul>

<p>السرعة تحسن التحويلات وتساعد على <a href="/ar/blog/generative-engine-optimization-geo-ai-search-guide/">الظهور في بحث الذكاء الاصطناعي</a>. اطلع على <a href="/ar/services/web-development/">خدمة تطوير المواقع</a>.</p>''',
    },

    # ── 9. Local SEO / Google Business Profile ──
    {
        'slug': 'local-seo-google-business-profile-morocco',
        'category_slug': 'business-strategy',
        'published': '2026-11-24',
        'is_featured': False,
        'tags': 'Local SEO, Google Business Profile, Google Maps, Morocco, Small Business',
        'title_en': "Local SEO in Morocco: How to Rank on Google Maps with Your Google Business Profile",
        'title_fr': "SEO local au Maroc : apparaître sur Google Maps grâce à votre fiche Google Business Profile",
        'title_ar': "السيو المحلي في المغرب: كيف تتصدر خرائط Google بملفك التجاري",
        'meta_title_en': "Local SEO in Morocco: Rank on Google Maps",
        'meta_title_fr': "SEO local au Maroc : être visible sur Maps",
        'meta_title_ar': "السيو المحلي في المغرب: تصدّر خرائط Google",
        'meta_description_en': "A step-by-step local SEO guide for Moroccan businesses: optimise your Google Business Profile, earn reviews, fix NAP consistency and build local pages.",
        'meta_description_fr': "Guide SEO local pour les entreprises marocaines : optimiser sa fiche Google Business Profile, obtenir des avis, cohérence NAP et pages locales.",
        'meta_description_ar': "دليل خطوة بخطوة للسيو المحلي للشركات المغربية: تحسين الملف التجاري على Google، جمع المراجعات، توحيد البيانات وصفحات المدن.",
        'excerpt_en': "When someone searches “restaurant near me” or “web agency Tangier”, Google shows a map with three businesses before any website. Ranking in that local pack depends on relevance, distance and prominence. This guide shows how to improve the factors you control.",
        'excerpt_fr': "Quand on cherche « agence web Tanger », Google affiche une carte avec trois entreprises avant tout site. Le classement dépend de la pertinence, de la distance et de la notoriété. Voici comment agir sur ce que vous contrôlez.",
        'excerpt_ar': "عندما يبحث شخص عن «وكالة ويب طنجة» يعرض Google خريطة بثلاث شركات قبل أي موقع. الترتيب يعتمد على الصلة والمسافة والشهرة. إليك كيف تحسن العوامل التي تتحكم فيها.",
        'body_en': '''<h2>How local rankings work</h2>
<p>Google says local results are based mainly on three factors: <strong>relevance</strong> (how well your profile matches the search), <strong>distance</strong> (how far you are from the searcher or the location in the query) and <strong>prominence</strong> (how well-known and well-reviewed you are). You cannot move your shop, but you can strongly influence relevance and prominence.</p>

<h2>Step 1: Claim and complete your Google Business Profile</h2>
<ul>
<li><strong>Exact business name</strong> as used on your signage, without stuffing keywords (that can get you suspended).</li>
<li><strong>Primary category:</strong> the most important relevance setting. Choose the most specific one, then add secondary categories.</li>
<li><strong>Address or service area,</strong> phone number, website and opening hours, including holiday hours for Eid and national holidays.</li>
<li><strong>Description</strong> in clear language explaining what you do and for whom.</li>
<li><strong>Services and products</strong> with short descriptions and prices if possible.</li>
<li><strong>Real photos:</strong> storefront, team, work, products. Update them regularly.</li>
</ul>

<h2>Step 2: Reviews, the prominence engine</h2>
<ol>
<li>Ask every satisfied customer, at the right moment, with a direct review link or QR code.</li>
<li>Make it easy: send the link on WhatsApp right after a successful delivery or service.</li>
<li>Reply to every review, positive or negative, politely and specifically.</li>
<li>Never buy reviews or offer rewards for positive ones; it violates Google's policies and destroys trust.</li>
</ol>

<h2>Step 3: NAP consistency</h2>
<p>NAP means Name, Address, Phone. It should be identical on your website, Google profile, Facebook, Instagram, LinkedIn, directories and partner sites. Inconsistent data confuses both Google and <a href="/en/blog/generative-engine-optimization-geo-ai-search-guide/">AI assistants</a>. Add <code>LocalBusiness</code> structured data on your website with the same information.</p>

<h2>Step 4: Local pages on your website</h2>
<p>If you serve several cities, create one genuinely useful page per city, with local details, projects and testimonials from that area. Avoid copy-pasted pages that only swap the city name. See how we structure our <a href="/en/services/web-development/">web development service</a> and its city pages.</p>

<h2>Step 5: Multilingual signals</h2>
<p>Moroccans search in French, Arabic, Darija transliterated in Latin letters, and English. Use the main terms naturally in your profile description and services, and make sure your website has proper <a href="/en/blog/multilingual-website-arabic-french-english-seo/">multilingual SEO</a>.</p>

<h2>Step 6: Keep the profile alive</h2>
<ul>
<li>Publish updates and offers regularly.</li>
<li>Answer questions in the Q&amp;A section.</li>
<li>Track calls, direction requests and website clicks in the performance report.</li>
</ul>

<h2>Common mistakes</h2>
<ul>
<li>Duplicate profiles for the same location.</li>
<li>A virtual office address you do not actually operate from.</li>
<li>Keywords stuffed in the business name.</li>
<li>Wrong opening hours that lead to bad reviews.</li>
</ul>

<h2>Frequently asked questions</h2>
<h3>How long does local SEO take?</h3>
<p>Profile improvements can show results in weeks; building review volume and authority takes months.</p>
<h3>Do I need a website if I have a Google profile?</h3>
<p>Yes. The website is a relevance signal, a conversion tool and an asset you fully control.</p>

<p>Need a fast, local-SEO-ready website? Check our <a href="/en/packages/">packages</a> or <a href="/en/contact/">contact us</a>.</p>''',
        'body_fr': '''<h2>Comment fonctionne le classement local</h2>
<p>Google s'appuie sur trois critères : <strong>pertinence</strong>, <strong>distance</strong> et <strong>notoriété</strong>. Vous ne pouvez pas déplacer votre local, mais vous pouvez agir sur les deux autres.</p>

<h2>1. Compléter sa fiche Google Business Profile</h2>
<ul>
<li>Nom exact de l'entreprise, sans mots-clés ajoutés.</li>
<li>Catégorie principale la plus précise possible.</li>
<li>Adresse, téléphone, site et horaires (y compris jours fériés).</li>
<li>Description claire, services, photos réelles.</li>
</ul>

<h2>2. Les avis clients</h2>
<p>Demandez un avis à chaque client satisfait via un lien direct ou un QR code, répondez à tous les avis, et n'achetez jamais d'avis.</p>

<h2>3. Cohérence NAP</h2>
<p>Nom, adresse et téléphone identiques partout : site, fiche Google, réseaux sociaux, annuaires. Ajoutez les données structurées <code>LocalBusiness</code>. C'est aussi essentiel pour le <a href="/fr/blog/generative-engine-optimization-geo-ai-search-guide/">GEO</a>.</p>

<h2>4. Pages locales et multilingues</h2>
<p>Une page vraiment utile par ville desservie, et un <a href="/fr/blog/multilingual-website-arabic-french-english-seo/">SEO multilingue</a> soigné pour le français, l'arabe et l'anglais.</p>

<h2>Erreurs fréquentes</h2>
<p>Fiches en double, adresse fictive, mots-clés dans le nom, horaires erronés.</p>

<p>Besoin d'un site optimisé pour le SEO local ? Voir nos <a href="/fr/packages/">packs</a>.</p>''',
        'body_ar': '''<h2>كيف يعمل الترتيب المحلي</h2>
<p>يعتمد Google على ثلاثة عوامل: <strong>الصلة</strong> و<strong>المسافة</strong> و<strong>الشهرة</strong>. لا يمكنك تغيير موقع متجرك، لكن يمكنك التأثير بقوة في العاملين الآخرين.</p>

<h2>1. أكمل ملفك التجاري على Google</h2>
<ul>
<li>اسم الشركة الحقيقي دون حشو كلمات مفتاحية.</li>
<li>الفئة الرئيسية الأكثر دقة.</li>
<li>العنوان والهاتف والموقع وساعات العمل بما فيها الأعياد.</li>
<li>صور حقيقية ووصف واضح للخدمات.</li>
</ul>

<h2>2. المراجعات</h2>
<p>اطلب مراجعة من كل عميل راضٍ عبر رابط مباشر في واتساب، ورد على جميع المراجعات، ولا تشترِ مراجعات أبداً.</p>

<h2>3. توحيد البيانات</h2>
<p>الاسم والعنوان والهاتف يجب أن تكون متطابقة في موقعك وملفك ومواقع التواصل والأدلة. وهذا مهم أيضاً لـ<a href="/ar/blog/generative-engine-optimization-geo-ai-search-guide/">الظهور في الذكاء الاصطناعي</a>.</p>

<h2>4. صفحات المدن واللغات</h2>
<p>صفحة مفيدة لكل مدينة تخدمها، و<a href="/ar/blog/multilingual-website-arabic-french-english-seo/">سيو متعدد اللغات</a> للعربية والفرنسية والإنجليزية.</p>

<p>هل تحتاج موقعاً جاهزاً للسيو المحلي؟ اطلع على <a href="/ar/packages/">باقاتنا</a>.</p>''',
    },

    # ── 10. MVP guide ──
    {
        'slug': 'mvp-development-guide-launch-in-10-weeks',
        'category_slug': 'engineering',
        'published': '2026-11-21',
        'is_featured': False,
        'tags': 'MVP, Startup, Product Development, SaaS, Agile, Lean Startup',
        'title_en': "How to Build an MVP in 10 Weeks: A Step-by-Step Guide for Founders",
        'title_fr': "Créer un MVP en 10 semaines : le guide étape par étape pour les fondateurs",
        'title_ar': "كيف تبني منتجاً أولياً MVP في 10 أسابيع: دليل خطوة بخطوة للمؤسسين",
        'meta_title_en': "How to Build an MVP in 10 Weeks",
        'meta_title_fr': "Créer un MVP en 10 semaines : le guide",
        'meta_title_ar': "كيف تبني منتجاً أولياً MVP في 10 أسابيع",
        'meta_description_en': "A week-by-week plan to build a Minimum Viable Product: scoping the core job, choosing the stack, design sprints, launch metrics and mistakes to avoid.",
        'meta_description_fr': "Un plan semaine par semaine pour créer un MVP : définir le besoin clé, choisir la stack, sprints de design, indicateurs de lancement et erreurs à éviter.",
        'meta_description_ar': "خطة أسبوعية لبناء منتج أولي قابل للتجربة: تحديد الحاجة الأساسية، اختيار التقنيات، التصميم، مؤشرات الإطلاق والأخطاء التي يجب تجنبها.",
        'excerpt_en': "An MVP is the smallest product that lets real users complete one valuable job, so you can learn whether to invest more. Most MVPs fail by being too big, not too small. Here is the 10-week plan we use with founders, from scoping to the first paying users.",
        'excerpt_fr': "Un MVP est le plus petit produit qui permet à de vrais utilisateurs d'accomplir une tâche utile. La plupart échouent parce qu'ils sont trop gros. Voici notre plan en 10 semaines.",
        'excerpt_ar': "المنتج الأولي MVP هو أصغر منتج يتيح لمستخدمين حقيقيين إنجاز مهمة مفيدة واحدة لتتعلم هل تستثمر أكثر. معظمها يفشل لأنه كبير جداً. إليك خطتنا في 10 أسابيع.",
        'body_en': '''<h2>What an MVP is, and is not</h2>
<p>A Minimum Viable Product is the smallest version of your product that lets <strong>real users complete one valuable job</strong> and gives you evidence about whether to continue. It is not a demo, not a prototype nobody can use, and not version 1.0 with every feature you imagined.</p>

<h2>The 10-week plan</h2>
<h3>Week 1: Define the core job</h3>
<p>Write one sentence: "<em>[User] can [do job] so that [outcome]</em>." Example: "Small restaurants can receive WhatsApp orders in one dashboard so they stop losing orders at peak time." Every feature must serve this sentence or wait.</p>
<h3>Week 2: Map the flow and cut features</h3>
<p>Draw the shortest path from sign-up to the outcome. List every feature, then mark each one <em>must</em>, <em>later</em> or <em>never</em>. Be brutal: login with email only, one payment method, manual admin work behind the scenes where possible.</p>
<h3>Week 3: Design and prototype</h3>
<p>Create a clickable prototype and test it with five target users. Watching five people struggle reveals most usability issues. Fix the design now; changing Figma is far cheaper than changing code.</p>
<h3>Week 3–4: Choose a boring, proven stack</h3>
<p>Pick technology your team knows and that hires easily: for example Django or Node on the backend, React/Next.js for web, Flutter for mobile, PostgreSQL for data. See our guide on <a href="/en/blog/choose-right-tech-stack-startup-morocco/">choosing a tech stack</a>.</p>
<h3>Weeks 4–8: Build in one-week sprints</h3>
<ul>
<li>Ship a working, deployed increment every week, even if ugly.</li>
<li>Demo it to the founder or stakeholders every Friday.</li>
<li>Set up analytics and error monitoring from the first deploy.</li>
<li>Automate deployment early; manual releases slow everything down.</li>
</ul>
<h3>Week 9: Beta with real users</h3>
<p>Onboard 10–30 users personally. Watch them, talk to them, fix blockers daily.</p>
<h3>Week 10: Launch and measure</h3>
<p>Launch to a wider audience with clear success metrics defined in advance.</p>

<h2>Metrics that matter</h2>
<ul>
<li><strong>Activation:</strong> percentage of sign-ups who complete the core job once.</li>
<li><strong>Retention:</strong> percentage who come back in week 2 and week 4.</li>
<li><strong>Willingness to pay:</strong> pre-orders, paid pilots or signed letters of intent.</li>
<li><strong>Qualitative signal:</strong> would users be disappointed if the product disappeared?</li>
</ul>

<h2>Common MVP mistakes</h2>
<ol>
<li>Building for "everyone" instead of one specific segment.</li>
<li>Spending weeks on admin panels and settings nobody uses yet.</li>
<li>Choosing an exotic stack to impress investors.</li>
<li>No analytics, so no learning.</li>
<li>Waiting for perfection before showing real users.</li>
</ol>

<h2>Budget</h2>
<p>A focused web MVP is often in the 35,000–120,000 MAD range in Morocco, a mobile MVP slightly more. Details in our <a href="/en/blog/mobile-app-development-cost-morocco/">app cost guide</a>.</p>

<h2>Frequently asked questions</h2>
<h3>Should an MVP be a mobile app?</h3>
<p>Only if the core job requires it. A responsive web app or a <a href="/en/blog/pwa-vs-native-app-which-to-build/">PWA</a> is often faster to test.</p>
<h3>Can I build an MVP with no-code tools?</h3>
<p>Yes, for validation. Plan a rebuild if you need complex logic, performance or full data ownership later.</p>

<p>Have an idea to validate? <a href="/en/booking/">Book a free product discovery call</a> or explore our <a href="/en/services/web-development/">web application development service</a>.</p>''',
        'body_fr': '''<h2>Ce qu'est un MVP</h2>
<p>Le Minimum Viable Product est la plus petite version qui permet à de <strong>vrais utilisateurs d'accomplir une tâche utile</strong> et qui vous apporte des preuves pour décider de la suite. Ce n'est ni une démo, ni la version 1.0 complète.</p>

<h2>Le plan en 10 semaines</h2>
<ol>
<li><strong>Semaine 1 :</strong> définir la tâche clé en une phrase.</li>
<li><strong>Semaine 2 :</strong> cartographier le parcours et couper les fonctionnalités (indispensable / plus tard / jamais).</li>
<li><strong>Semaine 3 :</strong> prototype cliquable testé avec cinq utilisateurs.</li>
<li><strong>Semaines 3–4 :</strong> choisir une stack éprouvée (voir notre <a href="/fr/blog/choose-right-tech-stack-startup-morocco/">guide de choix technologique</a>).</li>
<li><strong>Semaines 4–8 :</strong> sprints d'une semaine avec démo chaque vendredi, analytics et monitoring dès le départ.</li>
<li><strong>Semaine 9 :</strong> bêta avec 10 à 30 utilisateurs accompagnés.</li>
<li><strong>Semaine 10 :</strong> lancement avec des indicateurs définis à l'avance.</li>
</ol>

<h2>Les indicateurs qui comptent</h2>
<p>Activation, rétention à 2 et 4 semaines, volonté de payer (précommandes, pilotes payants) et retour qualitatif.</p>

<h2>Erreurs fréquentes</h2>
<p>Viser tout le monde, construire des écrans d'administration inutiles, choisir une technologie exotique, oublier les statistiques, attendre la perfection.</p>

<p>Budget indicatif : voir notre <a href="/fr/blog/mobile-app-development-cost-morocco/">guide des coûts</a>. <a href="/fr/booking/">Réservez un appel découverte</a> pour valider votre idée.</p>''',
        'body_ar': '''<h2>ما هو المنتج الأولي MVP؟</h2>
<p>هو أصغر نسخة من منتجك تتيح <strong>لمستخدمين حقيقيين إنجاز مهمة مفيدة</strong> وتمنحك دليلاً على جدوى الاستمرار. ليس عرضاً تجريبياً ولا النسخة الكاملة.</p>

<h2>خطة 10 أسابيع</h2>
<ol>
<li><strong>الأسبوع 1:</strong> حدد المهمة الأساسية في جملة واحدة.</li>
<li><strong>الأسبوع 2:</strong> ارسم المسار واحذف الميزات غير الضرورية.</li>
<li><strong>الأسبوع 3:</strong> نموذج تفاعلي يُختبر مع خمسة مستخدمين.</li>
<li><strong>الأسبوعان 3–4:</strong> اختر تقنيات مجربة (اقرأ <a href="/ar/blog/choose-right-tech-stack-startup-morocco/">دليل اختيار التقنيات</a>).</li>
<li><strong>الأسابيع 4–8:</strong> دورات تطوير أسبوعية مع عرض كل جمعة.</li>
<li><strong>الأسبوع 9:</strong> نسخة تجريبية مع 10 إلى 30 مستخدماً.</li>
<li><strong>الأسبوع 10:</strong> الإطلاق مع مؤشرات نجاح محددة مسبقاً.</li>
</ol>

<h2>أخطاء شائعة</h2>
<p>استهداف الجميع، بناء لوحات إدارة لا يستخدمها أحد، اختيار تقنيات غريبة، غياب التحليلات، انتظار الكمال.</p>

<p>لمعرفة الميزانية اقرأ <a href="/ar/blog/mobile-app-development-cost-morocco/">دليل التكلفة</a>، و<a href="/ar/booking/">احجز مكالمة استكشافية مجانية</a>.</p>''',
    },
]
