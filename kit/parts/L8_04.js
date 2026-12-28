//@@META{"format":"16:9","pad":[0.9,1.1,0.8,1.0,1.3,0.8,0.8,1.0,0.8,1.0,0.8],"ev":{"boom1":[0,2.6],"gun1":[0,4.6],"gun2":[2,0.5],"boom2":[2,3.0],"gun3":[7,1.0]},"mood":[[0,"dark",1.7,0.15,1],[3,"sad",2.3,0.13,0],[8,"hope",2.0,0.13,0],[11,"jig",1.6,0.14,1]]}
//@@CAST
@cast L8.cast.js
//@@SETS
    day: () => forestS('day'), fog: () => forestS('fog'), night: () => forestS('night'), rain: () => forestS('rain'), fire: () => forestS('fire'), green: () => forestS('green'), ring: ringS, city: () => cityS('old'), party: () => cityS('party'), trench: () => trenchS(0), trenchN: () => trenchS(1), hq: hqS, dug: dugS, guns: gunS, sky: skyS8, case: () => hallS('case'), post: () => hallS('post'), table: () => hallS('table'), steps: () => hallS('steps'), loft: () => hallS('loft'), court: () => hallS('court'),
//@@CUTS
    [0, F8('day', H8([[0, 6, 'idle', 'worry'], [1, 7, 'idle', 'worry'], [2, 9, 'idle', 'worry', 1], [3, 8, 'idle', 'worry', 1]]), { cam: PULL }, (c, u) => tag5(c, 'OCTOBER 3', u - 0.3, 420, 170, 76))],
    [AT(0, 2.3), F8('day', H8([[0, 6, 'panic', 'shock'], [1, 7, 'aim', 'worry'], [2, 9, 'aim', 'worry', 1], [3, 8, 'panic', 'shock']]), { ex: [[0.3, -3, -2.4, 1.3], [1.2, 2.7, -2.2, 1.3]], cam: LOW })],
    [AT(0, 4.5), F8('day', inWoods(9, 12, -2.4, 'aim', 1), { holes: 0, tr: 1, muz: [[-5.4, 1.7, -2.2], [-3, 1.6, -2.4], [-0.6, 1.7, -2.6], [2, 1.6, -2.2], [4.4, 1.7, -2.4]], cam: TR })],
    [AT(1), (c, u, t) => tt5(c, u, 'day', {}, 'CHAPTER 4', [['THE', 440, 150], ['POCKET', 690, 270, 'red'], ['NO FALLING BACK', 780, 60]])],
    [AT(2), F8('day', (u) => inWoods(9, 12, -4.6, 'run').map((q, k) => (q[2] += u * 1.3, q)), { holes: 0, ex: [[0.7, 3.8, -5, 1.1]], cam: PUSH })],
    [AT(2, 2.1), F8('day', FIGHT, { tr: 'x', ex: [[0.6, -2.6, -4.8, 1.3], [1.4, 2.6, -5, 1.2]], muz: [[-5.2, 1.1, -0.7], [-2.4, 1.1, -0.1], [2.3, 1.1, -0.5], [5.2, 1.1, -0.9]], cam: TL })],
    [AT(2, 4.4), K8('day', 6, 'aim', 'worry', { x: 160 })],
    [AT(3), F8('night', H8([[0, 6, 'idle', 'grief'], [1, 9, 'idle', 'worry'], [2, 7, 'idle', 'worry'], [3, 8, 'idle', 'grief'], [5, 6, 'idle', 'worry']]), { cam: PULL }), 1],
    [AT(3, 3.6), K8('night', 9, 'ear', 'grief', { x: -200 }), 1],
    [AT(4), F8('night', [lie(10, 0.6, 0.5, 'grief'), [1, -1.6, 0.0, 'reach', 'worry']], { holes: 0, cam: NEAR }), 1],
    [AT(4, 3.0), K8('night', 10, 'sad', 'grief', { x: -220 }), 1],
    [AT(4, 5.6), K8('night', 1, 'idle', 'grief', { x: 220 }), 1],
    [AT(4, 8.2), F8('night', [[1, -1.4, 0.4, 'sad', 'grief'], [7, 1.4, 0.2, 'sad', 'grief']], { holes: 0, cam: [[0, 2.0, 4.6], [0, 3.4, 7.6], 5, [0, 3.4, -4]] }), 1],
    [AT(5), D8('rain', [10, 'idle', 'grief', 0.82, 190], [9, 'hold', 'worry', 0.82, 190]), 1],
    [AT(6), K8('day', 7, 'panic', 'grief', { x: 0 })],
    [AT(6, 2.0), F8('fog', null, { holes: 0, water: 1, cam: [[-2.4, 1.3, 5.6], [1.4, 1.6, 5], 5, [0, 2.4, -4]] }, (c, u) => tag5(c, 'WATER', u - 0.3, 960, 190, 90, 0))],
    [AT(6, 4.0), F8('fog', inWoods(5, 12, -2.0, 'aim', 1), { holes: 0, water: 1, muz: [[-5.4, 1.6, -1.6], [-2.6, 1.6, -1.8], [0.2, 1.6, -2]], tr: 1, cam: TR })],
    [AT(7), F8('night', (u) => [lie(7, -1.9 + u * 0.5, 0.35, 'worry', 1, 0.4, 'reach'), lie(9, 1.5 + u * 0.5, -0.5, 'worry', 1, 0.4, 'reach')], { holes: 0, water: 1, tr: 1, cam: LOW }), 1],
    [AT(7, 3.2), F8('night', [[7, -1.0, 0, 'drink', 'smile'], [6, 0.8, -0.3, 'drink', 'smile', { f: 1 }]], { holes: 0, cam: NEAR }), 1],
    [AT(7, 4.9), F8('night', null, { holes: 0, water: 1, cam: PUSH }, (c, u) => { helmet8(c, 960, 640, 1.1); }), 1],
    [AT(8), F8('night', (u) => [[1, -3 + u * 0.9, 0.7, 'crouch8', 'worry']].map((q) => [1, q[1], q[2], 'trudge', 'worry', { y: -0.5 }]).concat(H8([[1, 7, 'idle', 'worry'], [2, 9, 'idle', 'worry'], [5, 6, 'idle', 'worry'], [3, 8, 'idle', 'worry']])), { cam: HI }), 1],
    [AT(8, 3.6), D8('night', [1, 'idle', 'smile', 0.82, 190], [9, 'idle', 'worry', 0.82, 190]), 1],
    [AT(8, 6.0), (c, u, t) => { close(c, 'night', 1, 'idle', 'smile', u, t, { bu: 1 + u, dark: 0.08, x: -340 }); bubble(c, 'Everything is', u - 0.05, 1330, 230, 72, -1); bubble(c, 'practically okay.', u - 0.5, 1330, 420, 72, -1); }, 1],
    [AT(9), F8('fire', H8([[0, 6, 'panic', 'grief'], [1, 7, 'panic', 'shock'], [2, 9, 'idle', 'grief'], [3, 8, 'panic', 'shock']]), { ex: [[0.4, -4, -5, 1.2], [1.5, 4, -5, 1.3]], rain: 1, cam: PULL })],
    [AT(9, 2.4), K8('night', 9, 'idle', 'smile', { x: 0 }), 1],
    [AT(10), (c, u, t) => { wide(c, 'fog', 1, t, { holes: 0 }, 0.3); soften(c, 0.08); basket8(c, u + 1.4, 3, 1.9); }],
    [AT(10, 3.4), K8('fog', 0, 'idle', 'worry', { x: -200 })],
    [AT(11), F8('day', H8([[0, 6, 'idle', 'worry'], [1, 0, 'idle', 'shock'], [2, 9, 'point', 'shock'], [3, 8, 'idle', 'shock'], [5, 7, 'point', 'shock']]), { cam: [[0, 2.8, 6.4], [0, 1.6, 5.2], 5, [0, 5.0, -5]] })],
    [AT(11, 2.6), K8('day', 0, 'ear', 'shock', { x: 0 })],
//@@TITLE
  function title(ctx, u) { }
