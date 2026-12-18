// Arma palabras.js (lista de palabras para grabar de cada juego) abriendo cada juego en Chromium.
// Uso: desde la raíz del repo, con un servidor en :8765 (python3 -m http.server 8765):
//   node herramientas/palabras/generar.js
// No hace falta correrlo a mano: .github/workflows/palabras.yml lo corre en cada cambio de main.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const raiz = path.join(__dirname, '..', '..');
  const ids = [...fs.readFileSync(path.join(raiz, 'comun.js'), 'utf8').matchAll(/\{ id: '([a-z]+)'/g)].map(m => m[1]);
  const b = await chromium.launch(), p = await b.newPage(), out = {};
  for (const id of ids) {
    await p.goto(`http://localhost:8765/${id}/`);
    await p.waitForFunction(j => localStorage.getItem('juegos.palabras.' + j), id, { timeout: 10000 });
    out[id] = JSON.parse(await p.evaluate(j => localStorage.getItem('juegos.palabras.' + j), id));
  }
  await b.close();
  fs.writeFileSync(path.join(raiz, 'palabras.js'),
    '// Generado por herramientas/palabras/generar.js: las palabras para grabar de cada juego,\n' +
    '// para que Ajustes las muestre aunque el juego no se haya abierto nunca en esta tablet.\n' +
    'window.PALABRAS = {\n' + Object.entries(out).map(([k, v]) => ` ${k}: [\n` + v.map(w => '  ' + JSON.stringify(w)).join(',\n') + '\n ]').join(',\n') + '\n};\n');
  console.log(Object.entries(out).map(([k, v]) => k + ': ' + v.length).join(', '));
})();
