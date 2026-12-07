from common import *
import stage
from stage import win, site_body, phone, out, inc, link, fl
def dmi(n): return '<i class="k-logo k-logo--sm"><img class="dm" src="/assets/img/demo/'+n+'.svg" width="48" height="48" alt=""></i>'
def hero(ar):
    return stage.stage(win('yourname.estavo.site',site_body(ar,tt(ar,'خ','K'),tt(ar,'خالد للعقارات','Khaled Properties'),tt(ar,'وحدات خالد للعقارات','Khaled Properties units'),tt(ar,'القاهرة الجديدة · الشيخ زايد · الساحل','New Cairo · Sheikh Zayed · North Coast'))),
        phone(tt(ar,'أحمد','Ahmed'),tt(ar,'عميل','Client'),
            out(tt(ar,'دي الوحدة من موقعي','Here is the unit, from my website'),link(A,tt(ar,'شقة ٣ غرف · التجمع','3-bed · New Cairo'),'yourname.estavo.site')),
            inc(tt(ar,'شكلها حلو، إيه خطة الدفع؟','Looks good. What is the payment plan?'))),
        fl('a',card(row(av(EYE,'green'),ts(tt(ar,'أحمد فتح الوحدة ٣ مرات','Ahmed opened it three times'),tt(ar,'وبص على خطة الدفع','and viewed the payment plan'))))),
        fl('b',card(row(av('OK','green'),ts(tt(ar,'موقع باسمك','A website under your name'),tt(ar,'مفيهوش غير وحداتك','with only your units'))),cls='k-card--dark')))
def a_shots(ar):
    return g3(*[card(img(s,640,400,'k-img k-mute'),S(tt(ar,'بروكر','Broker')+' '+L(i)),cls='k-col') for i,s in ((1,A),(2,A),(3,A))],cls='k-w24')
def a_portal(ar):
    o=tt(ar,'بروكر تاني','Another broker')
    return card(row(S(tt(ar,'موقع إعلانات','Listings portal')),end(chip(tt(ar,'٤ وحدات شبه بعض','Four similar listings'),'warn'))),
        '<span class="k-grid4">'+tile(B,o,'warn')+tile(A,tt(ar,'وحدتك','Your unit'),'green')+tile(stage.D,o,'warn')+tile(C,o,'warn')+'</span>',cls='k-col k-w24')
def a_seen(ar):
    return col(card(row(av('SEEN'),ts(tt(ar,'الواتساب: شاف','WhatsApp: seen'),tt(ar,'وبس','and nothing more')))),
        card(row(av(EYE,'green'),ts(tt(ar,'موقعك: فتح الوحدة ٣ مرات','Your website: opened three times'),tt(ar,'وبص على خطة الدفع','and viewed the payment plan'))),cls='k-card--dark'),cls='k-w24')
def a_units(ar):
    r=tt(ar,'ريسيل','Resale')
    return g3(tile(A,L('3.2M')+' · '+r,'dark'),tile(stage.D,L('5.1M')+' · '+r,'dark'),tile(C,L('8.4M')+' · '+r,'dark'),cls='k-w24')
def a_me(ar):
    return card(row(av('A'),ts(tt(ar,'أحمد خالد','Ahmed Khaled'),tt(ar,'مستشار عقاري · التجمع والشيخ زايد','Property consultant · New Cairo and Sheikh Zayed'))),
        row(chip(tt(ar,'كلمني واتساب','Message me on WhatsApp'),'green'),chip(L('010 •••• 4821'))),cls='k-col k-w24')
def a_devs(ar):
    return card(row(dmi('co-1'),dmi('co-2'),dmi('co-6'),dmi('co-5'),dmi('logo-dev')),
        row(chip(tt(ar,'أسعار وخطط دفع محدثة','Updated prices and payment plans'),'dark')),cls='k-col k-w20')
def a_self(ar):
    return col(card(row(klogo(tt(ar,'خ','K'),True),ts(tt(ar,'خالد للعقارات','Khaled Properties'),L('yourname.estavo.site')))),
        card(T(tt(ar,'العميل بيدور بنفسه','The client browses on their own')),chk(tt(ar,'يشوف السعر وخطة الدفع','Sees the price and payment plan')),chk(tt(ar,'يرجع يكلمك إنت','Comes back to you')),cls='k-col'),cls='k-w20')
def a_brand(ar):
    return card(row(klogo(tt(ar,'خ','K')),ts(tt(ar,'خالد للعقارات','Khaled Properties'),L('yourname.estavo.site'))),
        row('<span class="k-swatches"><i style="background:#163e69"></i><i style="background:#2b6cb0"></i><i style="background:#f2b233"></i></span>',chip(L('WhatsApp'),'green')),cls='k-col k-w17')
