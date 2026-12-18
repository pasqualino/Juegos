"""Hornea piezas en estilo acuarela (B) a archivos SVG con un WebP adentro.
Uso: python3 hornear.py <carpeta_salida> [nombre ...]
Cada pieza se dibuja en coordenadas 0..300; el archivo cubre -10..310 (margen para el borde irregular),
a 640x640 px (2x). Piezas que se animan por separado comparten el mismo marco (ej. lobo-cuerpo + lobo-cola)."""
import sys,os,subprocess,base64,io,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from build import defs, draw
from PIL import Image
def hornear(piezas,out,tmp='/tmp/hornear'):
    os.makedirs(tmp,exist_ok=True); os.makedirs(out,exist_ok=True)
    html='<!doctype html><style>body{margin:0;background:transparent}svg{display:block}</style>'
    for i,(n,items) in enumerate(piezas.items()):
        html+=f'<svg id="p{i}" viewBox="-10 -10 320 320" width="320" height="320" xmlns="http://www.w3.org/2000/svg">{defs("B")}{draw(items,"B",i)}</svg>'
    open(f'{tmp}/h.html','w').write(html)
    js=f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:320,height:320}},deviceScaleFactor:2}});
await p.goto('file://{tmp}/h.html');await p.waitForTimeout(300);
for(let i=0;i<{len(piezas)};i++){{await p.locator('#p'+i).screenshot({{path:'{tmp}/p'+i+'.png',omitBackground:true}});}}await b.close();}})();"""
    open(f'{tmp}/h.js','w').write(js)
    subprocess.run(['node',f'{tmp}/h.js'],check=True,env={**os.environ,'NODE_PATH':subprocess.check_output(['npm','root','-g'],text=True).strip()})
    for i,n in enumerate(piezas):
        im=Image.open(f'{tmp}/p{i}.png'); buf=io.BytesIO(); im.save(buf,'WEBP',quality=80,method=6)
        b64=base64.b64encode(buf.getvalue()).decode()
        open(f'{out}/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 320" width="320" height="320"><image width="320" height="320" href="data:image/webp;base64,{b64}"/></svg>\n')
        print(n, len(b64)*3//4//1024,'KB')
if __name__=='__main__':
    from set1 import SET1
    names=sys.argv[2:] or list(SET1)
    hornear({n:SET1[n] for n in names},sys.argv[1])
