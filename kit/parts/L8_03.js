//@@META{"format":"16:9","pad":[0.9,1.1,0.8,1.0,0.8,0.9,0.8,0.8,0.8,0.8],"ev":{"clunk1":[3,0.6],"boom1":[3,6.6],"gun1":[5,1.8],"boom2":[5,3.4],"gun2":[6,1.2]},"mood":[[0,"sad",2.2,0.13,0],[2,"dark",2.0,0.13,1],[8,"hope",1.9,0.13,1],[9,"sad",2.1,0.13,0],[10,"fun",1.6,0.13,1]]}
//@@CAST
@cast L8.cast.js
//@@SETS
    day: () => forestS('day'), fog: () => forestS('fog'), night: () => forestS('night'), rain: () => forestS('rain'), fire: () => forestS('fire'), green: () => forestS('green'), ring: ringS, city: () => cityS('old'), party: () => cityS('party'), trench: () => trenchS(0), trenchN: () => trenchS(1), hq: hqS, dug: dugS, guns: gunS, sky: skyS8, case: () => hallS('case'), post: () => hallS('post'), table: () => hallS('table'), steps: () => hallS('steps'), loft: () => hallS('loft'), court: () => hallS('court'),
//@@CUTS
    [0, (c, u, t) => { wide(c, 'fog', 1, t, { holes: 0 }, 0.3); soften(c, 0.2); drop(c, map8('trap')(), 9, { r: 0, k: 0.9 }); arr8(c, 960, 800, 960, 230, u / 0.9, '#3f7ab8', 50); arr8(c, 480, 800, 480, 640, u / 0.9, '#8a94a0', 40); arr8(c, 1440, 800, 1440, 640, u / 0.9, '#8a94a0', 40); stampW(c, 'STOPPED', u - 1.5, 480, 420, 80); stampW(c, 'STOPPED', u - 3.0, 1440, 420, 80, '#b3261e', 0.12); }],
    [AT(0, 5.0), F8('night', [[0, 0, 0.6, 'idle', 'worry'], [6, -2, -0.6, 'aim', 'worry'], [9, 2.2, -0.7, 'aim', 'worry', { f: 1 }]], { holes: 0, cam: PULL }), 1],
    [AT(1), (c, u, t) => tt5(c, u, 'night', { holes: 0 }, 'CHAPTER 3', [['THE', 440, 150], ['TRAP', 700, 330, 'red'], ['OCTOBER 3, 1918', 790, 60]]), 1],
    [AT(2), F8('night', (u) => [[2, -2.2 + u * 0.3, 0.6, 'walk', 'worry'], [7, -3.8 + u * 0.3, -0.3, 'walk', 'worry'], [9, -5.2 + u * 0.3, -1, 'walk', 'worry'], [3, -0.6 + u * 0.3, -1.4, 'walk', 'worry'], [1, 3.2, 0.4, 'wave', 'smile', { f: 1 }]], { holes: 0, cam: TL }), 1],
    [AT(2, 4.0), K8('night', 2, 'idle', 'calm', { x: -220 }, (c, u) => tag5(c, 'HOLDERMAN', u - 0.5, 1430, 290, 88, 0.04)), 1],
    [AT(3), F8('ring', null, { g: 0.55, r: 11, h: 9 }, (c, u) => { })],
    [AT(3, 2.4), F8('fog', (u) => inWoods(9, 12, -2.6 , 'walk').map((q) => (q[1] += u * 0.4, q)), { holes: 0, cam: LOW })],
    [AT(3, 5.0), F8('ring', null, (u) => ({ g: clamp(0.5 + u * 0.2), r: 11.5, h: 8.5, a0: 0.9 }), (c, u) => tag5(c, 'SURROUNDED', u - 2.4, 960, 170, 100, 0))],
    [AT(4), (c, u, t) => { wide(c, 'ring', u + 2, t, { cam: [[0, 11.5, 5.4], [0, 10.4, 4.8], 9, [0, 1.6, 0]] }); if (u > 2.6) { dim8(c, 430, 830, 1490, 830, '300 YARDS', u - 2.6); } if (u > 4.3) dim8(c, 1610, 230, 1610, 640, '60 YARDS', u - 4.3); }],
    [AT(4, 6.8), F8('day', H8([[0, 6, 'hold', 'worry'], [1, 0, 'idle', 'worry'], [2, 1, 'idle', 'worry'], [3, 9, 'aim', 'worry', 1], [4, 7, 'aim', 'worry'], [5, 8, 'idle', 'worry']]), { cam: HI }, (c, u) => big(c, 'THE POCKET', u - 0.2, 230, 150))],
    [AT(5), F8('rain', (u) => march8(u, 0.8, 'run', 'worry'), { holes: 0, cam: TL })],
    [AT(5, 2.4), F8('rain', [[6, -3, 0.4, 'panic', 'shock'], [7, -0.8, -0.2, 'panic', 'shock'], [9, 1.6, 0.4, 'panic', 'shock'], [8, 3.6, -0.6, 'run', 'shock', { f: 1 }]], { holes: 0, tr: 1, ex: [[0.3, 2.6, -2.6, 1.4], [1.3, -2.8, -2.8, 1.4]], muz: [[-3, 1.6, -5], [0.4, 1.7, -5], [3.4, 1.6, -5]], cam: PUSH })],
    [AT(6), F8('fog', (u) => [[7, -2 - 0.1 * u, -1 - u * 1.5, 'run', 'worry']], { holes: 0, cam: PULL }), 1],
    [AT(6, 1.9), F8('fog', null, { holes: 0, tr: 'x', cam: PUSH }), 1],
    [AT(7), K8('rain', 0, 'idle', 'worry', { x: -240 }), 1],
    [AT(7, 1.9), F8('rain', H8([[0, 6, 'idle', 'worry'], [1, 7, 'idle', 'grief'], [2, 9, 'idle', 'worry'], [3, 8, 'idle', 'worry'], [4, 7, 'idle', 'grief'], [5, 6, 'idle', 'worry'], [6, 9, 'idle', 'worry']]), { cam: HI }, (c, u) => big(c, '550 LEFT', u - 0.2, 230, 170)), 1],
    [AT(8), K8('rain', 1, 'hold', 'calm', { x: -260 })],
    [AT(8, 2.3), P8('rain', order8, { r: -0.04 })],
    [AT(9), F8('rain', H8([[1, 7, 'panic', 'grief'], [2, 9, 'panic', 'grief'], [5, 6, 'panic', 'grief'], [0, 8, 'idle', 'grief']]), { cam: NEAR }), 1],
    [AT(9, 3.8), K8('rain', 7, 'panic', 'grief', { x: 0 }), 1],
    [AT(9, 5.8), K8('rain', 9, 'sad', 'grief', { x: 200 }, (c, u) => plate8(c, u)), 1],
    [AT(10), F8('day', [[4, -1.6, 0.6, 'hold', 'smile'], [18, -0.3, -0.6, 'idle', 'calm', { k: 0.6 }], [18, 0.8, -1.0, 'idle', 'calm', { k: 0.6, f: 1 }], [18, 1.8, -0.5, 'idle', 'calm', { k: 0.6 }], [18, 2.8, -1.0, 'idle', 'calm', { k: 0.6 }]], { holes: 0, cam: NEAR })],
    [AT(10, 3.0), (c, u, t) => { wide(c, 'day', 1, t, { holes: 0 }, 0.3); soften(c, 0.08); basket8(c, u, 8); }],
//@@TITLE
  function title(ctx, u) { }
