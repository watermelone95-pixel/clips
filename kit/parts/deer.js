//@@META{"long":1,"pad":[0.3,0.4,0.3,0.3,0.3,0.3,0.3,0.4,0.3,0.3,0.3],"ev":{"clunk0":[0,1.35],"clunk1":[2,3.1]},"mood":[[0,"dark",1.8,0.12,1],[1,"hope",2.2,0.13,0],[2,"dark",1.6,0.12,1],[4,"sad",2.0,0.12,1],[6,"fun",1.6,0.13,2],[8,"dark",1.8,0.12,1],[10,"fun",1.6,0.13,2],[11,"hope",2.2,0.13,0]]}
//@@CAST
    { coat: '#e9e4d6', trim: '#5f8a8c', skin: '#c98f68', hair: '#3a2218', bob: 1, dress: 1, glasses: 1 }, // 0 scientist
    { coat: '#7d8a5a', lapel: '#6b774b', legs: '#5a4a38', skin: '#d9a57e', hair: '#5a3a22', tunic: 1, pocket: 1, stubble: 1, trim: '#e6dcc4' }, // 1 scientist
    { coat: '#b0522f', lapel: '#94431f', legs: '#3f4a5c', skin: '#d6a07a', hair: '#2f1f15', hat: 'cap', hatc: '#3f6472', scarf: '#d9b45a' }, // 2 hiker
    { beast: 'deer' }, // 3 buck
    { beast: 'deer', glow: 1 }, // 4 buck, ultraviolet
    { beast: 'deer', doe: 1, col: '#b98350' }, // 5 doe
    { beast: 'deer', doe: 1, glow: 1 }, // 6 doe, ultraviolet
