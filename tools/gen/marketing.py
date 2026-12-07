from common import *
import stage
def a_hero(ar):
    return col(card(row(av(tt(ar,'أ','A'),'navy'),ts(tt(ar,'عميل: أحمد','Client: Ahmed'),tt(ar,'آخر زيارة النهارده','Last visit today')),end(chip(tt(ar,'٣ زيارات','3 visits'),'green'))),
        row(av(EYE,'green'),ts(tt(ar,'فتح شقة ٣ غرف في التجمع','Opened a 3-bed in New Cairo'),tt(ar,'٣ مرات','3 times'))),
        row(av('٪' if ar else '%'),ts(tt(ar,'بص على خطة الدفع','Viewed the payment plan'),tt(ar,'مرتين','Twice'))),
        row(av('؟' if ar else '?'),ts(tt(ar,'سأل: مدة التقسيط كام؟','Asked: how long are the instalments?'),tt(ar,'من موقعك','From your website'))),cls='k-col k-w24'),
        chip(tt(ar,'ابدأ مكالمتك بخطة الدفع','Open your call with the payment plan'),'dark'),cls='k-w24')
def a_open(ar):
    return g3(tile(A,tt(ar,'٣ مرات','3 times'),'green'),tile(B,tt(ar,'مرة','Once')),tile(C,tt(ar,'ما فتحهاش','Not opened'),'warn'),cls='k-w24')
def a_back(ar):
    return card(row(ts(tt(ar,'٣ زيارات','3 visits'),tt(ar,'آخر زيارة النهارده','Last visit today')),end(chip(tt(ar,'رجع تاني','Came back'),'green'))),
        '<span class="k-bars"><i style="block-size:35%"></i><i style="block-size:12%"></i><i class="on" style="block-size:60%"></i><i style="block-size:12%"></i><i style="block-size:12%"></i><i class="on" style="block-size:100%"></i><i style="block-size:12%"></i></span>',cls='k-col k-w20')
def a_said(ar):
    return col(wa(tt(ar,'مدة التقسيط كام؟','How long are the instalments?')),card(row(av('؟' if ar else '?'),ts(tt(ar,'سؤال العميل','Client question'),tt(ar,'اتسجل جنب الوحدة اللي فتحها','Saved beside the unit he opened')))),cls='k-w20')
def a_call(ar):
    return col(card(T(tt(ar,'طلب العميل','Client request')),chk(tt(ar,'شقة ٣ غرف في التجمع','3-bed apartment in New Cairo')),chk(tt(ar,'مقدم أقل','Lower down payment')),chk(tt(ar,'سأل عن مدة التقسيط','Asked about instalment length')),cls='k-col'),
        card(S(tt(ar,'بداية المكالمة','Call opener')),T(tt(ar,'«شفت إنك مهتم بشقة التجمع وخطة الدفع، تحب نراجع أنسب تقسيط ليك؟»','“I saw you were looking at the New Cairo apartment and its payment plan. Shall we go through the instalments that suit you?”')),cls='k-col k-card--dark'),cls='k-w24')
