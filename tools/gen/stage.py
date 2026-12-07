from common import *
D='home/project-b.webp'
def win(url,body): return '<span class="k-win"><span class="k-win__bar"><i></i><i></i><i></i><span class="k-url">'+L(url)+'</span></span><span class="k-win__body">'+body+'</span></span>'
def unit(src,t,m,p): return '<span class="k-unit">'+img(src)+'<span class="k-unit__b">'+T(t)+S(m)+'<b class="k-price">'+p+'</b></span></span>'
def site_body(ar,letter,name,title,sub):
    egp=tt(ar,'ج.م','EGP')
    return (row(klogo(letter,True),T(name),'<span class="k-nav">'+S(tt(ar,'المشاريع','Projects'))+S(tt(ar,'الوحدات','Units'))+chip(tt(ar,'تواصل','Contact'),'dark')+'</span>')
        +'<span class="k-banner">'+img(C,1200,675)+'<span class="k-banner__t"><b>'+title+'</b><small>'+sub+'</small></span></span>'
        +'<span class="k-units">'+unit(A,tt(ar,'شقة ٣ غرف','3-bed apartment'),tt(ar,'التجمع · تقسيط ٨ سنين','New Cairo · 8-yr plan'),L('8.4M')+' '+egp)
        +unit(B,tt(ar,'تاون هاوس','Townhouse'),tt(ar,'الشيخ زايد · استلام 2029','Sheikh Zayed · 2029'),L('10.37M')+' '+egp)
        +unit(D,tt(ar,'فيلا مستقلة','Standalone villa'),tt(ar,'الساحل · جاهزة','North Coast · ready'),L('15.2M')+' '+egp)+'</span>')
def phone(title,sub,*msgs,kind='wa'):
    return '<span class="k-phone k-phone--'+kind+'"><span class="k-phone__scr"><span class="k-phone__top">'+av('AI' if kind=='ai' else title[0],'navy' if kind!='wa' else '')+ts(title,sub)+'</span><span class="k-phone__msgs">'+''.join(msgs)+'</span></span></span>'
def out(t,pre=''): return '<span class="k-msg k-msg--out">'+pre+'<span>'+t+'</span></span>'
def inc(t,pre=''): return '<span class="k-msg">'+pre+'<span>'+t+'</span></span>'
def link(src,t,host): return '<span class="k-link">'+img(src)+'<b>'+t+'</b><small>'+L(host)+'</small></span>'
def fl(pos,inner): return '<span class="k-float k-float--'+pos+'">'+inner+'</span>'
def stage(*parts):
    j=''.join(parts)
    return '<span class="k-stage'+(' k-stage--ph' if 'k-phone' in j else '')+'">'+j+'</span>'

def enterprise(ar):
    return stage(win('yourcompany.com',site_body(ar,tt(ar,'ش','B'),tt(ar,'شركتك العقارية','Your Brokerage'),tt(ar,'وحدات ومشاريع شركتك في مكان واحد','Your company’s units and projects in one place'),tt(ar,'القاهرة الجديدة · الشيخ زايد · الساحل','New Cairo · Sheikh Zayed · North Coast'))),
        phone(tt(ar,'أحمد','Ahmed'),tt(ar,'عميل','Client'),
            out(tt(ar,'دي الوحدة اللي كلمتك عنها','This is the unit I told you about'),link(A,tt(ar,'شقة ٣ غرف · التجمع','3-bed · New Cairo'),'yourcompany.com')),
            inc(tt(ar,'تمام، هشوفها','Great, I will take a look'))),
        fl('a',card(row(av(EYE,'green'),ts(tt(ar,'أحمد فتح الوحدة ٣ مرات','Ahmed opened it three times'),tt(ar,'وبص على خطة الدفع','and viewed the payment plan'))))),
        fl('b',card(row(av(tt(ar,'م','M'),'navy'),av(tt(ar,'س','S')),av(tt(ar,'ن','N')),ts(tt(ar,'٣ سيلز','3 agents'),tt(ar,'بيبعتوا من نفس الموقع','send from one website'))))))

def crow(letter,name,what,visits,on=False,kind='green'):
    return '<span class="k-crow'+(' k-crow--on' if on else '')+'">'+av(letter,'navy' if on else '')+ts(name,what)+end(chip(visits,kind))+'</span>'
