# Geometría propia de cada personaje (viewBox 300x300). (tag, attrs, fill, flags)
# flags: n=sin línea, d=detalle oscuro chico, l=solo línea, h=brillo
def mirror(d):
    import re
    out=[];toks=re.findall(r'[A-Za-z]|-?[\d.]+',d);isx=True;cmd=''
    for t in toks:
        if t.isalpha(): cmd=t;out.append(t);isx=True;continue
        v=float(t)
        if cmd in 'MLCQST' : out.append(f'{300-v:g}' if isx else f'{v:g}');isx=not isx
        elif cmd in 'mlcqst': out.append(f'{-v:g}' if isx else f'{v:g}');isx=not isx
        elif cmd=='H': out.append(f'{300-v:g}')
        elif cmd=='h': out.append(f'{-v:g}')
        else: out.append(t)
    return ' '.join(out)

INK='#3E3433'
def eyes(y=114,dx=22,r=6.5):
    return [('circle',f'cx="{150-dx}" cy="{y}" r="{r}"',INK,'d'),('circle',f'cx="{150+dx}" cy="{y}" r="{r}"',INK,'d'),
            ('circle',f'cx="{150-dx+2}" cy="{y-2.5}" r="2"','#fff','nd'),('circle',f'cx="{150+dx+2}" cy="{y-2.5}" r="2"','#fff','nd')]
def cheeks(y=140,dx=40,c='#EE9C9C'):
    return [('ellipse',f'cx="{150-dx}" cy="{y}" rx="11" ry="7"',c,'nc'),('ellipse',f'cx="{150+dx}" cy="{y}" rx="11" ry="7"',c,'nc')]

TAN='#E6BD8A'; BROWN='#A9714A'; CREAM='#F7EAD6'
earL='M104 84 C80 82 64 112 70 150 C73 170 95 172 101 152 C107 128 116 96 104 84Z'
dog=[('path','d="M192 238 C230 238 252 214 248 182 C246 172 236 174 236 184 C236 206 220 220 190 222Z"',TAN,''),
     ('ellipse','cx="150" cy="214" rx="64" ry="60"',TAN,''),
     ('path','d="M150 168 C124 186 120 236 150 262 C180 236 176 186 150 168Z"',CREAM,'n'),
     ('ellipse','cx="124" cy="262" rx="20" ry="13"',CREAM,''),('ellipse','cx="176" cy="262" rx="20" ry="13"',CREAM,''),
     ('ellipse','cx="150" cy="118" rx="62" ry="56"',TAN,''),
     ('ellipse','cx="174" cy="110" rx="20" ry="22"',BROWN,'n'),
     ('path',f'd="{earL}"',BROWN,''),('path',f'd="{mirror(earL)}"',BROWN,''),
     ('ellipse','cx="150" cy="146" rx="32" ry="23"',CREAM,''),
    ]+eyes(110,24)+[
     ('ellipse','cx="150" cy="134" rx="12" ry="8.5"',INK,'d'),
     ('path','d="M150 142 L150 151 M137 150 Q143 158 150 151 Q157 158 163 150"','none','l'),
    ]+cheeks(144,44)

RED='#E0675B'
apple=[('path','d="M150 96 C122 72 66 80 64 142 C62 204 106 252 150 238 C194 252 238 204 236 142 C234 80 178 72 150 96Z"',RED,''),
       ('ellipse','cx="104" cy="132" rx="14" ry="24" transform="rotate(20 104 132)"','#fff','nh'),
       ('path','d="M146 100 C146 82 150 64 160 50 L168 54 C158 68 155 84 155 100Z"','#7A5233',''),
       ('path','d="M160 70 C172 46 204 42 218 54 C206 78 180 84 160 70Z"','#86B872',''),
       ('path','d="M166 68 Q190 60 210 56"','none','l')]

PINK='#F2B0BA'; PINKD='#E58FA6'
earP='M104 82 L96 36 L140 66Z'
pig=[('path','d="M224 196 c16 -4 22 -18 12 -24 c-8 -4 -14 6 -6 10 c8 4 16 -2 18 -8"','none','l'),
     ('ellipse','cx="150" cy="206" rx="80" ry="56"',PINK,''),
     ('rect','x="104" y="236" width="24" height="38" rx="10"',PINK,''),('rect','x="172" y="236" width="24" height="38" rx="10"',PINK,''),
     ('rect','x="104" y="262" width="24" height="12" rx="5"',PINKD,'n'),('rect','x="172" y="262" width="24" height="12" rx="5"',PINKD,'n'),
     ('path',f'd="{earP}"',PINK,''),('path',f'd="{mirror(earP)}"',PINK,''),
     ('path','d="M106 76 L101 48 L128 66Z"',PINKD,'n'),('path',f'd="{mirror("M106 76 L101 48 L128 66Z")}"',PINKD,'n'),
     ('ellipse','cx="150" cy="122" rx="68" ry="58"',PINK,''),
    ]+eyes(110,26)+[
     ('ellipse','cx="150" cy="142" rx="28" ry="20"',PINKD,''),
     ('ellipse','cx="141" cy="142" rx="4.5" ry="7"','#9C4E5E','d'),('ellipse','cx="159" cy="142" rx="4.5" ry="7"','#9C4E5E','d'),
     ('path','d="M138 168 Q150 176 162 168"','none','l')]+cheeks(140,48,'#EA8E9E')

GREY='#9AA3B6'; GL='#EDEFF4'; GD='#6B7386'
earW='M106 96 L98 30 L144 70Z'
wolf_tail=[('path','d="M196 244 C246 254 272 206 266 160 C262 136 244 136 242 154 C240 190 228 214 194 224Z"',GREY,''),
           ('path','d="M266 160 C262 136 244 136 242 154 C242 166 244 176 246 182 C256 182 266 174 266 160Z"',GL,'')]
wolf=[('ellipse','cx="150" cy="216" rx="58" ry="60"',GREY,''),
      ('path','d="M150 158 C126 190 124 236 150 256 C176 236 174 190 150 158Z"',GL,'n'),
      ('ellipse','cx="124" cy="264" rx="20" ry="12"',GL,''),('ellipse','cx="176" cy="264" rx="20" ry="12"',GL,''),
      ('path',f'd="{earW}"',GREY,''),('path',f'd="{mirror(earW)}"',GREY,''),
      ('path','d="M110 88 L105 48 L134 74Z"',GD,'n'),('path',f'd="{mirror("M110 88 L105 48 L134 74Z")}"',GD,'n'),
      ('path','d="M150 58 C112 58 92 86 90 112 L74 126 L92 134 L80 150 L102 154 L100 168 L124 168 L150 186 L176 168 L200 168 L198 154 L220 150 L208 134 L226 126 L210 112 C208 86 188 58 150 58Z"',GREY,''),
      ('path','d="M122 128 C104 140 100 160 118 166 L150 186 L182 166 C200 160 196 140 178 128 C168 140 132 140 122 128Z"',GL,'n'),
      ('path','d="M150 110 C134 110 128 130 128 146 C128 164 138 172 150 172 C162 172 172 164 172 146 C172 130 166 110 150 110Z"',GL,''),
     ]+eyes(106,27)+[
      ('path','d="M138 136 C138 128 162 128 162 136 C162 144 154 148 150 148 C146 148 138 144 138 136Z"',INK,'d'),
      ('path','d="M150 148 L150 156 M138 156 Q144 164 150 156 Q156 164 162 156"','none','l')]+cheeks(150,46,'#E8A3A8')
