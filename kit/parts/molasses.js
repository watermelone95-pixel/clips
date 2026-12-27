//@@META{"pad":[0.4,0.5,0.45,0.5,0.9,0.5,0.6,0.7,0.5],"ev":{"boom":[4,1.9],"roll":[5,0],"boom2":[6,0.2]},"mood":[[0,"dark",1.8,0.1,1],[1,"sad",2.4,0.12,0],[3,"fun",1.8,0.12,0],[4,"dark",1.8,0.1,1],[7,"sad",2.8,0.1,0],[8,"fun",2,0.12,1],[9,"hope",2.6,0.13,0]]}
//@@CAST
    { coat: '#4f463c', lapel: '#41392f', legs: '#36302a', skin: '#d8a883', hair: '#3a261b', hat: 'cap', hatc: '#4a4338', stache: 1, tie: '#5a2f2a' }, // 0 worker
    { coat: '#5d6f63', trim: '#e3d6bb', skin: '#e2b592', hair: '#5a3420', bob: 1, dress: 1, hat: 'cloche', hatc: '#6d4a42' }, // 1 woman
    { coat: '#2f3038', lapel: '#25262d', legs: '#26262b', skin: '#d6a486', hair: '#5b534c', hat: 'fedora', hatc: '#26262c', stache: 1, tie: '#7a2f2a' }, // 2 company man
    { coat: '#1e1b20', lapel: '#151318', legs: '#1b1a1d', long: 1, skin: '#dcae90', hair: '#dcd8d0', old: 1, glasses: 1, tie: '#e8e2d2' }, // 3 judge
    { coat: '#3d5a78', lapel: '#334c66', legs: '#2f3b48', skin: '#cf9c78', hair: '#2c1c14', hat: 'cap', hatc: '#2f465e', tunic: 1 }, // 4 rescuer
    { coat: '#7a4c4a', trim: '#d9cdb6', skin: '#dcb088', hair: '#d7d2c8', bob: 1, dress: 1, old: 1 }, // 5 old woman
    { coat: '#6b5a48', lapel: '#594a3a', legs: '#3f372e', skin: '#d6a37c', hair: '#6a4326', stubble: 1, tie: '#39506b' }, // 6 man
