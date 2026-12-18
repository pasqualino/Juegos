"""Arma la lista de todo lo que dice la voz sintética en los juegos.

Sale de palabras.js (lo que dice cada juego) más las frases enteras del juego de contar
("¿Contamos las manzanas?", "¡Tres manzanas!"), que se dicen de corrido cuando no hay
grabaciones de la familia. Devuelve [(texto, decir)]: `texto` es lo que pide el juego y
`decir` es cómo lo decimos (con ¡! para que suene alegre si viene sin signos).
"""
import json, re, pathlib

RAIZ = pathlib.Path(__file__).resolve().parents[2]
NUM = ['', 'uno', 'dos', 'tres', 'cuatro', 'cinco', 'seis', 'siete', 'ocho', 'nueve', 'diez']
# [singular, plural, género] igual que CATS en contar/index.html
OBJ = [('manzana', 'manzanas', 'f'), ('naranja', 'naranjas', 'f'), ('pera', 'peras', 'f'), ('frutilla', 'frutillas', 'f'),
       ('dinosaurio', 'dinosaurios', 'm'), ('globo', 'globos', 'm'), ('perro', 'perros', 'm'), ('gato', 'gatos', 'm'),
       ('conejo', 'conejos', 'm'), ('oso', 'osos', 'm'), ('pollito', 'pollitos', 'm'), ('rana', 'ranas', 'f'),
       ('león', 'leones', 'm'), ('tortuga', 'tortugas', 'f'), ('elefante', 'elefantes', 'm'), ('pez', 'peces', 'm')]


# Juego "¿Dónde está…?" (buscar/): para cada objeto, pregunta, encontrado y "ese es".
BUSCAR = ['el sombrero', 'la pelota', 'el osito', 'el gato', 'el auto', 'el globo', 'el libro', 'la corona',
          'los lentes', 'el perro', 'la manzana', 'la gorra', 'el paraguas', 'el conejo', 'el pollito',
          'la tortuga', 'la rana', 'el nido', 'el pez', 'el sol', 'el balde']


def buscar(obj):
    art = obj.split()[0]
    pl = art == 'los'
    ese = {'el': 'Ese es', 'la': 'Esa es', 'los': 'Esos son'}[art]
    return [f'¿Dónde está{"n" if pl else ""} {obj}?', f'¡Ahí está{"n" if pl else ""} {obj}!', f'{ese} {obj}.']


def clave(t):
    """Igual que Comun.clave en comun.js: minúsculas, sin signos ni espacios de más."""
    t = re.sub(r'[¡!¿?.,…:;"]', ' ', t.lower())
    return re.sub(r'\s+', ' ', t).strip()


def alegre(t):
    return t if re.search(r'[!?.…]', t) else '¡' + t[0].upper() + t[1:] + '!'


def frases():
    src = (RAIZ / 'palabras.js').read_text()
    out = {}
    def add(texto, decir=None):
        k = clave(texto)
        if k and k not in out:
            out[k] = decir or alegre(texto)
    for m in re.finditer(r'"say":"([^"]+)"', src):
        add(m.group(1))
    for sing, plur, g in OBJ:
        add(f'¿Contamos {"las" if g == "f" else "los"} {plur}?')
        add(f'¡{"Una" if g == "f" else "Un"} {sing}!')
        for n in range(2, 11):
            add(f'¡{NUM[n].capitalize()} {plur}!')
    for obj in BUSCAR:
        for t in buscar(obj):
            add(t)
    return out


if __name__ == '__main__':
    f = frases()
    print(len(f))
    print(json.dumps(f, ensure_ascii=False, indent=0)[:1500])