P=dict(key='marketing',name='Client activity',
 hero=dict(eyebrow=('نشاط عملاءك · ببلاش','Client activity · free'),
  h1=('الواتساب بيقولك شاف، موقعك بيقولك اتفرج على إيه','WhatsApp tells you “seen”. Your website tells you what they looked at'),
  lead=('ابعت الوحدة من موقعك، واعرف العميل فتح إيه ورجع كام مرة وسأل عن إيه، وكلمه وإنت عارف هو مهتم بإيه','Send the unit from your website, see what the client opened, how often they came back and what they asked, and call knowing what they care about'),
  cta=('اعمل موقعك ببلاش','Create your free website'),
  note=('الموقع ونشاط عملاءك ببلاش، وتعاين موقعك في حوالي ٥ دقايق','The website and client activity are free, and you preview your website in around five minutes'),
  art=stage.marketing),
 sections=[
  dict(type='cards',eyebrow=('اللي بتشوفه','What you see'),h2=('٣ حاجات بتعرفها عن كل عميل قبل ما تكلمه','Three things you know about each client before you call'),cards=[
   (a_open,('فتح إيه','What they opened'),('الوحدات والمشاريع اللي العميل فتحها على موقعك، واللي ما فتحهاش','The units and projects the client opened on your website, and the ones they did not')),
   (a_back,('رجع كام مرة','How often they came back'),('عدد الزيارات وآخر مرة دخل فيها، عشان تعرف مين لسه مهتم','Number of visits and the last one, so you know who is still interested')),
   (a_said,('سأل عن إيه','What they asked'),('الأسئلة والطلب اللي كتبه بنفسه، متسجلين جنب الوحدة','The questions and request they wrote themselves, saved beside the unit')),
  ]),
  dict(type='split',photo=('proj-a.jpg','50% 50%'),eyebrow=('المتابعة','Follow-up'),h2=('ابدأ المكالمة من طلب العميل، مش من «حضرتك كنت عايز إيه؟»','Start the call from the client’s request, not from “what were you looking for?”'),
   ps=[('بدل ما تعيد نفس الأسئلة، افتح نشاط العميل قبل المكالمة: طلبه، الوحدات اللي فتحها، والسؤال اللي سأله','Instead of repeating the same questions, open the client’s activity before the call: the request, the units opened and the question asked')],
   items=[('تعرف تبدأ بأنهي وحدة','You know which unit to start with'),('تجهز الرد على سؤاله قبل ما تتصل','You prepare the answer to their question before calling'),('تكلم الأول اللي رجع أكتر من مرة','You call first the ones who came back more than once')],
   art=a_call),
  dict(type='lists',eyebrow=('بوضوح','To be clear'),h2=('اللي النشاط بيقوله، واللي مش بيقوله','What the activity tells you, and what it does not'),lists=[
   dict(title=('بيقولك','It tells you'),items=[('العميل فتح إيه على موقعك','What the client opened on your website'),('رجع كام مرة وإمتى','How often they came back, and when'),('الطلب والأسئلة اللي كتبها بنفسه','The request and questions they wrote themselves')]),
   dict(title=('مش بيقولك','It does not tell you'),no=True,items=[('إن العميل جاهز يحجز','That the client is ready to book'),('تقييم مخفي لنية الشراء','A hidden score of buying intent'),('نتيجة مضمونة لإعلاناتك','A guaranteed result for your ads')]),
  ],after=('عايز عملاء موقعك يسألوا ويلاقوا رد؟ <a href="/ai/">شوف مساعد موقعك</a>. بتعمل إعلانات؟ <a href="/meta/">شوف ربط <bdi>Meta</bdi></a>','Want your website visitors to ask and get answers? <a href="/ai/en.html">See the website assistant</a>. Running ads? <a href="/meta/en.html">See Meta connection</a>')),
  dict(type='faq',h2=('أسئلة عن نشاط العملاء','Questions about client activity'),faqs=[
   (('كل عميل هيظهر عنه نفس التفاصيل؟','Will every client show the same details?'),('التفاصيل بتعتمد على اللي العميل شاركه والنشاط اللي اتسجل من استخدامه لموقعك','The details depend on what the client shared and the activity recorded from their use of your website')),
   (('لو شاف مشروع أكتر من مرة، يبقى جاهز للشراء؟','If they viewed a project more than once, are they ready to buy?'),('ده نشاط يساعدك تفهم اهتمامه، لكنه مش تأكيد لقرار شراء أو حجز','It is activity that helps you understand their interest, not confirmation of a decision to buy or book')),
   (('نشاط العملاء بفلوس؟','Is client activity paid?'),('لأ. الموقع ونشاط عملاءك عليه ببلاش','No. The website and your clients’ activity on it are free')),
  ]),
 ],
 close=dict(h2=('اعمل موقعك ببلاش، واعرف كل عميل اتفرج على إيه','Create your free website and see what each client looked at'),cta=('اعمل موقعك ببلاش','Create your free website')))
write(P)