def marketing(ar):
    body=(row(T(tt(ar,'نشاط عملاءك','Client activity')),end(chip(tt(ar,'النهارده','Today'),'green')))
        +crow(tt(ar,'أ','A'),tt(ar,'أحمد','Ahmed'),tt(ar,'فتح شقة ٣ غرف · التجمع','Opened 3-bed · New Cairo'),tt(ar,'٣ زيارات','3 visits'),True)
        +crow('F',tt(ar,'منى','Mona'),tt(ar,'فتحت تاون هاوس · زايد','Opened townhouse · Zayed'),tt(ar,'زيارتين','2 visits'))
        +crow(tt(ar,'ك','K'),tt(ar,'كريم','Karim'),tt(ar,'ما فتحش اللينك','Has not opened it'),tt(ar,'لسه','Not yet'),False,'warn')
        +'<span class="k-detail">'+g3(*['<span class="k-ts"><b class="k-big">'+b+'</b>'+S(s)+'</span>' for b,s in ((tt(ar,'٣','3'),tt(ar,'زيارات','Visits')),(tt(ar,'٢','2'),tt(ar,'خطة الدفع','Payment plan')),(tt(ar,'١','1'),tt(ar,'سؤال','Question')))])
        +'<span class="k-bars"><i style="block-size:35%"></i><i style="block-size:12%"></i><i class="on" style="block-size:60%"></i><i style="block-size:12%"></i><i style="block-size:12%"></i><i class="on" style="block-size:100%"></i><i style="block-size:12%"></i></span></span>')
    return stage(win('yourname.estavo.site',body),
        phone(tt(ar,'أحمد','Ahmed'),tt(ar,'عميل','Client'),
            out(tt(ar,'دي الوحدة اللي كلمتك عنها','This is the unit I told you about'),link(A,tt(ar,'شقة ٣ غرف · التجمع','3-bed · New Cairo'),'yourname.estavo.site')),
            out(tt(ar,'ومعاها خطة الدفع','with its payment plan'))),
        fl('a',card(row(av('✓✓'),ts(tt(ar,'الواتساب: شاف','WhatsApp: seen'),tt(ar,'وبس','and nothing more'))))),
        fl('b',card(row(av(EYE,'green'),ts(tt(ar,'موقعك: فتحها ٣ مرات','Your website: opened 3 times'),tt(ar,'وسأل عن مدة التقسيط','and asked about instalments'))),cls='k-card--dark')))

def ai(ar):
    return stage(win('yourname.estavo.site',site_body(ar,tt(ar,'س','S'),tt(ar,'سلمى هومز','Salma Homes'),tt(ar,'دور على وحدتك مع سلمى هومز','Find your unit with Salma Homes'),tt(ar,'اسأل المساعد عن أي وحدة','Ask the assistant about any unit'))),
        phone(tt(ar,'مساعد سلمى','Salma assistant'),tt(ar,'بيرد دلوقتي','Replying now'),
            out(tt(ar,'عايز ٣ غرف في التجمع تقسيط','3-bed in New Cairo, instalments')),
            inc(tt(ar,'الميزانية تقريبا كام؟','Roughly what budget?')),
            out(tt(ar,'لحد ١٠ مليون','Up to 10 million')),
            inc(tt(ar,'عندنا اختيارين مناسبين','We have two matching options'),link(A,tt(ar,'شقة ٣ غرف · التجمع','3-bed · New Cairo'),'8.4M')),kind='ai'),
        fl('a',card(row(av('24','green'),ts(tt(ar,'بيرد في أي وقت','Answers at any time'),tt(ar,'من وحدات موقعك بس','Only from your website’s units'))))),
        fl('b',card(row(av('✓','navy'),ts(tt(ar,'العميل يكمل معاك','The client continues with you'),tt(ar,'وإنت عارف طلبه','and you know the request'))),cls='k-card--dark')))

def meta(ar):
    ev=card(row(av('ADS','navy'),ts(tt(ar,'حسابك على','Your account on')+' '+L('Meta'),tt(ar,'أحداث من موقعك','Events from your website')),end(chip(tt(ar,'ملكك','Yours'),'gold'))),
        chk(tt(ar,'مشاهدة مشروع · التجمع','Project viewed · New Cairo')),chk(tt(ar,'اختيار منطقة · الشيخ زايد','Area selected · Sheikh Zayed')),chk(tt(ar,'طلب تواصل','Contact request')),cls='k-col')
    return stage(win('yourname.estavo.site',site_body(ar,tt(ar,'ي','Y'),tt(ar,'يوسف العقارية','Youssef Realty'),tt(ar,'وحدات ومشاريع يوسف العقارية','Youssef Realty units and projects'),tt(ar,'القاهرة الجديدة · الشيخ زايد · الساحل','New Cairo · Sheikh Zayed · North Coast'))),
        fl('c',ev),
        fl('a',card(row(av(EYE,'green'),ts(tt(ar,'زائر فتح شقة التجمع','A visitor opened the New Cairo unit'),tt(ar,'الحدث اتبعت باسمه','The event was sent by name'))))))

def examples(ar):
    return stage(win('yourname.estavo.site',site_body(ar,tt(ar,'ل','L'),tt(ar,'ليلى للعقارات','Layla Properties'),tt(ar,'وحدات ومشاريع ليلى للعقارات','Layla Properties units and projects'),tt(ar,'القاهرة الجديدة · الشيخ زايد · الساحل','New Cairo · Sheikh Zayed · North Coast'))),
        phone(tt(ar,'أحمد','Ahmed'),tt(ar,'عميل','Client'),
            out(tt(ar,'ده عرض المشروع باسمي','Here is the project offer under my name'),link(B,tt(ar,'عرض مشروع ب','Project B offer'),'PDF')),
            inc(tt(ar,'ممتاز، ابعتلي خطة الدفع','Great, send me the payment plan'))),
        fl('a',card(row(av(EYE,'green'),ts(tt(ar,'نشاط العميل','Client activity'),tt(ar,'فتح الوحدة ٣ مرات','Opened the unit three times'))))),
        fl('b',card(row(chip(tt(ar,'قبل','Before')),chip(tt(ar,'بعد','After'),'green'),ts(tt(ar,'تحسين الوحدات','Unit enhancement'),tt(ar,'صور محسنة بالـ','Enhanced photos with')+' '+L('AI'))))))
