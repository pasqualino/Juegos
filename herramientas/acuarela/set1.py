from subjects import mirror, eyes, cheeks, INK, dog, apple, pig, wolf, wolf_tail
def sit(body, chest, paw, tail=None):
    out=[]
    if tail: out+=tail
    out+=[('ellipse','cx="150" cy="216" rx="60" ry="58"',body,''),
          ('path','d="M150 170 C126 192 124 236 150 258 C176 236 174 192 150 170Z"',chest,'n'),
          ('ellipse','cx="124" cy="264" rx="20" ry="12"',paw,''),('ellipse','cx="176" cy="264" rx="20" ry="12"',paw,'')]
    return out
def pair(d,fill,fl=''): return [('path',f'd="{d}"',fill,fl),('path',f'd="{mirror(d)}"',fill,fl)]
def smile(y): return [('path',f'd="M150 {y} L150 {y+8} M138 {y+8} Q144 {y+15} 150 {y+8} Q156 {y+15} 162 {y+8}"','none','l')]

# GATO naranja
O='#F0A860'; OL='#FBE3C6'; OD='#D9844A'
gato=sit(O,OL,OL,[('path','d="M196 240 C236 246 256 224 252 192 C250 170 262 150 254 140 C246 134 236 146 240 160 C244 182 236 214 194 224Z"',O,'')])
gato+=pair('M100 96 L100 40 L142 74Z',O)+pair('M108 88 L108 56 L132 76Z','#F2A7A7','n')
gato+=[('ellipse','cx="150" cy="122" rx="64" ry="54"',O,''),
       ('path','d="M150 70 L150 88 M134 72 L138 88 M166 72 L162 88"','none','l'),
       ('ellipse','cx="150" cy="146" rx="26" ry="18"',OL,'n')]+eyes(114,24)+[
       ('path','d="M142 136 L158 136 L150 145Z"','#D9787C','d')]+smile(145)+[
       ('path','d="M118 144 L84 138 M118 152 L86 156 M182 144 L216 138 M182 152 L214 156"','none','l')]+cheeks(140,44)

# CONEJO gris claro, orejas largas
R='#D8D2CC'; RL='#F6F2EE'; RP='#F2B4BC'
conejo=sit(R,RL,RL,[('circle','cx="206" cy="246" r="18"',RL,'')])
conejo+=pair('M124 80 C108 40 112 8 128 8 C146 8 150 46 142 78Z',R)+pair('M128 72 C118 44 120 20 129 20 C138 20 140 46 136 72Z',RP,'n')
conejo+=[('ellipse','cx="150" cy="126" rx="60" ry="52"',R,''),('ellipse','cx="150" cy="150" rx="26" ry="18"',RL,'n')]+eyes(116,24)+[
         ('ellipse','cx="150" cy="140" rx="8" ry="6"','#E58FA6','d'),
         ('rect','x="143" y="152" width="14" height="13" rx="3"','#fff','n'),
         ('path','d="M150 146 L150 152 M140 150 Q145 155 150 152 Q155 155 160 150 M150 152 L150 165"','none','l')]+cheeks(142,42)

# OSO marrón
B='#B88158'; BL='#E9CBA9'
oso=sit(B,BL,BL)+[('circle','cx="100" cy="76" r="24"',B,''),('circle','cx="200" cy="76" r="24"',B,''),
     ('circle','cx="100" cy="76" r="12"',BL,'n'),('circle','cx="200" cy="76" r="12"',BL,'n'),
     ('ellipse','cx="150" cy="122" rx="64" ry="56"',B,''),('ellipse','cx="150" cy="148" rx="30" ry="22"',BL,'')]+eyes(112,26)+[
     ('ellipse','cx="150" cy="138" rx="12" ry="8.5"',INK,'d')]+smile(146)+cheeks(142,46)

