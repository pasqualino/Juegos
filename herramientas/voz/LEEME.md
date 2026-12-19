# Voz de la app

Todo lo que dicen los juegos viene ya grabado en `voz/` (un mp3 por frase) con una voz
cálida rioplatense, generada una sola vez en la computadora. Así suena igual en iPad y en
Android y funciona sin internet. Orden de prioridad al hablar:

1. la grabación de la familia (Ajustes),
2. el audio de `voz/` (`Comun.decir` en `comun.js`, busca la frase en `voz/voz.js`),
3. la voz del sistema, solo si alguna frase nueva todavía no tiene audio.

## Cómo se genera

- `frases.py` arma la lista: lo que dice cada juego (`palabras.js`) y las frases enteras de
  contar ("¿Contamos las manzanas?", "¡Tres manzanas!").
- `generar.py` genera lo que falta con F5-TTS en español, imitando la voz de `referencia.wav`.
  En CPU tarda ~30 s por frase.

```
pip install f5-tts
HF_HUB_DISABLE_XET=1 python herramientas/voz/generar.py              # solo lo que falta
HF_HUB_DISABLE_XET=1 python herramientas/voz/generar.py --parte=0/2  # y en otra terminal --parte=1/2
python herramientas/voz/generar.py --indice                          # rearma voz/voz.js
```

Si se agrega una frase a un juego, correrlo de nuevo y subir VERSION en `sw.js`.

## Licencias

- Modelo: [F5-Spanish](https://huggingface.co/jpgallegoar/F5-Spanish), CC BY-NC 4.0 (uso no comercial).
- Voz de referencia (`referencia.wav`): hablante 7508 del corpus de español argentino de Google
  (OpenSLR 61, vía `ylacombe/google-argentinian-spanish`), CC BY-SA 4.0.

## Voz molde (una voz de la familia)

En vez de la locutora, el modelo puede imitar a alguien de la familia a partir de una nota de
voz de ~20 s leyendo, con el tono con que se le habla a la nena:

> ¡Hola, mi amor! ¿Contamos las manzanas? ¡Una, dos, tres! ¡Muy bien! ¡Mirá el pollito! ¿Vamos a la playa?
> ¡Qué lindo! ¿Dónde está el osito? ¡Ahí está! Había una vez tres chanchitos. ¡Llegó el lobo! ¿Descansamos un ratito?

El molde (≤ 12 s) se arma con frases sueltas de esa nota y su texto exacto. En una Mac con chip M
`generar-mac.sh` hace todo y deja un zip; la grabación nunca se sube al repo. Los tramos de
`generar-mac.sh` sirven solo para la grabación con la que se midieron: con una nota nueva hay que
medirlos de nuevo (los silencios con `silencedetect` de ffmpeg y el texto con Whisper).

**Voz actual de `voz/`:** la de Marcos (nota del 2026-12-18 a la noche, molde de 11,3 s con 8 frases,
velocidad 0,85). Generada en una MacBook con M4: ~30 s por frase con la GPU (unas 3 h para las 338);
correr varias tandas a la vez no rinde más. Whisper (`verificar.py`) marcó 10; se rehicieron con
otras semillas.
