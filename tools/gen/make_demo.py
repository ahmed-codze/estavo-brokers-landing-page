# Builds the demo logo + avatar set (assets/img/demo) and swaps letter placeholders for them.
import os, re, glob
D='assets/img/demo'; os.makedirs(D,exist_ok=True)
def w(n,s): open(os.path.join(D,n),'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48">'+s+'</svg>\n')
def bg(c,r=11): return '<rect width="48" height="48" rx="%d" fill="%s"/>'%(r,c)
# brand logos
w('logo-nour.svg',bg('#163e69')+'<path d="M13 36V23a11 11 0 0 1 22 0v13h-6V23a5 5 0 0 0-10 0v13z" fill="#fff"/><circle cx="24" cy="24" r="2.6" fill="#f2b233"/><rect x="11" y="36" width="26" height="2.4" rx="1.2" fill="#f2b233"/>')
w('logo-company.svg',bg('#0f2a47')+'<rect x="11" y="24" width="7" height="13" rx="1.2" fill="#fff"/><rect x="20.5" y="16" width="7" height="21" rx="1.2" fill="#fff"/><rect x="30" y="10" width="7" height="27" rx="1.2" fill="#f2b233"/>')
w('logo-dev.svg',bg('#1f6f8b')+'<path d="M9 37V25l7-5v6l7-9v9l7-6v17z" fill="#fff"/><rect x="33" y="14" width="6" height="23" rx="1" fill="#fff" opacity=".7"/>')
marks=[('#b23a2e','<path d="M24 11 37 22v15H11V22z" fill="none" stroke="#fff" stroke-width="3.2" stroke-linejoin="round"/><rect x="21" y="27" width="6" height="10" fill="#fff"/>'),
 ('#1f6f8b','<path d="M24 9l13 7.5v15L24 39l-13-7.5v-15z" fill="none" stroke="#fff" stroke-width="3.2" stroke-linejoin="round"/><circle cx="24" cy="24" r="4" fill="#fff"/>'),
 ('#2d6a4f','<rect x="11" y="11" width="17" height="17" rx="2.5" fill="#fff" opacity=".55"/><rect x="20" y="20" width="17" height="17" rx="2.5" fill="#fff"/>'),
 ('#6b4fa3','<circle cx="24" cy="24" r="12" fill="none" stroke="#fff" stroke-width="3.4"/><path d="M24 12v24M12 24h24" stroke="#fff" stroke-width="2.4"/>'),
 ('#b9770e','<path d="M24 9l15 15-15 15L9 24z" fill="#fff"/><path d="M24 17l7 7-7 7-7-7z" fill="#b9770e"/>'),
 ('#34495e','<path d="M11 35 24 13l13 22z" fill="none" stroke="#fff" stroke-width="3.2" stroke-linejoin="round"/><path d="M18 35h12" stroke="#f2b233" stroke-width="3.2" stroke-linecap="round"/>')]