# POLLITO amarillo
Y='#F6D27A'; YO='#EE9F4E'
pollito=[('path','d="M128 262 L120 280 M128 262 L128 282 M128 262 L136 280 M172 262 L164 280 M172 262 L172 282 M172 262 L180 280"','none','l'),
         ('path','d="M148 66 C138 50 136 36 146 34 C150 44 152 54 154 66Z"',Y,''),('path','d="M154 66 C160 48 170 40 176 46 C168 52 162 60 160 68Z"',Y,''),
         ('ellipse','cx="150" cy="164" rx="88" ry="100"',Y,''),
         ('path','d="M66 170 C40 160 40 200 70 212Z"',Y,''),('path',f'd="{mirror("M66 170 C40 160 40 200 70 212Z")}"',Y,'')]+eyes(130,28,7)+[
         ('path','d="M134 150 L166 150 L150 172Z"',YO,'')]+cheeks(160,52)

# RANA verde
G='#93C77C'; GL='#D7EBB8'
rana=[('ellipse','cx="90" cy="252" rx="34" ry="18"',G,''),('ellipse','cx="210" cy="252" rx="34" ry="18"',G,''),
      ('ellipse','cx="150" cy="210" rx="72" ry="56"',G,''),('ellipse','cx="150" cy="222" rx="44" ry="36"',GL,'n'),
      ('circle','cx="108" cy="96" r="30"',G,''),('circle','cx="192" cy="96" r="30"',G,''),
      ('ellipse','cx="150" cy="136" rx="82" ry="50"',G,''),
      ('circle','cx="108" cy="94" r="18"','#fff',''),('circle','cx="192" cy="94" r="18"','#fff',''),
      ('circle','cx="110" cy="96" r="9"',INK,'d'),('circle','cx="194" cy="96" r="9"',INK,'d'),
      ('circle','cx="113" cy="92" r="3"','#fff','nd'),('circle','cx="197" cy="92" r="3"','#fff','nd'),
      ('path','d="M100 146 Q150 184 200 146"','none','l')]+cheeks(146,62)

# LEÓN con melena
L='#EFC172'; M='#C9844A'
mane='M150 40 '+' '.join(f'Q{150+95*__import__("math").cos(a*__import__("math").pi/180+0.26):.0f} {120+88*__import__("math").sin(a*__import__("math").pi/180+0.26):.0f} {150+80*__import__("math").cos((a+30)*__import__("math").pi/180):.0f} {120+80*__import__("math").sin((a+30)*__import__("math").pi/180):.0f}' for a in range(-90,270,30))+'Z'
leon=sit(L,'#FAE6BE','#FAE6BE',[('path','d="M196 240 C236 248 252 230 250 206"','none','l'),('ellipse','cx="252" cy="200" rx="12" ry="15"',M,'')])
leon+=[('path',f'd="{mane}"',M,''),('circle','cx="104" cy="80" r="16"',L,''),('circle','cx="196" cy="80" r="16"',L,''),
       ('ellipse','cx="150" cy="124" rx="56" ry="52"',L,''),('ellipse','cx="150" cy="148" rx="28" ry="20"','#FAE6BE','')]+eyes(114,22)+[
       ('path','d="M140 136 C140 130 160 130 160 136 C160 142 154 146 150 146 C146 146 140 142 140 136Z"','#8A5A44','d')]+smile(146)+cheeks(140,40)

# TORTUGA de costado
T='#8FBF78'; TS='#B98C5A'; TD='#8C6440'
tortuga=[('ellipse','cx="100" cy="226" rx="18" ry="24"',T,''),('ellipse','cx="200" cy="226" rx="18" ry="24"',T,''),
         ('path','d="M238 206 L270 214 L240 222Z"',T,''),
         ('path','d="M60 214 C60 140 110 110 150 110 C190 110 240 140 240 214Z"',TS,''),
         ('path','d="M150 126 L178 146 L170 180 L130 180 L122 146Z M100 150 L122 146 L130 180 L92 196 M200 150 L178 146 L170 180 L208 196"','none','l'),
         ('rect','x="56" y="206" width="188" height="16" rx="8"',TD,''),
         ('ellipse','cx="44" cy="186" rx="38" ry="32"',T,'')]+[
         ('circle','cx="34" cy="178" r="6.5"',INK,'d'),('circle','cx="36" cy="175.5" r="2"','#fff','nd'),
         ('path','d="M18 198 Q30 206 42 198"','none','l'),('ellipse','cx="52" cy="194" rx="9" ry="6"','#EE9C9C','nc')]

