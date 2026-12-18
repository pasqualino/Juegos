"""Escenas en acuarela del juego "¿Dónde está…?" (buscar/).
Uso: python3 escenas_buscar.py  (escribe ../../buscar/<escena>.webp y <escena>-frente.webp)
Cada escena se pinta en un lienzo de 1536x1152 con el centro de 1024x768 (lo que se ve en una tablet horizontal)
corrido (256,192): los bordes de más se ven en pantallas de otra forma (teléfono, tablet vertical).
Las coordenadas de abajo son del centro (0..1024 x 0..768), igual que los lugares (LUGARES) de buscar/index.html.
"-frente" es una capa transparente que va arriba de los objetos (caja de juguetes, arbusto): lo que está atrás asoma."""
import os,sys,math,random,subprocess,io
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from build import defs, LINE, paper_overlay
from fondo_cuento import F_bg
from PIL import Image
RAIZ=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
OX,OY=256,192; CW,CH=1536,1152
X0,Y0,X1,Y1=-OX-20,-OY-20,1024+OX+20,768+OY+20   # borde del lienzo en coordenadas del centro

def P(d,f,fl=''): return ('path',f'd="{d}"',f,fl)
def L(ds): return ('path','d="'+' '.join(ds)+'"','none','l')
def R(x,y,w,h,f,rx=0,fl=''): return ('rect',f'x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}"',f,fl)
def E(cx,cy,rx,ry,f,fl=''): return ('ellipse',f'cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}"',f,fl)
def C(cx,cy,r,f,fl=''): return ('circle',f'cx="{cx}" cy="{cy}" r="{r}"',f,fl)
def T(d,f,op): return ('path',f'd="{d}" opacity="{op}"',f,'n')   # veladura (sombra o luz suave)
def flor(x,y,r,c,fl='nc'):
    return ('path','d="'+''.join(f'M{x+r*math.cos(a*1.2566):.1f} {y+r*math.sin(a*1.2566):.1f} m-{r*.7:.1f} 0 a{r*.7:.1f} {r*.7:.1f} 0 1 0 {r*1.4:.1f} 0 a{r*.7:.1f} {r*.7:.1f} 0 1 0 -{r*1.4:.1f} 0' for a in range(5))+'"',c,fl)

