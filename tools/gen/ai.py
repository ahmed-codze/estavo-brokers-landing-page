from common import *
import stage
def bot(t,s=None): return card(row(av('AI','navy'),ts(t,s) if s else T(t)))
def a_hero(ar):
    return col(wa(tt(ar,'عايز ٣ غرف في التجمع تقسيط','I want a 3-bed in New Cairo on instalments')),
        bot(tt(ar,'الميزانية تقريبا كام؟','Roughly what budget?')),
        wa(tt(ar,'لحد ١٠ مليون','Up to 10 million')),
        card(S(tt(ar,'اختيارين من وحدات موقعك','Two options from your website')),g2(tile(A,L('8.4M'),'dark'),tile(B,L('10.37M'),'dark')),cls='k-col'),cls='k-w20')
def a_scope(ar):
    return g3(tile(A,tt(ar,'على موقعك','On your site'),'green'),tile(B,tt(ar,'على موقعك','On your site'),'green'),tile(C,tt(ar,'على موقعك','On your site'),'green'),cls='k-w24')
def a_ask(ar):
    return col(wa(tt(ar,'عايز شقة في زايد','I want an apartment in Zayed')),bot(tt(ar,'كام غرفة، والميزانية تقريبا كام؟','How many bedrooms, and roughly what budget?')),cls='k-w20')
def a_na(ar):
    return col(bot(tt(ar,'المعلومة دي مش متاحة عندي','I do not have that information'),tt(ar,'تحب تكمل مع البروكر؟','Would you like to continue with the broker?')),chip(tt(ar,'كمل على واتساب','Continue on WhatsApp'),'green'),cls='k-w20')
def a_brand(ar):
    return card(row(av(tt(ar,'ن','N'),'gold'),ts(tt(ar,'مساعد نور العقارية','Nour Realty assistant'),tt(ar,'أهلا بيك، بتدور على إيه؟','Welcome, what are you looking for?'))),
        wrap(chip(tt(ar,'الاسم','Name')),chip(tt(ar,'رسالة الترحيب','Welcome message')),chip(tt(ar,'عربي / EN','AR / EN'))),cls='k-col k-w20')
def a_hand(ar):
    return card(row(T(tt(ar,'اللي بيوصلك','What reaches you')),end(chip(tt(ar,'من كلام العميل','From the client’s words'),'green'))),
        chk(tt(ar,'طلبه: ٣ غرف · التجمع · تقسيط','Request: 3-bed · New Cairo · instalments')),chk(tt(ar,'شاف: وحدتين من موقعك','Viewed: two units from your website')),chk(tt(ar,'طريقة التواصل اللي اختارها','The contact method they chose')),cls='k-col k-w24')
