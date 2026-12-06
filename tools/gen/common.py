import sys, os; sys.path.insert(0,'/tmp/gen'); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
EYE='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2 12s3.6-6.5 10-6.5S22 12 22 12s-3.6 6.5-10 6.5S2 12 2 12Z" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="12" r="3" fill="currentColor"/></svg>'
def tt(ar,a,e): return a if ar else e
def tile(src,label,kind=''): return '<span class="k-tile">'+img(src)+chip(label,kind)+'</span>'
def wa(t): return '<span class="k-wa">'+T(t)+'</span>'
def end(c): return c.replace('k-chip','k-chip k-end',1)
def chk(t): return row('<b class="k-check">✓</b>',S(t))
def wrap(*c): return '<span class="k-wrap">'+''.join(c)+'</span>'
def g3(*c,cls=''): return '<span class="k-grid3'+(' '+cls if cls else '')+'">'+''.join(c)+'</span>'
def g2(*c,cls=''): return '<span class="k-grid2'+(' '+cls if cls else '')+'">'+''.join(c)+'</span>'
A,B,C='home/project-a.webp','pillars/project-kin.webp','home/project-c.webp'