# ---------------- EL CUARTO ----------------
WALL='#F4E3DA'; WALL2='#EBD3C8'; SIDE='#E6CFC4'; FLOOR='#E3C7A0'; WOOD='#C99A66'; WOODD='#A9714A'
def cuarto():
    random.seed(3); r=[]
    r+=[R(X0,Y0,X1-X0,505-Y0,WALL,0,'n'),
        P(f'M{X0} {Y0} L130 50 L130 505 L{X0} 712Z',SIDE,'n'),
        R(130,385,X1-130,120,WALL2,0,'n'),R(130,378,X1-130,12,'#F7EDE6',3),
        L([f'M{x} 400 L{x} 498' for x in range(200,X1,90)]),
        P(f'M{X0} 712 L130 505 L{X1} 505 L{X1} {Y1} L{X0} {Y1}Z',FLOOR,'n'),L([f'M{X0} 712 L130 505 L{X1} 505','M130 50 L130 505',f'M130 50 L{X0} {Y0}'])]
    vp=(560,120); fl=[]
    for x in range(-900,2200,85):
        x2=vp[0]+(x-vp[0])*(Y1-vp[1])/(505-vp[1]); fl.append(f'M{x} 505 L{x2:.0f} {Y1}')
    r+=[('path','d="'+' '.join(fl)+'" clip-path="url(#piso)"','none','l')]
    for gy,y in enumerate(range(-180,370,62)):        # papel tapiz con florcitas
        for x in range(170+(gy%2)*45,X1,90):
            r.append(flor(x,y,7,'#E9B8B4' if (x//90+gy)%2 else '#C9C3E3'))
    r+=[T('M440 505 L640 505 L740 720 L380 720Z','#FFF8EE',.55)]   # luz de la ventana
    r+=[R(220,110,120,96,'#B98A5C',6),R(232,122,96,72,'#DDEEF5',2,'n'),P('M232 194 L262 150 L284 176 L304 156 L328 194Z','#9CCB86','n'),C(305,140,9,'#F6D27A','n')]
    r+=[R(440,60,190,210,'#FFFDF8',8),R(454,74,162,182,'#D6EBF5',4,'n'),
        P('M470 256 C470 200 520 190 545 210 C560 180 610 190 616 220 L616 256Z','#B5D79F','n'),
        P('M480 120 C480 104 500 100 510 108 C516 94 544 96 546 112 C562 110 566 128 552 132 L488 132 C474 132 472 122 480 120Z','#FFFFFF','n'),
        L(['M535 74 L535 256','M454 165 L616 165']),R(426,266,218,16,'#FFFDF8',5),
        P('M412 44 C446 44 452 44 458 44 C462 120 450 200 470 290 C450 300 430 296 414 292 C424 200 404 120 412 44Z','#CDB8E6'),
        P('M658 44 C624 44 618 44 612 44 C608 120 620 200 600 290 C620 300 640 296 656 292 C646 200 666 120 658 44Z','#CDB8E6'),
        R(396,36,276,12,WOODD,6)]
    r+=[R(720,210,280,16,WOOD,4),R(720,350,280,16,WOOD,4),L(['M750 226 L750 246 M970 226 L970 246 M750 366 L750 386 M970 366 L970 386']),
        T('M720 226 L1000 226 L990 246 L730 246Z','#B89A90',.3),T('M720 366 L1000 366 L990 386 L730 386Z','#B89A90',.3),T('M426 282 L644 282 L634 298 L436 298Z','#B89A90',.3),
        P('M1052 350 L1046 318 L1076 318 L1070 350Z','#E39A7E'),P('M1061 320 C1046 290 1040 270 1052 260 C1060 276 1064 290 1061 320 M1061 320 C1070 288 1084 276 1090 264 C1092 288 1080 306 1061 320','#86B872'),
        R(1010,350,150,16,WOOD,4)]
    r+=[E(690,512,34,8,'#8A6A5A','nc'),P('M672 512 L664 462 L716 462 L708 512Z','#E39A7E'),
        P('M690 464 C658 432 640 392 650 352 C674 372 688 412 690 464Z','#86B872'),P('M690 464 C716 422 726 372 710 332 C690 362 684 412 690 464Z','#9CCB86'),
        P('M690 464 C698 432 680 392 690 364 C702 392 704 432 690 464Z','#86B872')]
    r+=[E(330,540,200,22,'#8A6A5A','nc'),
        P('M150 545 L150 300 C150 262 210 262 210 300 L210 545Z',WOODD),('path','d="M180 320 c-8 -10 -22 -2 -14 10 l14 14 l14 -14 c8 -12 -6 -20 -14 -10Z"','#E9A598','n'),
        R(180,410,310,56,'#FFFDF8',14),E(240,402,56,26,'#FFFFFF'),R(470,372,26,175,WOODD,10),
        P('M268 402 C340 392 430 392 492 402 L496 520 C430 532 340 532 268 520Z','#E9A598')]
    cols=['#E9A598','#BFDDEB','#F6E3B0','#C9DDB8','#D9C9EE']
    r+=[R(x,y,44,40,cols[(i+j*2)%5],0,'n') for i,x in enumerate(range(270,490,44)) for j,y in enumerate(range(402,520,40))]
    r+=[L(['M268 402 C340 392 430 392 492 402 L496 520 C430 532 340 532 268 520Z','M312 400 L312 526 M356 396 L356 530 M400 396 L400 530 M444 398 L444 528','M268 442 L494 442 M268 482 L496 482']),
        T('M270 516 C340 528 430 528 494 516 L494 528 C430 540 340 540 270 528Z','#8A6A5A',.3),
        R(200,500,22,44,WOODD,6)]
    r+=[E(640,664,270,84,'#9FC6DD'),E(640,664,232,66,'#D3E7F1','n'),E(640,664,190,50,'#BFDCEB','n')]
    r+=[T(f'M{X0} {Y0} L130 50 L130 505 L{X0} 712Z','#B89A90',.25)]
    frente=[E(895,752,130,16,'#8A6A5A','nc'),P('M790 580 L1000 580 L990 752 L800 752Z','#E3B27A'),R(778,566,234,28,'#C98E5A',8),
        L(['M800 640 L992 640','M802 700 L990 700']),
        ('path','d="M850 670 l8 -16 l8 16 l18 2 l-13 12 l4 18 l-17 -9 l-17 9 l4 -18 l-13 -12Z"','#F6D27A',''),
        ('path','d="M940 662 c-8 -10 -22 -2 -14 10 l14 14 l14 -14 c8 -12 -6 -20 -14 -10Z"','#E9A598','')]
    clip=f'<clipPath id="piso"><path d="M{X0} 712 L130 505 L{X1} 505 L{X1} {Y1} L{X0} {Y1}Z"/></clipPath>'
    return r,frente,clip,WALL

# ---------------- EL JARDÍN ----------------
def jardin():
    random.seed(5)
    g=[R(X0,Y0,X1-X0,Y1-Y0,'#DCEBF2',0,'n'),
       P('M120 120 C120 96 152 88 166 102 C176 80 214 84 218 108 C242 106 248 132 228 138 L132 138 C112 138 108 124 120 120Z','#FFFFFF','n'),
       P('M700 80 C700 62 724 56 734 66 C742 50 772 52 774 72 C792 70 796 90 780 94 L710 94 C694 94 690 84 700 80Z','#FFFFFF','n'),
       P('M-160 -40 C-160 -60 -130 -66 -118 -54 C-108 -72 -74 -70 -70 -50 C-50 -52 -46 -30 -62 -26 L-150 -26 C-166 -26 -170 -38 -160 -40Z','#FFFFFF','n'),
       P(f'M{X0} 330 C-120 300 -40 290 120 270 C260 280 380 320 380 320 C500 270 680 260 820 300 C900 280 980 290 1100 280 C1200 290 1260 300 {X1} 310 L{X1} 500 L{X0} 500Z','#C9CFE6','n'),
       P(f'M{X0} 400 C-100 360 60 350 160 345 C330 350 480 380 480 380 C640 340 820 330 1044 370 C1150 360 1250 370 {X1} 380 L{X1} 560 L{X0} 560Z','#BCD9A8','n'),
       P(f'M{X0} 470 C0 440 200 440 200 440 C420 450 620 470 620 470 C800 450 940 440 1044 450 C1150 446 1250 456 {X1} 460 L{X1} {Y1} L{X0} {Y1}Z','#A8CF8E','n'),
       P(f'M380 {Y1} C430 860 470 700 560 620 C650 530 700 500 760 470 L800 476 C740 510 700 540 680 570 C630 640 600 760 640 {Y1}Z','#EBD8B4','n'),
       R(X0,412,X1-X0,10,'#E0C9A6',3),R(X0,446,X1-X0,10,'#E0C9A6',3)]
    for x in range(20-70*4,X1,70): g.append(P(f'M{x} 470 L{x} 404 L{x+11} 392 L{x+22} 404 L{x+22} 470Z','#F3E6D2'))
    g+=[E(840,640,150,52,'#9BC9E3'),E(830,648,110,34,'#B6DAEE','n'),L(['M770 640 Q790 630 810 640 Q830 650 850 640','M820 664 Q840 654 860 664']),
        P('M960 640 C956 600 962 580 968 566 M976 640 C980 606 988 590 996 580','none','l'),E(968,566,6,16,'#9A6A44'),E(996,580,6,16,'#9A6A44'),
        R(130,250,44,280,'#A9714A',10),P('M152 330 L100 290 M152 360 L206 316','none','l'),
        C(150,190,110,'#86B872'),C(80,240,70,'#9CCB86'),C(230,230,72,'#93C27C'),C(160,120,70,'#9CCB86'),
        E(152,532,80,14,'#6A7A5A','nc'),
        # arbolito lejos a la derecha (se ve en pantallas anchas)
        R(1150,330,24,150,'#A9714A',8),C(1162,300,62,'#93C27C'),C(1120,330,40,'#9CCB86'),C(1200,330,42,'#86B872')]
    for i in range(110):
        x=random.randint(X0+20,X1-20); y=random.randint(500,Y1-20)
        if 680<x<1000 and 580<y<700: continue
        if 380<x<700 and y>560 and abs(x-(560+(y-620)*(-0.6)))<60: continue
        g+=[flor(x,y,5,random.choice(['#F2B0BA','#F6D27A','#FFFFFF','#CDB8E6']),'nd'),('path',f'd="M{x} {y+6} l0 12"','none','l')]
    frente=[C(560,470,44,'#93C27C'),C(610,478,36,'#86B872'),C(515,482,32,'#9CCB86')]
    return g,frente,'','#DCEBF2'

def svg(items,front=False,clip='',base=None):
    s=f'<svg viewBox="{-OX} {-OY} {CW} {CH}" width="{CW}" height="{CH}" xmlns="http://www.w3.org/2000/svg">{defs("B")}<defs>{F_bg("bg0",11)}{F_bg("bg1",23)}{clip}</defs>'
    if base: s+=f'<rect x="{-OX}" y="{-OY}" width="{CW}" height="{CH}" fill="{base}"/>'
    for i,(tag,attrs,fill,fl) in enumerate(items):
        if 'c' in fl: s+=f'<{tag} {attrs} fill="{fill}" opacity=".35" filter="url(#soft)"/>'; continue
        big='n' in fl and not front
        if fill!='none': s+=f'<{tag} {attrs} fill="{fill}" filter="url(#{"bg%d"%(i%2) if big else "w%d"%(i%6)})"/>'
        if 'n' not in fl or (fill=='none' and 'l' in fl): s+=f'<{tag} {attrs} fill="none" stroke="{LINE}" stroke-width="{2.3 if "n" not in fl else 2}" filter="url(#pen)"/>'
    if not front: s+=f'<g transform="translate({-OX} {-OY})">{paper_overlay(CW,CH,.28)}</g>'
    return s+'</svg>'

def render(pages,tmp='/tmp/escenas_buscar',scale=1.25):
    os.makedirs(tmp,exist_ok=True)
    for n,s in pages.items(): open(f'{tmp}/{n}.html','w').write('<!doctype html><style>body{margin:0;background:transparent}</style>'+s)
    js=f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:{CW},height:{CH}}},deviceScaleFactor:{scale}}});
