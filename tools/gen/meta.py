from common import *
import stage
def ev(ar): return [tt(ar,'مشاهدة مشروع','Project viewed'),tt(ar,'اختيار منطقة','Area selected'),tt(ar,'طلب تواصل','Contact request')]
def a_hero(ar):
    e=ev(ar)
    return col(card(row('<i class="k-logo">'+tt(ar,'ن','N')+'</i>',ts(tt(ar,'موقعك','Your website'),L('yourname.estavo.site')))),
        wrap(chip(e[0]),chip(e[1]),chip(e[2],'green')),'<b class="k-arrow">↓</b>',
        card(row(av('M','navy'),ts(tt(ar,'حسابك على','Your account on')+' '+L('Meta'),tt(ar,'باسمك وتحت تحكمك','In your name and under your control')),end(chip(tt(ar,'ملكك','Yours'),'gold')))),cls='k-w20')
def a_own(ar):
    return card(T(tt(ar,'باسمك','In your name')),chk(L('Meta Business')),chk(L('Dataset / Pixel')),chk(L('Ad Account')),cls='k-col k-w17')
def a_named(ar):
    e=ev(ar)
    return card(S(tt(ar,'أحداث بتتبعت','Events sent')),wrap(chip(e[0]),chip(e[1]),chip(tt(ar,'نوع وحدة','Unit type')),chip(e[2],'green')),cls='k-col k-w20')
def a_budget(ar):
    return col(card(row(av(tt(ar,'إ','Y'),'navy'),ts(tt(ar,'إنت','You'),tt(ar,'الميزانية والجمهور','Budget and audiences')))),card(row(av(tt(ar,'و','A')),ts(tt(ar,'وكالتك','Your agency'),tt(ar,'إدارة الحملات','Campaign management')))),cls='k-w20')
def a_vs(ar):
    return col(card(row(ts(L('Page View'),tt(ar,'زيارة صفحة، من غير سياق','A page visit, with no context')),end(chip(tt(ar,'عادي','Regular'),'warn')))),
        card(row(ts(tt(ar,'مشاهدة مشروع','Project viewed'),tt(ar,'التجمع · شقة ٣ غرف','New Cairo · 3-bed apartment')),end(chip(tt(ar,'حدث باسمه','Named event'),'green'))),cls='k-card--dark'),cls='k-w24')