# ELEFANTE
E='#AEB6C8'; EP='#E9B7C0'
elefante=sit(E,E,'#C9CFDB')+[('ellipse','cx="86" cy="120" rx="46" ry="54"',E,''),('ellipse','cx="214" cy="120" rx="46" ry="54"',E,''),
         ('ellipse','cx="90" cy="122" rx="28" ry="36"',EP,'n'),('ellipse','cx="210" cy="122" rx="28" ry="36"',EP,'n'),
         ('ellipse','cx="150" cy="118" rx="56" ry="54"',E,''),
         ('path','d="M136 140 C134 180 134 208 150 222 C162 232 182 226 180 212 C178 204 168 206 166 212 C158 206 162 180 164 140Z"',E,'')]+eyes(108,24)+cheeks(136,40)

# FRUTAS
naranja=[('circle','cx="150" cy="164" r="92"','#F2A35A',''),('circle','cx="150" cy="80" r="5"','#B87A3E','d'),
         ('ellipse','cx="112" cy="128" rx="14" ry="22" transform="rotate(30 112 128)"','#fff','nh'),
         ('path','d="M152 76 C164 52 198 48 212 60 C200 84 172 90 152 76Z"','#86B872',''),('path','d="M158 74 Q184 66 204 62"','none','l')]
pera=[('path','d="M150 64 C126 64 118 90 120 116 C122 140 76 162 76 210 C76 256 112 276 150 276 C188 276 224 256 224 210 C224 162 178 140 180 116 C182 90 174 64 150 64Z"','#C8D36A',''),
      ('ellipse','cx="116" cy="206" rx="14" ry="26" transform="rotate(15 116 206)"','#fff','nh'),
      ('path','d="M146 68 C146 54 148 40 156 28 L164 32 C156 44 154 56 154 68Z"','#7A5233',''),
      ('path','d="M158 46 C170 24 200 22 212 32 C200 54 176 58 158 46Z"','#86B872','')]
frutilla=[('path','d="M150 270 C100 240 62 190 64 140 C66 104 96 92 150 92 C204 92 234 104 236 140 C238 190 200 240 150 270Z"','#E5605A','')]
import random; random.seed(4)
for x,y in [(110,130),(150,124),(190,130),(92,170),(132,164),(170,166),(208,170),(112,204),(150,204),(188,204),(130,236),(170,236)]:
    frutilla.append(('ellipse',f'cx="{x}" cy="{y}" rx="3.5" ry="5.5"','#F6D27A','nd'))
frutilla+=[('path','d="M150 104 L108 90 L132 80 L112 62 L142 70 L150 46 L158 70 L188 62 L168 80 L192 90Z"','#86B872',''),
           ('path','d="M150 56 L152 36"','none','l')]
zanahoria=[('path','d="M196 92 C222 70 252 74 262 84 C244 92 226 104 210 112Z M190 86 C190 56 212 34 228 34 C226 56 216 74 204 96Z M206 104 C236 100 256 116 260 130 C240 128 220 124 204 118Z"','#86B872',''),
           ('path','d="M206 98 C224 116 220 136 200 156 L76 270 C66 278 56 268 62 258 L156 110 C170 90 190 84 206 98Z"','#F2994A',''),
           ('path','d="M150 132 L166 140 M128 166 L144 176 M106 200 L120 208"','none','l')]
