//@@META{"format":"16:9","title":0,"pad":[0.7,0.7,1.0],"ev":{"boom1":[0,0.3],"gun1":[0,4.2],"boom2":[1,2.6],"boom3":[1,4.0]},"mood":[[0,"dark",1.8,0.14,1],[2,"sad",2.0,0.13,0],[3,"hope",1.7,0.14,2]]}
//@@CAST
@cast L8.cast.js
//@@SETS
    day: () => forestS('day'), fog: () => forestS('fog'), night: () => forestS('night'), rain: () => forestS('rain'), fire: () => forestS('fire'), green: () => forestS('green'), ring: ringS, city: () => cityS('old'), party: () => cityS('party'), trench: () => trenchS(0), trenchN: () => trenchS(1), hq: hqS, dug: dugS, guns: gunS, sky: skyS8, case: () => hallS('case'), post: () => hallS('post'), table: () => hallS('table'), steps: () => hallS('steps'), loft: () => hallS('loft'), court: () => hallS('court'),
//@@CUTS
    [0, F8('day', FIGHT, { ex: [[0.3, -3.2, -1.8, 1.2], [1.3, 3.6, -2.6, 1.2], [2.2, 0.6, -4.4, 1.4]], tr: 'x', cam: LOW })],
    [AT(0, 3.2), F8('ring', null, { r: 11, h: 7.5 }, (c, u) => tag5(c, '550 MEN', u - 0.4, 960, 170, 90, 0))],
    [AT(0, 6.0), F8('fog', inWoods(8, 12, -3.4, 'aim', 1), { holes: 0, tr: 1, muz: [[-4, 1.6, -3], [-1, 1.7, -4], [2, 1.6, -3.4], [4.6, 1.6, -3.6]], cam: TR })],
    [AT(1), K8('rain', 9, 'idle', 'grief', { x: -260 }), 1],
    [AT(1, 2.4), F8('day', H8([[0, 6, 'panic', 'shock'], [1, 7, 'panic', 'shock'], [2, 9, 'panic', 'shock'], [3, 8, 'panic', 'shock']]), { ex: [[0.2, -2.8, -2, 1.5], [1.6, 2.8, -2.2, 1.6], [0.9, 0.2, -5, 1.3]], cam: PUSH })],
    [AT(2), K8('day', 19, 'sit', 'calm', { y: 500, dark: 0.02, z: 0.86 })],
    [AT(3), F8('fog', US8.slice(0, 7).map(([x, z, id], k) => [k === 2 ? 0 : id, x, z, k === 2 ? 'idle' : 'hold', 'worry']), { holes: 0, cam: PUSH }, (c, u) => push(c, u, () => { metal(c, 'THE LOST', 230, 150, u); metal(c, 'BATTALION', 400, 190, u, 'red'); }))],
    [AT(3, 3.4), K8('fog', 0, 'idle', 'calm', { x: 0, dark: 0.02 })],
//@@TITLE
  function title(ctx, u) { }