for i,(c,m) in enumerate(marks,1): w('co-%d.svg'%i,bg(c)+m)
# people: flat professional avatars
def person(tint,suit,skin,hair,kind):
    s='<circle cx="24" cy="24" r="24" fill="%s"/>'%tint
    s+='<path d="M7 48c0-10 7.5-16.5 17-16.5S41 38 41 48z" fill="%s"/>'%suit
    if kind=='hijab':
        s+='<path d="M12.5 23c0-8.5 5-14 11.5-14s11.5 5.500 11.500 14c0 6.500-2.500 11-5 13.500h-13c-2.500-2.500-5-7-5-13.500z" fill="%s"/><ellipse cx="24" cy="21.500" rx="6.200" ry="7.400" fill="%s"/>'%(hair,skin)
    else:
        s+='<path d="M20.500 27h7v6.500l-3.500 3-3.500-3z" fill="%s"/>'%skin
        if kind=='long': s+='<path d="M13.500 21c0-7.500 4.500-12 10.500-12s10.500 4.500 10.500 12v11h-4.500V20h-12v12h-4.500z" fill="%s"/>'%hair
        s+='<circle cx="24" cy="20" r="8.200" fill="%s"/>'%skin
        if kind=='long': s+='<path d="M15.800 19.500c1-5 4.200-8 8.200-8s7.200 3 8.200 8c-3-.5-6-2-8.200-4.500-2.200 2.500-5.200 4-8.200 4.500z" fill="%s"/>'%hair
        else: s+='<path d="M15.600 18.500c.4-5.500 3.900-8.800 8.400-8.800s8 3.300 8.400 8.800c-2.600-1-4.600-2.600-5.800-4.600-2.600 2.400-6.400 4-11 4.600z" fill="%s"/>'%hair
        if kind=='beard': s+='<path d="M16.400 21.500c.6 4.500 3.600 7.300 7.600 7.300s7-2.800 7.600-7.300c-1.600 2.200-4.400 3.400-7.600 3.400s-6-1.200-7.600-3.400z" fill="%s"/>'%hair
        if kind!='long': s+='<path d="M20.500 33.500l3.500 3 3.500-3 1.800 2.200-5.300 8.300-5.300-8.300z" fill="#fff"/><path d="M23 36.500h2l1 7.500-2 2.500-2-2.500z" fill="%s"/>'%hair
    return s
P=[('#dfe9f7','#163e69','#e0b08a','#2b2118','short'),('#e6eef5','#34495e','#c98f62','#1c1612','beard'),('#f3e9df','#7a4a3a','#e6bb98','#3a2a20','long'),
   ('#e3f1ea','#2d6a4f','#e0b08a','#1f6f8b','hijab'),('#ece8f6','#0f2a47','#d39f76','#241a12','short'),('#f6ece2','#8a5a2b','#e6bb98','#163e69','hijab')]
for i,p in enumerate(P,1): w('person-%d.svg'%i,person(*p))

# swap letter placeholders in the hand-written templates
L=r'(?:<bdi[^>]*>)?(?:[ء-ي]ـ?|[A-Z])(?:</bdi>)?'
def dm(src,root): return '<img class="dm" src="'+root+'assets/img/demo/'+src+'" width="48" height="48" alt="">'
def cyc(prefix,n,root):
    c=[0]
    def f(m):
        c[0]+=1; return m.group(1)+dm('%s-%d.svg'%(prefix,(c[0]-1)%n+1),root)+m.group(2)
    return f
for f in glob.glob('tools/home/*.html')+glob.glob('tools/pages/*.html'):
    s=o=open(f).read(); root='' if '/home/' in f else '/'
    s=re.sub(r'(<b class="ws-logo"><i>)'+L+r'(</i>)',lambda m:m.group(1)+dm('logo-nour.svg',root)+m.group(2),s)
    s=re.sub(r'(builder-controls__head"><i>)'+L+r'(</i>)',lambda m:m.group(1)+dm('logo-nour.svg',root)+m.group(2),s)
    s=re.sub(r'(<span class="pod"[^>]*>(?:<u>.*?</u>)?<i>)'+L+r'(</i>)',cyc('person',6,root),s)
    s=re.sub(r'(<span class="pd-app__logo">)'+L+r'(</span>)',lambda m:m.group(1)+dm('logo-dev.svg',root)+m.group(2),s)
    s=re.sub(r'(<span class="dv-mini__head"><i>)'+L+r'(</i>)',lambda m:m.group(1)+dm('co-2.svg',root)+m.group(2),s)
    def tiles(m):
        c=[0]
        def g(n): c[0]+=1; return '<i>'+dm('co-%d.svg'%((c[0]-1)%6+1),root)+'</i>'
        return m.group(1)+re.sub(r'<i>'+L+r'</i>',g,m.group(2))+m.group(3)
    s=re.sub(r'(<span class="dv-mini__tiles">)(.*?)(</span>)',tiles,s,flags=re.S)
    if s!=o: open(f,'w').write(s); print('swapped',f)
