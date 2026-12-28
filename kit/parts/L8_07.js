//@@META{"format":"16:9","pad":[0.9,1.1,0.8,0.8,1.0,0.9,0.8,0.8,0.8,1.0,1.0],"ev":{"gun1":[0,5.4],"gun2":[6,2.6],"boom1":[9,0.4],"gun3":[9,0.2],"roll":[9,2.6]},"mood":[[0,"dark",1.9,0.14,1],[2,"hope",1.6,0.14,2],[4,"sad",2.0,0.13,0],[5,"fun",1.4,0.14,2],[6,"dark",1.7,0.14,1],[8,"jig",1.6,0.14,1],[10,"sad",2.3,0.13,0],[11,"hope",1.9,0.14,1]]}
//@@CAST
@cast L8.cast.js
//@@SETS
    day: () => forestS('day'), fog: () => forestS('fog'), night: () => forestS('night'), rain: () => forestS('rain'), fire: () => forestS('fire'), green: () => forestS('green'), ring: ringS, city: () => cityS('old'), party: () => cityS('party'), trench: () => trenchS(0), trenchN: () => trenchS(1), hq: hqS, dug: dugS, guns: gunS, sky: skyS8, case: () => hallS('case'), post: () => hallS('post'), table: () => hallS('table'), steps: () => hallS('steps'), loft: () => hallS('loft'), court: () => hallS('court'),
