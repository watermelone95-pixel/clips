const path = require('path');
const { SR, Bus, reverb } = require('./engine/audio/dsp');
const I = require('./engine/audio/instruments'), MIX = require('./engine/audio/mix'), sc = require('./score');
const N = Math.ceil(sc.DURATION * SR), bus = () => new Bus(N), M = sc.mood, st = sc.starts, D = sc.DURATION;
const drums = bus(), bass = bus(), keys = bus(), pad = bus(), fx = bus(), verb = bus(), K = I.kick();
const SETS = { dark: [[33, 52, 57, 60], [32, 50, 56, 59], [29, 48, 53, 56], [28, 47, 52, 56]], sad: [[33, 52, 57, 60], [29, 53, 57, 60], [36, 52, 55, 60], [31, 50, 55, 59]], fun: [[36, 52, 55, 60], [33, 52, 57, 60], [29, 53, 57, 60], [31, 50, 55, 59]], jig: [[33, 52, 57, 60], [31, 50, 55, 59], [33, 52, 57, 60], [28, 50, 56, 59]], hope: [[36, 52, 55, 60], [31, 50, 55, 59], [33, 52, 57, 60], [29, 53, 57, 60]] };
const key = (n, t, g) => { const x = I.marimba(n, { thock: 0 }); keys.addMono(x, t, g); verb.addMono(x, t, g * 0.8); };
// each part of the story: [first line, chords, seconds per chord, loudness, beat]
M.forEach(([ln, set, step, g, beat], i) => { const a = st[ln], b = i + 1 < M.length ? st[M[i + 1][0]] : D - 1; for (let k = 0, t = a; t < b - 0.3; k++, t += step) { const c = SETS[set][k % 4], d = Math.min(step + 0.3, b - t); for (const n of c.slice(1)) { const { L, R } = I.padNote(n, d, { cutoff: 750, attack: 0.4, release: 1.2 }); pad.addStereo(L, R, t, 0.08); } bass.addMono(I.bass(c[0], d * 0.6, { bright: 0.25, sub: 1 }), t, 0.35); const pat = beat === 2 ? [1, 3, 2, 3, 1, 3, 2, 3] : [1, 2, 3, 2]; pat.forEach((n, j) => { const x = t + (j * step) / pat.length; if (x < b - 0.05) key(c[n] + 12, x, g * (j % 2 ? 0.75 : 1)); }); if (beat) for (let j = 0; j < 4; j++) { const x = t + (j * step) / 4; if (x < b) drums.addMono(K, x, j % 2 ? 0.18 : 0.38); } } });
// a synthetic cat scream: gliding harmonics through a moving mouth shape (mee-ow), 1.25 s
const meow = () => { const L = Math.round(1.25 * SR), o = new Float32Array(L); let ph = 0; for (let i = 0; i < L; i++) { const u = i / L, f = 430 + 330 * Math.sin(Math.PI * Math.pow(u, 0.7)) + 14 * Math.sin(i / SR * 2 * Math.PI * 27); ph += (2 * Math.PI * f) / SR; const F1 = 500 + 750 * Math.sin(Math.PI * Math.min(1, u * 1.1)), F2 = 2500 - 1400 * u; let v = 0; for (let h = 1; h < 11; h++) { const q = h * f; v += Math.sin(ph * h) * (Math.exp(-(((q - F1) / 330) ** 2)) + 0.6 * Math.exp(-(((q - F2) / 420) ** 2)) + 0.05) / Math.sqrt(h); } o[i] = v * 0.42 * Math.min(1, u / 0.06) * Math.min(1, (1 - u) / 0.3); } return o; };
for (const [n, t] of Object.entries(sc.ev)) {
  if (n.startsWith('boom')) { fx.addMono(I.subBoom(2.6), t, 1); fx.addMono(I.thud(55, 0.2), t, 0.9); fx.addMono(I.noiseSweep(2.2, 1400, 120, { q: 0.6, pink: true }), t, 0.7); }
  if (n.startsWith('zap')) { fx.addMono(I.noiseSweep(0.3, 8000, 1500, { q: 0.5 }), t, 0.45); fx.addMono(I.thud(80, 0.1), t, 0.8); fx.addMono(I.subBoom(1.8), t + 0.12, 0.8); fx.addMono(I.noiseSweep(1.8, 900, 90, { q: 0.6, pink: true }), t + 0.12, 0.7); }
  if (n.startsWith('gun')) for (let k = 0; k < 11; k++) fx.addMono(I.thud(150, 0.04), t + k * 0.1, 0.34);
  if (n.startsWith('clunk')) { fx.addMono(I.thud(210, 0.05), t, 0.6); fx.addMono(I.thud(150, 0.06), t + 0.16, 0.5); }
  if (n.startsWith('meow')) fx.addMono(meow(), t, 0.55);
  if (n.startsWith('roll')) { fx.addMono(I.noiseSweep(4.6, 130, 700, { q: 0.6, pink: true }), t, 0.6); fx.addMono(I.subBoom(4), t, 0.7); }
}
// honk: a two-note car horn. trump: an elephant call. bell: a big church bell. splash: water. whoosh: fire swinging past
const tone = (d, f) => { const L = Math.round(d * SR), o = new Float32Array(L); for (let i = 0; i < L; i++) o[i] = f(i / SR, i / L); return o; }, TP = 2 * Math.PI;
const honk = () => tone(0.42, (s, u) => { let v = 0; for (const f of [392, 494]) for (let h = 1; h < 7; h++) v += Math.sin(TP * f * h * s) / (h + 0.6); return v * 0.2 * Math.min(1, u / 0.04) * Math.min(1, (1 - u) / 0.15); });
const trump = () => { let ph = 0; return tone(1.3, (s, u) => { const f = 330 + 260 * Math.sin(Math.PI * Math.pow(u, 0.6)) + 22 * Math.sin(TP * 31 * s); ph += (TP * f) / SR; let v = 0; for (let h = 1; h < 12; h++) v += Math.sin(ph * h) * Math.exp(-(((h * f - 1300) / 1100) ** 2)); return Math.tanh(v * 0.8) * 0.4 * Math.min(1, u / 0.08) * Math.min(1, (1 - u) / 0.25); }); };
const bell = () => tone(3.2, (s) => [[1, 1], [2, 0.7], [2.4, 0.5], [3, 0.35], [4.2, 0.25], [5.4, 0.15]].reduce((a, [r, g]) => a + Math.sin(TP * 196 * r * s) * g * Math.exp(-s * (0.8 + r * 0.5)), 0) * 0.3 * Math.min(1, s / 0.004));
for (const [n, t] of Object.entries(sc.ev)) { if (n.startsWith('honk')) fx.addMono(honk(), t, 0.5); if (n.startsWith('trump')) fx.addMono(trump(), t, 0.5); if (n.startsWith('bell')) fx.addMono(bell(), t, 0.7); if (n.startsWith('splash')) { fx.addMono(I.noiseSweep(1.1, 3200, 500, { q: 0.5, pink: true }), t, 0.6); fx.addMono(I.thud(90, 0.12), t, 0.5); } if (n.startsWith('whoosh')) fx.addMono(I.noiseSweep(0.8, 220, 1100, { q: 0.8, pink: true }), t, 0.5); }
fx.addMono(I.subBoom(2.4), st[1], 0.7); fx.addMono(I.thud(70, 0.12), st[1], 0.6);
for (const t of st.slice(2)) fx.addMono(I.noiseSweep(0.35, 300, 2500, { q: 1, pink: true }), t - 0.32, 0.12);
const mix = MIX.mixdown({ drums, bass, keys, pad, fx, verb: reverb(verb, { room: 0.85, damp: 0.35 }) }, { drums: 0.5, bass: 0.6, keys: 0.95, pad: 2.2, fx: 0.85, verb: 0.9 });
MIX.highpass(mix, 22); MIX.fadeOut(mix, D - 2.2, D); MIX.master(mix, 0.8); MIX.writeWav(path.join(__dirname, 'out', 'music.wav'), mix);
