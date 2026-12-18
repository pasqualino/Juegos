import math
from subjects import mirror, eyes, cheeks, INK
def pair(d,fill,fl=''): return [('path',f'd="{d}"',fill,fl),('path',f'd="{mirror(d)}"',fill,fl)]
def smile(y): return [('path',f'd="M150 {y} L150 {y+8} M138 {y+8} Q144 {y+15} 150 {y+8} Q156 {y+15} 162 {y+8}"','none','l')]
def stroke(d,c,w,fl='n'): return ('path',f'd="{d}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"','none',fl)
def star(cx,cy,ro,ri,n,rot=-90):
    pts=[]
    for i in range(2*n):
        r=ro if i%2==0 else ri; a=math.radians(rot+i*180/n); pts.append(f'{cx+r*math.cos(a):.1f} {cy+r*math.sin(a):.1f}')
    return 'M'+' L'.join(pts)+'Z'
def gear(cx,cy,ro,ri,n):
    pts=[];step=360/n
    for i in range(n):
        a=i*step
        for da,r in [(-step*.28,ri),(-step*.16,ro),(step*.16,ro),(step*.28,ri)]:
            t=math.radians(a+da); pts.append(f'{cx+r*math.cos(t):.1f} {cy+r*math.sin(t):.1f}')
    return 'M'+' L'.join(pts)+'Z'

# OSITO (vestir): cabeza arriba, ojos y≈76, cuello≈146, panza≈212, manos a los costados (36,200) y (264,200)
H='#C98E5A'; HL='#EFD3AE'
osito=[('ellipse','cx="100" cy="266" rx="36" ry="28"',H,''),('ellipse','cx="200" cy="266" rx="36" ry="28"',H,''),
       ('ellipse','cx="96" cy="270" rx="18" ry="15"',HL,'n'),('ellipse','cx="204" cy="270" rx="18" ry="15"',HL,'n'),
       ('ellipse','cx="66" cy="176" rx="42" ry="21" transform="rotate(-34 66 176)"',H,''),('ellipse','cx="234" cy="176" rx="42" ry="21" transform="rotate(34 234 176)"',H,''),
       ('circle','cx="35" cy="197" r="9"',HL,'n'),('circle','cx="265" cy="197" r="9"',HL,'n'),('ellipse','cx="150" cy="208" rx="72" ry="68"',H,''),('ellipse','cx="150" cy="220" rx="42" ry="40"',HL,'n'),
       ('circle','cx="96" cy="42" r="23"',H,''),('circle','cx="204" cy="42" r="23"',H,''),
       ('circle','cx="96" cy="42" r="11"',HL,'n'),('circle','cx="204" cy="42" r="11"',HL,'n'),
       ('ellipse','cx="150" cy="88" rx="68" ry="60"',H,''),('ellipse','cx="150" cy="110" rx="28" ry="21"',HL,'')]+eyes(80,26)+[
       ('ellipse','cx="150" cy="100" rx="12" ry="8.5"',INK,'d')]+smile(108)+cheeks(106,46)

sol=[('path',f'd="{star(150,150,128,96,12)}"','#F6C95E',''),('circle','cx="150" cy="150" r="88"','#F6D27A','')]+[
     ('path','d="M112 140 Q122 130 132 140 M168 140 Q178 130 188 140"','none','l'),
     ('path','d="M128 172 Q150 192 172 172"','none','l')]+cheeks(166,50)
CL='#F4F7FB'
nube=[('path','d="M62 200 C30 200 26 156 60 150 C58 112 104 96 126 120 C140 78 206 80 212 128 C250 120 274 154 254 184 C262 204 246 214 230 210 L70 210 C66 210 64 205 62 200Z"',CL,'')]
nube_lluvia=[('path','d="M100 220 C96 232 90 242 100 246 C110 246 108 232 100 220Z M150 232 C146 244 140 254 150 258 C160 258 158 244 150 232Z M200 220 C196 232 190 242 200 246 C210 246 208 232 200 220Z"','#7FB7D9',''),
             ('path','d="M62 180 C30 180 26 136 60 130 C58 92 104 76 126 100 C140 58 206 60 212 108 C250 100 274 134 254 164 C262 184 246 194 230 190 L70 190 C66 190 64 185 62 180Z"','#C9D2E0','')]
gota=[('path','d="M150 40 C120 100 80 150 80 196 C80 240 112 270 150 270 C188 270 220 240 220 196 C220 150 180 100 150 40Z"','#7FB7D9',''),
      ('ellipse','cx="118" cy="200" rx="12" ry="24" transform="rotate(15 118 200)"','#fff','nh')]