//@@SETS
    yard() {
      const s = set(['#8fa9bd', '#efdcba'], '#91877a', ['#ffe9c0', 1.7, [-7, 11, 9]], ['#cfdceb', '#6d6154', 1.05], cobble, 14); for (const [i, x, z, h] of [[0, -8, -6, 6], [1, 8.4, -7, 7], [3, -8.4, -13, 9], [4, 8.6, -14, 8]]) building(s, i, x, z, 5, h, 5, 0.2);
      const plates = (col, sd) => painted(1024, 512, col, sd, (c, w, h) => { c.strokeStyle = 'rgba(12,8,10,.6)'; c.lineWidth = 5; for (let r = 0; r <= 6; r++) { c.beginPath(); c.moveTo(0, (r * h) / 6); c.lineTo(w, (r * h) / 6); c.stroke(); } for (let q = 0; q < 24; q++) for (let r = 0; r < 6; r++) { const x = (q + (r % 2) * 0.5) * (w / 24); c.beginPath(); c.moveTo(x, (r * h) / 6); c.lineTo(x, ((r + 1) * h) / 6); c.stroke(); } });
      const g = new T3.Group(), a = cyl(g, 0, 0, 0, 3.5, 7, plates('#8b939b', 3)), br = cyl(g, 0, 0, 0, 3.56, 7, plates('#5b3216', 9)), top = new T3.Mesh(new T3.ConeGeometry(3.8, 0.9, 30), lam('#4c4f55')); top.position.y = 7.45; g.add(top); const sg = sign(g, 'MOLASSES', 0, 5.4, 3.62, 3.4, 0.9, '#e6dcc6', '#4a2a1a'); g.position.z = -8; s.add(g);
      const m = syrup(), drip = [], bm = syrup(); bm.shininess = 14; bm.specular.set('#5a3216'); for (let k = 0; k < 13; k++) { const an = -1.05 + k * 0.175, y = 1.6 + R(k) * 2.6, d = box(g, Math.sin(an) * 3.57, 0, Math.cos(an) * 3.57, 0.09 + R(k + 4) * 0.12, 1, 0.09, m, 0); d.userData.y = y; drip.push(d); const pd = new T3.Mesh(new T3.CircleGeometry(0.5 + R(k + 7) * 0.4, 20), m); pd.rotation.x = -Math.PI / 2; pd.position.set(Math.sin(an) * 3.9, 0.015 + k * 0.001, Math.cos(an) * 3.9); g.add(pd); d.userData.pd = pd; }
      const ps = crowd(s, [0, 1, 6]), bl = []; for (let k = 0; k < 46; k++) { const b = new T3.Mesh(new T3.SphereGeometry(1, 16, 12), bm); s.add(b); bl.push(b); } const fl = []; for (let k = 0; k < 10; k++) fl.push(box(s, 0, 0, 0, 1.7, 1.2, 0.08, '#5b3216', 0.03));
      return { s, at(u, t, o) { const f = o.burst ? t - E.boom : -1, hit = f > 0; g.visible = f < 0.12; g.position.x = o.burst && !hit ? Math.sin(t * 70) * 0.05 * clamp(u) : 0; br.visible = !!(o.brown || o.burst); if (o.brown) { const q = smooth(u / 2.4); br.scale.y = Math.max(0.01, q); br.position.y = 7 - 3.5 * q; } else { br.scale.y = 1; br.position.y = 3.5; }
        const lk = o.leak ? smooth((u - 1.2) / 3) : 1; drip.forEach((d, k) => { const h = Math.max(0.01, d.userData.y * lk); d.visible = d.userData.pd.visible = !o.burst || f < 0; d.scale.y = h; d.position.y = d.userData.y - h / 2; d.userData.pd.scale.setScalar(Math.max(0.01, smooth((lk - 0.5) * 2))); });
        bl.forEach((b, k) => { b.visible = hit; const an = R(k) * TAU, r = 2 + f * 4.5 * (0.5 + R(k + 5)); b.position.set(Math.cos(an) * r * 0.9, Math.max(0.4, 3.6 * R(k + 9) + f * 4 - f * f * 5), -8 + Math.sin(an) * r); b.scale.setScalar(1.1 + R(k + 2) * 1.3); }); fl.forEach((b, k) => { b.visible = hit; const an = R(k + 30) * TAU; b.position.set(Math.cos(an) * (3 + f * 7), 3 + f * 5 * R(k) - f * f * 3 + 1.5, -8 + Math.abs(Math.sin(an)) * (3 + f * 9)); b.rotation.set(f * 6, k, f * 4); });
        ps.forEach((q, k) => { q.position.set([-1.5, 1.6, 0.9][k], 0, [0.6, -0.4, -2][k]); act(q, hit ? 'panic' : 'idle', hit ? 'shock' : 'worry', t, { off: k * 3 }); }); const z = smooth(u / 7); return { p: [lerp(-1.4, 1.2, z), lerp(1.8, 2.6, z), lerp(9.4, 8.2, z)], l: [0, 4.6, -7], sh: hit ? shake(t, E.boom, 0.4) : 0 }; } };
    },
    flood() {
      const s = set(['#7f97a8', '#e8d3ac'], '#8b8073', ['#ffe3b4', 1.6, [-6, 11, 9]], ['#c6d3e0', '#6a5a4a', 1.05], cobble, 14); for (let k = 0; k < 6; k++) for (const d of [-1, 1]) building(s, k * 2 + (d > 0 ? 1 : 0), d * 5.7, 3 - k * 5.6, 4.6, 6 + R(k * 3 + d) * 4, 5.2, 0.25);
      const m = syrup(); m.shininess = 38; m.specular.set('#b8773a'); m.side = T3.DoubleSide; const w = new T3.Group(), NX = 46, NS = 40, geo = new T3.PlaneGeometry(1, 1, NX, NS), wm = new T3.Mesh(geo, m); wm.castShadow = true; wm.frustumCulled = false; w.add(wm); s.add(w);
      const cv = new T3.CatmullRomCurve3([[-26, 2.6], [-10, 3.1], [-5, 3.7], [-2.4, 4.9], [-0.6, 5.3], [0.7, 4.9], [1.1, 4.1], [0.5, 3.1], [0.1, 2.1], [0.4, 1], [1.5, 0.25], [2.6, 0]].map(([z, y]) => new T3.Vector3(0, y, z))), prof = cv.getPoints(NS);
      const roll = (t) => { const P = geo.attributes.position; for (let j = 0; j <= NS; j++) for (let i = 0; i <= NX; i++) { const x = (i / NX - 0.5) * 7.6, q = prof[j], n = U.noise1(x * 0.9 + t * 0.6 + j * 0.05, 3) * 0.55 + U.noise1(x * 2.6 - t * 1.4 + j * 0.16, 7) * 0.26 + Math.sin(j * 0.55 - t * 7 + x) * 0.07, k = j < 6 ? 0.4 : 1; P.setXYZ(j * (NX + 1) + i, x, Math.max(0.02, q.y + n * k * (q.y > 0.3 ? 1 : 0.3)), q.z + n * 0.9 * k); } P.needsUpdate = true; geo.computeVertexNormals(); };
      const jn = []; for (let k = 0; k < 9; k++) jn.push(k % 3 ? box(w, 0, 0, 0, 1.7, 0.12, 0.3, '#8a6238', 0.03) : cyl(w, 0, 0, 0, 0.32, 0.8, '#7a4a28')); const ps = crowd(s, [1, 0, 6, 2]);
      return { s, at(u, t, o) { w.position.z = lerp(-22, -2.6, clamp(u / 6)); roll(t); jn.forEach((b, k) => { b.position.set((R(k + 40) - 0.5) * 6, 5 + Math.sin(t * 4 + k) * 0.3, -0.4 + Math.sin(t * 3 + k * 2) * 0.6); b.rotation.set(t * 2 + k, k, t * 1.6 + k); });
        ps.forEach((q, k) => { q.position.set([-0.7, 0.8, -1.5, 1.7][k] + Math.sin(t * 2 + k) * 0.1, 0, -4.5 + u * 0.95 - k * 0.9 + (o.near || 0)); act(q, 'run', 'shock', t, { off: k * 3 }); }); return { p: [lerp(0.8, -0.5, u / 6), 1.7, lerp(8.6, 9.4, u / 6)], l: [0, 4.1, -5], sh: 0.05 + clamp(u / 6) * 0.1 }; } };
    },
    wreck() {
      const s = set(['#6f7f8e', '#d9c29c'], '#8b8073', ['#ffdcae', 1.35, [-5, 10, 9]], ['#b4bfcc', '#5a4838', 1], cobble, 14); [-1, 1].forEach((d) => { for (let k = 0; k < 4; k++) { const b = building(s, k * 2 + (d > 0 ? 1 : 0), d * 6, 0 - k * 6, 4.6, 5 + R(k + d + 3) * 3, 5, 0.05); b.rotation.set(0.03, d * 0.05, d * (k === 0 ? 0.2 : 0.09)); } });
      const m = syrup(), pl = new T3.Mesh(new T3.PlaneGeometry(60, 60, 40, 40), m); pl.rotation.x = -Math.PI / 2; pl.position.y = 0.22; pl.receiveShadow = true; const pp = pl.geometry.attributes.position; for (let k = 0; k < pp.count; k++) pp.setZ(k, Math.sin(pp.getX(k) * 1.7) * 0.07 + Math.sin(pp.getY(k) * 2.3 + pp.getX(k)) * 0.06); pl.geometry.computeVertexNormals(); s.add(pl);
      for (const x of [-3.2, 0, 3.2]) for (const z of [-6.6, -8.4]) { const c = box(s, x, 0, z, 0.3, 4.6, 0.3, '#3e4a50'); if (x === 0) c.rotation.z = 0.3; } for (const [x, r, y] of [[-3.4, 0.0, 4.6], [-0.9, -0.2, 4.3], [1.4, 0.24, 4.3], [3.9, 0, 4.7]]) { const b = box(s, x, y, -7.5, 2.7, 0.35, 2.4, '#4a565c'); b.rotation.z = r; for (const z of [0.7, -0.7]) box(b, 0, 0.17, z, 2.7, 0.1, 0.1, '#b5bcc0', 0); }
      for (let k = 0; k < 26; k++) { const b = k % 4 ? box(s, (R(k) - 0.5) * 7.4, 0.1, 1.5 - R(k + 5) * 10, 0.5 + R(k + 2) * 1.6, 0.1, 0.26, ['#8a6238', '#6b4a2c', '#a07a4a'][k % 3], 0.03) : cyl(s, (R(k) - 0.5) * 7, 0.1, -R(k + 5) * 8, 0.36, 0.9, '#7a4a28'); b.rotation.set(R(k) * 0.7, R(k + 1) * 6, R(k + 2) * 0.9); } const ps = crowd(s, [4, 0, 4, 6]);
      return { s, at(u, t) { ps.forEach((q, k) => { const d = k % 2 ? -1 : 1; q.position.set([-1.5, 1.3, -0.3, 2][k] + u * 0.12 * d, -0.35, [0.6, -0.8, -3, -4.4][k]); act(q, k === 1 ? 'sad' : 'trudge', 'grief', t * 0.6, { off: k * 4, flip: d < 0 }); }); return { p: [lerp(-1.3, 1, u / 9), lerp(2.6, 2, u / 9), lerp(9.6, 8.4, u / 9)], l: [0, 3.9, -5] }; } };
    },
    court() {
      const s = set(['#241a16', '#4a3626'], '#6d4a30', ['#ffe0a8', 1.0, [-4, 9, 9]], ['#d8bd92', '#3a261b', 0.85], planks, 9); box(s, 0, 0, -6, 14, 9, 0.3, painted(1024, 1024, '#6b4a33', 41, planks), 0); for (const x of [-2.6, 2.6]) { box(s, x, 3, -5.8, 1.3, 3.2, 0.1, basic('#f4e3b8')); box(s, x, 4.5, -5.72, 1.3, 0.08, 0.06, O, 0); box(s, x, 3, -5.72, 0.08, 3.2, 0.06, O, 0); } box(s, 0, 0, -3.6, 4.4, 2.1, 1, painted(512, 256, '#54341f', 12, planks)); box(s, 0, 2.1, -3.6, 4.8, 0.16, 1.2, '#7a5030'); const em = new T3.Mesh(new T3.CircleGeometry(0.55, 30), basic('#d9a24c')); em.position.set(0, 5.7, -5.8); s.add(em); const j = person(s, 3, 0, -4.2), a = person(s, 2, -1, 0.2), b = person(s, 5, 1.1, 0); j.position.y = 1.2;
      return { s, at(u, t, o) { act(j, 'idle', o.no ? 'worry' : 'calm', t); act(a, o.no ? 'sad' : 'reach', o.no ? 'grief' : 'worry', t); act(b, 'idle', 'calm', t, { off: 5 }); return { p: [lerp(1, -0.6, u / 5), 2.3, lerp(8.4, 7.4, u / 5)], l: [0, 3.5, -3] }; } };
    },
    summer() {
      const s = set(['#58a5d8', '#ffe6b0'], '#a5917a', ['#fff0c4', 2.1, [-6, 12, 8]], ['#dcebf5', '#8a6f52', 1.15], cobble, 14); for (let k = 0; k < 6; k++) for (const d of [-1, 1]) building(s, k * 2 + (d > 0 ? 1 : 0), d * 5.7, 3 - k * 5.6, 4.6, 6 + R(k * 3 + d) * 4, 5.2, 0.05); const sun = new T3.Mesh(new T3.CircleGeometry(2.2, 40), basic('#fff3c0')); sun.position.set(0.6, 14, -36); s.add(sun); for (let k = 0; k < 4; k++) for (const d of [-1, 1]) lamp(s, d * 2.9, 0 - k * 6); const ps = crowd(s, [5, 6, 1]), hz = puffs(s, 14, '#c98a4a');
      return { s, at(u, t) { ps.forEach((q, k) => { q.position.set([-0.9, 1, 0.1][k], 0, [0.6, -0.4, -3.4 + u * 0.3][k]); act(q, k === 2 ? 'walk' : 'idle', 'smile', t, { off: k * 4 }); }); hz.forEach((m, k) => { const l = (k / 14 + t * 0.12) % 1; m.position.set((R(k) - 0.5) * 6 + Math.sin(t + k) * 0.4, l * 4.5, -1 - R(k + 5) * 7); m.scale.set(1.6, 0.7 + l, 1); m.material.opacity = 0.16 * Math.sin(l * Math.PI); }); return { p: [lerp(-1, 1, u / 6), lerp(1.9, 3, u / 6), lerp(8.4, 9.4, u / 6)], l: [0, 4, -5] }; } };
    },
