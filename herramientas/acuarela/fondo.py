"""Texturas en acuarela para el fondo común (fondo.css), las burbujas y el ícono.
Uso: python3 fondo.py  (escribe en ../../img/fondo/ y ../../icons/)
Las texturas son neutras (blanco/marrón con transparencia) para que cada juego siga usando su color (--bg, --c)."""
import os,sys,subprocess,io
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from build import defs, draw
from set1 import SET1
from PIL import Image
RAIZ=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
OUT=os.path.join(RAIZ,'img','fondo')
NODE_PATH=subprocess.check_output(['npm','root','-g'],text=True).strip()
LINE='#5A4A44'

# Papel: manchas muy suaves y de baja frecuencia (sin manchones grandes) + grano fino. Se repite sin costura (stitchTiles).
MANCHAS='''<svg xmlns="http://www.w3.org/2000/svg" width="768" height="768"><filter id="m" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.0052" numOctaves="3" seed="11" stitchTiles="stitch"/>
<feColorMatrix type="matrix" values="0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0.9 0 0 0 -0.32"/></filter><rect width="768" height="768" filter="url(#m)"/></svg>'''
GRANO='''<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256"><filter id="g" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.7" numOctaves="3" seed="2" stitchTiles="stitch"/>
<feColorMatrix type="matrix" values="0 0 0 0 .42 0 0 0 0 .36 0 0 0 0 .3 0 0 0 -1.3 .78"/></filter><rect width="256" height="256" filter="url(#g)" opacity=".32"/></svg>'''

# Filtro de aguada calmo para áreas grandes (como F_bg del cuento): borde irregular, manchas muy suaves, sin borde oscuro.
def F_bg(id,seed):
    return f'''<filter id="{id}" x="-5%" y="-30%" width="110%" height="160%" color-interpolation-filters="sRGB">
 <feTurbulence type="fractalNoise" baseFrequency="0.02" numOctaves="3" seed="{seed}" result="w"/>
 <feDisplacementMap in="SourceGraphic" in2="w" scale="10" xChannelSelector="R" yChannelSelector="G" result="s"/>
 <feTurbulence type="fractalNoise" baseFrequency="0.006" numOctaves="2" seed="{seed+20}" result="b"/>
 <feColorMatrix in="b" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -0.6 0 0 0 0.42" result="bw"/>
 <feComposite in="s" in2="bw" operator="out"/></filter>'''
# Lomas: máscara (la forma, con transparencia en manchas) y línea de lápiz encima. Mismo camino que el fondo de antes.
LOMA1='M0 120C200 40 380 60 520 110S820 60 1000 100V220H0Z'
LOMA2='M0 160C180 110 420 100 600 150S880 120 1000 140V220H0Z'
def lomas():
    sx=2  # 2000x400 px
    m=f'''<svg xmlns="http://www.w3.org/2000/svg" width="2000" height="400" viewBox="0 0 1000 200" preserveAspectRatio="none"><defs>{F_bg('l1',3)}{F_bg('l2',9)}</defs>
<path d="{LOMA1}" fill="#000" fill-opacity=".55" filter="url(#l1)"/><path d="{LOMA2}" fill="#000" filter="url(#l2)"/></svg>'''
    l=f'''<svg xmlns="http://www.w3.org/2000/svg" width="2000" height="400" viewBox="0 0 1000 200" preserveAspectRatio="none">{defs('B')}
<path d="{LOMA1.split('V')[0]}" fill="none" stroke="{LINE}" stroke-opacity=".55" stroke-width="1.1" filter="url(#pen)"/>
<path d="{LOMA2.split('V')[0]}" fill="none" stroke="{LINE}" stroke-opacity=".7" stroke-width="1.1" filter="url(#pen)"/></svg>'''
    return m,l
NUBE='M62 200 C30 200 26 156 60 150 C58 112 104 96 126 120 C140 78 206 80 212 128 C250 120 274 154 254 184 C262 204 246 214 230 210 L70 210 C66 210 64 205 62 200Z'
def nube():
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="560" height="260" viewBox="10 70 280 150">{defs('B')}
<path d="{NUBE}" fill="#fff" fill-opacity=".85" filter="url(#w1)"/></svg>'''
# Burbuja: máscara de borde irregular + textura (brillo, manchas claras, borde algo más oscuro, línea de lápiz) que va encima de su color.
def burbuja():
    m=f'''<svg xmlns="http://www.w3.org/2000/svg" width="400" height="400" viewBox="-10 -10 320 320">{defs('B')}<circle cx="150" cy="150" r="146" fill="#000" filter="url(#det)"/></svg>'''
    t=f'''<svg xmlns="http://www.w3.org/2000/svg" width="400" height="400" viewBox="-10 -10 320 320">{defs('B')}
