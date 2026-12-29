//@@META{"format":"16:9","look":"torch","pad":[0.6,1.5,0.7,0.7,0.6,0.6,0.6,0.6],"ev":{"roll0":[0,0.1],"boom0":[0,2.6],"boom1":[1,0.4],"zap0":[2,2.6],"boom2":[3,0.6],"zap1":[4,1.2],"zap2":[6,0.1],"clunk0":[6,1.3],"boom3":[6,3.2]},"mood":[[0,"dark",1.9,0.13,1],[3,"hope",1.5,0.15,2],[6,"jig",1.3,0.16,2],[7,"hope",1.8,0.13,1]]}
//@@CAST
@use L9.kit.js
@use L10.kit.js
//@@SETS
@use L10.sets.js
//@@CUTS
    [0, X('war', [[-6.8, 2.2, 8.0], [-4.0, 1.3, 5.6], [-1.2, 0.8, -0.2], null, 4.4], (P, u, t) => { P.lie(t); P.bnd(true); P.hel.visible = true; P.hel.position.set(-2.9, 0.06, 0.75); P.hel.rotation.set(2.8, 0.4, 0.3); }, lbl('ITALY, 1944', 0.5, 380, 170, 60)), 0],
    [AT(0, 4.2), X('war', [[-1.0, 2.5, 2.3], [-1.5, 1.9, 1.6], [-1.9, 0.3, 0], null, 4, { fz: 1.6, ap: 0.4 }], (P, u, t) => { P.lie(t); P.bnd(true); }), 1],
    [AT(1), (c, u, t) => { shot(c, 'war', u, t, { kx: -2 + u, k: [[-3.6, 1.0, 5.4], [-1.4, 1.2, 5.2], [-1.4, 1.2, 0], [-0.2, 1.2, 0], 3.2], f: (P) => P.carry(-1.9 + u * 0.9, 0.2, t) }); titles(c, u, [['THE CRAZIEST GAME', 420, 155], ['IN AMERICA', 610, 200, 'red']], 'TRUE STORIES OF THE ROSE BOWL'); }, 2],
    [AT(2), (c, u, t) => shot(c, 'war', u, t, { kx: 1 + u * 0.8, k: [[4.0, 1.5, 4.6], [4.4, 1.4, 4.2], [1.6, 1.3, 0], [3.0, 1.3, 0], 3.4], f: (P) => P.carry(1.2 + u * 0.85, 0.1, t) }), 1],
    [AT(2, 2.6), X('mud', [[-3.4, 1.0, 5.2], [-2.6, 1.0, 4.4], [0, 1.2, 0], null, 3.6], (P, u, t) => { act(P.D[0], -0.95, 0, PI / 2 - 0.2, t, { pose: 'crouch', mood: 'angry' }); act(P.O[0], 0.95, 0, -PI / 2 + 0.2, t, { pose: 'crouch', mood: 'angry', off: 1 }); P.D.slice(1).forEach((g, i) => act(g, -1.8 - (i % 2) * 0.6, -1.4 - i * 1.1, PI / 2, t, { pose: 'crouch', mood: 'angry', off: i })); P.O.slice(1).forEach((g, i) => act(g, 1.8 + (i % 2) * 0.6, -1.4 - i * 1.1, -PI / 2, t, { pose: 'crouch', mood: 'angry', off: i + 3 })); }), 1],
    [AT(3), X('bowl', [[-34, 12, 38], [-22, 16, 34], [0, 3, 0], null, 3.4], (P) => { P.grow = 10; P.lt = 1; }), 2],
    [AT(4), X('bowl', [[4, 12, 34], [0, 26, 48], [0, 4, 0], null, 6.4], (P) => { P.grow = 10; P.fw = 1; P.lt = 1; }, (c, u) => { tag(c, 'JANUARY 1, 2027', u - 0.4, 420, 170, 58); tag(c, 'TEXAS VS WAKE FOREST', u - 1.6, 1370, 180, 60, '#ffd34a', '#3a1c08'); }), 1],
    [AT(5), X('pitch', [[-14, 2.8, -7.5], [-9, 2.6, -8.6], [-8, 2.8, -20], null, 3.6], (P) => { P.wild = 1.2; }), 1],
    [AT(6), X('track', [[10, 1.4, 4.6], [9, 1.2, 5.6], [1.5, 1.3, 0], null, 1.4, { sh: 0.04 }], (P, u, t) => { P.cx = -30 + u * 10; P.race(P.A, P.cx, 1.4, t, 1, { mood: 'angry' }); P.race(P.B, P.cx - 1.2, -3.2, t + 0.7, 1); P.du(P.cx - 2, 0, 7, 6); }), 2],
    [AT(6, 1.3), X('track', [[9, 1.4, 6.6], [8, 1.2, 7.2], [1, 1.9, 0], null, 2, { sh: 0.03 }], (P, u, t) => { P.cx = -10 + u * 5; P.eleph(P.cx - 0.6, -1.8, t, 1); P.camel(P.cx + 0.8, 2.0, t, 1); P.du(P.cx - 1, 0, 7, 3); P.wild = 1.5; }), 1],
    [AT(6, 3.1), X('pitch', [[-5, 1.0, 4.8], [-4.2, 1.2, 4.6], [0.2, 1.25, 0], null, 2.4, { sh: 0.02 }], (P, u, t) => { P.cx = 10 - u * 8; P.wild = 1.7; P.carry(P.C[0], P.cx, 0, -1, t); }), 1],
    [AT(6, 5.1), X('cards', [[-4, 5, 22], [0, 6, 19], [0, 6.5, -6], null, 3.4], (P, u, t) => P.show(1, 3, u, t, 0.4, 0.9)), 1],
    [AT(7), (c, u, t) => shot(c, 'war', u, t, { kx: 2, k: [[0.2, 1.4, 7.0], [1.4, 1.7, 8.0], [3.6, 1.6, -1.2], null, 5.6], f: (P) => P.carry(1.8 + u * 0.55, 0.1 - u * 0.1, t, PI / 2 + 0.2) }), 2],
//@@TITLE
