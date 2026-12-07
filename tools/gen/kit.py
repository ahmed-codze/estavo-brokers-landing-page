# Page kit: builds simple, pictured product pages in AR + EN.
import json
GO='https://estavo-brokers.com/website/'
WA='https://wa.me/201069528393'
def img(src,w=640,h=400,cls=''):
    c=(' class="'+cls+'"') if cls else ''
    return '<img'+c+' src="/assets/img/'+src+'" width="'+str(w)+'" height="'+str(h)+'" alt="" loading="lazy" decoding="async">'
def L(x): return '<bdi dir="ltr">'+str(x)+'</bdi>'
def pic(inner,extra=''): return '<div class="pk-pic sc'+extra+'" aria-hidden="true"><span class="sc__in">'+inner+'</span></div>'
def photo_pic(src,pos,inner): return '<div class="pk-pic pk-pic--big pk-pic--photo sc" aria-hidden="true"><img class="pk-photo" src="/assets/img/'+src+'" width="800" height="533" alt="" loading="lazy" decoding="async" style="object-position:'+pos+'"><span class="sc__in">'+inner+'</span></div>'
def hero_art(inner,ex): return '<figure class="pk-art es-service-hero-art" aria-hidden="true"><div class="pk-art__card'+(' pk-stage' if inner.startswith('<span class="k-stage') else '')+' sc"><span class="sc__in">'+inner+'</span></div><figcaption class="pd-ex">'+ex+'</figcaption></figure>'
def card(*parts,cls=''): return '<span class="k-card'+(' '+cls if cls else '')+'">'+''.join(parts)+'</span>'
def row(*parts,cls=''): return '<span class="k-row'+(' '+cls if cls else '')+'">'+''.join(parts)+'</span>'
def col(*parts,cls=''): return '<span class="k-col'+(' '+cls if cls else '')+'">'+''.join(parts)+'</span>'
def chip(t,kind=''): return '<span class="k-chip'+(' k-chip--'+kind if kind else '')+'">'+t+'</span>'
def _ic(d): return '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'+d+'</svg>'
ICONS={'AI':_ic('<path d="M12 3l1.900 5.100L19 10l-5.100 1.900L12 17l-1.900-5.100L5 10l5.100-1.900z"/><path d="M19 16v4M17 18h4"/>'),
 'Q':_ic('<path d="M4 5h16v11H9l-5 4z"/><path d="M9.500 9.500a2.500 2.500 0 1 1 3.500 2.300c-.700.300-1 .800-1 1.400"/>'),
 'PLAN':_ic('<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M9 3v4M15 3v4"/>'),
 'SEEN':_ic('<path d="M2 13l4 4 8-9M10 16l1.500 1.500L21 8"/>'),
 'CLOCK':_ic('<circle cx="12" cy="12" r="8.500"/><path d="M12 7.500V12l3 2"/>'),
 'OK':_ic('<path d="M5 12.500l4.500 4.500L19 7.500"/>'),
 'DOC':_ic('<path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4M10 13h5M10 17h5"/>'),
 'ADS':_ic('<path d="M4 10v4h3l8 4V6l-8 4z"/><path d="M18 9.500a4 4 0 0 1 0 5"/>')}
ALIAS={'\u061f':'Q','?':'Q','\u066a':'PLAN','%':'PLAN','\u2713\u2713':'SEEN','24':'CLOCK','\u2713':'OK'}
PERSON={'\u0623':1,'A':1,'\u0645':2,'M':2,'\u0625':2,'Y':2,'\u0633':3,'S':3,'\u0646':4,'N':4,'\u0643':5,'K':5,'\u0648':5,'F':6}
def av(letter,kind=''):
    k=ALIAS.get(letter,letter)
    if 'PDF' in k: k='DOC'
    if k in ICONS: letter=ICONS[k]
    elif k in PERSON: return '<i class="k-av k-av--img"><img class="dm" src="/assets/img/demo/person-%d.svg" width="48" height="48" alt=""></i>'%PERSON[k]
    return '<i class="k-av'+(' k-av--'+kind if kind else '')+'">'+letter+'</i>'
