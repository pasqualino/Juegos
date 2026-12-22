// Cosas comunes a todos los juegos y al menú principal.
// - Ajustes generales (sonidos, descanso) guardados en un solo lugar.
// - Voces de la familia en una sola base, para grabarlas todas desde Ajustes del menú principal.
// - Botón de la esquina (engranaje clásico): mantener apretado 2 s abre "Juegos / Seguir jugando / Ajustes".
// - El gesto "atrás" de Android no saca a la nena del juego.
(function () {
  const $ = i => document.getElementById(i);
  const raiz = document.currentScript.src.replace(/comun\.js.*$/, '');
  const IMG = n => raiz + 'img/' + n + '.svg';

  // ---- juegos (nombre para los adultos, icono, color de su fondo) ----
  const JUEGOS = [
    { id: 'contar', nombre: 'Contamos', icono: 'manzana', color: '#EAF4F1' },
    { id: 'burbujas', nombre: 'Burbujas', icono: 'burbujas', color: '#E6F4FB' },
    { id: 'caminos', nombre: 'Caminitos', icono: 'perro', color: '#EEF6E8' },
    { id: 'vestir', nombre: 'Vestimos al osito', icono: 'osito', color: '#F3ECF7' },
    { id: 'chanchitos', nombre: 'Los tres chanchitos', icono: 'chancho', color: '#DDEEF5' },
    { id: 'buscar', nombre: '¿Dónde está?', icono: 'lupa', color: '#F4E3DA' }
  ];

  // ---- dibujo de cada juego: el mismo en el menú y en la pantalla de empezar ----
  const I = (n, st) => `<img src="${IMG(n)}" alt="" draggable="false" style="${st}">`;
  const ICONOS = {
    contar: I('manzana', 'left:4%;top:44%;width:40%') + I('manzana', 'left:30%;top:4%;width:40%') + I('manzana', 'left:56%;top:44%;width:40%') +
      '<b class="cm-num" style="left:0;right:0;top:30%;color:#EDBE45">3</b>',
    burbujas: I('burbujas', 'left:6%;top:4%;width:88%'),
    caminos: '<svg viewBox="0 0 100 100" style="inset:0;width:100%;height:100%"><path d="M14 78 Q30 20 60 50 T90 40" stroke="#C9E2BB" stroke-width="13" fill="none" stroke-linecap="round"/><path d="M14 78 Q30 20 60 50 T90 40" stroke="#fff" stroke-width="2.5" stroke-dasharray="3 5" fill="none" stroke-linecap="round"/></svg>' +
      I('perro', 'left:-2%;top:54%;width:40%') + I('casa', 'left:58%;top:2%;width:42%'),
    vestir: I('osito', 'left:14%;top:12%;width:72%') + I('gorra', 'left:62%;top:-2%;width:36%') + I('paraguas', 'left:-2%;top:54%;width:40%'),
    chanchitos: I('casa-ladrillos', 'left:30%;top:0;width:70%') + I('chancho', 'left:-2%;top:40%;width:52%') + I('lobo', 'left:58%;top:44%;width:44%'),
    buscar: I('sombrero', 'left:20%;top:2%;width:60%') + I('gato', 'left:2%;top:46%;width:46%') + I('lupa', 'left:50%;top:44%;width:50%')
  };
  // Pone el dibujo del juego dentro de `el` (que tiene que tener tamaño). inset: margen interno.
  function icono(el, juego, inset = '9%') {
    estilo();
    el.innerHTML = `<div class="cm-ic" style="inset:${inset}">${ICONOS[juego] || ''}</div>`;
    if (el.id === 'go') pantallaEmpezar(el);
  }
  // Pantalla de empezar de cada juego: el juego espera un toque (hace falta uno para que
  // suene la voz en iPad). Para que se entienda: botón verde de "play" pegado al dibujo,
  // una onda suave que sale del círculo cada tanto, y toda la pantalla sirve para empezar.
  // Si los dibujos todavía no llegaron, tres puntitos de colores en su lugar.
  function pantallaEmpezar(go) {
    go.classList.add('cm-go');
    go.insertAdjacentHTML('beforeend', '<span class="cm-onda"></span><span class="cm-play"><i></i></span><span class="cm-cargando"><i></i><i></i><i></i></span>');
    const imgs = [...go.querySelectorAll('.cm-ic img')];
    const pendientes = imgs.filter(i => !i.complete);
    if (pendientes.length) {
      go.classList.add('cm-espera');
      let n = pendientes.length;
      const listo = () => { if (--n <= 0) go.classList.remove('cm-espera'); };
      pendientes.forEach(i => { i.addEventListener('load', listo, { once: true }); i.addEventListener('error', listo, { once: true }); });
      setTimeout(() => go.classList.remove('cm-espera'), 6000);
    }
    const fondo = go.closest('#start');
    if (fondo) fondo.addEventListener('click', e => { if (e.target === fondo) go.click(); });
  }

  // ---- ajustes generales ----
  const opt = { sonidos: true, descanso: 10 }; // descanso en minutos de juego (0 = nunca)
  try { Object.assign(opt, JSON.parse(localStorage.getItem('juegos.opt') || '{}')); } catch (e) {}
  const guardar = () => { try { localStorage.setItem('juegos.opt', JSON.stringify(opt)); } catch (e) {} };

  // ---- descanso: cuenta solo el tiempo que la app está a la vista ----
  let acum = 0, desde = null, activo = false, quieto = false;
  const jugado = () => acum + (desde ? performance.now() - desde : 0);
  const parar = () => { if (desde) { acum += performance.now() - desde; desde = null; } };
  const correr = () => { if (activo && !quieto && !document.hidden && desde === null) desde = performance.now(); };
  function empezar() { acum = 0; desde = null; activo = true; quieto = false; correr(); }
  document.addEventListener('visibilitychange', () => document.hidden ? parar() : correr());
  const descansar = () => opt.descanso > 0 && jugado() >= opt.descanso * 60000;

  // ---- voces de la familia (IndexedDB "voces", clave "juego:palabra") ----
  let db = null;
  function abrir() {
    if (db) return Promise.resolve(db);
    return new Promise(r => {
      try {
        const q = indexedDB.open('voces', 1);
        q.onupgradeneeded = () => q.result.createObjectStore('rec');
        q.onsuccess = () => r(db = q.result);
        q.onerror = () => r(null);
      } catch (e) { r(null); }
    });
  }
  const tx = m => db.transaction('rec', m).objectStore('rec');
  const leer = k => new Promise(r => { try { const q = tx('readonly').get(k); q.onsuccess = () => r(q.result || null); q.onerror = () => r(null); } catch (e) { r(null); } });
  function escribir(k, blob) {
    return new Promise(r => {
      try { const q = blob ? tx('readwrite').put(blob, k) : tx('readwrite').delete(k); q.onsuccess = q.onerror = () => r(); }
      catch (e) { r(); }
    });
  }
  // Antes cada juego guardaba sus voces en su propia base: se copian una vez a la común.
  function migrar(juego) {
    const marca = 'juegos.migrado.' + juego;
    if (localStorage.getItem(marca)) return Promise.resolve();
    return new Promise(r => {
      try {
        const q = indexedDB.open(juego, 1);
        q.onupgradeneeded = () => q.result.createObjectStore('rec');
        q.onerror = () => r();
        q.onsuccess = () => {
          const vieja = q.result, todo = [];
          try {
            const c = vieja.transaction('rec', 'readonly').objectStore('rec').openCursor();
            c.onsuccess = async () => {
              const cur = c.result;
              if (cur) { todo.push([cur.key, cur.value]); cur.continue(); return; }
              for (const [k, v] of todo) if (!(await leer(juego + ':' + k))) await escribir(juego + ':' + k, v);
              vieja.close(); try { localStorage.setItem(marca, '1'); } catch (e) {}
              r();
            };
            c.onerror = () => r();
          } catch (e) { r(); }
        };
      } catch (e) { r(); }
    });
  }
  // Un juego pide sus grabaciones: devuelve {palabra: url}. También deja anotada su lista
  // de palabras para que Ajustes del menú principal sepa qué se puede grabar.
  async function voces(juego, palabras) {
    try { localStorage.setItem('juegos.palabras.' + juego, JSON.stringify(palabras.map(({ k, say, g, img, c }) => ({ k, say, g, img, c })))); } catch (e) {}
    const recs = {};
    if (!await abrir()) return recs;
    await migrar(juego);
    for (const w of palabras) { const b = await leer(juego + ':' + w.k); if (b) recs[w.k] = URL.createObjectURL(b); }
    return recs;
  }
  async function grabacion(juego, k) { return await abrir() ? leer(juego + ':' + k) : null; }
  async function guardarGrabacion(juego, k, blob) { if (await abrir()) await escribir(juego + ':' + k, blob); }

  // ---- voz de la app ----
  // Lo que dice cada juego ya viene grabado en voz/ (voz cálida generada una vez con
  // herramientas/voz; voz/voz.js dice qué frase está en qué archivo). Si falta alguna frase,
  // la dice la voz del sistema. Las grabaciones de la familia las resuelve cada juego antes.
  const clave = t => String(t).toLowerCase().replace(/[¡!¿?.,…:;"]/g, ' ').replace(/\s+/g, ' ').trim();
  (() => { const sc = document.createElement('script'); sc.src = raiz + 'voz/voz.js'; document.head.appendChild(sc); })();
  let esVoz = null, turno = 0;
  const elegirVoz = () => { const v = speechSynthesis.getVoices();
    esVoz = v.find(x => /es[-_]AR/i.test(x.lang)) || v.find(x => /es[-_](419|UY|US|MX|CL|CO)/i.test(x.lang)) || v.find(x => /^es/i.test(x.lang)) || null; };
  if ('speechSynthesis' in window) { elegirVoz(); speechSynthesis.addEventListener('voiceschanged', elegirVoz); }
  // Un solo reproductor para toda la voz, "desbloqueado" con el primer toque: en iPad/iPhone un
  // Audio nuevo que arranca desde un temporizador (no desde un toque) a veces no suena, y entonces
  // la consigna se perdía (por ejemplo al cambiar de escena).
  const SILENCIO = 'data:audio/wav;base64,UklGRiQAAABXQVZFZm10IBAAAAABAAEAQB8AAEAfAAABAAgAZGF0YQAAAAA=';
  const voz = new Audio(); voz.preload = 'auto';
  let desbloqueada = false;
  function desbloquear() {
    if (desbloqueada) return; desbloqueada = true;
    if (voz.src) return; // ya está diciendo algo pedido en este mismo toque
    voz.src = SILENCIO;
    voz.play().then(() => { if (voz.src === SILENCIO) voz.pause(); }).catch(() => { desbloqueada = false; });
  }
  addEventListener('pointerdown', desbloquear, true); addEventListener('touchend', desbloquear, true);
  function callar() {
    turno++;
    try { voz.pause(); } catch (e) {}
    try { speechSynthesis.cancel(); } catch (e) {}
  }
  function sintetizar(texto, rate, volumen, fin) {
    if (!('speechSynthesis' in window)) return fin();
    const u = new SpeechSynthesisUtterance(texto); u.lang = esVoz?.lang || 'es-AR'; if (esVoz) u.voice = esVoz;
    u.rate = rate; u.pitch = 1.1; u.volume = volumen; u.onend = u.onerror = fin;
    speechSynthesis.speak(u); setTimeout(fin, 600 + String(texto).length * 110);
  }
  // Dice `texto`. Devuelve una promesa que se cumple cuando termina (o si no se pudo).
  // Si el audio grabado no arranca, la dice la voz del sistema (mejor eso que silencio).
  function decir(texto, { rate = 0.85, volumen = 0.95 } = {}) {
    callar();
    const mio = turno;
    return new Promise(res => {
      let listo = false; const fin = () => { if (!listo) { listo = true; res(); } };
      const f = (window.VOZ || {})[clave(texto)];
      if (!f) return sintetizar(texto, rate, volumen, fin);
      voz.onended = () => { if (turno === mio) fin(); };
      voz.onerror = () => { if (turno === mio) sintetizar(texto, rate, volumen, fin); };
      voz.src = raiz + 'voz/' + f; voz.volume = volumen; voz.currentTime = 0;
      voz.play().catch(() => { if (turno === mio) sintetizar(texto, rate, volumen, fin); });
      setTimeout(fin, 8000);
    });
  }

  // ---- "atrás" de Android: queda en la misma pantalla ----
  function sinAtras() {
    try {
      history.pushState({ quieto: 1 }, '');
      addEventListener('popstate', () => history.pushState({ quieto: 1 }, ''));
    } catch (e) {}
  }

  // ---- botón de la esquina ----
  const CSS = `
.cm-ic{position:absolute;pointer-events:none;container-type:size}
.cm-go{overflow:visible;-webkit-tap-highlight-color:transparent}
.cm-go .cm-ic{transition:opacity .4s}
.cm-go.cm-espera .cm-ic{opacity:0}
.cm-go>span{position:absolute;pointer-events:none}
.cm-onda{inset:0;border-radius:50%;border:4px solid rgba(94,140,134,.45);opacity:0;animation:cm-onda 2.8s cubic-bezier(.2,.6,.4,1) infinite}
@keyframes cm-onda{0%{transform:scale(1);opacity:.9}100%{transform:scale(1.32);opacity:0}}
.cm-play{right:-2%;bottom:-2%;width:30%;aspect-ratio:1;border-radius:50%;background:#5E8C86;border:5px solid #fff;box-sizing:border-box;box-shadow:0 4px 10px rgba(46,52,56,.16);animation:cm-latir 1.6s ease-in-out infinite}
.cm-play i{position:absolute;left:36%;top:27%;width:38%;height:46%;background:#fff;clip-path:polygon(0 0,100% 50%,0 100%);border-radius:3px}
@keyframes cm-latir{0%,100%{transform:scale(1)}50%{transform:scale(1.08)}}
.cm-cargando{inset:0;display:flex;align-items:center;justify-content:center;gap:5%;opacity:0;transition:opacity .3s}
.cm-espera .cm-cargando{opacity:1}
.cm-cargando i{width:9%;aspect-ratio:1;border-radius:50%;background:#E7766A;animation:cm-salto 1.1s ease-in-out infinite}
.cm-cargando i:nth-child(2){background:#F6D27A;animation-delay:.18s}
.cm-cargando i:nth-child(3){background:#7FB7D9;animation-delay:.36s}
@keyframes cm-salto{0%,100%{transform:translateY(0)}40%{transform:translateY(-55%)}}
@media (prefers-reduced-motion:reduce){.cm-onda,.cm-play,.cm-cargando i{animation:none}}
.cm-ic img,.cm-ic svg,.cm-ic b{position:absolute;pointer-events:none}
.cm-num{font:800 45cqw "Baloo 2",system-ui,sans-serif;text-align:center;line-height:1;-webkit-text-stroke:.14em #fff;paint-order:stroke fill;text-shadow:0 .05em .1em rgba(46,52,56,.14)}
#cm-esq{position:fixed;top:max(12px,env(safe-area-inset-top));right:max(12px,env(safe-area-inset-right));width:68px;height:68px;z-index:40;display:grid;place-items:center;border-radius:50%;background:rgba(255,255,255,.55);opacity:.5;touch-action:none;-webkit-tap-highlight-color:transparent;transition:opacity .3s}
#cm-esq img{width:42px;height:42px;pointer-events:none}
#cm-esq.on{opacity:1}
#menu.on~#cm-esq{display:none}
#cm-ani{position:absolute;inset:-5px;border-radius:50%;opacity:0;background:conic-gradient(#5E8C86 calc(var(--p,0)*1turn),transparent 0);-webkit-mask:radial-gradient(circle,transparent 33px,#000 34px);mask:radial-gradient(circle,transparent 33px,#000 34px)}
#cm-hoja{position:fixed;inset:0;z-index:41;display:none;place-items:center;background:rgba(46,52,56,.32);font-family:"Baloo 2",system-ui,sans-serif}
#cm-hoja.on{display:grid}
#cm-hoja .caja{background:#F7F5F0;border-radius:36px;padding:36px 40px;display:flex;gap:28px;flex-wrap:wrap;justify-content:center;max-width:94vw}
#cm-hoja button,#cm-hoja a{width:210px;height:190px;border-radius:28px;background:#fff;border:4px solid #5E8C86;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;font:800 24px "Baloo 2",system-ui,sans-serif;color:#2E3438;text-decoration:none;cursor:pointer;padding:0}
#cm-hoja img{width:88px;height:88px;pointer-events:none}
@media(max-width:760px){#cm-hoja button,#cm-hoja a{width:150px;height:150px;font-size:19px}#cm-hoja img{width:62px;height:62px}}`;
  function estilo() { if ($('cm-css')) return; const s = document.createElement('style'); s.id = 'cm-css'; s.textContent = CSS; document.head.appendChild(s); }

  // Mantener apretado `ms` milisegundos, con un anillo que se llena despacio.
  function mantener(el, ms, alFinal) {
    const ani = el.querySelector('#cm-ani');
    let t0 = 0, raf = 0;
    const tic = () => {
      const p = (performance.now() - t0) / ms;
      ani.style.setProperty('--p', Math.min(p, 1)); ani.style.opacity = p > .08 ? 1 : 0;
      if (p >= 1) { fin(); alFinal(); } else raf = requestAnimationFrame(tic);
    };
    const fin = () => { cancelAnimationFrame(raf); raf = 0; ani.style.opacity = 0; el.classList.remove('on'); };
    el.addEventListener('pointerdown', e => { e.preventDefault(); e.stopPropagation(); t0 = performance.now(); el.classList.add('on'); raf = requestAnimationFrame(tic); });
    for (const ev of ['pointerup', 'pointercancel', 'pointerleave']) el.addEventListener(ev, fin);
  }
  function boton(label) {
    estilo();
    const b = document.createElement('div');
    b.id = 'cm-esq'; b.setAttribute('role', 'button'); b.setAttribute('aria-label', label);
    b.innerHTML = `<div id="cm-ani"></div><img src="${IMG('engranaje')}" alt="">`;
    document.body.appendChild(b);
    return b;
  }

  // En un juego: el engranaje abre la hoja con Juegos / Seguir jugando / Ajustes del juego.
  function esquina({ juego, ajustes, pausar, seguir }) {
    const J = JUEGOS.find(j => j.id === juego) || { icono: 'engranaje' };
    const b = boton('Menú para papá y mamá (mantener apretado)');
    const h = document.createElement('div');
    h.id = 'cm-hoja';
    h.innerHTML = `<div class="caja">
      <a href="${raiz}" id="cm-juegos"><img src="${IMG('casa')}" alt="">Juegos</a>
      <button id="cm-seguir"><img src="${IMG(J.icono)}" alt="">Seguir jugando</button>
      <button id="cm-ajustes"><img src="${IMG('engranaje')}" alt="">Ajustes</button></div>`;
    document.body.appendChild(h);
    let cierre = 0;
    const cerrar = (volver) => { clearTimeout(cierre); h.classList.remove('on'); if (volver && seguir) seguir(); };
    mantener(b, 2000, () => {
      callar();
      quieto = true; parar();
      pausar && pausar();
      h.classList.add('on');
      cierre = setTimeout(() => cerrar(true), 20000); // si nadie elige, vuelve solo al juego
    });
    const reanudar = () => { quieto = false; correr(); };
    $('cm-seguir').addEventListener('click', () => { reanudar(); cerrar(true); });
    $('cm-ajustes').addEventListener('click', () => { cerrar(false); ajustes && ajustes(); }); // al volver del menú del juego, el juego llama a Comun.empezar()
    h.addEventListener('pointerdown', e => { if (e.target === h) { reanudar(); cerrar(true); } });
    sinAtras();
  }

  // En el menú principal: el engranaje (2 s) lleva a Ajustes generales.
  function esquinaMenu() {
    const b = boton('Ajustes para papá y mamá (mantener apretado)');
    mantener(b, 2000, () => { location.href = raiz + 'ajustes/'; });
    sinAtras();
  }

  window.Comun = { JUEGOS, icono, opt, guardar, empezar, descansar, jugado, voces, grabacion, guardarGrabacion, esquina, esquinaMenu, IMG, clave, decir, callar };
})();