P=dict(key='meta',name='Meta connection',
 hero=dict(eyebrow=('ربط موقعك بـ <bdi>Meta</bdi>','Connect your website to Meta'),
  h1=('حسابك على <bdi>Meta</bdi> يعرف العميل اتفرج على أنهي مشروع','Your Meta account knows which project the client looked at'),
  lead=('موقعك يبعت لحسابك أحداث واضحة، زي مشاهدة مشروع أو طلب تواصل، عشان إعلاناتك تتبني على اللي الناس فتحته فعلا','Your website sends clear events to your account, such as a project view or a contact request, so your ads build on what people actually opened'),
  cta=('اعمل موقعك ببلاش','Create your free website'),
  note=('ابدأ موقعك في حوالي ٥ دقايق. ربط <bdi>Meta</bdi> خطوة إعداد منفصلة، وحسابك وميزانيتك يفضلوا تحت تحكمك','Start your website in around five minutes. Meta connection is a separate setup step, and your account and budget stay under your control'),
  art=stage.meta),
 sections=[
  dict(type='cards',eyebrow=('الربط','The connection'),h2=('الحساب ملكك، والأحداث واضحة، والميزانية قرارك','The account is yours, the events are clear, and the budget is your decision'),cards=[
   (a_own,('الحساب ملكك','The account is yours'),('الـ <bdi>Business</bdi> والـ <bdi>Dataset</bdi> والـ <bdi>Ad Account</bdi> يفضلوا باسمك، وإنت اللي بتدي الصلاحيات وتسحبها','The Business, Dataset and Ad Account stay in your name, and you grant and revoke access')),
   (a_named,('أحداث باسمها','Named events'),('فئات محددة ومسموح بيها بتوصف اللي حصل على الموقع، مش نص حر ولا بيانات شخصية','Defined, permitted categories that describe what happened on the website, not free text or personal data')),
   (a_budget,('الميزانية قرارك','The budget is your decision'),('إستاڤو مابتصرفش ولا بتعدل حملات. إنت أو وكالتك بتديروا الإعلانات زي ما إنتم','Estavo does not spend or change campaigns. You or your agency run the ads as you do now')),
  ]),
  dict(type='split',photo=('hero-banner.jpg','80% 50%'),eyebrow=('الفرق','The difference'),h2=('«زيارة صفحة» مابتقولش حاجة. «شاف مشروع في التجمع» بتقول','“Page view” tells you nothing. “Viewed a project in New Cairo” does'),
   ps=[('مع موقع إستاڤو، كل حدث مرتبط بحاجة مفهومة: مشروع، منطقة أو نوع وحدة','With an Estavo website, each event is tied to something clear: a project, an area or a unit type')],
   items=[('اعمل جمهور من اللي فتحوا مشروع معين','Build an audience from people who opened a specific project'),('أو اللي اختاروا منطقة أو نوع وحدة','Or who chose an area or a unit type'),('أسماء الجمهور بتوصف الفعل، مش الشخص','Audience names describe the action, not the person')],
   art=a_vs),
  dict(type='lists',eyebrow=('الأدوار','Roles'),h2=('كل واحد بيعمل إيه','Who does what'),lists=[
   dict(title=('إنت أو شركتك','You or your company'),items=[('ملكية الحساب والصلاحيات','Account ownership and access'),('الجمهور والميزانية','Audiences and budget')]),
   dict(title=('وكالتك أو الـ <bdi>Media Buyer</bdi>','Your agency or media buyer'),items=[('إدارة الحملات والمحتوى','Campaigns and content'),('التحسين اليومي','Daily optimisation')]),
   dict(title=('إستاڤو','Estavo'),items=[('الموقع والربط','The website and the connection'),('الأحداث المسموح بيها','The permitted events')]),
  ]),
  dict(type='lists',eyebrow=('الخصوصية والحدود','Privacy and limits'),h2=('اللي بيتبعت، واللي مابيتبعتش','What is sent, and what is not'),lists=[
   dict(title=('بيتبعت','Sent'),items=[('فئات أحداث محددة: مشاهدة مشروع، اختيار منطقة، طلب تواصل','Defined event categories: project viewed, area selected, contact request'),('أقل قدر من البيانات اللازم للحدث','The minimum data the event needs'),('ضمن الإشعار والموافقة المطلوبين على موقعك','Within the notice and consent required on your website')]),
   dict(title=('مابيتبعتش','Not sent'),no=True,items=[('نص المحادثات وأرقام التواصل','Chat text and contact numbers'),('تقييم مخفي لنية الشراء أو تصنيف «عميل مؤهل»','A hidden score of buying intent or a “qualified lead” label'),('وعد بعدد <bdi>Leads</bdi> أو مبيعات','A promise of leads or sales')]),
  ],after=('مدة الاحتفاظ وطريقة الحذف بيتحددوا وقت الإعداد، والصياغة النهائية للخصوصية والموافقة بتتراجع قانونيا قبل التفعيل. نتيجة الحملة بتعتمد كمان على المحتوى والعرض والميزانية والمتابعة','Retention and deletion are set during setup, and the final privacy and consent wording is legally reviewed before activation. Campaign results also depend on content, offer, budget and follow-up')),
  dict(type='faq',h2=('أسئلة عن ربط <bdi>Meta</bdi>','Questions about Meta connection'),faqs=[
   (('حساب <bdi>Meta</bdi> بيكون بتاع مين؟','Who owns the Meta account?'),('بتاعك. الـ <bdi>Meta Business</bdi> والـ <bdi>Dataset</bdi> والـ <bdi>Ad Account</bdi> يفضلوا باسمك، والربط مابينقلش الملكية لإستاڤو','You do. The Meta Business, Dataset and Ad Account stay in your name, and the connection does not transfer ownership to Estavo')),
   (('عندي <bdi>Pixel</bdi> ووكالة بالفعل، ينفع يفضلوا؟','I already have a Pixel and an agency. Can they stay?'),('أيوه. وكالتك تكمل إدارة الحملات زي ما هي، وإستاڤو بتوفر الربط والأحداث','Yes. Your agency keeps running the campaigns as it does, and Estavo provides the connection and the events')),
   (('لازم أربط <bdi>Meta</bdi> عشان الموقع يشتغل؟','Do I have to connect Meta for the website to work?'),('لأ. الموقع بيشتغل من غير الربط، والربط خطوة اختيارية','No. The website works without it, and the connection is optional')),
   (('الربط بيضمن نتايج إعلانات أحسن؟','Does the connection guarantee better ad results?'),('لأ. الربط بيوصل أحداث أوضح لحسابك، ونتيجة الحملة بتحتاج قياس فعلي ومفيش وعد ثابت بنتيجة','No. The connection sends clearer events to your account. Campaign results need real measurement and there is no fixed promise of a result')),
  ]),
 ],
 close=dict(h2=('اعمل موقعك ببلاش، واربطه بحسابك على <bdi>Meta</bdi>','Create your free website and connect it to your Meta account'),cta=('اعمل موقعك ببلاش','Create your free website')))
write(P)
