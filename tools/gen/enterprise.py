import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
import stage
EYE='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2 12s3.6-6.5 10-6.5S22 12 22 12s-3.6 6.5-10 6.5S2 12 2 12Z" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="12" r="3" fill="currentColor"/></svg>'
def tt(ar,a,e): return a if ar else e
def tile(src,label,kind=''): return '<span class="k-tile">'+img(src)+chip(label,kind)+'</span>'
def a_hero(ar):
    name=tt(ar,'شركتك العقارية','Your Brokerage')
    return col(card(row('<i class="k-logo">'+tt(ar,'ش','B')+'</i>',ts(name,L('yourcompany.com')),chip(tt(ar,'عربي / EN','AR / EN')+'','').replace('k-chip','k-chip k-end')),
        '<span class="k-grid3">'+tile('home/project-a.webp',L('8.4M'),'dark')+tile('pillars/project-kin.webp',L('10.37M'),'dark')+tile('home/project-c.webp',L('15.2M'),'dark')+'</span>',cls='k-col k-w24'),
        row(av(tt(ar,'م','M'),'navy'),av(tt(ar,'س','S')),av(tt(ar,'ن','N')),chip(tt(ar,'الفريق كله بيبعت من نفس الموقع','The whole team sends from one website'),'dark')),cls='k-w24')
def a_shots(ar):
    return '<span class="k-grid3 k-w24">'+''.join(card(img(s,640,400,'k-img k-mute'),S(tt(ar,'سيلز','Sales')+' '+L(i)),cls='k-col') for i,s in ((1,'home/project-a.webp'),(2,'home/project-b.webp'),(3,'home/project-c.webp')))+'</span>'
def a_plan(ar):
    return card(row(T(tt(ar,'خطة الدفع · كين','Payment plan · Kin')),chip(tt(ar,'محدث','Updated'),'green').replace('k-chip','k-chip k-end')),
        '<span class="k-grid3">'+''.join('<span class="k-ts"><b class="k-big">'+b+'</b>'+S(s)+'</span>' for b,s in ((L('5%'),tt(ar,'مقدم','Down')),(tt(ar,'10 سنين','10 yrs'),tt(ar,'تقسيط','Instalments')),(L('2029'),tt(ar,'استلام','Handover'))))+'</span>',
        '<span class="k-bars"><i class="on" style="block-size:100%"></i><i style="block-size:50%"></i><i style="block-size:50%"></i><i style="block-size:50%"></i><i style="block-size:50%"></i><i style="block-size:50%"></i><i style="block-size:50%"></i><i style="block-size:50%"></i></span>',cls='k-col k-w20')
def a_activity(ar):
    return col(card(row(av(EYE,'green'),ts(tt(ar,'عميل فتح الوحدة','A client opened the unit')+' '+L(3)+' '+tt(ar,'مرات','times'),tt(ar,'وبص على خطة الدفع','and viewed the payment plan')))),
               card(row(av(tt(ar,'س','S')),ts(tt(ar,'السيلز المسؤول: سارة','Assigned to: Sara'),tt(ar,'آخر متابعة النهارده','Last follow-up today')))),cls='k-w20')
def a_brand(ar):
    return card(row('<i class="k-logo">'+tt(ar,'ش','B')+'</i>',ts(tt(ar,'شركتك العقارية','Your Brokerage'),L('yourcompany.com'))),
        row('<span class="k-swatches"><i style="background:#163e69"></i><i style="background:#2b6cb0"></i><i style="background:#f2b233"></i></span>',chip(tt(ar,'عربي / EN','AR / EN'))),
        '<span class="k-wrap">'+chip(tt(ar,'المشاريع','Projects'))+chip(tt(ar,'الوحدات','Units'))+chip(tt(ar,'تواصل','Contact'),'green')+'</span>',cls='k-col k-w17')
def a_units(ar):
    return '<span class="k-grid3 k-w24">'+tile('home/project-a.webp',tt(ar,'وحدة الشركة','Company unit'),'green')+tile('pillars/project-kin.webp',tt(ar,'مشروع مطور','Developer project'))+tile('home/project-c.webp',tt(ar,'وحدة الشركة','Company unit'),'green')+'</span>'
def a_team(ar):
    return col(card(row(av(tt(ar,'م','M'),'navy'),ts(tt(ar,'مدير المبيعات','Sales manager'),tt(ar,'كل الوحدات وكل العملاء','All units and all clients')))),
               card(row(av(tt(ar,'س','S')),ts(tt(ar,'سيلز','Sales agent'),tt(ar,'عملاؤه ومتابعاته','Their own clients and follow-ups')))),cls='k-w20')
