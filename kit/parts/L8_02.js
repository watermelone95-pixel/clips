//@@META{"format":"16:9","pad":[0.9,1.1,0.8,0.8,0.8,1.0,0.8,0.8,0.8,0.8,0.9],"ev":{"gun1":[2,1.6],"boom1":[6,3.4],"gun2":[7,0.4],"boom2":[7,2.4],"boom3":[9,0.6]},"mood":[[0,"dark",2.0,0.13,0],[4,"jig",1.8,0.13,1],[6,"dark",1.7,0.14,1],[9,"hope",1.6,0.14,2],[11,"sad",2.2,0.13,0]]}
//@@CAST
@cast L8.cast.js
//@@SETS
    day: () => forestS('day'), fog: () => forestS('fog'), night: () => forestS('night'), rain: () => forestS('rain'), fire: () => forestS('fire'), green: () => forestS('green'), ring: ringS, city: () => cityS('old'), party: () => cityS('party'), trench: () => trenchS(0), trenchN: () => trenchS(1), hq: hqS, dug: dugS, guns: gunS, sky: skyS8, case: () => hallS('case'), post: () => hallS('post'), table: () => hallS('table'), steps: () => hallS('steps'), loft: () => hallS('loft'), court: () => hallS('court'),
//@@CUTS
    [0, F8('fog', null, { holes: 0, wire: 1, cam: [[-5, 1.6, 6.6], [2.4, 2, 5.4], 6, [0, 3, -5]] }), 1],
    [AT(0, 3.0), F8('fog', inWoods(6, 12, -3, 'idle'), { holes: 0, wire: 1, cam: PUSH }), 1],
    [AT(1), (c, u, t) => tt5(c, u, 'fog', { holes: 0 }, 'CHAPTER 2', [['INTO THE', 480, 220], ['FOREST', 700, 260, 'red'], ['OCTOBER 2, 1918', 780, 60]])],
    [AT(2), F8('fog', [[6, 1.6, -3.6, 'reach', 'worry']], { wire: 1, holes: 0, cam: [[-2, 1.2, 1.2], [1.4, 1.4, 0.6], 4, [0.4, 2.2, -6]] })],
    [AT(2, 1.6), F8('day', inWoods(5, 12, -3.2, 'aim', 1), { holes: 0, muz: [[-5, 1.6, -3], [-2.4, 1.6, -3], [0.6, 1.7, -3.4], [3.2, 1.6, -3.2]], tr: 1, cam: TR })],
    [AT(2, 3.9), D8('fog', [9, 'idle', 'worry', 0.8, 200], [6, 'idle', 'shock', 0.8, 200], { dark: 0.02 }, (c, u) => { const a = clamp((u - 1) / 2) * 0.72; c.fillStyle = `rgba(214,212,200,${a})`; c.fillRect(0, 0, W, H); })],
    [AT(3), K8('hq', 11, 'ear', 'worry', { x: -220 })],
    [AT(3, 3.4), F8('day', (u) => [[7, -4.6 + u * 2.6, 0.6, 'run', 'worry']], { holes: 0, tr: 'x', cam: LOW }, (c, u) => tag5(c, '1. A RUNNER', u - 0.2, 480, 180, 76))],
    [AT(3, 5.5), F8('loft', [[4, -1.0, 0.3, 'hold', 'smile'], [18, 1.0, 0.4, 'idle', 'calm', { k: 0.62, y: 0.0 }]], { cam: NEAR }, (c, u) => tag5(c, '2. A PIGEON', u - 0.2, 1440, 180, 76, 0.03))],
    [AT(4), K8('trench', 0, 'hold', 'worry', { x: -260 }, (c, u) => { if (u > 1) push(c, u, () => { tag5(c, 'ATTACK', u - 1.6, 1400, 300, 130, 0.04); }); })],
    [AT(4, 3.4), (c, u, t) => { wide(c, 'fog', 1, t, { holes: 0 }, 0.3); soften(c, 0.2); drop(c, map8('trap')(), 9, { r: 0, k: 0.9 }); arr8(c, 960, 800, 960, 260, u / 1.2, '#3f7ab8', 50); arr8(c, 480, 800, 480, 620, (u - 1.0) / 0.8, '#8a94a0', 40); arr8(c, 1440, 800, 1440, 620, (u - 1.4) / 0.8, '#8a94a0', 40); stampW(c, 'DO NOT WAIT', u - 2.1, 960, 480, 100); }],
    [AT(5), D8('fog', [0, 'idle', 'worry', 0.82, 190], [1, 'idle', 'worry', 0.82, 190])],
    [AT(5, 2.8), F8('ring', null, { g: 1, r: 13, h: 10 })],
    [AT(6), F8('fog', US8.map(([x, z, id]) => [id, x, z, 'hold', 'worry']), { holes: 0, cam: HI }, (c, u) => tag5(c, '6:30 AM', u - 0.5, 420, 170, 90)), 1],
    [AT(6, 3.5), F8('fog', US8.map(([x, z, id]) => [id, x, z, 'idle', 'worry']), { holes: 0, ex: [[0.05, -5, -6, 0.6], [0.4, 5, -6, 0.6]], cam: LOW }, (c, u) => { for (const [x, d] of [[620, 0], [1320, 0.35]]) { const q = u - d; if (q > 0 && q < 2.4) { const y = 560 - q * 330; c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(x, y, 0, x, y, 190); g.addColorStop(0, 'rgba(255,240,190,1)'); g.addColorStop(0.2, 'rgba(255,120,60,.8)'); g.addColorStop(1, 'rgba(255,60,20,0)'); c.fillStyle = g; c.fillRect(x - 200, y - 200, 400, 400); c.restore(); } } }), 1],
    [AT(6, 5.6), F8('fog', (u) => [[0, -1.6 + u * 0.4, 1.6, 'walk', 'calm'], [1, -3.4 + u * 0.35, -0.2, 'walk', 'worry'], [7, -5 + u * 0.35, -1, 'walk', 'worry'], [9, 1.4 + u * 0.35, -1.6, 'walk', 'worry'], [6, 3.4 + u * 0.35, -1.0, 'walk', 'worry'], [8, 0.2 + u * 0.35, -3, 'walk', 'worry']], { holes: 0, cam: TL })],
    [AT(6, 8.0), K8('fog', 0, 'hold', 'calm', { x: -220 }, (c, u) => cut8(c, u))],
    [AT(7), F8('fog', [lie(6, -1.8, 0.6, 'shock'), lie(7, 0.9, 0.0, 'shock'), lie(9, 3.0, 0.7, 'shock')], { holes: 0, tr: 1, ex: [[1.6, -4, -3, 1], [2.6, 4, -3, 1]], cam: LOW })],
    [AT(7, 2.6), K8('fog', 8, 'panic', 'shock', { x: 0 })],
    [AT(8), K8('day', 0, 'hold', 'calm', { x: -260 }, (c, u) => tag5(c, 'HILL 198', u - 2.0, 1430, 300, 100, 0.04))],
    [AT(8, 3.4), F8('day', null, { holes: 0, wire: 1, cam: [[-1, 1.8, 7], [1, 3.4, 4.6], 4, [0, 5.4, -14]] })],
    [AT(9), F8('day', (u) => march8(u, 1.0, 'run', 'smile'), { holes: 0, ex: [[0.4, 5.2, -5.6, 1]], cam: LOW })],
    [AT(9, 2.0), F8('day', [[34, -0.9, 0.3, 'panic', 'worry'], [35, 0.8, -0.1, 'panic', 'worry'], [34, 2.4, -0.7, 'panic', 'worry'], [7, -3, 0.5, 'aim', 'calm', { f: 1 }], [9, 4.4, 0.2, 'aim', 'calm']], { holes: 0, cam: NEAR }, (c, u) => tag5(c, '30 PRISONERS', u - 0.3, 960, 150, 76, 0))],
    [AT(9, 4.0), F8('day', H8([[0, 6, 'cheer', 'smile'], [1, 7, 'hold', 'smile'], [2, 9, 'hold', 'smile'], [3, 8, 'cheer', 'smile'], [5, 6, 'hold', 'calm']]), { cam: HI })],
    [AT(10), D8('day', [0, 'idle', 'smile', 0.82, 190], [1, 'cheer', 'smile', 0.82, 190])],
    [AT(10, 2.6), F8('day', H8([[0, 6, 'cheer', 'smile'], [1, 7, 'cheer', 'smile'], [2, 9, 'cheer', 'smile'], [3, 8, 'cheer', 'smile'], [4, 7, 'cheer', 'smile'], [5, 6, 'cheer', 'smile'], [6, 9, 'cheer', 'smile']]), { cam: PULL })],
    [AT(11), K8('fog', 0, 'idle', 'worry', { x: 0 }), 1],
    [AT(11, 1.9), F8('ring', null, { g: 0, r: 10, h: 14 }), 1],
//@@TITLE
  function title(ctx, u) { }
