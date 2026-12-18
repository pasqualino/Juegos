# Dibujos en acuarela

Todos los dibujos de `img/` salen de acá (estilo "cuento en acuarela", elegido por Marcos el 18/12/2026).

- `subjects.py`, `set1.py`, `set2.py`: la forma de cada dibujo (coordenadas 0..300, de frente, formas simples).
- `build.py`: la receta de la acuarela (filtros SVG: borde irregular, manchas, borde más oscuro, granulado, línea de lápiz marrón #5A4A44).
- `hornear.py`: pinta cada dibujo con Chromium (Playwright) a 640x640 px y lo guarda como `img/<nombre>.svg` con un WebP adentro, así los juegos lo usan igual que antes y no se filtra nada en vivo en la tablet.

Para sumar un dibujo: agregarlo a `set2.py` (o un set nuevo) y correr `python3 hornear.py ../../img <nombre>`.
Piezas que se animan por separado (por ejemplo `lobo-cuerpo` y `lobo-cola`) comparten el mismo marco para encimarse exacto.

- `set4.py`: pelota, auto, libro, lupa y árbol (juego "¿Dónde está…?"). `escenas_buscar.py`: las escenas de ese juego (cuarto, jardín) en `buscar/`.