P=dict(key='ai',name='Website assistant',
 hero=dict(eyebrow=('مساعد موقعك · لعملاء موقعك','Website assistant · for your website visitors'),
  h1=('عميلك يسأل في أي وقت، والمساعد يرد من وحدات موقعك','Your client asks at any time. The assistant answers from your units'),
  lead=('بيفهم طلب العميل، يسأله عن الناقص، ويقارن له الأسعار وخطط الدفع من وحدات موقعك. والتواصل يكمل معاك إنت','It understands the request, asks for what is missing, and compares prices and payment plans from your website’s units. Then the client continues with you'),
  cta=('اعمل موقعك ببلاش','Create your free website'),
  note=('تعاين موقعك في حوالي ٥ دقايق، والمساعد بيرد من الوحدات والمشاريع المسموح بعرضها على موقعك بس','You preview your website in around five minutes, and the assistant answers only from the units and projects allowed on your website'),
  art=stage.ai),
 sections=[
  dict(type='cards',eyebrow=('بيرد إزاي','How it answers'),h2=('مش شات عادي بيستنى رد منك','Not a regular chat that waits for you to reply'),cards=[
   (a_scope,('من وحدات موقعك بس','Only from your website’s units'),('بيرد من المشاريع والوحدات المعروضة على موقعك، مش من كل السوق ولا من داتا شركة تانية','It answers from the projects and units shown on your website, not the whole market or another company’s data')),
   (a_ask,('يسأل قبل ما يرشح','It asks before it recommends'),('لو الطلب ناقص ميزانية أو عدد غرف، بيسأل سؤال واحد واضح بدل ما يخمن','If the request is missing a budget or bedroom count, it asks one clear question instead of guessing')),
   (a_na,('يقول «مش متاح عندي»','It says “I do not have that”'),('لو المعلومة مش موجودة، بيقول كده ويسهل للعميل يكمل معاك، من غير إجابة مخترعة','If the information is missing, it says so and helps the client continue with you, with no made-up answer')),
   (a_brand,('باسم وأسلوب موقعك','In your website’s name and tone'),('تختار اسم المساعد ورسالة الترحيب ولغة الرد وطريقة الكلام','You choose the assistant’s name, welcome message, reply language and tone')),
  ]),
  dict(type='steps',photo=('proj-b.jpg','50% 50%',a_ask),eyebrow=('المحادثة','The conversation'),h2=('من طلب عام لاختيارات من وحداتك في ٣ خطوات','From a general request to options from your units in three steps'),cta=('اعمل موقعك وفعل المساعد','Create your website and turn on the assistant'),steps=[
   (('يفهم الطلب','It understands the request'),('عربي أو إنجليزي أو الاتنين مع بعض، زي ما العميل بيكتب','Arabic, English or both together, the way the client writes')),
   (('يسأل عن الناقص','It asks for what is missing'),('الميزانية أو المنطقة أو طريقة السداد','Budget, area or payment method')),
   (('يقارن ويشرح','It compares and explains'),('الفرق بين الوحدات وخطط الدفع، ولو العميل غير طلبه يكمل على آخر كلامه','The difference between units and payment plans, and if the client changes the request it follows their latest words')),
  ]),
  dict(type='split',photo=('proj-c.jpg','50% 50%'),eyebrow=('التواصل يرجعلك','The handoff'),h2=('العميل يوصلك وإنت عارف هو بيدور على إيه','The client reaches you and you already know what they want'),
   ps=[('العميل مش لازم يسيب رقمه من أول خطوة. يسأل ويقارن الأول، ولما يجهز يكمل معاك على <bdi>WhatsApp</bdi>','The client does not have to leave a number at the first step. They ask and compare first, and when ready they continue with you on WhatsApp')],
   items=[('طلب العميل بكلامه هو','The client’s request in their own words'),('الوحدات اللي شافها على موقعك','The units they viewed on your website'),('طريقة التواصل اللي اختارها','The contact method they chose')],
   art=a_hand),
  dict(type='lists',eyebrow=('حدود الداتا','Data limits'),h2=('المساعد عارف اللي على موقعك وبس','The assistant knows what is on your website, and nothing else'),lists=[
   dict(title=('بيرد من','It answers from'),items=[('مشاريع إستاڤو اللي اخترت تعرضها','The Estavo projects you chose to show'),('وحداتك الأولي والريسيل المفعلة','Your active primary and resale units'),('المعلومات اللي سمحت بيها على الموقع','The information you allowed on the website')]),
   dict(title=('مابيردش من','It does not answer from'),no=True,items=[('داتا شركة تانية','Another company’s data'),('كل السوق تلقائيا','The whole market automatically'),('أي معلومة مش موجودة في المصدر','Any information not in the source')]),
  ],after=('نص المحادثات وأرقام التواصل مابتتبعتش في أحداث التحليلات، ومفيش تقييم مخفي لنية الشراء. بتدور على مساعد ليك إنت؟ <a href="/broker-ai/">شوف مساعد البروكر</a>','Chat text and contact numbers are not sent in analytics events, and there is no hidden score of buying intent. Looking for an assistant for yourself? <a href="/broker-ai/en.html">See the broker assistant</a>')),
  dict(type='faq',h2=('أسئلة عن مساعد موقعك','Questions about the website assistant'),faqs=[
   (('هو مجرد <bdi>ChatGPT</bdi> على الموقع؟','Is it just ChatGPT on the website?'),('لأ. هو مساعد مربوط بوحدات ومشاريع موقعك، وبيستخدمها في البحث والمقارنة والرد على العميل','No. It is an assistant connected to your website’s units and projects, and it uses them to search, compare and answer the client')),
   (('ممكن يرد بمعلومة غلط؟','Can it give a wrong answer?'),('بيرد من البيانات الموجودة على موقعك. ولو المعلومة مش موجودة بيقول إنها مش متاحة ويسهل التواصل معاك','It answers from the data on your website. If the information is not there, it says so and helps the client reach you')),
   (('العميل لازم يسيب رقمه عشان يسأل؟','Does the client have to leave a number to ask?'),('لأ. يقدر يسأل ويقارن الأول، ويشارك طريقة التواصل لما يكون جاهز','No. They can ask and compare first, and share a contact method when ready')),
   (('إيه الفرق بينه وبين مساعد البروكر؟','How is it different from the broker assistant?'),('مساعد موقعك لزوار موقعك وبيرد من وحدات موقعك بس. مساعد البروكر ليك إنت، تدور بيه في السوق كله وتجهز عروض لعملائك','The website assistant is for your website visitors and answers only from your website’s units. The broker assistant is for you, to search the whole market and prepare offers for your clients')),
  ]),
 ],
 close=dict(h2=('اعمل موقعك ببلاش، وخلي عميلك يلاقي رد في أي وقت','Create your free website and let your client get an answer at any time'),cta=('اعمل موقعك ببلاش','Create your free website')))
write(P)