//@@SETS
    woods() { // moonlit forest, seen the way a deer might
      const s = night(), d = [4, 6, 4, 6, 6].map((w) => deerGlow(person(s, w, 0, 0))), n = [3, 5].map((w) => person(s, w, 0, 0)), h = person(s, 2, 0, 0), g = Array.from({ length: 6 }, () => { const m = glowAt(s, 0, 0, 0, 1); m.material.depthTest = false; return m; }), ff = flies(s);
      return { s, at(u, t, o) { ff(t); const all = [...d, ...n, h, ...g]; all.forEach((m) => { m.visible = false; }); const put = (m, x, z, k, pose, op = {}, sc = 1) => { m.visible = true; m.userData.s = sc; m.scale.setScalar(sc); m.position.set(x, 0, z); act(m, pose, op.e || 'calm', t, { off: k * 3, ...op }); };
        const cam0 = (a, b, l, q) => ({ p: a.map((v, i) => lerp(v, b[i], smooth(u / q))), l });
        if (o.one) { put(d[0], lerp(0.25, 0, u / 5), 0.6, 0, 'side', {}, 1.12); const T = [[-0.52, 1.24, 0], [-0.4, 0.45, 1.2], [-0.05, 0.08, 2.8]]; T.forEach(([x, y, at], k) => { const f = u - at, m = g[k]; m.visible = f > 0; m.position.set(d[0].position.x + x, y, 0.75); m.scale.setScalar(0.8 + 1.5 * Math.exp(-Math.max(0, f) * 3)); m.material.opacity = 0.35 + 0.6 * Math.exp(-Math.max(0, f) * 2); }); return cam0([-1, 1.5, 6.4], [0.5, 1.8, 5.6], [0, 2.35, -2], 5); }
        if (o.hike) { put(h, lerp(-1.7, 1.5, u / 4.4), 1.3, 0, 'walk'); put(n[0], -0.9, -2.6, 1, 'side', { tint: '#7f8cb4' }); put(n[1], 1.5, -3.6, 2, 'side', { tint: '#7f8cb4', flip: true }); return cam0([0.8, 1.9, 7.4], [-0.4, 2.3, 6.8], [0, 3.0, -4], 4); }
        if (o.age) { [[-1.35, 0.66, '#6b74a0'], [-0.35, 0.88, '#a9b4d8'], [0.95, 1.18, '#ffffff']].forEach(([x, sc, c], k) => { put(d[k === 0 ? 1 : k === 1 ? 0 : 2], x, 0.4 - k * 0.2, k, 'side', { tint: c }, sc); const m = g[k]; m.visible = k > 0; m.position.set(x - 0.62 * sc, 1.4 * sc, 0.3); m.scale.setScalar(k * 1.1); m.material.opacity = 0.3 * k + 0.12 * Math.sin(t * 3); }); return cam0([-1.2, 1.8, 7.2], [0.5, 2.1, 6.8], [0, 2.6, -3], 3.6); }
        if (o.herd) { [[-0.7, 0.4], [1.15, -1.4], [-0.9, -3.6], [2.3, -4.6], [-2.9, -5.4]].forEach(([x, z], k) => put(d[k], x + Math.sin(t * 0.3 + k) * 0.1, z, k, 'side', { flip: k % 2 === 1 }, k ? 1.1 : 1.2)); if (o.last) put(h, lerp(-0.1, 1.25, u / 4), 0.9, 0, 'walk', { tint: '#8a90a8' }); return cam0([1, 2, 7.4], [-0.5, 2.5, 6.8], [0, 2.8, -4], 5); }
        const on = o.title || t > E.clunk0; put(on ? d[0] : n[0], -0.35, 0.3, 0, 'side', { tint: on ? '#ffffff' : '#7f8cb4' }, 1.25); put(on ? d[1] : n[1], 1.75, -2.4, 1, 'side', { flip: true, tint: on ? '#ffffff' : '#7f8cb4' }); return cam0([-1, 1.9, 6.6], [0.4, 2.2, 6], [0, 2.7, -4], 5); } };
    },
    lab() { // a dark research shed with an ultraviolet lamp
      const s = roomW(['#141a2c', '#2b3654'], '#59657a', '#4a4f58', ['#b8c4ff', 1.3, [-4, 9, 9]], ['#9aa6e0', '#3a3550', 1.5], { z: -5 }); sign(s, 'DEER LAB', 0, 6.0, -4.7, 3.2, 0.75, '#2f5a4c', '#f4ecd2'); for (const x of [-3.2, 3.2]) { box(s, x, 0, -4, 1.6, 2.9, 0.8, '#6b7488'); for (let k = 0; k < 4; k++) box(s, x, 0.35 + k * 0.66, -3.57, 1.3, 0.5, 0.05, ['#8a94a8', '#7a8498'][k % 2], 0.02); }
      const lamp0 = new T3.Group(); cyl(lamp0, 0, 0, 0, 0.05, 4.2, '#22262e'); box(lamp0, 0, 3.7, 0, 2.6, 0.22, 0.4, '#2b303a'); const tube = box(lamp0, 0, 3.58, 0, 2.3, 0.12, 0.24, basic('#5a5f7a'), 0.02); lamp0.position.set(0.2, 0, -1.6); s.add(lamp0); const pl = new T3.PointLight('#8a5cff', 0, 14, 1.4); pl.position.set(0.2, 3.3, 0.4); s.add(pl); const beam = new T3.Mesh(new T3.ConeGeometry(1.9, 3.5, 24, 1, true), basic('#8f6bff', { transparent: true, opacity: 0.16, depthWrite: false, side: T3.DoubleSide })); beam.position.set(0.2, 1.8, -0.9); s.add(beam);
      const dn = person(s, 5, 0.1, -0.2, 1.2), dg = deerGlow(person(s, 6, 0.1, -0.2, 1.2)), a = person(s, 0, -1.25, -0.9), b = person(s, 1, 1.4, -1.1), g = glowAt(s, -0.6, 1.62, 0, 1.8);
      return { s, at(u, t, o) { const on = o.on || t > E.clunk1; tube.material.color.set(on ? '#cbb4ff' : '#5a5f7a'); pl.intensity = on ? 34 : 0; beam.visible = dg.visible = g.visible = on; dn.visible = !on; act(dn, 'side', 'calm', t, { tint: '#aab2d0' }); act(dg, 'side', 'calm', t); act(a, on ? 'reach' : 'idle', on ? 'shock' : 'worry', t); act(b, on ? 'panic' : 'idle', on ? 'shock' : 'calm', t, { flip: true, off: 4 }); g.material.opacity = 0.6 + Math.sin(t * 5) * 0.12; return { p: [lerp(-1.2, 0.8, u / 6), lerp(2, 2.5, u / 6), lerp(7.8, 7.0, u / 6)], l: [0.1, 3.2, -3] }; } };
    },
    fall() { // golden autumn evening
      const s = set(['#e08a4a', '#ffdc9a'], '#a8602e', ['#ffd890', 2.0, [-6, 9, 7]], ['#ffd9b0', '#8a4a2c', 1.2], null, 8); ridge(s, '#b8694a', -38, 0.8, 5); ridge(s, '#9a4f36', -32, 0.45, 15); ball(s, 3.4, 12.5, -44, 2.6, basic('#fff0c0'), 1, 1, 0.2, 0); for (let k = 0; k < 16; k++) { const d = k % 2 ? 1 : -1; tree(s, d * (2.8 + R(k + 2) * 5), -3.5 - k * 1.1, 4.6 + R(k) * 2, ['#d9772c', '#e8a03a', '#c24a2a', '#d98a2f'][k % 4], k * 5); } const lv = flakes(s, 120, '#e8a03a', 0.15, 21), lv2 = flakes(s, 90, '#c9482a', 0.14, 71), b = person(s, 3, 0, 0, 1.05), d = person(s, 5, 0, 0, 0.95);
      return { s, at(u, t) { lv.userData.fall(t, 1, 2, [9, 8, 10], -6); lv2.userData.fall(t, 1.2, 2.4, [9, 8, 10], -6); const q = smooth(u / 3); b.position.set(lerp(-1.7, -0.65, q), 0, 0.2); d.position.set(lerp(1.75, 0.95, q), 0, -0.3); act(b, u < 3 ? 'run' : 'side', 'calm', t * 0.6); act(d, 'side', 'calm', t, { flip: true, off: 3 }); return { p: [lerp(1.1, -0.5, u / 5), lerp(1.8, 2.3, u / 5), lerp(7.6, 7, u / 5)], l: [0, 2.7, -4] }; } };
    },
    trail() { // glowing rubs on trees and scrapes on the ground
      const s = night(1), M = []; for (let k = 0; k < 13; k++) { const d = k % 2 ? 1 : -1, x = k === 0 ? 1.0 : d * (1.35 + R(k + 3) * 1.7), z = k === 0 ? -0.5 : -1.6 - k * 1.5; cyl(s, x, 0, z, 0.3, 11, painted(256, 1024, '#4a4152', 20 + k, planks)); const r = new T3.Group(); for (let j = 0; j < 7; j++) { const q = box(r, (j - 3) * 0.06, 0.95 + R(j + k) * 0.25, 0.31 - Math.abs(j - 3) * 0.02, 0.035, 0.8 + R(j + 7) * 0.4, 0.02, basic('#9dfbe8'), 0); q.rotation.z = (R(j + k) - 0.5) * 0.12; } r.position.set(x, 0, z); s.add(r); const gl = glowAt(s, x, 1.45, z + 0.36, 2.2), sp = new T3.Mesh(new T3.CircleGeometry(0.42, 18), basic('#5fd8d0', { transparent: true, opacity: 0.75, depthWrite: false })); sp.rotation.x = -Math.PI / 2; sp.position.set(x - d * 0.95, 0.02, z + 0.8); sp.scale.y = 0.7; s.add(sp); const g2 = glowAt(s, x - d * 0.95, 0.12, z + 0.85, 1.6); M.push([gl, g2]); } const b = deerGlow(person(s, 4, -0.75, 0.3, 1.05)), ff = flies(s);
      return { s, at(u, t, o) { ff(t); M.forEach(([a, c], k) => { a.material.opacity = 0.5 + Math.sin(t * 2.4 + k) * 0.16; c.material.opacity = 0.42 + Math.sin(t * 2 + k * 2) * 0.12; }); b.visible = !o.many; act(b, o.eat ? 'eat' : 'side', 'calm', t); const q = smooth(u / 6); return o.many ? { p: [lerp(0.5, -0.3, q), lerp(2.1, 2.7, q), lerp(6.8, 3.2, q)], l: [0, 3.2, -8] } : { p: [lerp(-1, 0.7, q), lerp(1.7, 2.1, q), lerp(7, 6.2, q)], l: [0.1, 2.6, -3] }; } };
    },