P=dict(key='websites',name='Broker website',
 hero=dict(eyebrow=('موقعك ووحداتك · ببلاش','Your website and units · free'),
  h1=('ماتبعتش لعميلك زي باقي البروكرز','Do not send your client what every other broker sends'),
  lead=('الـ <bdi>Screenshots</bdi> كل البروكرز بيبعتوها، وصفحة بيوت أو بروبرتي فايندر بتودي عميلك لوحدات بروكرز منافسين ليك. ابعت الوحدة من موقع باسمك، مفيهوش غير شغلك إنت','Every broker sends the same screenshots, and a Bayut or Property Finder page takes your client to units from competing brokers. Send the unit from a website under your name, with only your own work on it'),
  cta=('اعمل موقعك ببلاش','Create your free website'),
  second=(('شوف أمثلة','See examples'),('/examples/','/examples/en.html'),'','') ,
  note=('موقعك ووحداتك الريسيل ونشاط كل عميل ببلاش. ومن غير فريق تقني أو فريق داتا، تعاين موقعك في حوالي ٥ دقايق','Your website, your resale units and each client’s activity are free. And without a tech or data team, you preview your website in around five minutes'),
  art=hero),
 sections=[
  dict(type='cards',eyebrow=('ليه ماتبعتش بالطريقة العادية؟','Why not send the usual way?'),h2=('اللي بتبعته دلوقتي بيخدم غيرك','What you send today works for someone else'),cards=[
   (a_shots,('الـ <bdi>Screenshots</bdi> شبه بعضها','Screenshots all look the same'),('نفس الصور ونفس الكلام من كل بروكر، ومفيش حاجة تفرقك. على موقعك الوحدة بصورها وسعرها وخطة الدفع، واسمك ورقمك فوقها','The same photos and the same words from every broker, with nothing to set you apart. On your website the unit has its photos, price and payment plan, with your name and number above it')),
   (a_portal,('بيوت وبروبرتي فايندر بيعرضوا منافسينك','Bayut and Property Finder show your competitors'),('لما تبعت لعميلك صفحة من مواقع الإعلانات، بيلاقي جنب وحدتك وحدات شبهها من بروكرز تانيين. موقعك مفيهوش غير وحداتك إنت','When you send your client a page from a listings portal, they find similar units from other brokers beside yours. Your website has only your units')),
   (a_seen,('الواتساب بيقولك «شاف» وبس','WhatsApp only tells you “seen”'),('موقعك بيقولك العميل فتح إيه، رجع كام مرة، وبص على خطة الدفع ولا لأ، فتكلمه وإنت عارف هو مهتم بإيه','Your website tells you what the client opened, how often they came back and whether they viewed the payment plan, so you call knowing what they care about')),
  ]),
  dict(type='cards',eyebrow=('موقعك ووحداتك','Your website and units'),h2=('موقع عليه شغلك إنت بس','A website with only your work on it'),cards=[
   (a_units,('وحداتك الريسيل','Your resale units'),('بصورك وأسعارك. ضيفها بنفسك، أو ابعتها لنا على <bdi>WhatsApp</bdi> ونضيفها أول مرة','With your photos and prices. Add them yourself, or send them to us on WhatsApp and we add them the first time')),
   (a_me,('اسمك ورقمك','Your name and number'),('في كل صفحة. العميل يشوفك إنت ويكلمك إنت','On every page. The client sees you and contacts you')),
   (a_devs,('مشاريع المطورين لو حبيت','Developer projects if you want them'),('اختار المدن، وإستاڤو بتتابع تحديث الأسعار وخطط الدفع','Choose the cities, and Estavo keeps prices and payment plans updated')),
  ]),
  dict(type='split',photo=('proj-b.jpg','50% 50%'),eyebrow=('«عندي <bdi>Instagram</bdi> و <bdi>WhatsApp</bdi>، ليه أحتاج موقع؟»','“I have Instagram and WhatsApp. Why do I need a website?”'),h2=('موقعك يكمل شغلك على <bdi>Instagram</bdi> و <bdi>WhatsApp</bdi>','Your website completes your work on Instagram and WhatsApp'),
   ps=[('السوشيال ميديا بتعرف العميل بيك، والواتساب بتكلمه عليه. لكن لما يطلب تفاصيل، بتبعت له نفس الصور اللي بعتها له عشر بروكرز قبلك','Social media introduces you to the client and WhatsApp is where you talk. But when they ask for details, you send the same photos ten brokers sent before you')],
   items=[('العميل بيدور بنفسه في وحداتك','The client browses your units on their own'),('يشوف السعر وخطة الدفع','They see the price and the payment plan'),('ويرجع يكلمك إنت، وإنت عارف هو اتفرج على إيه','And they come back to you, and you know what they looked at')],
   art=a_self),
  dict(type='steps',photo=('hero-banner.jpg','80% 50%',a_brand),eyebrow=('بيشتغل إزاي','How it works'),h2=('٣ خطوات، ويبقى عندك موقع باسمك','Three steps to a website under your name'),cta=('ابدأ موقعك ببلاش','Start your free website'),steps=[
   (('اختار هويتك','Choose your identity'),('الاسم واللون ورقم <bdi>WhatsApp</bdi> اللي يظهروا لعميلك','The name, colour and WhatsApp number your client sees')),
   (('ضيف وحداتك','Add your units'),('وحداتك الريسيل، ومشاريع المدن اللي تختارها لو حبيت','Your resale units, and the projects of the cities you choose if you want them')),
   (('ابعت لعميلك','Send to your client'),('ابعت الوحدة من موقعك، والعميل يشوف التفاصيل ويرجع لك إنت','Send the unit from your website; the client sees the details and comes back to you')),
  ]),
  dict(type='lists',eyebrow=('المجاني والمدفوع','Free and paid'),h2=('الموقع ووحداتك ونشاط عملاءك ببلاش','The website, your units and client activity are free'),lists=[
   dict(title=('ببلاش','Free'),items=[('موقع باسمك','A website under your name'),('وحداتك الريسيل من غير حد','Your resale units, with no limit'),('نشاط كل عميل على موقعك','Each client’s activity on your website')]),
   dict(title=('تحسين الوحدات','Unit enhancement'),sub=('مدفوع لما تحتاجه','Paid when you need it'),items=[('تحسين الصور','Photo enhancement'),('فرش وتشطيب افتراضي','Virtual furnishing and finishing'),('جولة جوه الوحدة','A tour inside the unit')]),
   dict(title=('مشاريع السوق الأولي','Primary-market projects'),sub=('مدفوع لما تحتاجه','Paid when you need it'),items=[('مشاريع وخطط دفع المدن اللي تختارها','Projects and payment plans of your chosen cities'),('إستاڤو بتتابع تحديثها بدل فريق داتا','Estavo keeps them updated instead of a data team')]),
  ],after=('الصور المعدلة عليها علامة إنها معدلة، والأصل موجود. الوحدات اللي تضيفها بنفسك إنت المسؤول عن تحديثها. <a href="/enhance/">اعرف تحسين الوحدات</a>، وحسابك بيفتح لك كمان <a href="/market/">السوق كله</a> ببلاش','Edited photos are marked as edited, and the original stays available. Units you add yourself are yours to keep updated. <a href="/enhance/en.html">See unit enhancement</a>. Your account also opens <a href="/market/en.html">the whole market</a> for free')),
  dict(type='faq',h2=('أسئلة عن موقعك','Questions about your website'),faqs=[
   (('إيه المجاني وإيه المدفوع؟','What is free and what is paid?'),('الموقع باسمك، ووحداتك الريسيل، ونشاط عملاءك ببلاش. بتدفع بس لو عايز تحسن صور وحداتك، أو تعرض مشاريع السوق الأولي للمدن اللي تختارها محدثة على موقعك','The website under your name, your resale units and client activity are free. You pay only if you want to enhance your unit photos, or show updated primary-market projects for the cities you choose')),
   (('إيه اللي بيكون موجود على موقعي؟','What will be on my website?'),('وحداتك اللي إنت مختار تعرضها، وبيانات التواصل والبراند بتوعك. وتقدر تضيف مشاريع السوق الأولي للمدن اللي تشتغل فيها','The units you choose to show, and your contact details and brand. You can add primary-market projects for the cities you work in')),
   (('الموقع باسم إستاڤو ولا باسمي؟','Is the website under Estavo’s name or mine?'),('باسمك. الواجهة اللي يشوفها العميل عليها اسمك وهويتك وطرق التواصل اللي اخترتها','Yours. What the client sees carries your name, your identity and the contact methods you chose')),
   (('أقدر أضيف عقاراتي أول بيع أو إعادة بيع بنفسي؟','Can I add my own primary or resale properties?'),('آه. تضيفها من صفحة الإدارة بنفسك، وإنت المسؤول عن دقة وتحديث المعلومات اللي تدخلها','Yes. You add them from the admin page, and you are responsible for the accuracy and updating of what you enter')),
   (('ينفع أربط دومين خاص بالموقع؟','Can I connect a custom domain?'),('آه. شروطه بتظهر أثناء الإعداد قبل التأكيد','Yes. Its terms are shown during setup before you confirm')),
  ]),
 ],
 close=dict(h2=('الوحدة الجاية، ابعتها من موقعك','Send your next unit from your own website'),cta=('اعمل موقعك ببلاش','Create your free website')))
write(P)
