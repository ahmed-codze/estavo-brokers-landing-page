from common import *
import stage
MK='https://brokers.estavo.space/go/?ref=default-landing-page-market'
def a_hero(ar):
    return col(card(row('<i class="k-logo">'+tt(ar,'ن','N')+'</i>',ts(tt(ar,'نور العقارية','Nour Realty'),L('yourname.estavo.site'))),
        g3(tile(A,L('8.4M'),'dark'),tile(B,L('10.37M'),'dark'),tile(C,L('15.2M'),'dark')),cls='k-col k-w24'),
        row(chip(tt(ar,'السوق','Market'),'dark'),chip(tt(ar,'موقعك','Your website')),chip(tt(ar,'تحسين الوحدات','Unit enhancement'),'green')),cls='k-w24')
def a_market(ar):
    return card(row(T(tt(ar,'مشروع ب','Project B')),end(chip(tt(ar,'الأنسب للطلب','Best match'),'green'))),
        g3(*['<span class="k-ts"><b class="k-big">'+b+'</b>'+S(s)+'</span>' for b,s in ((L('8.0M'),tt(ar,'السعر','Price')),(L('1.2M'),tt(ar,'المقدم','Down')),(tt(ar,'7 سنين','7 yrs'),tt(ar,'التقسيط','Instalments')))]),cls='k-col k-w20')
def a_pdf(ar):
    return col(wa(tt(ar,'عايز ٣ غرف في التجمع، مقدم أقل','3-bed in New Cairo, lower down payment')),
        card(row(av(L('PDF'),'navy'),ts(tt(ar,'عرض مشروع ب','Project B offer'),tt(ar,'باسمك ورقمك','With your name and number'))),cls='k-card--dark'),cls='k-w20')
def a_enh(ar):
    return g2('<span class="k-tile">'+img(A,640,400,'k-mute')+chip(tt(ar,'قبل','Before'))+'</span>',tile(A,tt(ar,'بعد','After'),'green'),cls='k-w20')
def a_news(ar):
    return col(card(row(chip(tt(ar,'إطلاق جديد','New launch'),'green'),ts(tt(ar,'مشروع جديد في التجمع','New project in New Cairo'),tt(ar,'النهارده','Today')))),
        card(row(chip(tt(ar,'خطة دفع','Payment plan')),ts(tt(ar,'تقسيط على ٨ سنين','Instalments over 8 years'),tt(ar,'امبارح','Yesterday')))),cls='k-w24')
def a_site(ar):
    return card(row('<i class="k-logo">'+tt(ar,'ن','N')+'</i>',ts(tt(ar,'نور العقارية','Nour Realty'),L('yourname.estavo.site'))),
        g3(tile(A,L('8.4M'),'dark'),tile(B,L('10.37M'),'dark'),tile(C,L('15.2M'),'dark')),cls='k-col k-w24')
def a_co(ar):
    return col(card(row('<i class="k-logo">'+tt(ar,'ش','B')+'</i>',ts(tt(ar,'شركتك العقارية','Your Brokerage'),L('yourcompany.com')))),
        row(av(tt(ar,'م','M'),'navy'),av(tt(ar,'س','S')),av(tt(ar,'ن','N')),chip(tt(ar,'الفريق كله من موقع واحد','The whole team on one website'),'dark')),cls='k-w24')
def a_act(ar):
    return col(card(row(av(EYE,'green'),ts(tt(ar,'فتح الوحدة ٣ مرات','Opened the unit three times'),tt(ar,'وبص على خطة الدفع','and viewed the payment plan')))),
        card(row(av('؟' if ar else '?'),ts(tt(ar,'سأل: مدة التقسيط كام؟','Asked: how long are the instalments?'),tt(ar,'من موقعك','From your website')))),cls='k-w24')
def lk(a,e,la,le): return (a,e,(la,le))
P=dict(key='examples',name='Examples',
 hero=dict(eyebrow=('أمثلة','Examples'),
  h1=('شوف إستاڤو شغال قبل ما تبدأ','See Estavo working before you start'),
  lead=('أمثلة للسوق وموقعك وتحسين الوحدات. اختار اللي يخص شغلك وافتح صفحته','Examples of the market, your website and unit enhancement. Pick what fits your work and open its page'),
  cta=('اعمل موقعك ببلاش','Create your free website'),
  second=(('تصفح السوق مجانا','Browse the market free'),MK,'market_opened','hero'),
  note=('كل الأمثلة توضيحية بأسماء وأرقام للعرض بس','All examples are illustrations, with names and numbers for display only'),
  art=stage.examples),
 sections=[
  dict(type='cards',eyebrow=('السوق','The market'),h2=('من طلب العميل للمقارنة والعرض','From the client’s request to the comparison and the offer'),cards=[
   (a_market,('البحث والمقارنة','Search and compare'),('طلب العميل يتحول لمشاريع مطابقة، ومقارنة بالسعر والمقدم والتقسيط','The client’s request turns into matching projects, compared by price, down payment and instalments'),lk('/market/#compare','/market/en.html#compare','شوف المقارنة','See the comparison')),
   (a_pdf,('مساعد البروكر وعرض <bdi>PDF</bdi>','Broker assistant and PDF offer'),('اكتب طلب العميل، وخد رد من داتا السوق وعرض <bdi>PDF</bdi> باسمك','Write the client’s request and get an answer from market data and a PDF offer under your name'),lk('/broker-ai/','/broker-ai/en.html','شوف مساعد البروكر','See the broker assistant')),
   (a_news,('أخبار السوق','Market news'),('الإطلاقات الجديدة وتحديثات خطط الدفع كل يوم','New launches and payment-plan updates every day'),lk('/insights/','/insights/en.html','شوف أخبار السوق','See market news')),
  ]),
  dict(type='cards',eyebrow=('موقعك ووحداتك','Your website and units'),h2=('موقع باسمك أو باسم شركتك، عليه وحداتك','A website under your name or your company’s, with your units'),cards=[
   (a_site,('موقع البروكر','Broker website'),('موقع باسمك عليه وحداتك، تعاينه في حوالي ٥ دقايق','A website under your name with your units, previewed in around five minutes'),lk('/websites/','/websites/en.html','شوف موقع البروكر','See the broker website')),
   (a_co,('موقع الشركة','Company website'),('براند واحد ووحدات مشتركة وصلاحيات للفريق','One brand, shared units and team permissions'),lk('/enterprise/','/enterprise/en.html','شوف موقع الشركة','See the company website')),
   (a_enh,('تحسين الوحدات','Unit enhancement'),('صور محسنة وجولات افتراضية للوحدة بالـ <bdi>AI</bdi>','Enhanced photos and virtual tours of the unit with AI'),lk('/enhance/','/enhance/en.html','شوف تحسين الوحدات','See unit enhancement')),
   (a_act,('نشاط عملاءك','Client activity'),('اعرف كل عميل فتح إيه ورجع كام مرة وسأل عن إيه','See what each client opened, how often they came back and what they asked'),lk('/marketing/','/marketing/en.html','شوف نشاط العملاء','See client activity')),
  ]),
 ],
 close=dict(h2=('اختار اللي يخص شغلك وابدأ ببلاش','Pick what fits your work and start free'),cta=('اعمل موقعك ببلاش','Create your free website')))
write(P)
