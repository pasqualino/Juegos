"""Opciones del ícono de la app, en acuarela. Uso: python3 icono.py <opcion> [carpeta]
Sin carpeta: arma una hoja de comparación en /tmp/iconos/. Con carpeta: escribe los PNG del ícono elegido."""
import os,sys,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from build import defs, draw
from set1 import SET1
from set2 import SET2
from fondo import F_bg, render, MANCHAS, GRANO
from PIL import Image
LINE='#5A4A44'
def papel(color):
    return f'<rect width="512" height="512" fill="{color}"/><image href="MANCHAS" width="768" height="768"/><rect width="512" height="512" fill="url(#gp)"/>'
HEAD=lambda: f'''<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512">{defs('B')}<defs>{F_bg('fb',4)}{F_bg('fb2',8)}
<pattern id="gp" width="256" height="256" patternUnits="userSpaceOnUse"><image href="GRANO" width="256" height="256"/></pattern></defs>'''
def loma(color,d='M-20 400 C120 340 300 350 532 390 V540 H-20Z'):
    return f'<path d="{d}" fill="{color}" filter="url(#fb)"/><path d="{d.split(" V")[0]}" fill="none" stroke="{LINE}" stroke-opacity=".6" stroke-width="2.4" filter="url(#pen)"/>'
def g(items,x,y,s,off=0): return f'<g transform="translate({x} {y}) scale({s})">{draw(items,"B",off)}</g>'
OPC={
 # A: la cara del osito, grande, sobre menta
 'osito': lambda: HEAD()+papel('#EAF4F1')+loma('#CFE6C3')+g(SET2['osito'],58,70,1.32)+'</svg>',
 # B: sol sonriente sobre cielo y lomas
 'sol': lambda: HEAD()+papel('#E6F4FB')+loma('#BFDCA9','M-20 360 C140 300 320 320 532 350 V540 H-20Z')+loma('#97C47F','M-20 430 C160 390 360 400 532 420 V540 H-20Z')+g(SET2['sol'],106,56,1.0)+'</svg>',
 # C: perrito y burbuja sobre la loma
 'perrito': lambda: HEAD()+papel('#F3ECF7')+loma('#CFE6C3','M-20 410 C140 360 320 370 532 400 V540 H-20Z')+g(SET1['perro'],70,130,1.12)
     +f'<g transform="translate(318 60) scale(.48)"><circle cx="150" cy="150" r="140" fill="#7FB7D9" fill-opacity=".85" filter="url(#w2)"/><ellipse cx="100" cy="90" rx="34" ry="20" transform="rotate(-35 100 90)" fill="#fff" opacity=".5" filter="url(#soft)"/><circle cx="150" cy="150" r="140" fill="none" stroke="{LINE}" stroke-width="3.2" filter="url(#pen)"/></g>'+'</svg>',
}
def hacer(nombres):
    tex=render([('manchas',MANCHAS,768,768),('grano',GRANO,256,256)])
    jobs=[(n,OPC[n]().replace('href="MANCHAS"',f'href="file://{tex}/manchas.png"').replace('href="GRANO"',f'href="file://{tex}/grano.png"'),512,512) for n in nombres]
    return render(jobs)
if __name__=='__main__':
    if len(sys.argv)>2:
        n=sys.argv[1];tmp=hacer([n]);ic=Image.open(f'{tmp}/{n}.png').convert('RGB');I=sys.argv[2]
        ic.save(f'{I}/icon-512-osito.png');ic.resize((192,192),Image.LANCZOS).save(f'{I}/icon-192-osito.png')
        ic.resize((180,180),Image.LANCZOS).save(f'{I}/apple-touch-icon-osito.png');ic.resize((32,32),Image.LANCZOS).save(f'{I}/favicon-32-osito.png')
    else:
        tmp=hacer(list(OPC));print(tmp)
