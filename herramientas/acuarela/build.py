import sys; sys.path.insert(0,'/root/w/gen' if False else __import__('os').path.dirname(__file__))
from subjects import *
import os
LINE='#5A4A44'
def F_wash(id,seed,disp=9,rim=0.55):
    return f'''<filter id="{id}" x="-20%" y="-20%" width="140%" height="140%" color-interpolation-filters="sRGB">
 <feTurbulence type="fractalNoise" baseFrequency="0.028" numOctaves="3" seed="{seed}" result="w"/>
 <feDisplacementMap in="SourceGraphic" in2="w" scale="{disp}" xChannelSelector="R" yChannelSelector="G" result="s"/>
 <feTurbulence type="fractalNoise" baseFrequency="0.014" numOctaves="2" seed="{seed+20}" result="b"/>
 <feColorMatrix in="b" type="matrix" values="0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 1.8 0 0 0 -0.8" result="bw"/>
 <feComposite in="bw" in2="s" operator="in" result="bl"/>
 <feTurbulence type="fractalNoise" baseFrequency="0.4" numOctaves="2" seed="{seed+40}" result="g"/>
 <feColorMatrix in="g" type="matrix" values="0 0 0 0 0.35 0 0 0 0 0.3 0 0 0 0 0.3 1.1 0 0 0 -0.62" result="gd0"/><feGaussianBlur in="gd0" stdDeviation=".6" result="gd"/>
 <feComposite in="gd" in2="s" operator="in" result="gr"/>
 <feMorphology in="s" operator="erode" radius="2.5" result="e"/>
 <feGaussianBlur in="e" stdDeviation="2.5" result="eb"/>
 <feComposite in="s" in2="eb" operator="out" result="rim"/>
 <feColorMatrix in="rim" type="matrix" values=".72 0 0 0 0 0 .7 0 0 0 0 0 .74 0 0 0 0 0 {rim} 0" result="rd"/>
 <feComponentTransfer in="s" result="sa"><feFuncA type="linear" slope=".94"/></feComponentTransfer>
 <feMerge><feMergeNode in="sa"/><feMergeNode in="bl"/><feMergeNode in="gr"/><feMergeNode in="rd"/></feMerge>
</filter>'''
def F_simple(id,seed,disp):
    return f'''<filter id="{id}" x="-30%" y="-30%" width="160%" height="160%">
 <feTurbulence type="fractalNoise" baseFrequency="0.06" numOctaves="2" seed="{seed}" result="w"/>
 <feDisplacementMap in="SourceGraphic" in2="w" scale="{disp}" xChannelSelector="R" yChannelSelector="G"/></filter>'''
def F_pencil(id):
    return f'''<filter id="{id}" x="-10%" y="-10%" width="120%" height="120%">
 <feTurbulence type="fractalNoise" baseFrequency="0.04" numOctaves="2" seed="7" result="w"/>
 <feDisplacementMap in="SourceGraphic" in2="w" scale="3.5" xChannelSelector="R" yChannelSelector="G" result="s"/>
 <feTurbulence type="fractalNoise" baseFrequency="1.2" numOctaves="1" seed="9" result="g"/>
 <feColorMatrix in="g" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1.4 0.15" result="ga"/>
 <feComposite in="s" in2="ga" operator="in"/></filter>'''
def F_paper(id,seed,disp=3):
    # papel recortado pintado: vetas de pincel + borde de corte + sombrita suave
    return f'''<filter id="{id}" x="-20%" y="-20%" width="140%" height="140%" color-interpolation-filters="sRGB">
 <feTurbulence type="fractalNoise" baseFrequency="0.07" numOctaves="2" seed="{seed}" result="w"/>
 <feDisplacementMap in="SourceGraphic" in2="w" scale="{disp}" xChannelSelector="R" yChannelSelector="G" result="s"/>
 <feTurbulence type="fractalNoise" baseFrequency="{0.006+seed%3*0.002} {0.09+seed%4*0.02}" numOctaves="3" seed="{seed+5}" result="t"/>
 <feColorMatrix in="t" type="matrix" values="0.55 0 0 0 0.7 0.55 0 0 0 0.7 0.55 0 0 0 0.7 0 0 0 0 1" result="tg"/>
 <feBlend in="s" in2="tg" mode="multiply" result="m"/>
 <feTurbulence type="fractalNoise" baseFrequency="0.02 0.3" numOctaves="2" seed="{seed+9}" result="t2"/>
 <feColorMatrix in="t2" type="matrix" values="0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 1.1 0 0 0 -0.6" result="hl"/>
 <feComposite in="hl" in2="s" operator="in" result="hli"/>
 <feComposite in="m" in2="s" operator="in" result="mi"/>
 <feDropShadow in="s" dx="1.5" dy="2.5" stdDeviation="1.6" flood-color="#5a4030" flood-opacity=".22" result="sh"/>
 <feMerge><feMergeNode in="sh"/><feMergeNode in="mi"/><feMergeNode in="hli"/></feMerge>
</filter>'''
PAPER_BG='#FBF6EC'
def paper_overlay(w,h,op=.5):
    return f'''<filter id="grainf" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.75" numOctaves="3" seed="2"/>
 <feColorMatrix type="matrix" values="0 0 0 0 .5 0 0 0 0 .45 0 0 0 0 .4 0 0 0 -1.2 .75"/></filter>
 <rect width="{w}" height="{h}" filter="url(#grainf)" opacity="{op}" style="mix-blend-mode:multiply"/>'''

def defs(style):
    out=[]
    if style=='B':
        out+=[F_wash(f'w{i}',i*3+1) for i in range(6)]+[F_simple('det',4,2.5),F_simple('soft',5,6),F_pencil('pen')]
    if style=='C':
        out+=[F_paper(f'w{i}',i*7+2) for i in range(6)]+[F_simple('det',4,1.5),F_simple('soft',5,3)]
    return '<defs>'+''.join(out)+'</defs>'

def shape(tag,attrs,fill,flags,style,i):
    if 'l' in flags:
        if style=='B': return f'<{tag} {attrs} fill="none" stroke="{LINE}" stroke-width="2.6" stroke-linecap="round" filter="url(#pen)"/>'
        return f'<{tag} {attrs} fill="none" stroke="#4A3A36" stroke-width="5" stroke-linecap="round" filter="url(#det)"/>'
    if 'c' in flags: return f'<{tag} {attrs} fill="{fill}" opacity=".45" filter="url(#soft)"/>'
    if 'h' in flags: return f'<{tag} {attrs} fill="{fill}" opacity="{.35 if style=="B" else .3}" filter="url(#soft)"/>'
    if 'd' in flags: return f'<{tag} {attrs} fill="{fill}" filter="url(#det)"/>'
    s=f'<{tag} {attrs} fill="{fill}" filter="url(#w{i%6})"/>'
    if style=='B' and 'n' not in flags:
        s+=f'<{tag} {attrs} fill="none" stroke="{LINE}" stroke-width="2.2" filter="url(#pen)"/>'
    return s
def draw(items,style,off=0):
    return ''.join(shape(*it,style,i+off) for i,it in enumerate(items))