def a_own(ar):
    items=[tt(ar,'البراند','Brand'),tt(ar,'الحسابات','Accounts'),tt(ar,'العملاء','Clients'),tt(ar,'تنزيل البيانات','Data export')]
    return card(T(tt(ar,'باسم الشركة','Under the company')),'<span class="k-grid2">'+''.join(row('<b class="k-check">✓</b>',S(i)) for i in items)+'</span>',cls='k-col k-w17')
P=dict(key='enterprise',name='Company website',
 hero=dict(eyebrow=('للشركات · موقع الشركة ببلاش','For companies · free company website'),
  h1=('عميل شركتك يشوف براند واحد، وفريقك يشتغل من داتا واحدة','One brand for your client, one set of data for your team'),
  lead=('موقع باسم الشركة عليه وحداتها ومشاريع المدن اللي تختارها. الفريق كله يبعت منه، ونشاط كل عميل قدامكم','A website under the company name with its units and the projects of your chosen cities. The whole team sends from it and sees each client’s activity'),
  cta=('اعمل موقع شركتك ببلاش','Create your company website free'),
  second=(('كلمنا على <bdi>WhatsApp</bdi>','Message us on WhatsApp'),WA,'whatsapp_clicked','enterprise_hero'),
  note=('الموقع ووحدات الشركة ونشاط العملاء ببلاش. بتدفع بس على مشاريع السوق الأولي للمدن اللي تختارها وعلى تحسين الوحدات','The website, company units and client activity are free. You pay only for primary-market projects in the cities you choose and for unit enhancement'),
  art=stage.enterprise),
 sections=[
  dict(type='cards',eyebrow=('ليه موقع للشركة؟','Why a company website?'),h2=('كل سيلز بيبعت بطريقته، والعميل مش شايف شركة','Every agent sends their own way, and the client never sees a company'),cards=[
   (a_shots,('كل واحد بيبعت من عنده','Everyone sends their own files'),('<bdi>Screenshots</bdi> وملفات مختلفة من كل سيلز. على موقع الشركة، الفريق كله يبعت نفس الوحدة بنفس الشكل وباسم الشركة','Different screenshots and files from every agent. On the company website, the whole team sends the same unit in the same form, under the company name')),
   (a_plan,('الأسعار في شيت عند كل واحد','Prices live in everyone’s own sheet'),('إستاڤو بتتابع تحديث مشاريع وخطط دفع المدن اللي تختارها، والفريق كله يشوف نفس الرقم','Estavo keeps the projects and payment plans of your chosen cities updated, so the whole team sees the same number')),
   (a_activity,('محدش عارف العميل اتفرج على إيه','No one knows what the client looked at'),('نشاط كل عميل على موقع الشركة قدام الفريق: فتح إيه ورجع كام مرة','Each client’s activity on the company website is in front of the team: what they opened and how often they came back')),
  ]),
  dict(type='cards',eyebrow=('اللي الشركة بتاخده','What the company gets'),h2=('موقع واحد للبراند والوحدات والفريق','One website for the brand, the units and the team'),cards=[
   (a_brand,('موقع ببراند الشركة','A website in the company brand'),('الاسم واللوجو والألوان وطرق التواصل، بالعربي والإنجليزي','Name, logo, colours and contact details, in Arabic and English')),
   (a_units,('وحدات الشركة ومشاريع السوق','Company units and market projects'),('وحدات الشركة جنب مشاريع المدن اللي تختارها، وكل مصدر باين','Company units beside the projects of your chosen cities, each source clearly marked')),
   (a_team,('فريق بصلاحيات','A team with permissions'),('كل دور يشوف ويعمل اللي يخصه بس','Each role sees and does only what belongs to it')),
   (a_own,('كل حاجة ملك الشركة','Everything belongs to the company'),('البراند والحسابات والعملاء باسم الشركة، وبياناتها تقدر تنزلها في أي وقت','The brand, accounts and clients are the company’s, and its data can be exported at any time')),
  ]),
  dict(type='steps',photo=('estavo-courtyard-v1.webp','50% 50%',a_team),eyebrow=('البداية','Getting started'),h2=('٣ خطوات وموقع الشركة شغال','Three steps to a working company website'),cta=('ابدأ موقع شركتك ببلاش','Start your company website free'),steps=[
   (('افتح موقع الشركة','Open the company website'),('الاسم واللوجو والألوان وطرق التواصل','Name, logo, colours and contact details')),
   (('ضيف الوحدات واختار المدن','Add units and choose cities'),('وحدات الشركة، ومشاريع المدن اللي شغالين عليها','The company’s units, and the projects of the cities you work in')),
   (('ادي الفريق صلاحياته','Give the team access'),('كل سيلز يبعت من الموقع ويتابع عملاءه','Each agent sends from the website and follows their own clients')),
  ]),
  dict(type='lists',eyebrow=('مين بيحدث إيه','Who updates what'),h2=('إستاڤو بتتابع داتا السوق، والشركة بتتابع وحداتها','Estavo follows market data, the company follows its own units'),lists=[
   dict(title=('إستاڤو بتتابع','Estavo follows'),sub=('<bdi dir="ltr">2,400+</bdi> مشروع من <bdi dir="ltr">700</bdi> مطور','2,400+ projects from 700 developers'),items=[('مشاريع ووحدات المطورين','Developer projects and units'),('الأسعار وخطط السداد المتاحة','Available prices and payment plans'),('تحديثات دورية','Regular updates')]),
   dict(title=('الشركة بتتابع','The company follows'),sub=('وحداتها الخاصة','Its own units'),items=[('وحدات الشركة الأولي والريسيل','Company primary and resale units'),('الحالة والسعر حسب ما تدخلوه','Status and price as you enter them'),('التحديث مسؤولية الشركة، أو خدمة إدخال متفق عليها','Updating is the company’s job, or an agreed entry service')]),
  ]),
  dict(type='lists',eyebrow=('المجاني والمدفوع','Free and paid'),h2=('موقع الشركة ووحداتها ونشاط عملاءها ببلاش','The company website, its units and client activity are free'),lists=[
   dict(title=('ببلاش','Free'),items=[('موقع باسم الشركة','A website under the company name'),('وحدات الشركة الريسيل','The company’s resale units'),('نشاط كل عميل على الموقع','Each client’s activity on the website')]),
   dict(title=('مدفوع لما تحتاجه','Paid when you need it'),items=[('مشاريع السوق الأولي للمدن اللي تختارها','Primary-market projects for the cities you choose'),('تحسين صور الوحدات والجولات الافتراضية','Unit photo enhancement and virtual tours'),('دومين خاص أو خدمة إدخال البيانات','A custom domain or a data-entry service')]),
  ],after=('التكلفة بتتحدد حسب المدن وحجم الفريق، وبتظهر قبل أي تأكيد. عندك منصة شغالة؟ <a href="/integrations/">شوف ربط الداتا بمنصتك</a>','The cost depends on the cities and team size, and is shown before any confirmation. Already have a platform? <a href="/integrations/en.html">See data connection</a>')),
  dict(type='faq',h2=('أسئلة شركات الوساطة','Questions from brokerages'),faqs=[
   (('إيه الفرق بين موقع الفرد وموقع الشركة؟','How is the company website different from the individual one?'),('موقع الفرد باسم البروكر نفسه. موقع الشركة مبني على براند الشركة ووحدات مشتركة وأدوار للفريق، عشان أكتر من شخص يشتغلوا من نفس الأساس','The individual website is under the broker’s own name. The company website is built on the company brand, shared units and team roles, so several people work from the same base')),
   (('الشركة بتدفع على إيه؟','What does the company pay for?'),('الموقع ووحدات الشركة ونشاط العملاء ببلاش. الشركة بتدفع على مشاريع السوق الأولي للمدن اللي تختارها، وعلى تحسين الوحدات والخدمات الاختيارية لو احتاجتها','The website, company units and client activity are free. The company pays for primary-market projects in the cities it chooses, and for unit enhancement and optional services if it needs them')),
   (('مين بيدير الداتا والوحدات؟','Who manages the data and units?'),('إستاڤو بتتابع داتا المشاريع المختارة من مصادرها. الوحدات اللي الشركة بتدخلها بتفضل مسؤوليتها في المراجعة والتحديث، إلا لو فيه خدمة إدخال متفق عليها','Estavo follows the selected project data from its sources. Units the company enters remain its responsibility to review and update, unless an entry service is agreed')),
   (('نقدر نربط حساب <bdi>Meta</bdi> بتاع الشركة؟','Can we connect the company’s Meta account?'),('أيوه. الأحداث المدعومة والمسموح بيها بتوصل لحساب الشركة، والملكية والجمهور والميزانية بيفضلوا قرار الشركة','Yes. Supported and permitted events reach the company’s account, and ownership, audiences and budget remain the company’s decision')),
   (('لو عندنا موقع أو منصة بالفعل؟','What if we already have a website or platform?'),('تقدر تكمل بموقع على إستاڤو جنبه، أو تحتفظ بمنصتك وتناقش ربط الداتا كنطاق مخصص','You can run an Estavo website beside it, or keep your platform and discuss a custom data connection')),
  ]),
 ],
 close=dict(h2=('ابدأ موقع شركتك ببلاش، وخلي الفريق كله يبعت منه','Start your company website free, and have the whole team send from it'),cta=('اعمل موقع شركتك ببلاش','Create your company website free')))
write(P)
