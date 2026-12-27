// Painted 2D figures: realistic proportions, light from the left, brush texture. Drawn as vectors so any close-up stays sharp.
(function () {
  const U = globalThis.U, O = '#1b1210', TAU = Math.PI * 2, R = (i) => U.hash(i);
  const PW = 640, PH = 1280;
  const POSE = { // left elbow, left hand, right elbow, right hand (from the feet)
    idle: [[-120, -740], [-112, -585], [120, -740], [112, -585]], sad: [[-116, -735], [-78, -610], [116, -735], [78, -610]],
    cheer: [[-165, -1010], [-150, -1190], [150, -780], [85, -880]], panic: [[-175, -960], [-82, -1085], [175, -960], [82, -1085]],
    reach: [[-120, -740], [-100, -600], [175, -900], [245, -1040]], bowl: [[-122, -745], [-34, -770], [122, -745], [34, -770]],
  };
  function person(c, o, pose, p, expr) {
    const ell = (x, y, rx, ry, f, lw, rot) => { c.beginPath(); c.ellipse(x, y, rx, ry, rot || 0, 0, TAU); if (f) { c.fillStyle = f; c.fill(); } if (lw) { c.lineWidth = lw; c.strokeStyle = O; c.stroke(); } };
    const shape = (d, f, lw = 6) => { const q = new Path2D(d); if (f) { c.fillStyle = f; c.fill(q); } if (lw) { c.lineWidth = lw; c.strokeStyle = O; c.stroke(q); } return q; };
    const line = (d, lw, col) => { c.lineWidth = lw; c.strokeStyle = col || O; c.stroke(new Path2D(d)); };
    const taper = (a, b, wa, wb, f) => { const n = Math.atan2(b[1] - a[1], b[0] - a[0]) + Math.PI / 2, x = Math.cos(n), y = Math.sin(n); shape(`M${a[0] + x * wa} ${a[1] + y * wa}L${b[0] + x * wb} ${b[1] + y * wb}A${wb} ${wb} 0 0 0 ${b[0] - x * wb} ${b[1] - y * wb}L${a[0] - x * wa} ${a[1] - y * wa}A${wa} ${wa} 0 0 0 ${a[0] + x * wa} ${a[1] + y * wa}Z`, f); };
    c.lineCap = c.lineJoin = 'round'; c.save(); c.translate(PW / 2, 1252);
    const a = (p / 12) * TAU, run = pose === 'run', walk = pose === 'walk' || run || pose === 'trudge', amp = run ? 95 : 48;
    const by = walk ? -Math.abs(Math.sin(a)) * (run ? 20 : 9) : Math.sin(a) * 3, slump = expr === 'grief' ? 14 : 0;
    // legs
    for (const s of [-1, 1]) {
      const k = walk ? Math.sin(a + (s > 0 ? Math.PI : 0)) : 0, up = walk ? Math.max(0, Math.cos(a + (s > 0 ? Math.PI : 0))) : 0;
      const hip = [s * 34, -560 + by], knee = [s * 38 + k * amp * 0.45 + up * 12, -300 - up * 18], foot = [s * 40 + k * amp, -46 - up * (run ? 80 : 26)];
      if (o.dress) { taper(knee, foot, 22, 16, '#8b6a55'); } else { taper(hip, knee, 46, 36, o.legs); taper(knee, foot, 36, 27, o.legs); line(`M${knee[0] - 20} ${knee[1] - 6}q18 12 34 2`, 3); }
      shape(`M${foot[0] - 28} ${foot[1] + 4}L${foot[0] + 22} ${foot[1] + 2}Q${foot[0] + 34} ${foot[1] + 26} ${foot[0] + s * 8 + 46} ${foot[1] + 34}L${foot[0] + s * 8 + 46} ${foot[1] + 46}L${foot[0] - 32} ${foot[1] + 46}Z`, '#2b1d16');
    }
    const sh = -935 + by + slump, swing = Math.sin(a), arms = pose === 'walk' || pose === 'trudge' ? [[-122 + swing * 8, -745], [-112 - swing * 46, -600], [122 + swing * 8, -745], [112 - swing * 46, -600]] : run ? [[-130, -790], [-60 - swing * 90, -830], [130, -790], [60 - swing * 90, -830]] : POSE[pose];
    const w = pose === 'cheer' || pose === 'panic' ? Math.sin(a) * 12 : 0;
    const arm = (i, s) => {
      const e = [arms[i][0] + w * 0.5, arms[i][1] + by + slump * 0.6], h = [arms[i + 1][0] + w, arms[i + 1][1] + by + slump * 0.6]; taper([s * 84, sh + 32], e, 37, 30, o.coat); taper(e, h, 31, 25, o.coat);
      const an = Math.atan2(h[1] - e[1], h[0] - e[0]); c.save(); c.translate(h[0] + Math.cos(an) * 24, h[1] + Math.sin(an) * 24); c.rotate(an); const hand = o.bandage ? '#e6ddc9' : o.skin; shape('M-22 -20Q8 -30 28 -22Q46 -18 44 -8Q48 2 42 12Q34 24 10 22L-22 18Z', hand, 5); line('M16 -8L42 -8M16 4L42 4', 3); shape('M-8 -20Q10 -40 20 -32Q22 -22 6 -14Z', hand, 4); c.restore(); line(`M${e[0] - 14} ${e[1] - 12}q14 10 26 2`, 3);
    };
    arm(0, -1); if (pose !== 'bowl' && pose !== 'panic') arm(2, 1);
    // neck, shirt, coat
    shape(`M-34 ${sh - 60}L34 ${sh - 60}L40 ${sh + 20}L-40 ${sh + 20}Z`, o.skin);
    const hem = o.dress ? -300 : o.long ? -395 : -540, hw = o.dress ? 128 : o.long ? 118 : 96;
    shape(`M-46 ${sh - 14}Q-104 ${sh} -116 ${sh + 44}Q-108 ${sh + 180} -92 ${sh + 260}Q-104 ${hem - 90} ${-hw} ${hem + by}Q0 ${hem + 22 + by} ${hw} ${hem + by}Q104 ${hem - 90} 92 ${sh + 260}Q108 ${sh + 180} 116 ${sh + 44}Q104 ${sh} 46 ${sh - 14}Z`, o.coat, 7);
    if (o.dress) { shape(`M-40 ${sh - 16}Q0 ${sh + 60} 40 ${sh - 16}L30 ${sh - 20}Q0 ${sh + 26} -30 ${sh - 20}Z`, o.trim || '#d8c7a6', 5); line(`M-90 ${sh + 262}Q0 ${sh + 284} 90 ${sh + 262}`, 12, '#33231c'); for (let k = -3; k <= 3; k++) line(`M${k * 24} ${sh + 290}Q${k * 32} ${hem - 90} ${k * 36} ${hem - 4 + by}`, 3, 'rgba(20,10,8,.5)'); }
    else {
      shape(`M-36 ${sh - 20}L36 ${sh - 20}L0 ${sh + 150}Z`, '#d9cfb8', 5); shape(`M-11 ${sh}L11 ${sh}L17 ${sh + 96}L0 ${sh + 132}L-17 ${sh + 96}Z`, o.tie || '#5b2a22', 4);
      for (const s of [-1, 1]) { shape(`M${s * 44} ${sh - 22}L${s * 84} ${sh + 62}L${s * 58} ${sh + 74}L${s * 64} ${sh + 96}L0 ${sh + 170}Z`, o.lapel || o.coat, 5); }
      line(`M2 ${sh + 170}Q8 ${sh + 300} 4 ${hem + 14 + by}`, 5); for (let k = 0; k < 3; k++) ell(20, sh + 200 + k * 62, 7, 7, O); line(`M-78 ${sh + 285}L-34 ${sh + 292}M44 ${sh + 292}L82 ${sh + 285}`, 6);
      line(`M-88 ${sh + 90}Q-72 ${sh + 160} -84 ${sh + 220}M86 ${sh + 110}Q72 ${sh + 160} 82 ${sh + 230}M-60 ${sh + 310}Q-56 ${hem - 60} -66 ${hem}M58 ${sh + 310}Q66 ${hem - 60} 60 ${hem}`, 3, 'rgba(20,10,8,.55)');
    }
    if (o.scarf) { shape(`M-56 ${sh - 42}Q0 ${sh + 14} 56 ${sh - 42}L62 ${sh - 2}Q0 ${sh + 52} -62 ${sh - 2}Z`, o.scarf, 5); shape(`M-34 ${sh + 18}L4 ${sh + 26}L-4 ${sh + 160}L-46 ${sh + 152}Z`, o.scarf, 5); }
    head(c, o, 0, sh - 112, expr, p, { ell, shape, line });
    if (pose === 'bowl') { arm(0, -1); arm(2, 1); shape(`M-58 ${-812 + by + slump * 0.6}L58 ${-812 + by + slump * 0.6}Q50 ${-752 + by} 0 ${-748 + by}Q-50 ${-752 + by} -58 ${-812 + by + slump * 0.6}Z`, '#8d9298'); ell(0, -812 + by + slump * 0.6, 58, 13, '#a8743c', 5); }
    if (pose === 'panic') arm(2, 1);
    c.restore(); paint(c, PW, PH, o.id);
  }
  function head(c, o, x, y, expr, p, { ell, shape, line }) {
    c.save(); c.translate(x, y); if (expr === 'grief') { c.rotate(0.05); }
    const shock = expr === 'shock', grief = expr === 'grief', smile = expr === 'smile', S = o.skin, blink = p === 11 && !shock;
    if (o.bob) shape('M-84 -40Q-104 40 -80 78Q-58 88 -46 60L46 60Q58 88 80 78Q104 40 84 -40Z', o.hair);
    for (const s of [-1, 1]) if (!o.bob) shape(`M${s * 68} -14Q${s * 92} -22 ${s * 86} 12Q${s * 82} 36 ${s * 66} 30Z`, S, 5);
    shape(o.dress ? 'M-68 -40Q-74 30 -52 62Q-26 96 0 98Q26 96 52 62Q74 30 68 -40Q50 -104 0 -104Q-50 -104 -68 -40Z' : 'M-70 -40Q-76 30 -62 62Q-42 98 -16 104L16 104Q42 98 62 62Q76 30 70 -40Q50 -106 0 -106Q-50 -106 -70 -40Z', S, 6);
    // hollows, cheeks, stubble
    c.fillStyle = 'rgba(70,25,15,.20)'; for (const s of [-1, 1]) { c.beginPath(); c.ellipse(s * 34, -6, 25, 17, 0, 0, TAU); c.fill(); c.beginPath(); c.ellipse(s * 48, 44, 13, 26, s * 0.35, 0, TAU); c.fill(); }
    c.fillStyle = 'rgba(190,70,50,.20)'; for (const s of [-1, 1]) { c.beginPath(); c.ellipse(s * 40, 24, 17, 11, 0, 0, TAU); c.fill(); }
    if (o.stubble) { c.fillStyle = 'rgba(40,28,24,.30)'; c.fill(new Path2D('M-64 40Q-40 34 -24 44Q0 30 24 44Q40 34 64 40Q58 80 16 103L-16 103Q-58 80 -64 40Z')); }
    for (const s of [-1, 1]) {
      const ex = s * 31, ey = 0, h = shock ? 17 : grief ? 8 : smile ? 9 : 11;
      if (blink) { line(`M${ex - 17} ${ey + 3}Q${ex} ${ey + 9} ${ex + 17} ${ey + 3}`, 6); }
      else {
        const eye = new Path2D(`M${ex - 19} ${ey + 2}Q${ex} ${ey - h * 1.5} ${ex + 19} ${ey + 2}Q${ex} ${ey + h * 1.25} ${ex - 19} ${ey + 2}Z`); c.fillStyle = '#efe6d6'; c.fill(eye); c.save(); c.clip(eye); ell(ex + 2, ey + (grief ? 5 : 0), shock ? 8 : 9.5, shock ? 8 : 9.5, o.eye || '#4d3a26'); ell(ex + 2, ey + (grief ? 5 : 0), 4.5, 4.5, '#0c0806'); ell(ex - 2, ey - 3 + (grief ? 4 : 0), 2.6, 2.6, '#fff'); c.fillStyle = 'rgba(30,14,10,.35)'; c.fillRect(ex - 22, ey - 26, 44, 20); c.restore();
        line(`M${ex - 20} ${ey + 2}Q${ex} ${ey - h * 1.6} ${ex + 20} ${ey + 2}`, o.dress ? 7 : 5.5); line(`M${ex - 15} ${ey + 4}Q${ex} ${ey + h * 1.4} ${ex + 15} ${ey + 4}`, 2, 'rgba(40,18,12,.7)');
      }
      if (!o.dress || grief) line(`M${ex - 14} ${ey + 20}Q${ex} ${ey + 27} ${ex + 15} ${ey + 19}`, 2.5, 'rgba(70,28,18,.55)');
      const b = shock ? -38 : -27, t = smile ? -2 : 8; // inner ends lifted = worried
      line(`M${s * 11} ${b - (smile ? 0 : t)}Q${s * 32} ${b - 9} ${s * 56} ${b + t}`, o.dress ? 6 : 10, o.hat && !o.hair ? O : o.hair);
      if (!o.dress) line(`M${s * 17} 42Q${s * 34} 52 ${s * 36} 72`, 3, 'rgba(60,24,16,.6)');
    }
    if (!smile && !o.dress) line('M-24 -58Q0 -66 24 -58M-30 -70Q0 -78 30 -70M-5 -38L-7 -24M6 -38L8 -24', 2.5, 'rgba(60,24,16,.55)');
    c.fillStyle = 'rgba(70,25,15,.25)'; c.fill(new Path2D('M4 -14L20 34L4 40Z')); line('M-6 -14Q-8 14 -17 30Q-18 41 -6 39Q2 45 10 39Q21 41 18 29', 4);
    if (shock) { shape('M-19 68Q0 50 19 68Q21 90 0 93Q-21 90 -19 68Z', '#3a0f10', 4); c.fillStyle = '#e0d5bf'; c.fillRect(-11, 62, 22, 6); }
    else if (smile) { shape('M-31 62Q0 72 31 62Q22 88 0 88Q-22 88 -31 62Z', '#3a0f10', 4); c.fillStyle = '#e8dfcc'; c.fill(new Path2D('M-25 66Q0 74 25 66L20 74Q0 80 -20 74Z')); }
    else { line(grief ? 'M-24 76Q0 62 24 76' : 'M-24 70Q0 65 24 70', 5); if (!o.dress) line('M-10 82Q0 86 10 82', 3, 'rgba(60,24,16,.6)'); if (o.dress) { c.fillStyle = 'rgba(150,45,40,.6)'; c.fill(new Path2D('M-22 70Q0 58 22 70Q0 84 -22 70Z')); } }
    if (o.stache) shape('M0 47Q24 41 38 60Q18 65 0 57Q-18 65 -38 60Q-24 41 0 47Z', o.hair, 3);
    if (o.beard) shape('M-68 24Q-74 78 -34 116Q0 132 34 116Q74 78 68 24Q56 52 34 54Q20 46 0 50Q-20 46 -34 54Q-56 52 -68 24ZM-20 70Q0 62 20 70Q0 80 -20 70Z', o.hair, 4);
    if (!o.hat) { shape(o.bob ? 'M-80 0Q-96 -112 0 -124Q96 -112 80 0Q62 -52 30 -62Q-30 -44 -80 0Z' : 'M-74 -22Q-92 -108 -20 -124Q70 -134 78 -58L74 -20Q66 -58 40 -72Q-10 -62 -48 -74Q-68 -58 -74 -22Z', o.hair); line('M-40 -100Q0 -118 48 -96M-20 -84Q16 -98 58 -76', 3, 'rgba(255,220,170,.25)'); }
    else {
      c.fillStyle = 'rgba(20,8,6,.42)'; c.fill(new Path2D('M-70 -52Q0 -14 70 -52L68 -30Q0 -4 -68 -30Z'));
      if (o.hat === 'cap') { shape('M-86 -46Q-108 -136 -8 -146Q104 -142 92 -48Q0 -76 -86 -46Z', o.hatc, 7); shape('M-72 -50Q0 -86 78 -50Q52 -26 0 -28Q-46 -28 -72 -50Z', o.hatc, 6); line('M-10 -144Q-30 -110 -40 -70M10 -144Q36 -112 44 -72', 3, 'rgba(20,10,8,.55)'); }
      else if (o.hat === 'cloche') { shape('M-88 -14Q-104 -142 0 -146Q104 -142 88 -14Q60 -56 0 -58Q-60 -56 -88 -14Z', o.hatc, 7); line('M-90 -46Q0 -96 90 -46', 12, o.trim || '#caa66a'); }
      else { shape('M-70 -56Q-80 -140 -46 -156Q-20 -166 0 -148Q20 -166 46 -156Q80 -140 70 -56Z', o.hatc, 7); shape('M-73 -92L73 -92L72 -58L-72 -58Z', '#17100e', 4); shape('M-126 -46Q-116 -74 0 -72Q116 -74 126 -46Q70 -28 0 -30Q-70 -28 -126 -46Z', o.hatc, 7); }
    }
    if (o.old) line('M-46 34Q-52 52 -44 66M46 34Q52 52 44 66M-40 -46Q0 -54 40 -46M-52 14L-62 8M-52 20L-62 22M52 14L62 8M52 20L62 22', 2.5, 'rgba(60,24,16,.5)');
    if (o.glasses) { for (const s of [-1, 1]) { ell(s * 32, 2, 25, 21, 'rgba(235,245,255,.16)', 5); } line('M-8 0Q0 -6 8 0M-57 0L-74 -6M57 0L74 -6', 5); }
    if (o.bandage) { const W = '#e6ddc9'; shape('M-78 -62Q0 -92 80 -62L79 -24Q0 -52 -78 -24Z', W, 6); shape('M42 -34L76 -28L68 44Q56 84 30 98L6 100Q40 60 42 -34Z', W, 6); line('M-76 -46Q0 -76 78 -46M-70 -34Q0 -60 74 -36M50 -10L74 -6M50 14L70 20M44 38L66 48M36 60L54 74', 2.5, 'rgba(90,70,50,.6)'); }
    c.restore();
  }
  function paint(c, w, h, id) { // brush texture and side light, only where the figure is
    c.save(); c.setTransform(c.getTransform()); c.globalCompositeOperation = 'source-atop';
    for (let k = 0; k < 420; k++) { const x = R(k + id * 7) * w, y = R(k + 999) * h, L = 20 + R(k + 55) * 60; c.strokeStyle = R(k + 3) > 0.5 ? 'rgba(255,230,190,.05)' : 'rgba(15,6,10,.07)'; c.lineWidth = 3 + R(k + 8) * 9; c.beginPath(); c.moveTo(x, y); c.lineTo(x + L * 0.35, y + L); c.stroke(); }
    let g = c.createLinearGradient(w * 0.26, 0, w * 0.76, 0); g.addColorStop(0, 'rgba(255,214,150,.30)'); g.addColorStop(0.35, 'rgba(255,214,150,0)'); g.addColorStop(0.5, 'rgba(12,8,24,.05)'); g.addColorStop(1, 'rgba(12,8,24,.62)'); c.fillStyle = g; c.fillRect(0, 0, w, h);
    g = c.createLinearGradient(0, h * 0.4, 0, h); g.addColorStop(0, 'rgba(10,6,18,0)'); g.addColorStop(1, 'rgba(10,6,18,.42)'); c.fillStyle = g; c.fillRect(0, 0, w, h); c.restore();
  }
  const CAST = [
    { coat: '#4b5560', lapel: '#3e4751', legs: '#3a3b40', skin: '#d9ab82', hair: '#17110f', tie: '#5a2f2a' }, // 0 Yamaguchi, 29
    { coat: '#59605f', lapel: '#4b5251', legs: '#3a3b40', skin: '#d2a27a', hair: '#17110f', tie: '#5a2f2a', bandage: 1 }, // 1 bandaged
    { coat: '#4d4238', lapel: '#3f362d', legs: '#332e2a', skin: '#d0a078', hair: '#4b4642', stache: 1, glasses: 1, tie: '#2f3d4b' }, // 2 the boss
    { coat: '#56707c', trim: '#e3dccb', skin: '#e0b48c', hair: '#17110f', bob: 1, dress: 1 }, // 3 Hisako
    { coat: '#6b6459', lapel: '#5b554b', legs: '#45413c', skin: '#d3a680', hair: '#d9d5cd', glasses: 1, old: 1, tie: '#39506b' }, // 4 Yamaguchi, old
    { coat: '#5c5a43', lapel: '#4d4b37', legs: '#3f3d30', hat: 'cap', hatc: '#55533d', skin: '#cf9f76', hair: '#17110f' }, // 5
    { coat: '#7a4c4a', trim: '#d9cdb6', skin: '#dcb088', hair: '#1b1412', bob: 1, dress: 1 }, // 6
    { coat: '#54606b', lapel: '#46515b', legs: '#38393d', hat: 'cap', hatc: '#454a4f', skin: '#d6a77e', hair: '#17110f', scarf: '#8a7d5f' }, // 7
  ].map((o, id) => ({ ...o, id: id + 1 }));
  const cache = new Map();
  // region = [x, y, w, h] of the figure to draw, scale = pixels per unit
  function sprite(who, pose, p, expr, region = [0, 0, PW, PH], scale = 1) {
    const k = [who, pose, p, expr, region, scale].join();
    if (!cache.has(k)) { const cv = document.createElement('canvas'); cv.width = region[2] * scale; cv.height = region[3] * scale; const c = cv.getContext('2d'); c.scale(scale, scale); c.translate(-region[0], -region[1]); person(c, CAST[who], pose, p, expr); cache.set(k, cv); }
    return cache.get(k);
  }
  globalThis.ART = { clear: () => cache.clear(), sprite, CAST, PW, PH, O };
})();