//@@CUTS
    [0, (c, u, t) => wide(c, 'flood', u * 0.8 + 1.4, t)],
    [AT(0, 3), (c, u, t) => close(c, 'flood', 1, 'run', 'shock', u, t, { bu: 4.2 + u * 0.6, dark: 0.1, y: 400 })],
    [AT(1), (c, u, t) => { wide(c, 'flood', 4.6 + u * 0.3, t, { drop: 1.2 }); soften(c, 0.4); title(c, u); }],
    [AT(2), (c, u, t) => wide(c, 'yard', u, t, { leak: 1 })],
    [AT(2, 4.9), (c, u, t) => close(c, 'yard', 0, 'idle', 'worry', u, t, { bu: 5, dark: 0.15, y: 400 })],
    [AT(3), (c, u, t) => wide(c, 'yard', u, t, { brown: 1 })],
    [AT(4), (c, u, t) => { wide(c, 'yard', u + 1, t, { burst: 1 }); flash(c, 0.6 * (t > E.boom ? 1 - (t - E.boom) / 0.35 : 0)); }],
    [AT(5), (c, u, t) => wide(c, 'flood', u, t)],
    [AT(5, 3.7), (c, u, t) => wide(c, 'flood', u + 4, t, { near: 0.5, drop: 1 })],
    [AT(6), (c, u, t) => wide(c, 'wreck', u, t)],
    [AT(7), (c, u, t) => close(c, 'wreck', 4, 'sad', 'grief', u * 0.8, t, { bu: 6 + u * 0.4, dark: 0.22, y: 400 })],
    [AT(8), (c, u, t) => wide(c, 'court', u, t)],
    [AT(8, 1.75), (c, u, t) => close(c, 'court', 3, 'idle', 'calm', u, t, { bu: 3, dark: 0.15, y: 400 })],
    [AT(8, 3.4), (c, u, t) => wide(c, 'court', u + 2, t, { no: 1 })],
    [AT(9), (c, u, t) => wide(c, 'summer', u, t)],
    [AT(9, 3.1), (c, u, t) => { close(c, 'summer', 5, 'idle', 'smile', u * 0.6, t, { bu: 4 + u * 0.3, dark: 0.08, y: 400 }); bokeh(c, t, 9, 'rgba(230,150,70,.4)', -40, 46, 60); }],
//@@TITLE
  function title(ctx, u) { titles(ctx, u, [['THE GREAT', 330, 96], ['MOLASSES', 490, 180], ['FLOOD', 700, 250, 'red']], '1919'); }