//@@CUTS
    [0, F8('hq', [[11, -1.2, 0.2, 'point', 'worry'], [9, 2.0, -0.1, 'idle', 'worry', { f: 1 }]], { cam: PUSH })],
    [AT(0, 3.2), F8('day', (u) => march8(u, 1.0, 'run', 'worry'), { holes: 0, ex: [[0.4, 3.8, -5, 1.3], [1.6, -3.4, -5, 1.4]], cam: TL })],
    [AT(0, 6.0), F8('fog', inWoods(8, 12, -2.6, 'aim', 1), { holes: 0, wire: 1, tr: 1, muz: [[-4.8, 1.6, -2.4], [-1.6, 1.6, -2.6], [1.6, 1.6, -2.4], [4.8, 1.6, -2.6]], cam: TR })],
    [AT(1), (c, u, t) => tt5(c, u, 'sky', { pl: [3.4, 2.4, -2, 0.7, 0] }, 'CHAPTER 7', [['HELP FROM', 460, 200], ['THE SKY', 690, 260, 'red'], ['OCTOBER 5, 1918', 780, 60]])],
    [AT(2), K8('loft', 16, 'idle', 'smile', { x: -240, dark: 0.12 })],
    [AT(2, 2.4), F8('sky', null, (u) => ({ pl: [0.4, 1.7, 0, 0.95, 0], drop8: 1, mood: 'smile', pose: 'idle' }), (c, u) => tag5(c, 'FOOD DELIVERY', u - 1.0, 460, 170, 70, -0.04))],
    [AT(2, 5.3), D8('sky', [16, 'idle', 'smile', 0.82, 190], [17, 'cheer', 'smile', 0.82, 190], { pl: null })],
    [AT(3), F8('day', H8([[0, 6, 'idle', 'smile'], [1, 7, 'cheer', 'smile'], [2, 9, 'cheer', 'smile'], [3, 8, 'cheer', 'smile'], [5, 0, 'idle', 'smile']]), (u) => ({ plane: [-7 + u * 3.4, 5.2, -4.5], pr: 0.15, cam: [[0, 2, 7], [0, 2, 6.4], 5, [0, 4.6, -4]] }))],
    [AT(3, 3.6), (c, u, t) => { wide(c, 'day', 1, t, { holes: 0, cam: [[0, 4, 6], [0, 4, 6], 4, [0, 7, -6]] }, 0.3); soften(c, 0.02); for (let k = 0; k < 4; k++) box8(c, 420 + k * 370 + Math.sin(u * 2 + k) * 24, -150 + u * 280 - k * 70, 1, Math.sin(u * 2.4 + k) * 0.22); }],
    [AT(4), F8('fog', [[12, -1.5, 0.2, 'cheer', 'smile'], [13, 1.4, 0, 'cheer', 'smile', { f: 1 }], [14, 0, -1.4, 'drink', 'smile']], { holes: 0, cam: NEAR }, (c, u) => { box8(c, 960, 690, 1.1, -0.06); box8(c, 1240, 720, 0.9, 0.1); })],
    [AT(4, 2.0), K8('day', 7, 'idle', 'grief', { x: 0 })],
    [AT(5), F8('night', H8([[1, 6, 'cheer', 'worry'], [2, 9, 'cheer', 'worry']]).concat([[12, -2.4, -5.4, 'cheer', 'worry'], [13, 1.6, -5.6, 'cheer', 'worry']]), { cam: PULL }), 1],
    [AT(5, 3.0), (c, u, t) => { close(c, 'night', 14, 'point', 'calm', u, t, { bu: 1 + u, dark: 0.06, x: -340 }); tag5(c, 'VERY FANCY ENGLISH', u - 0.5, 1370, 300, 66, 0.04); }, 1],
    [AT(5, 5.7), (c, u, t) => { close(c, 'night', 8, 'cheer', 'smile', u, t, { bu: 1 + u, dark: 0.06, x: 340 }); bubble(c, "WHO'S THAT?", u - 0.3, 560, 240, 82, 1); bubble(c, 'The Prince of Wales?', u - 1.6, 560, 460, 66, 1); }, 1],
    [AT(6), F8('sky', null, (u) => ({ pl: [0.2, 1.8, 0, 0.85, 0], drop8: 1, guns: 1 }), (c, u) => tag5(c, '13 MORE FLIGHTS', u - 0.9, 1440, 170, 70, 0.04))],
    [AT(6, 3.0), F8('sky', null, (u) => ({ pl: [1 - u, 2.2 - u * 1.3, -1, 0.85, -0.16 - u * 0.08], smoke: 1, guns: 1, flak: 1 }))],
    [AT(7), K8('sky', 16, 'idle', 'calm', { x: -240, pl: null }, (c, u) => tag5(c, 'GOETTLER', u - 0.5, 1420, 280, 88, 0.04))],
    [AT(7, 1.7), K8('sky', 17, 'idle', 'calm', { x: 240, pl: null }, (c, u) => tag5(c, 'BLECKLEY', u - 0.3, 500, 280, 88, -0.04))],
    [AT(7, 3.4), D8('sky', [16, 'idle', 'worry', 0.82, 190], [17, 'hold', 'worry', 0.82, 190], { pl: null })],
    [AT(7, 5.2), F8('sky', null, (u) => ({ pl: [-0.6 + u * 0.4, 1.8 - u * 0.35, 0.6, 1.0, -0.05], ty: -4.6 + u * 0.9 }))],
    [AT(8), F8('sky', null, { pl: [0, 1.4, 0.6, 1.0, 0], ty: -3.2, guns: 1, flak: 1, sh: 0.05 })],
    [AT(8, 3.2), (c, u, t) => { wide(c, 'ring', u, t, { cam: [[0, 11.5, 5.4], [0, 10.4, 4.8], 9, [0, 1.6, 0]] }); for (let k = 0; k < 9; k++) { const a = (k / 9) * TAU + 0.3, q = u - 0.2 - k * 0.14; if (q > 0) spark8(c, 960 + Math.cos(a) * 690, 470 + Math.sin(a) * 330, 60 * (0.8 + 0.3 * Math.sin(t * 22 + k * 2))); } tag5(c, 'QUIET HERE', u - 2.0, 960, 470, 76, 0); }],
    [AT(9), F8('sky', null, (u) => ({ pl: [0.2 - u * 0.1, 1.6, 0.8, 1.05, Math.sin(u * 14) * 0.04], ty: -3.4, guns: 1, flak: 1, sh: 0.16, mood: 'shock', pose: 'hold' }))],
    [AT(9, 2.2), K8('sky', 16, 'hold', 'grief', { x: -160, pl: null, flak: 1 })],
    [AT(9, 4.2), F8('sky', null, (u) => ({ pl: [0.6 + u * 0.6, 2.0 - u * 1.1, -1, 0.9, -0.14 - u * 0.1], smoke: 1, ty: -4 }))],
    [AT(10), F8('fog', [[31, -1.3, 0.2, 'sad', 'grief'], [31, 1.4, 0.0, 'sad', 'grief']], { holes: 0, cam: PULL }), 1],
    [AT(10, 2.0), F8('fog', [[31, -0.2, 0.7, 'hold', 'worry']], { holes: 0, cam: NEAR }), 1],
    [AT(10, 3.7), (c, u, t) => { wide(c, 'fog', 1, t, { holes: 0 }, 0.3); soften(c, 0.2); drop(c, map8('trap')(), u, { y: 450, r: -0.05, k: 0.92 }); c.save(); c.strokeStyle = O; const q = clamp((u - 0.6) / 1.2); for (const [w, k] of [[24, O], [13, '#c2302a']]) { c.lineWidth = w; c.strokeStyle = k; c.beginPath(); c.ellipse(1000, 450, 250, 130, -0.05, -1.4, -1.4 + TAU * q); c.stroke(); } c.restore(); tag5(c, "BLECKLEY'S MAP", u - 0.3, 520, 190, 60, -0.05); }, 1],
    [AT(11), F8('guns', [[9, -1.6, 0.2, 'point', 'calm']], { fire: 1, cam: PUSH })],
    [AT(11, 2.5), (c, u, t) => { duo(c, 'sky', [16, 'idle', 'calm', 0.82, 190], [17, 'idle', 'calm', 0.82, 190], u, t, { dark: 0.04, pl: null, gap: 440 }); medal8(c, 960, 400, 1.0, u - 0.4); }],
//@@TITLE
  function title(ctx, u) { }
