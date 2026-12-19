// Guarda la app entera para que funcione sin internet.
// Al publicar cambios, subir VERSION para que las tablets bajen lo nuevo.
const VERSION = 'juegos-v27';
const FILES = [
  './', 'index.html', 'manifest.webmanifest', 'anim.js', 'fondo.css', 'comun.js',
  'ajustes/', 'ajustes/index.html', 'grabador.js', 'palabras.js', 'img/burbujas.svg', 'img/engranaje.svg',
  'contar/', 'contar/index.html',
  'burbujas/', 'burbujas/index.html',
  'caminos/', 'caminos/index.html',
  'img/casa.svg', 'img/conejo.svg', 'img/dino1.svg', 'img/dino2.svg', 'img/elefante.svg', 'img/frutilla.svg', 'img/gato.svg', 'img/globo.svg', 'img/agua.svg', 'img/leon.svg', 'img/manzana.svg', 'img/naranja.svg', 'img/nido.svg', 'img/oso.svg', 'img/pera.svg', 'img/perro.svg', 'img/pez1.svg', 'img/pez2.svg', 'img/pollito.svg', 'img/rana.svg', 'img/tortuga.svg', 'img/zanahoria.svg',
  'vestir/', 'vestir/index.html',
  'img/osito.svg', 'img/sombrero.svg', 'img/gorra.svg', 'img/galera.svg', 'img/corona.svg', 'img/lentes.svg', 'img/antiparras.svg', 'img/salvavidas.svg', 'img/helado.svg', 'img/paraguas.svg', 'img/guantes.svg', 'img/chocolate.svg', 'img/mono.svg', 'img/balde.svg', 'img/sol.svg', 'img/nube-lluvia.svg', 'img/nube.svg', 'img/copo.svg', 'img/muneco-nieve.svg', 'img/sombrilla.svg', 'img/gota.svg',
  'chanchitos/', 'chanchitos/index.html', 'chanchitos/fondo.webp',
  'img/chancho.svg', 'img/lobo.svg', 'img/lobo-cuerpo.svg', 'img/lobo-cola.svg', 'img/casa-paja.svg', 'img/casa-palos.svg', 'img/casa-ladrillos.svg', 'img/atado-paja.svg', 'img/atado-palos.svg', 'img/ladrillo.svg', 'img/llama.svg', 'img/soplido.svg', 'img/humo.svg',
  'buscar/', 'buscar/index.html', 'buscar/cuarto.webp', 'buscar/cuarto-frente.webp', 'buscar/jardin.webp', 'buscar/jardin-frente.webp',
  'img/pelota.svg', 'img/auto.svg', 'img/libro.svg', 'img/lupa.svg', 'img/arbol.svg',
  'img/fondo/manchas.webp', 'img/fondo/grano.webp', 'img/fondo/nube.webp', 'img/fondo/lomas-mascara.webp', 'img/fondo/lomas-linea.webp', 'img/fondo/burbuja-mascara.webp', 'img/fondo/burbuja-textura.webp',
  'fonts/fonts.css', 'fonts/baloo2.woff2', 'fonts/nunito.woff2',
  'icons/icon-192-osito.png', 'icons/icon-512-osito.png', 'icons/apple-touch-icon-osito.png', 'icons/favicon-32-osito.png'
];
// La voz de la app (voz/*.mp3): la lista sale de voz/voz.js.
try { importScripts('voz/voz.js'); FILES.push('voz/voz.js', ...Object.values(self.VOZ).map(f => 'voz/' + f)); } catch (e) {}
self.addEventListener('install', e => {
  e.waitUntil(caches.open(VERSION).then(c => c.addAll(FILES)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(keys => Promise.all(keys.filter(k => k !== VERSION).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});
// Primero lo guardado (rápido y sin internet); si hay internet, se actualiza por detrás.
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET' || new URL(e.request.url).origin !== location.origin) return;
  e.respondWith(caches.open(VERSION).then(async c => {
    const hit = await c.match(e.request, {ignoreSearch: true});
    const net = fetch(e.request).then(r => { if (r.ok) c.put(e.request, r.clone()); return r; }).catch(() => null);
    if (hit) { e.waitUntil(net); return hit; }
    return (await net) || (await c.match('index.html')) || Response.error();
  }));
});
