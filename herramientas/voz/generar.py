"""Genera los audios de la voz de la app (voz/*.mp3 y voz/voz.js) con F5-TTS en español.

Voz: F5-Spanish (jpgallegoar/F5-Spanish, CC BY-NC 4.0) imitando a una locutora argentina
(referencia.wav, hablante 7508 de OpenSLR 61 / google-argentinian-spanish, CC BY-SA 4.0).
Solo genera lo que falta: para rehacer una frase, borrar su mp3 y volver a correrlo.

  pip install f5-tts            # CPU alcanza: ~20 s por frase
  HF_HUB_DISABLE_XET=1 python herramientas/voz/generar.py [--rehacer] [--parte=0/2] [--ref=voz.wav --velocidad=0.85]
"""
import json, pathlib, subprocess, sys, tempfile, unicodedata, re
from frases import frases, RAIZ

AQUI = pathlib.Path(__file__).resolve().parent
VOZ = RAIZ / 'voz'
VELOCIDAD = 0.72   # más lento que lo normal: le hablamos a una nena de 2 años


def archivo(k):
    s = unicodedata.normalize('NFD', k).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-') + '.mp3'


# Sin silencio al principio (la voz tiene que salir apenas la nena toca), mono, volumen parejo
# y entrada/salida suave.
FILTRO = ('silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.02,areverse,'
          'silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.08,areverse,'
          'loudnorm=I=-18:TP=-2,afade=t=in:d=0.01,areverse,afade=t=in:d=0.04,areverse')


def pulir(entra, sale):
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', str(entra), '-af', FILTRO,
                    '-ac', '1', '-ar', '24000', '-b:a', '48k', str(sale)], check=True)


def indice(lista):
    mapa = {k: archivo(k) for k in lista if (VOZ / archivo(k)).exists()}
    (VOZ / 'voz.js').write_text(
        '// Generado por herramientas/voz/generar.py: frase (Comun.clave) -> audio en voz/.\n'
        '// Usa self para que lo lean tanto las páginas (Comun.decir) como sw.js.\n'
        'self.VOZ = ' + json.dumps(mapa, ensure_ascii=False, indent=0) + ';\n')
    return mapa


# El modelo lee la "ll" (y la "y" antes de vocal) como una "l": "leva la paja". Se la escribimos
# como suena en rioplatense. LL = 'y' o 'sh' (elegido de oído por Marcos).
LL = 'sh'


def como_suena(t):
    t = re.sub(r'll|y(?=[aeiouáéíóú])', LL, t)
    return re.sub(r'Ll|Y(?=[aeiouáéíóú])', LL.capitalize(), t)


def arg(nombre, si_no):
    return next((a.split('=', 1)[1] for a in sys.argv if a.startswith('--' + nombre + '=')), si_no)


def main():
    global VOZ
    VOZ = pathlib.Path(arg('salida', VOZ))  # --salida=otra/carpeta para probar otra voz sin pisar voz/
    VOZ.mkdir(exist_ok=True)
    lista = frases()
    if '--indice' in sys.argv:
        print(len(indice(lista)), 'en voz.js'); return
    falta = [(k, d) for k, d in lista.items() if '--rehacer' in sys.argv or not (VOZ / archivo(k)).exists()]
    solo = arg('solo', None)  # --solo=regex: rehace solo las frases que coinciden (aunque existan)
    if solo:
        falta = [(k, d) for k, d in lista.items() if re.search(solo, d)]
    parte = arg('parte', None)  # p. ej. --parte=0/2
    if parte:  # para correr varios a la vez
        i, n = map(int, parte.split('/'))
        falta = falta[i::n]
    print(len(falta), 'frases para generar de', len(lista), flush=True)
    if falta:
        from f5_tts.api import F5TTS
        from huggingface_hub import hf_hub_download
        rep = 'jpgallegoar/F5-Spanish'
        tts = F5TTS(model='F5TTS_Base', ckpt_file=hf_hub_download(rep, 'model_1250000.safetensors'),
                    vocab_file=hf_hub_download(rep, 'vocab.txt'))  # usa la placa (cuda/mps) si hay
        ref = pathlib.Path(arg('ref', AQUI / 'referencia.wav'))  # --ref=otra.wav (con otra.txt al lado)
        ref_txt = ref.with_suffix('.txt').read_text().strip()
        vel = float(arg('velocidad', VELOCIDAD))
        # Las frases cortas ("¡Cinco gatos!") con el tiempo que calcula F5 salen apuradas y no se
        # entienden: les damos 0,09 s por byte (mínimo 0,8 s) además del molde.
        import soundfile
        from f5_tts.infer.utils_infer import preprocess_ref_audio_text
        ref_seg = soundfile.info(preprocess_ref_audio_text(str(ref), ref_txt)[0]).duration
        for i, (k, decir) in enumerate(falta):
            # Sin ¡ ni ¿ al principio: el modelo los pronuncia como una sílaba de más
            # ("o uno", "para dos"). Los ! y ? del final sí van, dan la entonación.
            texto = como_suena(decir.replace('¡', '').replace('¿', ''))
            corta = len(texto.encode()) < 20
            dur = ref_seg + max(0.8, 0.09 * len(texto.encode())) if corta else None
            for semilla in (7, 11, 23, 42):  # a veces sale mudo: se prueba con otra semilla
                with tempfile.NamedTemporaryFile(suffix='.wav') as w:
                    tts.infer(ref_file=str(ref), ref_text=ref_txt, gen_text=texto,
                              file_wave=w.name, speed=1 if corta else vel, remove_silence=True,
                              seed=semilla, fix_duration=dur)
                    pulir(w.name, VOZ / archivo(k))
                if (VOZ / archivo(k)).stat().st_size > 2000:
                    break
            print(f'{i + 1}/{len(falta)} {decir}', flush=True)
    print(len(indice(lista)), 'en voz.js')


if __name__ == '__main__':
    main()
