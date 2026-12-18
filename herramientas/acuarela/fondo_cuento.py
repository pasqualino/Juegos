"""Fondo en acuarela del cuento de los tres chanchitos (cielo + lomas), con manchas suaves
(Marcos pidió sin manchas claras grandes). Uso: python3 fondo_cuento.py ../../chanchitos/fondo.webp"""
import sys,os,subprocess,io; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from build import defs, LINE, paper_overlay
from PIL import Image
W,H=1024,768
def F_bg(id,seed):
    return f'''<filter id="{id}" x="-5%" y="-5%" width="110%" height="110%" color-interpolation-filters="sRGB">
 <feTurbulence type="fractalNoise" baseFrequency="0.028" numOctaves="3" seed="{seed}" result="w"/>
 <feDisplacementMap in="SourceGraphic" in2="w" scale="9" xChannelSelector="R" yChannelSelector="G" result="s"/>
 <feTurbulence type="fractalNoise" baseFrequency="0.006" numOctaves="2" seed="{seed+20}" result="b"/>
 <feColorMatrix in="b" type="matrix" values="0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0.6 0 0 0 -0.22" result="bw"/>
 <feComposite in="bw" in2="s" operator="in" result="bl"/>
 <feTurbulence type="fractalNoise" baseFrequency="0.4" numOctaves="2" seed="{seed+40}" result="g"/>
 <feColorMatrix in="g" type="matrix" values="0 0 0 0 0.35 0 0 0 0 0.3 0 0 0 0 0.3 1.1 0 0 0 -0.68" result="gd0"/><feGaussianBlur in="gd0" stdDeviation=".6" result="gd"/>
 <feComposite in="gd" in2="s" operator="in" result="gr"/>
 <feMerge><feMergeNode in="s"/><feMergeNode in="bl"/><feMergeNode in="gr"/></feMerge></filter>'''
BG=[('path','d="M-20 470 C200 420 380 430 560 465 C760 500 900 430 1044 445 L1044 790 L-20 790Z"','#BFDCA9',''),
    ('path','d="M-20 560 C260 520 520 540 760 565 C900 580 980 550 1044 545 L1044 790 L-20 790Z"','#97C47F',''),
    ('path','d="M120 150 C120 122 160 114 176 130 C188 104 236 108 240 136 C268 134 276 166 252 174 L130 174 C108 174 104 154 120 150Z"','#FFFFFF','n'),
    ('path','d="M620 110 C620 88 650 82 662 94 C672 74 708 78 712 100 C734 98 740 124 720 130 L630 130 C612 130 608 114 620 110Z"','#FFFFFF','n')]
def svg():
    sky='#DDEEF5'
    s=f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg">{defs("B")}<defs>{F_bg("bg0",11)}{F_bg("bg1",23)}</defs>'
    s+=f'<rect width="{W}" height="{H}" fill="{sky}"/><rect x="-40" y="-40" width="{W+80}" height="{H+80}" fill="{sky}" filter="url(#bg0)"/>'
    for i,(tag,attrs,fill,fl) in enumerate(BG):
        s+=f'<{tag} {attrs} fill="{fill}" filter="url(#bg{i%2})"/>'
        if 'n' not in fl: s+=f'<{tag} {attrs} fill="none" stroke="{LINE}" stroke-width="2.2" filter="url(#pen)"/>'
    return s+paper_overlay(W,H,.3)+'</svg>'
if __name__=='__main__':
    tmp='/tmp/fondo_cuento'; os.makedirs(tmp,exist_ok=True)
    open(f'{tmp}/f.html','w').write('<!doctype html><body style="margin:0">'+svg())
    js=f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:{W},height:{H}}},deviceScaleFactor:1.5}});
await p.goto('file://{tmp}/f.html');await p.waitForTimeout(400);await p.screenshot({{path:'{tmp}/f.png'}});await b.close();}})();"""
    open(f'{tmp}/f.js','w').write(js)
    subprocess.run(['node',f'{tmp}/f.js'],check=True,env={**os.environ,'NODE_PATH':subprocess.check_output(['npm','root','-g'],text=True).strip()})
    Image.open(f'{tmp}/f.png').convert('RGB').save(sys.argv[1],'WEBP',quality=72,method=6)
    print(sys.argv[1], os.path.getsize(sys.argv[1])//1024,'KB')
