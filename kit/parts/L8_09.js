//@@META{"format":"16:9","pad":[1.0,1.1,1.0,0.9,1.0,0.8,1.2,0.8,1.0,0.8,1.1],"ev":{"clunk1":[5,6.2],"gun1":[8,0.6]},"mood":[[0,"sad",2.2,0.13,0],[2,"fun",1.5,0.14,2],[5,"jig",1.9,0.13,0],[7,"fun",1.6,0.13,1],[8,"dark",2.0,0.13,1],[11,"hope",1.7,0.14,1]]}
//@@CAST
@cast L8.cast.js
//@@SETS
    day: () => forestS('day'), fog: () => forestS('fog'), night: () => forestS('night'), rain: () => forestS('rain'), fire: () => forestS('fire'), green: () => forestS('green'), ring: ringS, city: () => cityS('old'), party: () => cityS('party'), trench: () => trenchS(0), trenchN: () => trenchS(1), hq: hqS, dug: dugS, guns: gunS, sky: skyS8, case: () => hallS('case'), post: () => hallS('post'), table: () => hallS('table'), steps: () => hallS('steps'), loft: () => hallS('loft'), court: () => hallS('court'),
//@@CUTS
    [0, F8('day', H8([[1, 0, 'hold', 'worry'], [2, 1, 'idle', 'worry']]).concat([[5, 2.9, 0.3, 'idle', 'grief', { f: 1 }]]), { cam: PUSH })],
    [AT(0, 2.6), F8('rain', H8([[0, 6, 'sad', 'grief'], [1, 10, 'sad', 'grief'], [2, 9, 'sad', 'grief'], [3, 8, 'sad', 'grief'], [5, 7, 'sad', 'grief']]), { cam: HI }), 1],
    [AT(0, 4.6), K8('day', 0, 'idle', 'worry', { x: 0 })],
    [AT(1), (c, u, t) => tt5(c, u, 'day', {}, 'CHAPTER 9', [['THE', 440, 150], ['ANSWER', 690, 270, 'red'], ['OCTOBER 7, 1918', 780, 60]])],
    [AT(2), K8('day', 1, 'hold', 'calm', { x: -260 })],
    [AT(2, 1.5), (c, u, t) => { close(c, 'day', 1, 'idle', 'smile', u, t, { bu: 1 + u, dark: 0.04, x: -340 }); bubble(c, "They're begging us", u - 0.1, 1330, 230, 70, -1); bubble(c, 'to quit!', u - 0.6, 1330, 420, 70, -1); }],
    [AT(2, 3.7), D8('day', [0, 'idle', 'smile', 0.82, 190], [1, 'cheer', 'smile', 0.82, 190])],
    [AT(3), P8('city', news8('"GO TO HELL!"', 'SAYS WHITTLESEY', 4), { r: 0.04 })],
    [AT(3, 3.6), F8('city', [[25, 0, 0.8, 'cheer', 'smile'], [27, -2, 0.2, 'cheer', 'smile'], [26, 2, 0.1, 'cheer', 'smile']], { cam: LOW })],
    [AT(3, 5.3), (c, u, t) => { P8('city', news8('"GO TO HELL!"', 'SAYS WHITTLESEY', 4), { r: 0.04 })(c, u + 1, t); stampW(c, 'NOT IN HIS REPORT', u - 0.3, 960, 640, 105, '#b3261e', -0.06); }],
    [AT(4), F8('hq', [[0, 0.2, -0.6, 'hold', 'calm']], { cam: PUSH })],
    [AT(4, 2.6), P8('hq', report8, { r: -0.03 })],
    [AT(4, 6.0), K8('court', 0, 'idle', 'smile', { x: 0 })],
    [AT(5), F8('day', [[0, 2.8, -0.4, 'point', 'calm', { f: 1 }]], { sheet: 1, sz: 0.2, holes: 0, cam: HI })],
    [AT(5, 3.4), F8('day', H8([[4, 7, 'idle', 'worry'], [6, 9, 'idle', 'worry']]), { sheet: 1, sz: -1.95, cam: [[0, 9, 3.4], [0, 7.6, 3], 5, [0, 1.6, -0.6]] })],
    [AT(5, 5.6), F8('day', (u) => [[6, -2.3 + 3 * (1 - clamp(u / 2.6)), -0.5, 'trudge', 'worry']], (u) => ({ sheet: 1 - clamp(u / 2.6), sz: 0.3, holes: 0, cam: [[0, 3.0, 5.6], [-0.4, 2.8, 5.0], 5, [-0.2, 2.2, -2]] }))],
    [AT(5, 8.2), (c, u, t) => { wide(c, 'day', 1, t, { holes: 0 }, 0.3); soften(c, 0.1); flag8(c, 820, 150, t, 2.5); if (u > 0.7) { const q = clamp((u - 0.7) / 0.25); c.save(); c.lineCap = 'round'; for (const [w, k] of [[70, O], [46, '#c2302a']]) { c.strokeStyle = k; c.lineWidth = w; c.beginPath(); c.moveTo(640, 180); c.lineTo(lerp(640, 1320, q), lerp(180, 780, q)); c.stroke(); } c.restore(); } }],
    [AT(6), F8('dug', [[14, 0, 0.5, 'ear', 'worry'], [12, -2.2, -0.4, 'idle', 'calm'], [13, 2.3, -0.5, 'idle', 'calm']], { cam: PUSH })],
    [AT(6, 2.2), K8('dug', 14, 'idle', 'worry', { x: 0 })],
    [AT(7), F8('city', [[22, 0, 0.9, 'wave', 'smile']], { cam: NEAR }, (c, u) => tag5(c, 'REMEMBER HIM?', u - 0.3, 1450, 200, 74, 0.04))],
    [AT(7, 2.6), K8('trench', 3, 'idle', 'worry', { x: 200 })],
    [AT(8), F8('fog', (u) => [[7, -2 + u * 1.6, 0.2, 'run', 'worry']], { holes: 0, tr: 'x', cam: LOW }), 1],
    [AT(8, 3.4), D8('rain', [0, 'idle', 'worry', 0.82, 190], [3, 'salute', 'calm', 0.82, 190]), 1],
    [AT(9), F8('fog', (u) => [lie(3, -2.2 + u * 0.5, 0.4, 'worry', 1, 0.42, 'reach')], { holes: 0, cam: LOW }), 1],
    [AT(9, 2.7), F8('fog', (u) => [lie(3, 0, 0.5, 'calm', 0, 0.42, 'idle'), [12, 3.6 - u * 0.7, -0.5, 'walk', 'calm', { f: 1 }], [13, 5.2 - u * 0.7, -1.2, 'walk', 'calm', { f: 1 }]], { holes: 0, cam: PUSH }), 1],
    [AT(10), (c, u, t) => { wide(c, 'fog', 1, t, { holes: 0, cam: [[0, 1.2, 3], [0, 1.2, 3], 4, [0, 1.6, -4]] }, 0.3); soften(c, 0.1); boot8(c, u); }, 1],
    [AT(10, 2.2), K8('fog', 3, 'idle', 'shock', { x: 0 }), 1],
    [AT(11), F8('night', (u) => [lie(3, -1.8 + u * 0.45, 0.4, 'worry', 1, 0.42, 'reach')], { holes: 0, wire: 1, cam: LOW }), 1],
    [AT(11, 2.6), F8('trenchN', [[3, 0, 0.6, 'idle', 'grief']], { cam: PULL }), 1],
    [AT(11, 5.6), (c, u, t) => { close(c, 'trenchN', 3, 'ear', 'shock', u, t, { bu: 1 + u, dark: 0.04, x: -260 }); tag5(c, 'ENGLISH!', u - 2.0, 1400, 300, 100, 0.04); }, 1],
//@@TITLE
  function title(ctx, u) { }