def klogo(letter,sm=False):
    n={'\u0634':'logo-company','B':'logo-company','\u062e':'co-3','K':'co-3','\u0633':'co-2','S':'co-2','\u064a':'co-5','Y':'co-5','\u0644':'co-4','L':'co-4'}.get(letter,'logo-nour')
    return '<i class="k-logo'+(' k-logo--sm' if sm else '')+'"><img class="dm" src="/assets/img/demo/%s.svg" width="48" height="48" alt=""></i>'%n
def face(): return img('pillars/branding.webp',800,450,'k-face')
def T(t): return '<b class="k-t">'+t+'</b>'
def S(t): return '<small class="k-s">'+t+'</small>'
def ts(t,s): return '<span class="k-ts">'+T(t)+S(s)+'</span>'

def page(P,lang):
    ar=lang=='ar'
    def t(x): return x[0] if ar else x[1]
    ex=t(('مثال توضيحي','Example'))
    out=[]
    h=P['hero']
    btn2=''
    if h.get('second'):
        lab,href,track,pos=h['second']
        btn2='<a href="'+(t(href) if isinstance(href,tuple) else href)+'" class="es-button es-button--secondary"'+(' data-track="'+track+'" data-position="'+pos+'"' if track else '')+'>'+t(lab)+'</a>'
    out.append('        <!-- '+P['name']+' — '+('Arabic' if ar else 'English')+' source template (Dec 2026 pictured rewrite). -->\n'
      '        <section class="es-hero es-service-hero pk-hero" aria-labelledby="hero-h"><div class="es-container"><div class="es-hero__copy" data-reveal><span class="es-eyebrow">'+t(h['eyebrow'])+'</span><h1 id="hero-h">'+t(h['h1'])+'</h1><p class="es-lead">'+t(h['lead'])+'</p><div class="es-cluster es-cluster--actions"><a href="'+GO+'" class="es-button es-button--primary" data-track="website_preview_started" data-position="hero">'+t(h['cta'])+'</a>'+btn2+'</div><p class="pk-note">'+t(h['note'])+'</p></div>\n'+hero_art(h['art'](ar),ex)+'</div></section>')
    n=0
    for s in P['sections']:
        n+=1; k=s['type']; hid=s.get('id','s%d-h'%n); mist=' es-section--mist' if n%2==1 else ''
        head='<div class="es-section-head" data-reveal>'+('<span class="es-eyebrow">'+t(s['eyebrow'])+'</span>' if s.get('eyebrow') else '')+'<h2 id="'+hid+'">'+t(s['h2'])+'</h2>'+('<p class="es-lead">'+t(s['lead'])+'</p>' if s.get('lead') else '')+'</div>'
        body=''
        if k=='cards':
            g='es-grid-2' if len(s['cards'])%2==0 and len(s['cards'])!=3 else 'es-grid-3'
            body='<div class="'+g+' es-mt-8" data-reveal-stagger>'+''.join('<article class="es-panel pk-panel">'+pic(c[0](ar))+'<h3>'+t(c[1])+'</h3><p>'+t(c[2])+'</p>'+(('<a class="es-text-link pk-link" href="'+(c[3][0] if ar else c[3][1])+'">'+t(c[3][2])+'</a>') if len(c)>3 else '')+'</article>' for c in s['cards'])+'</div>'
            if s.get('after'): body+='<p class="pk-after" data-reveal>'+t(s['after'])+'</p>'
        elif k=='steps':
            body='<div class="'+('pk-steps-col' if s.get('photo') else 'es-grid-3 es-mt-8')+'" data-reveal-stagger>'+''.join('<article class="es-panel pk-step"><span class="pk-step__n">'+str(i+1)+'</span><h3>'+t(c[0])+'</h3><p>'+t(c[1])+'</p></article>' for i,c in enumerate(s['steps']))+'</div>'
            if s.get('photo'): body='<div class="pk-steps-photo es-mt-8">'+body+photo_pic(s['photo'][0],s['photo'][1],s['photo'][2](ar))+'</div>'
            body+='<div class="pk-center es-mt-8" data-reveal><a href="'+GO+'" class="es-button es-button--primary" data-track="website_preview_started" data-position="workflow">'+t(s['cta'])+'</a></div>'
        elif k=='lists':
            body='<div class="es-grid-'+str(len(s['lists']))+' es-mt-8" data-reveal-stagger>'+''.join('<article class="es-panel pk-list'+(' pk-list--no' if l.get('no') else '')+'"><h3>'+t(l['title'])+'</h3>'+('<p class="pk-list__sub">'+t(l['sub'])+'</p>' if l.get('sub') else '')+'<ul class="es-check-list">'+''.join('<li>'+t(i)+'</li>' for i in l['items'])+'</ul></article>' for l in s['lists'])+'</div>'
            if s.get('after'): body+='<p class="pk-after" data-reveal>'+t(s['after'])+'</p>'
        elif k=='split':
            body='<div class="pk-split es-mt-8"><div class="pk-split__copy" data-reveal>'+''.join('<p>'+t(p)+'</p>' for p in s.get('ps',[]))+('<ul class="es-check-list">'+''.join('<li>'+t(i)+'</li>' for i in s['items'])+'</ul>' if s.get('items') else '')+('<p class="pk-note">'+t(s['note'])+'</p>' if s.get('note') else '')+'</div>'+(photo_pic(s['photo'][0],s['photo'][1],s['art'](ar)) if s.get('photo') else pic(s['art'](ar),' pk-pic--big'))+'</div>'
        elif k=='faq':
            body='<div class="es-faq es-mt-8" data-exclusive-details data-reveal>'+''.join('<details'+(' open' if i==0 else '')+'><summary>'+t(q)+'</summary><p>'+t(a)+'</p></details>' for i,(q,a) in enumerate(s['faqs']))+'</div>'
            ld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":strip(t(q)),"acceptedAnswer":{"@type":"Answer","text":strip(t(a))}} for q,a in s['faqs']]}
            out.append('        <section class="es-section'+mist+'" aria-labelledby="faq-h"><div class="es-container es-container--reading"><div class="es-section-head" data-reveal><h2 id="faq-h">'+t(s['h2'])+'</h2></div>'+body+'</div></section>\n        <script type="application/ld+json">\n'+json.dumps(ld,ensure_ascii=False,indent=2)+'\n        </script>')
            continue
        out.append('        <section class="es-section'+mist+'" aria-labelledby="'+hid+'"><div class="es-container">'+head+body+'</div></section>')
    c=P['close']
    out.append('        <section class="es-section es-dark pk-close" aria-labelledby="close-h"><img class="pk-close__bg" src="/assets/img/estavo-courtyard-v1.webp" width="1536" height="1024" alt="" loading="lazy" decoding="async"><div class="es-container es-close"><div data-reveal><h2 id="close-h">'+t(c['h2'])+'</h2><div class="es-button-row es-mt-6"><a href="'+GO+'" class="es-button es-button--light" data-track="website_preview_started" data-position="close">'+t(c['cta'])+'</a><a href="'+WA+'" class="es-button es-button--secondary" data-track="whatsapp_clicked" data-position="'+P['key']+'_close">'+t(('كلمنا على <bdi>WhatsApp</bdi>','Message us on WhatsApp'))+'</a></div></div></div></section>')
    return '\n'.join(out)+'\n'
import re
def strip(x): return re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',x)).strip()
def write(P):
    for lang in ('ar','en'):
        open('tools/pages/%s.%s.html'%(P['key'],lang),'w').write(page(P,lang))
