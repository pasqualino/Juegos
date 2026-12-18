"""Escucha cada audio de voz/ con Whisper y avisa cuáles no dicen lo que deberían.

El modelo de voz a veces agrega sílabas ("o uno", "para dos") o se come palabras. Esto las
encuentra sin tener que escuchar las 338 a mano. No es perfecto (Whisper también se equivoca
con palabras sueltas), así que lo marcado conviene escucharlo antes de rehacerlo.

  python herramientas/voz/verificar.py [--salida=voz] [--borrar]   # --borrar: borra las que fallan
                                                                   # para que generar.py las rehaga
"""
import difflib, re, sys, pathlib
from frases import frases, clave
from generar import archivo, arg, VOZ

NUM = {'1': 'uno', '2': 'dos', '3': 'tres', '4': 'cuatro', '5': 'cinco', '6': 'seis', '7': 'siete',
       '8': 'ocho', '9': 'nueve', '10': 'diez'}


def normal(t):
    t = re.sub(r'\b(10|[1-9])\b', lambda m: NUM[m.group(1)], t)
    return clave(t).replace('á', 'a').replace('é', 'e').replace('í', 'i').replace('ó', 'o').replace('ú', 'u')


def main():
    carpeta = pathlib.Path(arg('salida', VOZ))
    from transformers import pipeline
    asr = pipeline('automatic-speech-recognition', model='openai/whisper-large-v3-turbo')
    malas = []
    for k, decir in frases().items():
        f = carpeta / archivo(k)
        if not f.exists():
            continue
        try:
            oido = asr(str(f), generate_kwargs={'language': 'es', 'task': 'transcribe'})['text']
        except ValueError:  # archivo vacío o roto
            oido = ''
        parecido = difflib.SequenceMatcher(None, normal(decir), normal(oido)).ratio()
        if parecido < 0.85:
            malas.append(f)
            print(f'{parecido:.2f}  {decir!r:45} se oye {oido.strip()!r}', flush=True)
    print(len(malas), 'para revisar')
    if '--borrar' in sys.argv:
        for f in malas:
            f.unlink()


if __name__ == '__main__':
    main()
