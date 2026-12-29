//@@META{"format":"16:9","look":"torch","pad":[0.6,1.6,0.6,0.55,0.6,0.55,0.6,0.55,0.6,0.9],"ev":{"zap0":[0,3.2],"boom0":[1,0.9],"roll0":[1,0.2],"zap1":[2,0.2],"clunk0":[3,0.6],"clunk1":[4,2.6],"boom1":[6,4.0],"roll1":[7,2.0],"roll2":[8,0.3],"boom2":[8,5.4],"zap2":[9,5.6]},"mood":[[0,"fun",1.6,0.14,1],[2,"jig",1.4,0.14,2],[4,"sad",1.8,0.12,0],[5,"hope",1.7,0.13,1],[8,"hope",1.5,0.15,2],[9,"dark",1.6,0.13,1]]}
//@@CAST
@use L9.kit.js
@use L10.kit.js
//@@SETS
@use L10.sets.js
//@@CUTS
    [0, X('track', [[7.8, 1.2, 7.0], [6.4, 1.6, 7.4], [0.6, 1.7, 0], null, 3.4], (P, u, t) => { P.eleph(0, -1.6, t, 0.1); P.camel(0.4, 1.9, t, 0.05); }, lbl('NEW YEAR\'S 1913', 0.4, 420, 170, 56)), 0],
    [AT(0, 3.2), X('track', [[3.4, 2.2, 3.4], [2.8, 2.2, 3.0], [1.6, 2.3, 1.6], null, 2.6, { ap: 0.4, fz: 1.4 }], (P, u, t) => { P.camel(0.4, 1.9, t, 0.08); P.eleph(0, -1.6, t, 0.1); }), 1],
    [AT(1), X('track', [[10, 1.4, 6.6], [9, 1.2, 7.2], [1, 1.9, 0], null, 3.6, { sh: 0.04 }], (P, u, t) => { P.cx = -20 + u * 5; P.eleph(P.cx - 0.6, -1.8, t, 1); P.camel(P.cx + 0.8, 2.0, t, 1); P.du(P.cx - 1, 0, 7, 3); P.wild = 1.5; }, TT([['ELEPHANT', 420, 180], ['VS CAMEL', 620, 190, 'red']], 'A REAL RACE')), 2],
    [AT(2), X('track', [[7.4, 1.2, 5.2], [6.4, 1.5, 4.8], [1, 1.5, 0], null, 3], (P, u, t) => { P.cx = -20 + u * 8; [0, 1, 2, 3].forEach((k) => P.ost(k, P.cx + k * 1.3 - 1.5 + Math.sin(t + k * 2) * 0.6, -3 + k * 1.7, t, 1, Math.sin(t * 2 + k * 3) * 0.3)); P.du(P.cx, 0, 7, 4); P.wild = 1.3; }, lbl('OSTRICH RACES', 0.4, 420, 180, 62)), 1],
    [AT(2, 2.8), X('track', [[-1.8, 1.5, 6.4], [-0.6, 1.6, 6.0], [0.4, 1.4, 0], null, 3], (P, u, t) => { P.cx = 6; P.ost(0, 6 - 1.6 - u * 1.6, 1.4, t, 1, PI + 0.3); P.ost(1, 6 + 0.4 + Math.sin(u * 2.6) * 0.8, -0.4, t, 1, u * 2.6); P.ost(2, 6 + 2 + u * 1.8, 0.8, t, 1, -0.5); P.ost(3, 6 - 0.2, -3 + u * 0.8, t, 0.8, PI / 2); P.du(6, 0, 5, 1); P.wild = 1.6; }, lbl('EVERY WAY BUT STRAIGHT', 0.3, 1300, 180, 56)), 0],
    [AT(3), X('news', [[0.8, 4.4, 3.8], [0.0, 3.8, 2.4], [0, 0, 0.3], [0, 0, 0.05], 5, { ap: 0.2, fz: 2 }], (P) => P.show(0)), 2],
    [AT(4), X('track', [[-9, 1.8, 8.4], [-5, 2.4, 9.4], [1.4, 1.2, 0], null, 5], (P, u, t) => { P.race(P.A, 0, 0, t, 0.0, { off: 1 }); P.A.dr.root.visible = false; P.wild = 0.05; }, lbl('1915: THE LAST RACE', 1.4, 440, 180, 60)), 1],
    [AT(5), X('old', [[-2.6, 0.5, 3.6], [-0.8, 0.6, 2.8], [0, 0.35, 0], null, 5], (P, u, t) => { P.bd.visible = false; P.b.visible = true; P.b.position.set(0, 0.17, 0); P.b.rotation.set(0, 0.9, 0); P.wild = 0.2; const k = smooth((u - 1.6) / 1.4); act(P.N[1], lerp(3.6, 0.55, k), -0.5, -1.1, t, { pose: u < 3 ? 'walk' : 'crouch', from: 'idle', k: clamp((u - 3) / 0.5), mood: 'think' }); }), 2],
    [AT(6), X('old', [[2.8, 1.1, 6.2], [2.2, 1.0, 5.4], [0.3, 1.1, 0], null, 3.2], (P, u, t) => { const x = -10 + u * 6.6; P.cx = x; P.wild = 1.2; P.bd.visible = false; act(P.N[2], x, 0, PI / 2, t, { pose: 'run', mood: 'joy', set: CARRY(t) }); hug(P.b, P.N[2]); P.b.visible = true; P.B.forEach((g, i) => act(g, x - 1.4 - i * 0.8, -1 + i * 0.75, PI / 2, t, { pose: 'run', mood: 'angry', off: i * 0.3 })); }, lbl('1916: FOOTBALL IS BACK', 0.5, 480, 180, 58)), 1],
    [AT(6, 3.2), X('old', [[-3, 1.4, 6.4], [-1.4, 1.6, 5.6], [0, 1.4, 0], null, 3.6], (P, u, t) => { P.wild = 1.7; P.bd.visible = false; P.N.forEach((g, i) => act(g, -2.5 + i * 1.0, -0.6 + (i % 2) * 0.8, 0, t, { pose: 'cheer', mood: 'joy', off: i * 0.4 })); }), 0],
    [AT(7), X('pitch', [[-26, 6.4, -2], [-10, 5.4, -4], [-14, 3.2, -20], [0, 3.2, -20], 6], (P) => { P.wild = 1.7; }, lbl('UNSAFE', 4.4, 1450, 200, 90)), 2],
    [AT(8), X('build', [[-46, 26, 52], [-26, 30, 50], [0, 1, 0], null, 6.6], (P, u) => { P.grow = clamp((u - 0.3) / 4.2) * 10; P.du = u < 4.6; }, lbl('1922', 4.0, 1500, 210, 110)), 1],
    [AT(9), X('pitch', [[-7, 0.6, 5.4], [-5, 0.9, 5.0], [0, 1.3, 0], null, 3.4], (P, u, t) => { const x = 6 + u * 4; P.cx = x; P.wild = 1.2; P.carry(P.C[0], x, 0, 1, t); }), 2],
    [AT(9, 3.2), X('pitch', [[4.6, 1.0, 6.0], [3.6, 1.2, 5.4], [0, 1.3, 0], null, 5], (P, u, t) => { const x = 14 - u * 6; P.cx = x; P.wild = 1.7; P.carry(P.C[0], x, 0, -1, t); }, (c, u) => big(c, 'WRONG WAY', u - 1.6, 250, 170, 'red')), 1],
//@@TITLE