copo=[stroke(' '.join(f'M150 150 L{150+110*math.cos(math.radians(a)):.0f} {150+110*math.sin(math.radians(a)):.0f}' for a in range(-90,270,60)),'#8EC3E6',18,'n')]
copo+=[stroke(' '.join(f'M{150+70*math.cos(math.radians(a))+30*math.cos(math.radians(a+s)):.0f} {150+70*math.sin(math.radians(a))+30*math.sin(math.radians(a+s)):.0f} L{150+70*math.cos(math.radians(a)):.0f} {150+70*math.sin(math.radians(a)):.0f}' for a in range(-90,270,60) for s in (40,-40)),'#8EC3E6',13,'n'),
       ('circle','cx="150" cy="150" r="22"','#8EC3E6','n')]
casa=[('rect','x="184" y="42" width="30" height="60"','#B5734F',''),
      ('rect','x="64" y="130" width="172" height="136"','#F3DDB8',''),
      ('path','d="M40 140 L150 46 L260 140Z"','#D9786A',''),
      ('rect','x="128" y="190" width="44" height="76" rx="22"','#9A6A44',''),('circle','cx="162" cy="230" r="3.5"',INK,'nd'),
      ('rect','x="84" y="158" width="34" height="34" rx="4"','#BFDDEB',''),('rect','x="182" y="158" width="34" height="34" rx="4"','#BFDDEB',''),
      ('path','d="M101 158 L101 192 M84 175 L118 175 M199 158 L199 192 M182 175 L216 175"','none','l'),
      ('path','d="M40 270 C80 256 220 256 260 270 L260 280 L40 280Z"','#9CCB86','n')]
nido=[('ellipse','cx="120" cy="150" rx="26" ry="32"','#AFD3EA',''),('ellipse','cx="180" cy="150" rx="26" ry="32"','#AFD3EA',''),('ellipse','cx="150" cy="160" rx="26" ry="32"','#C7E2F2',''),
      ('path','d="M48 160 C48 240 100 268 150 268 C200 268 252 240 252 160 C220 176 80 176 48 160Z"','#B98A5C',''),
      ('path','d="M60 186 Q150 210 240 186 M70 214 Q150 236 230 214 M90 240 Q150 256 210 240"','none','l')]
agua=[('ellipse','cx="150" cy="180" rx="130" ry="76"','#8EC3E6',''),('ellipse','cx="150" cy="186" rx="100" ry="54"','#A9D3EE','n'),
      ('path','d="M90 170 Q105 160 120 170 Q135 180 150 170 M160 200 Q175 190 190 200 Q205 210 220 200"','none','l'),
      ('path','d="M196 140 C210 124 248 126 250 146 C250 160 230 166 214 160 L224 146Z"','#9CCB86',''),
      ('path','d="M44 170 C40 130 46 100 50 84 M58 168 C60 130 66 110 72 96"','none','l'),('ellipse','cx="50" cy="84" rx="6" ry="16"','#9A6A44',''),('ellipse','cx="72" cy="96" rx="6" ry="16"','#9A6A44','')]
burbujas=[('circle','cx="190" cy="110" r="72"','#BFE0F2',''),('circle','cx="96" cy="196" r="54"','#D7C9F0',''),('circle','cx="200" cy="232" r="38"','#F5C9D4',''),
          ('ellipse','cx="164" cy="80" rx="12" ry="22" transform="rotate(40 164 80)"','#fff','nh'),('ellipse','cx="78" cy="176" rx="9" ry="16" transform="rotate(40 78 176)"','#fff','nh'),('ellipse','cx="188" cy="218" rx="6" ry="11" transform="rotate(40 188 218)"','#fff','nh')]
engranaje=[('path',f'd="{gear(150,150,128,100,8)} M192 150 A42 42 0 1 0 108 150 A42 42 0 1 0 192 150Z" fill-rule="evenodd"','#9AA3B6','')]
chocolate=[('path','d="M206 140 C254 140 254 214 206 214" stroke="#E7766A" stroke-width="18" fill="none"','none','n'),
           ('path','d="M70 120 L230 120 L218 250 C216 264 204 272 190 272 L110 272 C96 272 84 264 82 250Z"','#E7766A',''),
           ('ellipse','cx="150" cy="122" rx="80" ry="16"','#8A5A3C',''),
           ('path','d="M110 96 C100 80 120 70 110 50 M150 96 C140 80 160 70 150 46 M190 96 C180 80 200 70 190 50"','none','l')]
