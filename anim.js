// Movimientos calmos, comunes a todos los juegos.
// Usa las animaciones que ya trae el navegador (Web Animations API): sin librerías, anda sin internet.
// Reglas de calma: movimientos lentos (2-3 s en reposo), chicos (≤ 6 px o ≤ 3 %), sin parpadeos ni rebotes fuertes.
// Si la tablet tiene "reducir movimiento" activado, nada se mueve.
// Usa las propiedades sueltas translate / rotate / scale para no pisar el transform que ya pone el CSS de cada juego.
(function () {
  const mq = matchMedia('(prefers-reduced-motion: reduce)');
  const quieto = () => mq.matches || !Element.prototype.animate;
  const suave = 'cubic-bezier(.45,0,.55,1)';   // entra y sale despacio
  const asentar = 'cubic-bezier(.22,1,.36,1)'; // llega y se acomoda, sin rebote
  const lista = els => (els instanceof Element ? [els] : Array.from(els || []));

  const Calma = {
    // Aparecer: sube un poquito y se hace visible, uno detrás del otro.
    entrar(els, { paso = 90, dur = 600 } = {}) {
      return lista(els).map((el, i) => quieto() ? null : el.animate(
        [{ opacity: 0, translate: '0 14px' }, { opacity: 1, translate: '0 0' }],
        { duration: dur, delay: i * paso, easing: asentar, fill: 'backwards' }));
    },

    // Respirar: en reposo flota hacia arriba y abajo, muy despacio. Cada uno arranca en otro momento,
    // así no se mueven todos juntos como un bloque.
    respirar(els, { px = 5, dur = 2800 } = {}) {
      return lista(els).map(el => {
        if (quieto()) return null;
        const a = el.animate(
          [{ translate: '0 0' }, { translate: `0 ${-px}px` }],
          { duration: dur, direction: 'alternate', iterations: Infinity, easing: suave, composite: 'add' });
        a.currentTime = Math.random() * dur * 2;
        return a;
      });
    },

    // Contento: al tocarlo se balancea un poquito, como diciendo "¡sí!".
    contento(el, { grados = 5, dur = 700 } = {}) {
      if (quieto() || !el) return null;
      return el.animate(
        [{ rotate: '0deg' }, { rotate: `${-grados}deg` }, { rotate: `${grados * .6}deg` }, { rotate: `${-grados * .25}deg` }, { rotate: '0deg' }],
        { duration: dur, easing: 'ease-in-out' });
    },

    // Pop: algo nuevo (un número, una letra) aparece creciendo y se acomoda, con un rebote muy chico.
    pop(el, { dur = 520 } = {}) {
      if (quieto() || !el) return null;
      return el.animate(
        [{ scale: .4, opacity: 0 }, { scale: 1.1, opacity: 1, offset: .6 }, { scale: 1, opacity: 1 }],
        { duration: dur, easing: asentar });
    },

    // Ola: cuando se termina una ronda, cada uno salta bajito, uno detrás del otro.
    ola(els, { px = 10, paso = 120, dur = 650 } = {}) {
      return lista(els).map((el, i) => quieto() ? null : el.animate(
        [{ translate: '0 0' }, { translate: `0 ${-px}px`, offset: .4 }, { translate: '0 0' }],
        { duration: dur, delay: i * paso, easing: suave, composite: 'add' }));
    },

    // Irse: baja un poquito y se desvanece. Devuelve una promesa que se cumple al terminar.
    salir(els, { dur = 450 } = {}) {
      const anims = lista(els).map(el => quieto() ? null : el.animate(
        [{ opacity: 1, translate: '0 0' }, { opacity: 0, translate: '0 10px' }],
        { duration: dur, easing: suave, fill: 'forwards' }));
      return Promise.all(anims.map(a => a && a.finished.catch(() => {})));
    },

    get quieto() { return quieto(); }
  };
  window.Calma = Calma;
})();