# PECES
def pez(c,cl,stripes):
    p=[('path','d="M228 150 L278 106 C284 140 284 160 278 194Z"',c,''),
       ('path','d="M140 92 C160 70 190 76 200 104Z"',c,''),
       ('ellipse','cx="150" cy="150" rx="94" ry="62"',c,'')]
    if stripes: p+=[('path','d="M150 92 C162 120 162 180 150 208 L174 204 C186 176 186 124 174 96Z"',cl,'n'),('path','d="M196 104 C206 128 206 172 196 196 L210 186 C218 164 218 136 210 114Z"',cl,'n')]
    else: p+=[('ellipse','cx="140" cy="176" rx="40" ry="22"',cl,'n')]
    p+=[('path','d="M130 168 C140 186 160 190 168 176 C156 170 142 168 130 168Z"',c,''),
        ('circle','cx="96" cy="136" r="9"',INK,'d'),('circle','cx="99" cy="132.5" r="2.8"','#fff','nd'),
        ('path','d="M62 160 Q72 168 82 160"','none','l'),('ellipse','cx="104" cy="160" rx="10" ry="6"','#EE9C9C','nc')]
    return p
pez1=pez('#7FB7D9','#D6ECF6',True)
pez2=pez('#F2A65A','#FBE0C0',False)
# DINOS
DG='#8CC79B'; DGL='#D3EDD6'
dino1=[('path','d="M60 170 C30 180 10 210 6 230 C28 222 52 210 70 200Z"',DG,''),
       ('rect','x="92" y="214" width="30" height="58" rx="12"',DG,''),('rect','x="178" y="214" width="30" height="58" rx="12"',DG,''),
       ('ellipse','cx="140" cy="190" rx="86" ry="52"',DG,''),
       ('path','d="M190 170 C200 120 206 80 218 60 L248 66 C236 96 230 140 226 186Z"',DG,''),
       ('ellipse','cx="240" cy="56" rx="38" ry="26"',DG,''),
       ('ellipse','cx="140" cy="206" rx="56" ry="24"',DGL,'n'),
       ('circle','cx="248" cy="48" r="6.5"',INK,'d'),('circle','cx="250.5" cy="45.5" r="2"','#fff','nd'),
       ('path','d="M256 66 Q266 68 272 60"','none','l'),('ellipse','cx="238" cy="64" rx="8" ry="5"','#EE9C9C','nc')]
DO='#F2B26A'; DOL='#FBE2BE'
dino2=[('path','d="M110 190 C70 200 30 230 14 260 C50 250 90 236 120 222Z"',DO,''),
       ('rect','x="104" y="226" width="30" height="48" rx="12"',DO,''),('rect','x="164" y="226" width="30" height="48" rx="12"',DO,''),
       ('ellipse','cx="150" cy="196" rx="62" ry="58"',DO,''),('ellipse','cx="160" cy="206" rx="36" ry="38"',DOL,'n'),
       ('path','d="M196 182 L214 196 L206 202Z"',DO,''),
       ('path','d="M120 150 C110 100 130 50 184 48 C238 46 262 76 262 102 C262 128 236 140 200 140 C180 140 172 150 168 166Z"',DO,''),
       ('circle','cx="196" cy="84" r="7"',INK,'d'),('circle','cx="199" cy="81" r="2.2"','#fff','nd'),
       ('path','d="M214 118 Q236 128 256 114"','none','l'),('ellipse','cx="200" cy="108" rx="10" ry="6"','#EE9C9C','nc'),
       ('circle','cx="246" cy="92" r="3"',INK,'nd')]
globo=[('path','d="M150 222 C140 240 162 252 150 270 C140 284 152 292 156 296"','none','l'),
       ('path','d="M142 218 L158 218 L150 206Z"','#C95A50',''),
       ('path','d="M150 210 C96 196 70 150 72 108 C74 62 108 30 150 30 C192 30 226 62 228 108 C230 150 204 196 150 210Z"','#E0675B',''),
       ('ellipse','cx="112" cy="90" rx="14" ry="26" transform="rotate(25 112 90)"','#fff','nh')]
SET1=dict(perro=dog,gato=gato,conejo=conejo,oso=oso,pollito=pollito,rana=rana,leon=leon,tortuga=tortuga,elefante=elefante,
          manzana=apple,naranja=naranja,pera=pera,frutilla=frutilla,zanahoria=zanahoria,pez1=pez1,pez2=pez2,dino1=dino1,dino2=dino2,globo=globo,
          chancho=pig,lobo=wolf_tail+wolf,**{'lobo-cuerpo':wolf,'lobo-cola':wolf_tail})