<filter id="tx" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.018" numOctaves="2" seed="5"/>
<feColorMatrix type="matrix" values="0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 1.2 0 0 0 -0.5"/></filter>
<clipPath id="c"><circle cx="150" cy="150" r="150"/></clipPath>
<g clip-path="url(#c)"><rect x="-10" y="-10" width="320" height="320" filter="url(#tx)"/>
<circle cx="150" cy="150" r="146" fill="none" stroke="#3a3040" stroke-opacity=".16" stroke-width="22" filter="url(#soft)"/></g>
<ellipse cx="96" cy="82" rx="40" ry="24" transform="rotate(-35 96 82)" fill="#fff" opacity=".55" filter="url(#soft)"/>
<circle cx="150" cy="150" r="143" fill="none" stroke="{LINE}" stroke-opacity=".75" stroke-width="2.6" filter="url(#pen)"/></svg>'''
    return m,t
# Ícono: manzana y burbuja en acuarela sobre papel menta (contenido dentro del 80% central para "maskable").
def icono():
    burb=f'<g transform="translate(300 70) scale(.55)"><circle cx="150" cy="150" r="140" fill="#7FB7D9" fill-opacity=".85" filter="url(#w2)"/><ellipse cx="100" cy="90" rx="34" ry="20" transform="rotate(-35 100 90)" fill="#fff" opacity=".5" filter="url(#soft)"/><circle cx="150" cy="150" r="140" fill="none" stroke="{LINE}" stroke-width="3.2" filter="url(#pen)"/></g>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512">{defs('B')}<defs><pattern id="gp" width="256" height="256" patternUnits="userSpaceOnUse"><image href="grano.png" width="256" height="256"/></pattern></defs>
<rect width="512" height="512" fill="#EAF4F1"/><image href="manchas.png" width="768" height="768"/><rect width="512" height="512" fill="url(#gp)"/>
{burb}<g transform="translate(70 130) scale(1.05)">{draw(SET1['manzana'],'B',0)}</g></svg>'''
def render(jobs):
    tmp='/tmp/fondo'; os.makedirs(tmp,exist_ok=True)
    js="const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();\n"
    for n,svg,w,h in jobs:
        open(f'{tmp}/{n}.svg','w').write(svg)
        js+=f"await p.setViewportSize({{width:{w},height:{h}}});await p.goto('file://{tmp}/{n}.svg');await p.waitForTimeout(200);await p.screenshot({{path:'{tmp}/{n}.png',omitBackground:true}});\n"
    js+="await b.close()})();"
    open(f'{tmp}/r.js','w').write(js)
    subprocess.run(['node',f'{tmp}/r.js'],check=True,env={**os.environ,'NODE_PATH':NODE_PATH})
    return tmp
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True)
    lm,ll=lomas(); bm,bt=burbuja()
    tmp=render([('manchas',MANCHAS,768,768),('grano',GRANO,256,256),('lomas-mascara',lm,2000,400),('lomas-linea',ll,2000,400),('nube',nube(),560,260),('burbuja-mascara',bm,400,400),('burbuja-textura',bt,400,400)])
    for n in ['manchas','grano','lomas-mascara','lomas-linea','nube','burbuja-mascara','burbuja-textura']:
        im=Image.open(f'{tmp}/{n}.png')
        if n=='manchas': im=im.resize((384,384),Image.LANCZOS)  # es suave: se agranda 2x en el CSS
        im.save(f'{OUT}/{n}.webp','WEBP',quality=82,method=6)
        print(n, os.path.getsize(f'{OUT}/{n}.webp')//1024,'KB')
    tmp=render([('icono',icono().replace('href="manchas.png"',f'href="file://{tmp}/manchas.png"').replace('href="grano.png"',f'href="file://{tmp}/grano.png"'),512,512)])
    ic=Image.open(f'{tmp}/icono.png').convert('RGB'); I=os.path.join(RAIZ,'icons')
    ic.save(f'{I}/icon-512.png'); ic.resize((192,192),Image.LANCZOS).save(f'{I}/icon-192.png')
    ic.resize((180,180),Image.LANCZOS).save(f'{I}/apple-touch-icon.png'); ic.resize((32,32),Image.LANCZOS).save(f'{I}/favicon-32.png')
    print('ícono listo')
