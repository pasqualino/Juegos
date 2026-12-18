"""Dibujos nuevos para el juego de buscar ("¿Dónde está…?") (estilo acuarela B, coordenadas 0..300).
Uso: python3 set4.py ../../img [nombre ...]"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from build import *
def lines(ds): return [('path','d="'+' '.join(ds)+'"','none','l')]
# pelota de playa: gajos de colores
pelota=[('circle','cx="150" cy="160" r="112"','#F7F2EC',''),
        ('path','d="M150 48 C96 80 86 230 150 272 C110 230 112 90 150 48Z"','#E7766A','n'),
        ('path','d="M150 48 C204 80 214 230 150 272 C190 230 188 90 150 48Z"','#7FB7D9','n'),
        ('path','d="M150 48 C70 60 30 150 62 220 C70 150 100 80 150 48Z"','#F6D27A','n'),
        ('path','d="M150 48 C230 60 270 150 238 220 C230 150 200 80 150 48Z"','#9CCB86','n'),
        ('circle','cx="150" cy="160" r="112"','none','l'),('ellipse','cx="110" cy="110" rx="14" ry="24" transform="rotate(35 110 110)"','#fff','nh')]
# auto de costado (así lo reconocen los chicos)
auto=[('path','d="M30 214 C30 182 44 170 70 166 L96 118 C102 106 112 100 126 100 L196 100 C210 100 220 108 228 120 L250 166 C276 170 284 186 284 214 L284 226 L30 226Z"','#E7766A',''),
      ('path','d="M108 160 L124 120 L156 120 L156 160Z"','#BFDDEB',''),('path','d="M172 160 L172 120 L204 120 L224 160Z"','#BFDDEB',''),
      ('circle','cx="88" cy="228" r="30"','#4E4A5E',''),('circle','cx="226" cy="228" r="30"','#4E4A5E',''),
      ('circle','cx="88" cy="228" r="12"','#C9CCD6','n'),('circle','cx="226" cy="228" r="12"','#C9CCD6','n'),
      ('ellipse','cx="270" cy="190" rx="10" ry="8"','#F6D27A','n')]+lines(['M164 120 L164 220','M180 184 L196 184'])
# libro abierto
libro=[('path','d="M150 96 C120 76 70 74 34 86 L34 244 C70 232 120 234 150 254Z"','#F7F2EC',''),
       ('path','d="M150 96 C180 76 230 74 266 86 L266 244 C230 232 180 234 150 254Z"','#F7F2EC',''),
       ('path','d="M24 96 L24 256 C70 244 120 246 150 266 C180 246 230 244 276 256 L276 96 L266 96 L266 244 C230 232 180 234 150 254 C120 234 70 232 34 244 L34 96Z"','#7FB7D9','')]+lines([
       'M58 120 C90 112 116 116 132 124','M58 146 C90 138 116 142 132 150','M58 172 C90 164 116 168 132 176','M168 124 C184 116 210 112 242 120','M168 150 C184 142 210 138 242 146','M168 176 C184 168 210 164 242 172','M150 96 L150 254'])
# lupa (dibujo del juego en el menú)
lupa=[('path','d="M188 196 L262 270" stroke="#A9714A" stroke-width="30" stroke-linecap="round"','none','n'),('path','d="M188 196 L262 270"','none','l'),
      ('circle','cx="126" cy="132" r="92"','#6B7386',''),('circle','cx="126" cy="132" r="72"','#DDEEF5',''),
      ('ellipse','cx="96" cy="104" rx="14" ry="26" transform="rotate(40 96 104)"','#fff','nh')]
# árbol (botón del jardín)
arbol=[('rect','x="132" y="150" width="36" height="130" rx="10"','#A9714A',''),('path','d="M40 280 C90 266 210 266 260 280 L260 290 L40 290Z"','#9CCB86','n'),
       ('circle','cx="150" cy="96" r="70"','#86B872',''),('circle','cx="92" cy="144" r="52"','#9CCB86',''),('circle','cx="208" cy="140" r="54"','#93C27C',''),
       ('circle','cx="120" cy="80" r="8"','#E0675B','n'),('circle','cx="196" cy="124" r="8"','#E0675B','n')]
SET4=dict(pelota=pelota,auto=auto,libro=libro,lupa=lupa,arbol=arbol)
if __name__=='__main__':
    from hornear import hornear
    names=sys.argv[2:] or list(SET4)
    hornear({n:SET4[n] for n in names},sys.argv[1])