corona=[('path','d="M50 220 L40 90 L100 150 L150 70 L200 150 L260 90 L250 220Z"','#F6CF6E',''),('rect','x="48" y="208" width="204" height="32" rx="8"','#EDB84E',''),
        ('circle','cx="40" cy="88" r="12"','#F6CF6E',''),('circle','cx="150" cy="66" r="12"','#F6CF6E',''),('circle','cx="260" cy="88" r="12"','#F6CF6E',''),
        ('circle','cx="150" cy="224" r="11"','#E7766A',''),('circle','cx="96" cy="224" r="8"','#7FB7D9',''),('circle','cx="204" cy="224" r="8"','#9CCB86','')]
galera=[('ellipse','cx="150" cy="236" rx="128" ry="30"','#4E4A5E',''),('path','d="M82 232 L92 66 C92 52 208 52 208 66 L218 232Z"','#4E4A5E',''),
        ('path','d="M86 196 L214 196 L216 228 L84 228Z"','#D9786A','')]
gorra=[('path','d="M60 196 C60 110 100 76 150 76 C200 76 240 110 240 196Z"','#7FB7D9',''),
       ('path','d="M150 196 C200 190 260 196 288 216 C260 230 196 222 150 214Z"','#6AA3C8',''),
       ('path','d="M150 80 L150 194 M104 92 C96 120 94 160 96 194 M196 92 C204 120 206 160 204 194"','none','l'),('circle','cx="150" cy="78" r="10"','#6AA3C8','')]
guantes=[('path','d="M96 240 L96 140 C96 92 120 70 150 70 C182 70 204 94 204 140 L204 240Z"','#E7766A',''),
         ('path','d="M96 170 C60 150 50 110 70 100 C86 92 98 116 100 140Z"','#E7766A',''),
         ('rect','x="86" y="224" width="128" height="44" rx="12"','#F6E3D0',''),('path','d="M110 232 L110 262 M130 232 L130 262 M150 232 L150 262 M170 232 L170 262 M190 232 L190 262"','none','l')]
helado=[('path','d="M100 150 L150 286 L200 150Z"','#E6B477',''),('path','d="M112 170 L176 230 M132 160 L188 214 M188 170 L124 230 M168 160 L112 214"','none','l'),
        ('circle','cx="150" cy="138" r="56"','#F3E3C4',''),('circle','cx="150" cy="80" r="48"','#F2B0BA',''),('circle','cx="150" cy="34" r="12"','#E0675B','')]
lentes=[stroke('M86 128 Q150 112 214 128','#4E4A5E',10,'n'),
        ('path','d="M30 128 L136 128 C136 178 116 196 84 196 C52 196 34 176 30 128Z"','#5D6E8E',''),
        ('path',f'd="{mirror("M30 128 L136 128 C136 178 116 196 84 196 C52 196 34 176 30 128Z")}"','#5D6E8E',''),
        ('path','d="M50 144 L80 140 M184 144 L214 140"','#fff','nh'),stroke('M50 146 L78 142 M190 146 L218 142','#fff',6,'n')]
antiparras=[('rect','x="10" y="130" width="280" height="40" rx="14"','#E7766A',''),
            ('rect','x="34" y="100" width="232" height="104" rx="50"','#6B7386',''),
            ('rect','x="48" y="112" width="204" height="80" rx="40"','#A9D3EE',''),
            ('ellipse','cx="100" cy="136" rx="22" ry="8" transform="rotate(-10 100 136)"','#fff','nh')]
mono=[('path','d="M150 150 C110 100 40 90 40 150 C40 210 110 200 150 150Z"','#E0675B',''),('path',f'd="{mirror("M150 150 C110 100 40 90 40 150 C40 210 110 200 150 150Z")}"','#E0675B',''),
      ('path','d="M140 160 L110 240 L130 236 L142 252 L150 170Z M160 160 L190 240 L170 236 L158 252 L150 170Z"','#C95A50',''),
      ('ellipse','cx="150" cy="150" rx="22" ry="26"','#E0675B','')]