//@@CUTS
    [0, (c, u, t) => { const on = t > E.clunk0; close(c, 'woods', on ? 4 : 3, 'idle', on ? 'shock' : 'calm', u, t, { bu: u, dark: on ? 0.1 : 0.32, y: 390 }); flash(c, on ? 0.7 * Math.exp(-(t - E.clunk0) * 6) : 0, '150,255,235'); if (on) bokeh(c, t, 9, 'rgba(120,255,225,.3)', -40, 34, 12); }],
    [AT(0, 2.2), (c, u, t) => wide(c, 'woods', u, t)],
    [AT(1), (c, u, t) => { wide(c, 'woods', u, t, { title: 1, drop: 1.2 }); soften(c, 0.3); title(c, u); }],
    [AT(2), (c, u, t) => wide(c, 'lab', u, t)],
    [AT(2, 4.3), (c, u, t) => close(c, 'lab', 0, 'panic', 'shock', u, t, { bu: 4 + u, on: 1, dark: 0.08, y: 400 })],
    [AT(3), (c, u, t) => wide(c, 'woods', u, t, { one: 1 })],
    [AT(4), (c, u, t) => wide(c, 'woods', u, t, { hike: 1 })],
    [AT(4, 2.3), (c, u, t) => { close(c, 'woods', 4, 'idle', 'calm', u, t, { bu: u, herd: 1, dark: 0.08, y: 330, z: 1.12 }); bokeh(c, t, 8, 'rgba(120,255,225,.28)', -40, 34, 12); }],
    [AT(5), (c, u, t) => close(c, 'lab', 1, 'idle', 'smile', u, t, { bu: 2 + u, on: 1, dark: 0.08, y: 400 })],
    [AT(5, 2.3), (c, u, t) => wide(c, 'woods', u, t, { herd: 1 })],
    [AT(6), (c, u, t) => wide(c, 'fall', u, t)],
    [AT(6, 2.7), (c, u, t) => { close(c, 'fall', 5, 'idle', 'calm', u, t, { bu: 3 + u, dark: 0.04, y: 330, z: 1.05 }); bokeh(c, t, 9, 'rgba(255,200,120,.4)', 60, 40, 8); }],
    [AT(7), (c, u, t) => wide(c, 'woods', u, t, { age: 1 })],
    [AT(8), (c, u, t) => wide(c, 'trail', u, t, { eat: 1 })],
    [AT(9), (c, u, t) => wide(c, 'trail', u, t, { many: 1 })],
    [AT(9, 4.1), (c, u, t) => close(c, 'trail', 6, 'idle', 'calm', u, t, { bu: 2 + u, many: 1, dark: 0.08, y: 330, z: 1.05 })],
    [AT(10), (c, u, t) => { close(c, 'woods', 4, 'idle', 'calm', u, t, { bu: 2 + u, herd: 1, dark: 0.08, y: 430 }); bubble(c, "I'M SINGLE?", u - 0.9, 360, 250, 58, 1); bubble(c, 'FOLLOW ME?', u - 2.1, 730, 420, 54, -1); }],
    [AT(11), (c, u, t) => wide(c, 'woods', u, t, { herd: 1, last: 1 })],
