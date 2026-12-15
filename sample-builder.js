/* Medieval FX sample builder: turns YOUR OWN EP-1320 Medieval exports into a pack's 1.wav-4.wav, in the browser.
   Nothing is uploaded: the files are read, cut and zipped on this device. The EP-1320 sounds belong to Teenage
   Engineering and are not hosted here. Same recipe as tools/make_samples.py (tools/sample_recipes.json).
   Copyright (c) 2026 Nola Drift. MIT License (see LICENSE). */
(() => {
  'use strict';
  const root = document.getElementById('builder');
  if (!root) return;
  const $ = (s) => root.querySelector(s);
  const status = $('.b-status'), list = $('.b-found');
  let recipes = null;
  const files = new Map(); // "155" -> File

  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const say = (msg, bad) => { status.textContent = msg; status.classList.toggle('bad', !!bad); };

  fetch('tools/sample_recipes.json').then((r) => { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then((j) => { recipes = j; render(); })
    .catch(() => say('could not load the sample recipe. reload the page and try again.', true));

  function addFiles(fl) {
    let n = 0;
    for (const f of fl) {
      const m = /^(\d{3})/.exec(f.name);
      if (m && /\.wav$/i.test(f.name)) { files.set(m[1], f); n++; }
    }
    say(n ? `${n} ep–1320 wav${n > 1 ? 's' : ''} read. they stay on this device.` :
      'no wavs found whose names start with a three‑digit sound number (like "155 HELL BELL.wav").', !n);
    render();
  }
  $('.b-files').addEventListener('change', (e) => addFiles(e.target.files));
  $('.b-folder').addEventListener('change', (e) => addFiles(e.target.files));

  function render() {
    if (!recipes) return;
    list.innerHTML = Object.entries(recipes.packs).map(([pack, rs]) => {
      const ok = rs.every((r) => files.has(String(r.num).padStart(3, '0')));
      return `<div class="b-pack"><h4>${esc(pack.replace(/_/g, ' ').toLowerCase())}</h4><ul>` +
        rs.map((r) => {
          const k = String(r.num).padStart(3, '0'), f = files.get(k);
          return `<li class="${f ? 'ok' : 'miss'}"><b>${esc(r.slot)}</b> ← ${k} ${esc(r.name.toLowerCase())}` +
            ` <span>${f ? '✓ found' : 'needed'}</span></li>`;
        }).join('') +
        `</ul><button type="button" class="button b-go" data-pack="${esc(pack)}" ${ok ? '' : 'disabled'}>build ${esc(pack.replace(/_/g, ' ').toLowerCase())} ↓</button></div>`;
    }).join('');
    list.querySelectorAll('.b-go').forEach((b) => b.addEventListener('click', () => buildPack(b.dataset.pack, b)));
  }

  async function cut(file, r, fmt) {
    const AC = window.OfflineAudioContext || window.webkitOfflineAudioContext;
    const ctx = new AC(1, 1, fmt.rate); // decodeAudioData resamples to the context's rate (32 kHz)
    const buf = await ctx.decodeAudioData(await file.arrayBuffer());
    const sr = buf.sampleRate, n = buf.length;
    const mono = new Float64Array(n);
    for (let c = 0; c < buf.numberOfChannels; c++) {
      const d = buf.getChannelData(c);
      for (let i = 0; i < n; i++) mono[i] += d[i] / buf.numberOfChannels;
    }
    let x = mono.slice(Math.floor(r.start * sr), r.end == null ? n : Math.floor(r.end * sr));
    if (r.playmode === 'startstop') {
      const m = Math.floor(fmt.loop_crossfade * sr);
      if (x.length <= 2 * m) throw new Error(`${file.name}: too short to loop`);
      const out = x.slice(0, x.length - m);
      for (let i = 0; i < m; i++) {
        const t = (Math.PI / 2) * (i / (m - 1));
        out[i] = x[i] * Math.sin(t) + x[x.length - m + i] * Math.cos(t);
      }
      x = out;
    } else {
      const a = Math.floor(fmt.fade_in * sr), b = Math.floor(fmt.fade_out * sr);
      for (let i = 0; i < a; i++) x[i] *= a > 1 ? i / (a - 1) : 0;
      for (let i = 0; i < b; i++) x[x.length - b + i] *= b > 1 ? 1 - i / (b - 1) : 0;
    }
    let peak = 0;
    for (const v of x) peak = Math.max(peak, Math.abs(v));
    if (!peak) throw new Error(`${file.name}: the cut is silent`);
    const g = Math.pow(10, fmt.peak_dbfs / 20) / peak;
    return wav16(x, g, sr);
  }

  function wav16(x, g, sr) {
    const b = new ArrayBuffer(44 + x.length * 2), v = new DataView(b);
    const s = (o, t) => { for (let i = 0; i < t.length; i++) v.setUint8(o + i, t.charCodeAt(i)); };
    s(0, 'RIFF'); v.setUint32(4, 36 + x.length * 2, true); s(8, 'WAVE'); s(12, 'fmt ');
    v.setUint32(16, 16, true); v.setUint16(20, 1, true); v.setUint16(22, 1, true); v.setUint32(24, sr, true);
    v.setUint32(28, sr * 2, true); v.setUint16(32, 2, true); v.setUint16(34, 16, true); s(36, 'data');
    v.setUint32(40, x.length * 2, true);
    for (let i = 0; i < x.length; i++) v.setInt16(44 + i * 2, Math.round(Math.max(-1, Math.min(1, x[i] * g)) * 32767), true);
    return new Uint8Array(b);
  }

  const CRC = (() => { const t = new Uint32Array(256); for (let n = 0; n < 256; n++) { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xEDB88320 ^ (c >>> 1) : c >>> 1; t[n] = c >>> 0; } return t; })();
  const crc32 = (d) => { let c = 0xFFFFFFFF; for (let i = 0; i < d.length; i++) c = CRC[(c ^ d[i]) & 255] ^ (c >>> 8); return (c ^ 0xFFFFFFFF) >>> 0; };

  function zip(entries) { // stored (uncompressed) zip: [{name, data: Uint8Array}]
    const enc = new TextEncoder(), parts = [], central = [];
    let off = 0;
    for (const e of entries) {
      const name = enc.encode(e.name), crc = crc32(e.data), h = new DataView(new ArrayBuffer(30));
      h.setUint32(0, 0x04034b50, true); h.setUint16(4, 20, true); h.setUint16(6, 0x0800, true);
      h.setUint32(14, crc, true); h.setUint32(18, e.data.length, true); h.setUint32(22, e.data.length, true);
      h.setUint16(26, name.length, true);
      parts.push(new Uint8Array(h.buffer), name, e.data);
      const c = new DataView(new ArrayBuffer(46));
      c.setUint32(0, 0x02014b50, true); c.setUint16(4, 20, true); c.setUint16(6, 20, true); c.setUint16(8, 0x0800, true);
      c.setUint32(16, crc, true); c.setUint32(20, e.data.length, true); c.setUint32(24, e.data.length, true);
      c.setUint16(28, name.length, true); c.setUint32(42, off, true);
      central.push(new Uint8Array(c.buffer), name);
      off += 30 + name.length + e.data.length;
    }
    const size = central.reduce((a, p) => a + p.length, 0), end = new DataView(new ArrayBuffer(22));
    end.setUint32(0, 0x06054b50, true); end.setUint16(8, entries.length, true); end.setUint16(10, entries.length, true);
    end.setUint32(12, size, true); end.setUint32(16, off, true);
    return new Blob([...parts, ...central, new Uint8Array(end.buffer)], { type: 'application/zip' });
  }

  async function buildPack(pack, btn) {
    btn.disabled = true;
    say(`building ${pack.replace(/_/g, ' ').toLowerCase()}…`);
    try {
      const fmt = recipes.format, out = [];
      let total = 0;
      for (const r of recipes.packs[pack]) {
        const data = await cut(files.get(String(r.num).padStart(3, '0')), r, fmt);
        total += data.length;
        out.push({ name: `${pack}/${r.slot}`, data });
      }
      if (total > fmt.pack_limit_bytes) throw new Error(`the four sounds come to ${total} bytes, over the mic's ~1 mb limit`);
      const enc = new TextEncoder();
      for (const f of ['config.json', 'README.md']) {
        const res = await fetch(`${pack}/${f}`);
        if (!res.ok) throw new Error(`could not load ${pack}/${f}`);
        out.unshift({ name: `${pack}/${f}`, data: new Uint8Array(await res.arrayBuffer()) });
      }
      out.push({ name: `${pack}/HOW_TO_INSTALL.txt`, data: enc.encode(
        'Copy config.json and 1.wav, 2.wav, 3.wav, 4.wav to the ROOT of the "fx-mic disk" drive, then eject.\r\n' +
        'These four sounds were made from your own EP-1320 Medieval and belong to Teenage Engineering:\r\n' +
        'keep them for your own use and please do not share or upload them.\r\n') });
      const a = document.createElement('a');
      a.href = URL.createObjectURL(zip(out));
      a.download = `${pack}-with-your-samples.zip`;
      document.body.appendChild(a); a.click(); a.remove();
      setTimeout(() => URL.revokeObjectURL(a.href), 10000);
      say(`done: ${pack.replace(/_/g, ' ').toLowerCase()} built from your sounds (${Math.round(total / 1024)} kb of samples). unzip it and copy the five files to the mic.`);
    } catch (e) {
      say(`couldn't build it: ${e.message || e}. check that each file is the ep–1320 sound named above.`, true);
    } finally {
      btn.disabled = false;
    }
  }
})();
