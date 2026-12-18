"""Piezas del cuento de los tres chanchitos (estilo acuarela B, coordenadas 0..300).
Uso: python3 set3.py ../../img   (hornea todas a img/<nombre>.svg)"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from build import *
STRAW='#EBCB7E'; STRAWD='#D2A85A'; DOOR='#8A6A3C'; WOOD='#C99A66'; WOODD='#A9714A'
BRICK='#E39A7E'; ROOF='#C9655A'; WIN='#BFDDEB'
def lines(ds): return [('path','d="'+' '.join(ds)+'"','none','l')]
# --- casa de paja (300x300)
paja=[('path','d="M70 270 L70 170 L230 170 L230 270Z"',STRAW,''),
      ('path','d="M150 50 C110 60 60 120 44 176 C60 186 80 176 96 184 C112 174 130 186 150 180 C170 186 188 174 204 184 C220 176 240 186 256 176 C240 120 190 60 150 50Z"',STRAWD,''),
      ('path','d="M126 270 L126 222 C126 200 174 200 174 222 L174 270Z"',DOOR,'')]+lines([
      'M150 62 L120 176','M150 62 L150 178','M150 62 L182 176','M150 62 L92 180','M150 62 L210 180',
      'M86 196 L86 214','M100 230 L100 252','M206 198 L206 218','M196 236 L196 258','M214 246 L214 262'])
# --- casa de palos
palos=[('path','d="M66 272 L66 160 L234 160 L234 272Z"',WOOD,''),
       ('path','d="M40 170 L150 66 L260 170 L240 176 L150 92 L60 176Z"',WOODD,''),
       ('path','d="M60 176 L150 92 L240 176Z"',WOOD,''),
       ('path','d="M128 272 L128 214 L172 214 L172 272Z"',WOODD,''),
       ('rect','x="86" y="196" width="28" height="28" rx="3"',WIN,''),('rect','x="186" y="196" width="28" height="28" rx="3"',WIN,'')]+lines([
       'M86 164 L86 192','M86 228 L86 270','M104 164 L104 192','M104 228 L104 270','M122 160 L122 210','M140 120 L140 210','M160 120 L160 210','M178 160 L178 210',
       'M196 164 L196 192','M196 228 L196 270','M214 164 L214 192','M214 228 L214 270','M100 150 L100 176','M200 150 L200 176','M120 126 L120 176','M180 126 L180 176',
       'M134 52 L170 92','M166 52 L130 92','M66 240 L234 240','M100 210 L114 210','M186 210 L214 210','M150 214 L150 272'])
# --- casa de ladrillos
lad=[('rect','x="208" y="70" width="30" height="70" rx="3"',BRICK,''),
     ('path','d="M64 272 L64 156 L236 156 L236 272Z"',BRICK,''),
     ('path','d="M150 64 C152 64 262 156 262 160 L38 160 C38 156 148 64 150 64Z"',ROOF,''),
     ('path','d="M128 272 L128 222 C128 202 172 202 172 222 L172 272Z"',DOOR,''),
     ('rect','x="82" y="186" width="32" height="30" rx="3"',WIN,''),('rect','x="186" y="186" width="32" height="30" rx="3"',WIN,'')]
br=[]
for r,y in enumerate(range(176,272,16)):
    br.append(f'M64 {y} L236 {y}')
    off=0 if r%2 else 14
    for x in range(64+off+28,236,28): br.append(f'M{x} {y} L{x} {y+16}')
lad+=lines(br)+lines(['M208 88 L238 88','M208 106 L238 106','M222 70 L222 88','M216 88 L216 106','M230 88 L230 106','M98 186 L98 216','M82 200 L114 200','M202 186 L202 216','M186 200 L218 200'])
# --- piezas sueltas (300x300)
atado_paja=[('path','d="M112 252 C108 210 126 176 124 160 C104 130 70 100 60 60 C90 74 110 60 128 70 C136 54 164 54 172 70 C190 60 210 74 240 60 C230 100 196 130 176 160 C174 176 192 210 188 252 C168 260 132 260 112 252Z"',STRAW,''),
            ('rect','x="104" y="150" width="92" height="20" rx="8"','#B98A4A','')]+lines(['M90 80 L132 150','M128 78 L140 150','M172 78 L160 150','M210 80 L168 150','M132 176 L126 246','M150 176 L150 250','M168 176 L174 246'])
def stick(x1,y1,x2,y2,w=20,c=WOOD):
    import math; L=math.hypot(x2-x1,y2-y1); a=math.degrees(math.atan2(y2-y1,x2-x1))
    return ('rect',f'x="{x1}" y="{y1-w/2}" width="{L:.0f}" height="{w}" rx="{w/2}" transform="rotate({a:.1f} {x1} {y1})"',c,'')
atado_palos=[stick(60,210,240,110),stick(60,160,240,170,c=WOODD),stick(70,110,230,220),('rect','x="136" y="130" width="28" height="44" rx="8" transform="rotate(-10 150 152)"','#E8D6AE','')]
ladrillo=[('rect','x="60" y="110" width="180" height="84" rx="10"',BRICK,''),('rect','x="76" y="122" width="100" height="14" rx="7"','#fff','nh')]
llama=[('path','d="M150 40 C190 90 230 130 222 190 C216 244 184 270 150 270 C116 270 84 244 78 190 C74 150 104 130 118 96 C128 120 136 128 146 132 C140 100 140 70 150 40Z"','#F2A65A',''),
       ('path','d="M150 140 C172 170 190 196 184 224 C178 250 164 258 150 258 C136 258 122 250 116 224 C112 204 130 180 150 140Z"','#F6D27A','')]
nube_soplido=[('path','d="M70 190 C50 150 90 110 128 128 C140 90 200 90 212 130 C250 124 266 176 236 196 C240 226 200 236 182 218 C160 240 114 238 104 214 C80 222 62 206 70 190Z"','#E9F1F7',''),
              ('path','d="M120 170 C140 150 170 150 178 168 C184 182 168 190 160 180"','none','l')]
humo=[('path','d="M70 190 C50 150 90 110 128 128 C140 90 200 90 212 130 C250 124 266 176 236 196 C240 226 200 236 182 218 C160 240 114 238 104 214 C80 222 62 206 70 190Z"','#D7D6DC','')]
SET3={'casa-paja':paja,'casa-palos':palos,'casa-ladrillos':lad,'atado-paja':atado_paja,'atado-palos':atado_palos,'ladrillo':ladrillo,
      'llama':llama,'soplido':nube_soplido,'humo':humo}
if __name__=='__main__':
    from hornear import hornear
    names=sys.argv[2:] or list(SET3)
    hornear({n:SET3[n] for n in names},sys.argv[1])
