//@@META{"format":"16:9","pad":[1.0,1.1,0.8,0.9,1.1,1.0,1.2,1.1,0.8,0.8,1.1,1.0],"ev":{"boom1":[6,0.1],"clunk1":[8,3.4]},"mood":[[0,"dark",2.2,0.12,0],[3,"hope",1.7,0.14,1],[6,"sad",2.4,0.13,0],[7,"hope",1.6,0.15,2],[8,"sad",2.1,0.13,0],[9,"fun",1.5,0.14,1],[10,"jig",1.7,0.13,1],[11,"hope",1.8,0.14,1],[12,"fun",1.4,0.15,2]]}
//@@CAST
@cast L8.cast.js
//@@SETS
    day: () => forestS('day'), fog: () => forestS('fog'), night: () => forestS('night'), rain: () => forestS('rain'), fire: () => forestS('fire'), green: () => forestS('green'), ring: ringS, city: () => cityS('old'), party: () => cityS('party'), trench: () => trenchS(0), trenchN: () => trenchS(1), hq: hqS, dug: dugS, guns: gunS, sky: skyS8, case: () => hallS('case'), post: () => hallS('post'), table: () => hallS('table'), steps: () => hallS('steps'), loft: () => hallS('loft'), court: () => hallS('court'),
//@@CUTS
    [0, F8('night', H8([[0, 6, 'idle', 'worry'], [1, 0, 'idle', 'worry'], [2, 9, 'idle', 'worry'], [3, 8, 'idle', 'worry'], [5, 7, 'idle', 'worry']]), { cam: HI }, (c, u) => tag5(c, '7:00 PM', u - 0.8, 420, 170, 80)), 1],
    [AT(0, 3.2), K8('night', 0, 'ear', 'worry', { x: 0 }), 1],
    [AT(1), (c, u, t) => tt5(c, u, 'night', { holes: 0 }, 'CHAPTER 10', [['FOUND', 660, 330, 'red'], ['OCTOBER 7, 1918', 770, 60]]), 1],
    [AT(2), F8('fire', (u) => march8(u, 1.1, 'run', 'worry'), { holes: 0, ex: [[0.5, 4, -5, 1.2]], tr: -1, cam: LOW })],
    [AT(2, 2.7), F8('night', (u) => inWoods(8, 12, -2.6, 'walk', 1).map((q) => (q[1] -= u * 0.9, q)), { holes: 0, cam: PULL }), 1],
    [AT(3), F8('night', (u) => H8([[1, 7, 'aim', 'worry', 1], [2, 9, 'aim', 'worry', 1]]).concat([[21, 0.2, -6 + u * 0.8, 'walk', 'calm'], [6, -1.6, -6.6 + u * 0.8, 'walk', 'calm'], [8, 2, -6.8 + u * 0.8, 'walk', 'calm']]), { cam: PUSH }), 1],
    [AT(3, 3.6), K8('night', 21, 'cheer', 'smile', { x: -220 }, (c, u) => tag5(c, 'TILLMAN', u - 0.3, 1420, 290, 88, 0.04)), 1],
    [AT(3, 7.2), F8('night', [[3, 0, 0.6, 'wave', 'smile'], [21, -1.8, -0.5, 'idle', 'smile'], [6, 1.9, -0.6, 'idle', 'smile'], [9, 3.6, -0.9, 'idle', 'smile']], { holes: 0, cam: NEAR }), 1],
    [AT(4), F8('night', [[6, -1.4, 0.4, 'drink', 'smile'], [21, 0.4, 0.2, 'hold', 'smile'], [9, 2.0, 0.4, 'drink', 'smile', { f: 1 }], [10, -3.2, 0, 'cheer', 'smile']], { holes: 0, cam: TL }), 1],
    [AT(4, 2.8), K8('night', 9, 'cheer', 'smile', { x: 0 }), 1],
    [AT(5), F8('fog', (u) => [[11, -2.6 + u * 0.5, 0.6, 'walk', 'calm'], [6, 1.8, 0.2, 'salute', 'calm', { f: 1 }]], { holes: 0, cam: PUSH })],
    [AT(5, 2.4), (c, u, t) => { close(c, 'fog', 11, 'idle', 'calm', u, t, { bu: 1 + u, dark: 0.03, x: -320 }); bubble(c, 'Where is Whittlesey?', u - 0.2, 1330, 280, 68, -1); }],
    [AT(5, 5.0), (c, u, t) => { close(c, 'fog', 11, 'point', 'smile', u, t, { bu: 1 + u, dark: 0.03, x: -320 }); bubble(c, 'By no means.', u - 0.5, 1330, 230, 72, -1); bubble(c, "I'll go to him.", u - 2.2, 1330, 430, 84, -1); }],
    [AT(6), F8('fog', US8.map(([x, z, id]) => [id, x, z, 'idle', 'grief']), { holes: 0, cam: HI }, (c, u) => big(c, '550', u - 0.2, 240, 220)), 1],
    [AT(6, 2.4), F8('fog', (u) => [[7, -2 + u * 0.35, 0.5, 'trudge', 'grief'], [10, -0.6 + u * 0.35, 0.2, 'trudge', 'grief'], [9, 1.2 + u * 0.35, 0.5, 'trudge', 'grief']], { holes: 0, cam: TL }, (c, u) => big(c, '190', u - 0.3, 240, 220)), 1],
    [AT(6, 5.4), F8('rain', null, { holes: 0, cam: PULL }, (c) => { for (let k = 0; k < 9; k++) helmet8(c, 320 + k * 160, 600 + (k % 2) * 80, 0.5); }), 1],
    [AT(7), F8('trench', [[6, -1.2, 0.4, 'idle', 'shock'], [31, 1.2, 0.2, 'idle', 'shock'], [9, 0, -1.4, 'idle', 'calm']], { cam: PULL }, (c, u) => tag5(c, 'NOVEMBER 11, 1918', u - 0.8, 960, 170, 76, 0))],
    [AT(7, 3.2), F8('party', (u) => march8(u, 0.5, 'walk', 'smile').map((q) => (q[2] *= 0.7, q)).concat([[25, -4.4, 1.2, 'cheer', 'smile'], [26, 4.6, 1.0, 'cheer', 'smile']]), { cam: LOW })],
    [AT(8), (c, u, t) => { wide(c, 'party', 1, t, {}, 0.3); soften(c, 0.05); [0, 1, 2].forEach((id, k) => { c.save(); face(c, id, 'idle', 'calm', t, -560 + k * 560, { z: 0.62, y: 330 }); c.restore(); medal8(c, 400 + k * 560, 250, 0.72, u - 0.5 - k * 0.6); }); }],
    [AT(8, 3.9), F8('steps', [[0, -2.6, 0.2, 'salute', 'grief'], [6, 2.6, 0.2, 'salute', 'grief', { f: 1 }], [9, -4.2, -1, 'salute', 'grief'], [7, 4.2, -1, 'salute', 'grief', { f: 1 }]], { cam: PUSH })],
    [AT(9), F8('table', [[29, 0, 0.2, 'cheer', 'smile'], [27, -2.6, -0.4, 'cheer', 'smile'], [24, 2.6, -0.4, 'cheer', 'smile', { f: 1 }], [23, 4.4, -0.8, 'idle', 'smile', { f: 1 }]], { cam: PUSH })],
    [AT(9, 4.1), (c, u, t) => { wide(c, 'case', 1, t, {}, 0.3); soften(c, 0.55); film8(c, u, t); }],
    [AT(9, 6.6), F8('post', [[28, 0, 0.1, 'hold', 'smile']], { cam: PUSH })],
    [AT(10), K8('green', 0, 'idle', 'calm', { x: -200 })],
    [AT(10, 3.4), F8('day', H8([[1, 0, 'idle', 'smile'], [2, 1, 'idle', 'smile'], [0, 6, 'aim', 'calm'], [3, 8, 'aim', 'calm', 1]]), { cam: HI }, (c, u) => spot8(c, 960, 330, '#3f7ab8', 'RIGHT HERE', u - 0.3))],
    [AT(10, 5.8), F8('hq', [[11, -1.2, 0.3, 'panic', 'shock'], [9, 1.6, 0.1, 'panic', 'shock'], [6, 0.2, -0.8, 'ear', 'worry']], { cam: NEAR })],
    [AT(11), F8('green', [[33, -1.4, 0.4, 'idle', 'calm'], [32, -0.2, 0.6, 'point', 'calm']], { stone: 1, cam: [[-2.4, 2.4, 7], [0.8, 2.6, 6], 7, [0.6, 3, -4]] })],
    [AT(11, 3.2), F8('green', US8.map(([x, z, id]) => [id, x, z - 0.6, 'idle', 'calm']), { stone: 1, cam: PUSH })],
    [AT(11, 6.4), K8('green', 32, 'idle', 'smile', { x: 0, y: 460 })],
    [AT(12), (c, u, t) => { wide(c, 'green', 1, t, {}, 0.3); soften(c, 0.02); [[0, -560], [3, 0]].forEach(([id, x]) => face(c, id, 'idle', 'smile', t, x, { z: 0.62, y: 330 })); c.drawImage(ART.sprite(20, 'idle', Math.floor(t * 5) % 12, 'calm', [0, 560, 640, 720], 1), 1270, 330, 520, 585); ['THE LAWYER', 'THE BARBER', 'THE PIGEON'].forEach((s, k) => tag5(c, s, u - 1.0 - k * 0.65, 400 + k * 560, 210, 60, 0)); }],
    [AT(12, 4.4), (c, u, t) => { skyBird8(c, u, t, 1); tag5(c, 'WHO IS YOUR HERO?', u - 0.2, 960, 190, 84, 0); }],
//@@TITLE
  function title(ctx, u) { }