//@@TITLE
  function title(ctx, u) { titles(ctx, u, [['THE SECRET', 330, 110], ['GLOW', 530, 235, 'red'], ['OF THE DEER', 680, 130]], 'NEW IN 2026'); }
  let glowTex; function glowAt(s, x, y, z, k) { glowTex = glowTex || canvasTex(128, 128, (c) => { const g = c.createRadialGradient(64, 64, 0, 64, 64, 64); g.addColorStop(0, 'rgba(150,255,232,1)'); g.addColorStop(0.35, 'rgba(90,235,215,.45)'); g.addColorStop(1, 'rgba(60,200,200,0)'); c.fillStyle = g; c.fillRect(0, 0, 128, 128); }); const m = new T3.Mesh(new T3.PlaneGeometry(1, 1), new T3.MeshBasicMaterial({ map: glowTex, transparent: true, opacity: 0.6, depthWrite: false, side: T3.DoubleSide, blending: T3.AdditiveBlending, fog: false })); m.position.set(x, y, z); m.scale.setScalar(k); s.add(m); return m; }
  function deerGlow(m) { for (const [x, y, k] of [[-0.46, 1.1, 0.95], [-0.36, 0.4, 0.6], [-0.36, 0.05, 0.4], [0.28, 0.05, 0.4]]) glowAt(m, x, y, 0.03, k).material.opacity = 0.75; return m; }
  function flies(s) { const a = Array.from({ length: 16 }, (_, k) => glowAt(s, 0, 0, 0, 0.16)); return (t) => a.forEach((m, k) => { m.position.set((R(k) - 0.5) * 7 + Math.sin(t * 0.7 + k) * 0.5, 0.6 + R(k + 5) * 3.4 + Math.sin(t + k * 2) * 0.3, -5 + R(k + 9) * 6); m.material.opacity = 0.4 + 0.4 * Math.sin(t * 3 + k * 2); }); }
  function night(bare) { const s = set(['#0e1a3c', '#5b7cab'], '#4a6070', ['#c3d6ff', 1.9, [-5, 10, 8]], ['#93aae6', '#3a4a5a', 1.6], null, 8); s.fog.far = 46; starsW(s, 90, 9); moonW(s, 4.6, 17, 1.7); ridge(s, '#2f4a70', -40, 1.1, 3); ridge(s, '#26405e', -34, 0.7, 14); const L = []; for (let k = 0; k < 26; k++) L.push([(k % 2 ? 1 : -1) * ((bare ? 4.2 : 2.7) + R(k + 3) * 5), -3.4 - R(k + 11) * 14, 4 + R(k + 21) * 3.6]); pines(s, L); for (let k = 0; k < 90; k++) { const x = (R(k + 70) - 0.5) * 10, z = 1.8 - R(k + 80) * 9; bar(s, [x, 0, z], [x + 0.08, 0.2 + R(k) * 0.25, z], 0.03, ['#5a7a70', '#6b8a86'][k % 2]); } return s; }
