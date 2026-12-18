// Grabador de voces de la familia (lo usa ajustes/).
// - El micrófono queda abierto y escuchando mientras está la ventana de grabar: al tocar
//   "Grabar" se guarda también el medio segundo anterior, así nunca se pierde la primera sílaba.
// - Al terminar arregla el sonido: saca zumbido grave y ruido de fondo, recorta el silencio
//   de antes y de después, y deja todas las palabras con el mismo volumen.
// - Guarda WAV (suena igual en iPad y Android, sin internet).
(function () {
  const AC = window.AudioContext || window.webkitAudioContext;
  const PREVIO = 0.6; // segundos que se guardan antes de tocar "Grabar"

  // ---------- micrófono ----------
  function Mic() {
    let ctx = null, stream = null, src = null, proc = null, mudo = null;
    let trozos = [], previo = 0, grabando = false;
    const m = { rate: 48000, onNivel: null };
    m.abrir = async () => {
      ctx = new AC();
      if (ctx.state === 'suspended') ctx.resume();
      stream = await navigator.mediaDevices.getUserMedia({ audio: {
        channelCount: 1, echoCancellation: false, noiseSuppression: true, autoGainControl: false } });
      if (ctx.state === 'suspended') await ctx.resume();
      m.rate = ctx.sampleRate;
      src = ctx.createMediaStreamSource(stream);
      proc = ctx.createScriptProcessor(2048, 1, 1);
      mudo = ctx.createGain(); mudo.gain.value = 0;
      proc.onaudioprocess = e => {
        const d = e.inputBuffer.getChannelData(0).slice();
        let s = 0; for (let i = 0; i < d.length; i++) s += d[i] * d[i];
        trozos.push(d); previo += d.length;
        if (!grabando) while (trozos.length > 1 && previo - trozos[0].length >= PREVIO * m.rate) previo -= trozos.shift().length;
        if (m.onNivel) m.onNivel(Math.sqrt(s / d.length));
      };
      src.connect(proc); proc.connect(mudo); mudo.connect(ctx.destination);
    };
    m.empezar = () => { grabando = true; };
    m.parar = () => {
      grabando = false;
      const out = new Float32Array(trozos.reduce((a, t) => a + t.length, 0));
      let o = 0; for (const t of trozos) { out.set(t, o); o += t.length; }
      trozos = []; previo = 0;
      return out;
    };
    m.cerrar = () => {
      try { proc && (proc.onaudioprocess = null); src && src.disconnect(); proc && proc.disconnect(); } catch (e) {}
      if (stream) stream.getTracks().forEach(t => t.stop());
      if (ctx) ctx.close().catch(() => {});
      ctx = stream = src = proc = null; trozos = []; previo = 0; grabando = false;
    };
    return m;
  }

  // ---------- arreglo del sonido ----------
  function fft(re, im, inv) { // radix-2 en el lugar
    const n = re.length;
    for (let i = 1, j = 0; i < n; i++) {
      let b = n >> 1; for (; j & b; b >>= 1) j ^= b; j ^= b;
      if (i < j) { let t = re[i]; re[i] = re[j]; re[j] = t; t = im[i]; im[i] = im[j]; im[j] = t; }
    }
    for (let len = 2; len <= n; len <<= 1) {
      const a = (inv ? 2 : -2) * Math.PI / len, wr = Math.cos(a), wi = Math.sin(a);
      for (let i = 0; i < n; i += len) {
        let cr = 1, ci = 0;
        for (let k = 0; k < len / 2; k++) {
          const p = i + k, q = p + len / 2;
          const tr = re[q] * cr - im[q] * ci, ti = re[q] * ci + im[q] * cr;
          re[q] = re[p] - tr; im[q] = im[p] - ti; re[p] += tr; im[p] += ti;
          const nr = cr * wr - ci * wi; ci = cr * wi + ci * wr; cr = nr;
        }
      }
    }
    if (inv) for (let i = 0; i < n; i++) { re[i] /= n; im[i] /= n; }
  }

  function pasaAltos(x, rate, fc) { // 2º orden (Butterworth), saca golpes y zumbido grave
    const w = 2 * Math.PI * fc / rate, c = Math.cos(w), al = Math.sin(w) / Math.SQRT2, a0 = 1 + al;
    const b0 = (1 + c) / 2 / a0, b1 = -(1 + c) / a0, b2 = b0, a1 = -2 * c / a0, a2 = (1 - al) / a0;
    const y = new Float32Array(x.length); let x1 = 0, x2 = 0, y1 = 0, y2 = 0;
    for (let i = 0; i < x.length; i++) {
      const v = b0 * x[i] + b1 * x1 + b2 * x2 - a1 * y1 - a2 * y2;
      x2 = x1; x1 = x[i]; y2 = y1; y1 = v; y[i] = v;
    }
    return y;
  }

  // Energía en tramos de 10 ms
  function energias(x, rate) {
    const L = Math.round(rate / 100), n = Math.floor(x.length / L), e = new Float32Array(n);
    for (let f = 0; f < n; f++) { let s = 0; for (let i = f * L; i < (f + 1) * L; i++) s += x[i] * x[i]; e[f] = Math.sqrt(s / L); }
    return { e, L };
  }
  const percentil = (a, p) => { const s = Float32Array.from(a).sort(); return s[Math.min(s.length - 1, Math.floor(p * s.length))] || 0; };

  // Dónde está la voz: tramos fuertes de al menos 80 ms (un golpe en la pantalla no cuenta).
  function dondeHablo(x, rate) {
    const { e, L } = energias(x, rate);
    if (!e.length) return null;
    const piso = percentil(e, 0.2), pico = Math.max(...e);
    const umbral = Math.max(piso * 3, pico * 0.06, 0.002);
    const tramos = []; let ini = -1, ult = -1;
    for (let f = 0; f <= e.length; f++) {
      const on = f < e.length && e[f] > umbral;
      if (on) { if (ini < 0) ini = f; else if (f - ult > 25) { tramos.push([ini, ult]); ini = f; } ult = f; }
    }
    if (ini >= 0) tramos.push([ini, ult]);
    const voz = tramos.filter(([a, b]) => b - a + 1 >= 8);
    if (!voz.length || pico < 0.003) return null;
    let s = 0, n = 0;
    for (const [a, b] of voz) for (let f = a; f <= b; f++) if (e[f] > umbral) { s += e[f] * e[f]; n++; }
    return { desde: voz[0][0] * L, hasta: (voz[voz.length - 1][1] + 1) * L, rms: Math.sqrt(s / n), umbral, e, L };
  }

  // Resta suave del ruido de fondo (se mide en los silencios de la misma grabación).
  function sinRuido(x, rate) {
    const N = rate > 50000 ? 2048 : 1024, H = N / 4;
    const voz = dondeHablo(x, rate);
    if (!voz || x.length < N * 4) return x;
    const w = new Float32Array(N); for (let i = 0; i < N; i++) w[i] = 0.5 - 0.5 * Math.cos(2 * Math.PI * i / N);
    const cuadros = Math.floor((x.length - N) / H) + 1;
    // perfil del ruido: cuadros sin voz
    const ruido = new Float32Array(N / 2 + 1); let nr = 0;
    const re = new Float32Array(N), im = new Float32Array(N);
    const callado = c => { const f0 = Math.floor(c * H / voz.L), f1 = Math.floor((c * H + N) / voz.L); for (let f = f0; f < f1 && f < voz.e.length; f++) if (voz.e[f] > voz.umbral * 0.7) return false; return true; };
    for (let c = 0; c < cuadros; c++) {
      if (!callado(c)) continue;
      for (let i = 0; i < N; i++) { re[i] = x[c * H + i] * w[i]; im[i] = 0; }
      fft(re, im, false);
      for (let k = 0; k <= N / 2; k++) ruido[k] += re[k] * re[k] + im[k] * im[k];
      nr++;
    }
    if (nr < 3) return x;
    for (let k = 0; k <= N / 2; k++) ruido[k] /= nr;
    const y = new Float32Array(x.length), wsum = new Float32Array(x.length);
    let antes = new Float32Array(N / 2 + 1).fill(1);
    const g = new Float32Array(N / 2 + 1);
    for (let c = 0; c < cuadros; c++) {
      const o = c * H;
      for (let i = 0; i < N; i++) { re[i] = x[o + i] * w[i]; im[i] = 0; }
      fft(re, im, false);
      for (let k = 0; k <= N / 2; k++) {
        const p = re[k] * re[k] + im[k] * im[k] + 1e-12;
        g[k] = Math.max(0.12, 1 - 2 * ruido[k] / p);
      }
      for (let k = 0; k <= N / 2; k++) { // alisado en frecuencia y tiempo: evita el "sonido metálico"
        const v = (g[Math.max(0, k - 1)] + g[k] + g[Math.min(N / 2, k + 1)]) / 3;
        antes[k] = v > antes[k] ? v : 0.5 * v + 0.5 * antes[k];
      }
      for (let k = 0; k <= N / 2; k++) {
        re[k] *= antes[k]; im[k] *= antes[k];
        if (k && k < N / 2) { re[N - k] = re[k]; im[N - k] = -im[k]; }
      }
      fft(re, im, true);
      for (let i = 0; i < N; i++) { y[o + i] += re[i] * w[i]; wsum[o + i] += w[i] * w[i]; }
    }
    for (let i = 0; i < y.length; i++) y[i] = wsum[i] > 1e-3 ? y[i] / wsum[i] : 0;
    return y;
  }

  function wav(x, rate) {
    const b = new DataView(new ArrayBuffer(44 + x.length * 2));
    const s = (o, t) => { for (let i = 0; i < t.length; i++) b.setUint8(o + i, t.charCodeAt(i)); };
    s(0, 'RIFF'); b.setUint32(4, 36 + x.length * 2, true); s(8, 'WAVE'); s(12, 'fmt ');
    b.setUint32(16, 16, true); b.setUint16(20, 1, true); b.setUint16(22, 1, true);
    b.setUint32(24, rate, true); b.setUint32(28, rate * 2, true); b.setUint16(32, 2, true); b.setUint16(34, 16, true);
    s(36, 'data'); b.setUint32(40, x.length * 2, true);
    for (let i = 0; i < x.length; i++) b.setInt16(44 + i * 2, Math.max(-1, Math.min(1, x[i])) * 32767, true);
    return new Blob([b], { type: 'audio/wav' });
  }

  // Devuelve {blob, seg} o null si no se escuchó ninguna voz.
  function arreglar(x, rate) {
    let y = pasaAltos(x, rate, 90);
    y = sinRuido(y, rate);
    const voz = dondeHablo(y, rate);
    if (!voz) return null;
    const a = Math.max(0, voz.desde - Math.round(0.08 * rate)), b = Math.min(y.length, voz.hasta + Math.round(0.2 * rate));
    y = y.slice(a, b);
    // mismo volumen para todas las palabras, sin pasarse
    const g = Math.min(0.12 / voz.rms, 30);
    const fi = Math.round(0.015 * rate), fo = Math.round(0.06 * rate);
    for (let i = 0; i < y.length; i++) {
      let v = y[i] * g; const av = Math.abs(v);
      if (av > 0.6) v = Math.sign(v) * (0.6 + 0.35 * Math.tanh((av - 0.6) / 0.35));
      if (i < fi) v *= i / fi;
      if (i > y.length - fo) v *= (y.length - i) / fo;
      y[i] = v;
    }
    return { blob: wav(y, rate), seg: y.length / rate };
  }

  // Un audio ya grabado (archivo elegido o grabación vieja): lo arregla igual.
  async function arreglarArchivo(blob) {
    const ctx = new AC();
    try {
      const ab = await new Response(blob).arrayBuffer();
      const buf = await new Promise((ok, mal) => { const p = ctx.decodeAudioData(ab, ok, mal); if (p && p.catch) p.catch(mal); });
      const x = new Float32Array(buf.length);
      for (let c = 0; c < buf.numberOfChannels; c++) { const d = buf.getChannelData(c); for (let i = 0; i < x.length; i++) x[i] += d[i] / buf.numberOfChannels; }
      return arreglar(x, buf.sampleRate);
    } finally { ctx.close().catch(() => {}); }
  }

  window.Grabador = { Mic, arreglar, arreglarArchivo, puede: !!(AC && navigator.mediaDevices && navigator.mediaDevices.getUserMedia) };
})();