SN='#F4F7FB'
muneco=[('circle','cx="150" cy="214" r="70"',SN,''),('circle','cx="150" cy="112" r="50"',SN,''),
        ('path','d="M104 138 C130 154 170 154 196 138 L200 158 C170 172 130 172 100 158Z"','#E7766A',''),('path','d="M170 160 L178 206 L196 202 L188 156Z"','#E7766A',''),
        ('path','d="M150 112 L196 120 L150 124Z"','#F2994A','')]+[
        ('circle','cx="132" cy="98" r="6"',INK,'d'),('circle','cx="168" cy="98" r="6"',INK,'d'),
        ('circle','cx="150" cy="196" r="7"',INK,'d'),('circle','cx="150" cy="226" r="7"',INK,'d'),
        ('path','d="M96 70 L204 70 L204 78 L96 78Z"','#4E4A5E',''),('rect','x="116" y="28" width="68" height="46" rx="6"','#4E4A5E',''),
        ('path','d="M84 190 L40 160 M60 174 L50 150 M216 190 L260 160 M240 174 L250 150"','none','l')]
paraguas=[stroke('M150 120 L150 250 C150 276 120 276 118 256','#8A5E3C',12,'n'),
          ('path','d="M20 130 C20 60 80 24 150 24 C220 24 280 60 280 130 C258 116 238 116 216 130 C194 116 172 116 150 130 C128 116 106 116 84 130 C62 116 42 116 20 130Z"','#B9A3E3',''),
          ('path','d="M150 26 C126 50 112 90 116 128 M150 26 C174 50 188 90 184 128"','none','l'),('circle','cx="150" cy="20" r="8"','#8A5E3C','')]
ring=[]
for i in range(8):
    a0=math.radians(i*45-22.5);a1=math.radians(i*45+22.5);R1,R2=118,70
    d=f'M{150+R2*math.cos(a0):.1f} {150+R2*math.sin(a0):.1f} L{150+R1*math.cos(a0):.1f} {150+R1*math.sin(a0):.1f} A{R1} {R1} 0 0 1 {150+R1*math.cos(a1):.1f} {150+R1*math.sin(a1):.1f} L{150+R2*math.cos(a1):.1f} {150+R2*math.sin(a1):.1f} A{R2} {R2} 0 0 0 {150+R2*math.cos(a0):.1f} {150+R2*math.sin(a0):.1f}Z'
    ring.append(('path',f'd="{d}"','#E7766A' if i%2==0 else '#F7F2EC','n'))
salvavidas=ring+[('circle','cx="150" cy="150" r="118" fill-opacity="0"','none','l'),('circle','cx="150" cy="150" r="70"','none','l')]
sombrero=[('ellipse','cx="150" cy="186" rx="140" ry="50"','#EED29A',''),('path','d="M82 184 C82 110 110 86 150 86 C190 86 218 110 218 184Z"','#EED29A',''),
          ('path','d="M84 160 L216 160 L218 184 L82 184Z"','#E58FA6',''),('path','d="M200 168 C230 160 240 190 214 196 C236 210 220 232 202 212Z"','#E58FA6','')]
R12='transform="rotate(-14 150 250)"'
sombrilla=[('path','d="M10 270 C60 240 240 240 290 270 L290 290 L10 290Z"','#F5E0B0',''),
           ('rect',f'x="146" y="40" width="8" height="222" rx="4" {R12}','#8A5E3C',''),
           ('path',f'd="M40 120 C40 64 92 34 150 34 C208 34 260 64 260 120 C242 108 222 108 204 120 C186 108 168 108 150 120 C132 108 114 108 96 120 C78 108 58 108 40 120Z" {R12}','#E7766A',''),
           ('path',f'd="M150 36 C126 56 114 86 114 114 C126 108 138 110 150 120 C162 110 174 108 186 114 C186 86 174 56 150 36Z" {R12}','#F7F2EC',''),
           ('circle',f'cx="150" cy="32" r="7" {R12}','#8A5E3C','')]
balde=[stroke('M80 130 C80 50 220 50 220 130','#6B7386',8,'n'),
       ('path','d="M70 120 L230 120 L212 262 C210 270 202 276 194 276 L106 276 C98 276 90 270 88 262Z"','#7FB7D9',''),
       ('ellipse','cx="150" cy="122" rx="80" ry="16"','#6AA3C8',''),('path','d="M84 230 L216 230"','none','l')]
SET2=dict(osito=osito,sol=sol,nube=nube,**{'nube-lluvia':nube_lluvia,'muneco-nieve':muneco},gota=gota,copo=copo,casa=casa,nido=nido,agua=agua,burbujas=burbujas,
          engranaje=engranaje,chocolate=chocolate,corona=corona,galera=galera,gorra=gorra,guantes=guantes,helado=helado,lentes=lentes,
          antiparras=antiparras,mono=mono,paraguas=paraguas,salvavidas=salvavidas,sombrero=sombrero,sombrilla=sombrilla,balde=balde)