for(const n of {list(pages)!r}){{await p.goto('file://{tmp}/'+n+'.html');await p.waitForTimeout(500);await p.screenshot({{path:'{tmp}/'+n+'.png',omitBackground:true}});}}await b.close();}})();"""
    open(f'{tmp}/r.js','w').write(js)
    subprocess.run(['node',f'{tmp}/r.js'],check=True,env={**os.environ,'NODE_PATH':subprocess.check_output(['npm','root','-g'],text=True).strip()})
    return tmp

if __name__=='__main__':
    out=os.path.join(RAIZ,'buscar'); os.makedirs(out,exist_ok=True)
    pages={}
    for nombre,fn in [('cuarto',cuarto),('jardin',jardin)]:
        back,front,clip,base=fn()
        pages[nombre]=svg(back,clip=clip,base=base); pages[nombre+'-frente']=svg(front,True)
    tmp=render(pages)
    for n in pages:
        im=Image.open(f'{tmp}/{n}.png')
        if n.endswith('-frente'):
            bb=im.getbbox(); im=im.crop(bb); f=f'{out}/{n}.webp'; im.save(f,'WEBP',quality=80,method=6)
            print(n,os.path.getsize(f)//1024,'KB','caja',[round(v/1.25)-o for v,o in zip(bb,(OX,OY,OX,OY))])
        else:
            f=f'{out}/{n}.webp'; im.convert('RGB').save(f,'WEBP',quality=74,method=6); print(n,os.path.getsize(f)//1024,'KB')
