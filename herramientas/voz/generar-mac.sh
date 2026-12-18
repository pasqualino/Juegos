#!/bin/bash
# Genera todas las frases de la app con una voz molde, en una Mac con chip M1 o más nuevo.
# Trabaja en la carpeta donde se corre y deja ahí voz-molde.zip. No sube nada a ningún lado.
#
#   bash generar-mac.sh "/ruta/a/la/nota de voz.m4a"
#
# La nota de voz tiene que ser la lectura de herramientas/voz/LEEME.md (sección "Voz molde");
# los tramos de abajo están medidos para la grabación de Marcos del 2026-12-18.
set -euo pipefail
trap 'echo "*** Falló en la línea $LINENO del script. Mandale a Claude lo que dice arriba."' ERR
[ $# -ge 1 ] || { echo "Uso: bash generar-mac.sh \"nota de voz.m4a\""; exit 1; }
NOTA="$(cd "$(dirname "$1")" && pwd)/$(basename "$1")"
[ -f "$NOTA" ] || { echo "No encuentro la nota de voz: $1"; exit 1; }
RAMA=claude/project-thread-dzrkt7
W="$(pwd)"
echo "== 1/5 Herramientas (uv, Python 3.11)"
command -v uv >/dev/null || curl -LsSf https://astral.sh/uv/install.sh | sh </dev/null
export PATH="$HOME/.local/bin:$PATH"
echo "== 2/5 Código de la app"
rm -rf .codigo && mkdir .codigo && curl -fsSL -o .codigo/c.zip "https://codeload.github.com/pasqualino/juegos/zip/refs/heads/$RAMA"
(cd .codigo && unzip -q c.zip && rm c.zip && mv ./* app)
echo "== 3/5 Modelo de voz (F5-TTS, unos 3 GB la primera vez)"
[ -d .venv ] || uv venv -q --python 3.11 .venv
uv pip install -q --python .venv/bin/python f5-tts imageio-ffmpeg
ln -sf "$(.venv/bin/python -c 'import imageio_ffmpeg as f; print(f.get_ffmpeg_exe())')" .venv/bin/ffmpeg
export PATH="$W/.venv/bin:$PATH"
python -c "import torch; print('GPU de la Mac (mps):', torch.backends.mps.is_available())"
echo "== 4/5 Molde: 8 frases de la nota, pegadas, ~11,6 s"
T="0.89:1.85 2.15:3.47 3.89:5.18 5.50:6.42 6.86:7.76 11.39:12.44 14.00:16.05 18.13:19.52"
F=""; C=""; i=0
for t in $T; do
  F="$F[0:a]atrim=${t%:*}:${t#*:},asetpts=N/SR/TB,afade=t=in:d=0.02,areverse,afade=t=in:d=0.04,areverse,apad=pad_dur=0.22[a$i];"
  C="$C[a$i]"; i=$((i+1))
done
ffmpeg -loglevel error -y -i "$NOTA" -filter_complex "${F}${C}concat=n=$i:v=0:a=1,highpass=f=80,loudnorm=I=-18[o]" \
  -map "[o]" -ac 1 -ar 24000 molde.wav
echo "¡Hola, mi amor! ¿Contamos las manzanas? ¡Una, dos, tres! ¡Muy bien! ¡Mirá el pollito! ¿Dónde está el osito? Había una vez tres chanchitos. ¿Descansamos un ratito?" > molde.txt
echo "== 5/5 Generando las frases (se puede cortar con Ctrl-C y volver a correr: sigue donde quedó)"
cd .codigo/app
HF_HUB_DISABLE_XET=1 PYTORCH_ENABLE_MPS_FALLBACK=1 python herramientas/voz/generar.py \
  --ref="$W/molde.wav" --velocidad=0.85 --salida="$W/voz-molde"
cd "$W" && rm -f voz-molde.zip && zip -q -r voz-molde.zip voz-molde
echo "Listo: $(ls voz-molde/*.mp3 | wc -l | tr -d ' ') frases en $W/voz-molde.zip"
