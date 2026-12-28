//@@META{"format":"16:9","pad":[0.9,1.1,0.9,0.8,1.0,0.8,0.9,1.0,0.8,0.9],"ev":{"roll":[2,0.1],"zap1":[2,1.6],"gun1":[4,2.4],"boom1":[4,5.0],"gun2":[7,3.6]},"mood":[[0,"dark",1.8,0.14,1],[4,"dark",1.6,0.15,2],[5,"sad",2.3,0.13,0],[6,"fun",1.5,0.13,1],[7,"dark",1.9,0.13,1],[9,"jig",1.9,0.13,0]]}
//@@CAST
@cast L8.cast.js
//@@SETS
    day: () => forestS('day'), fog: () => forestS('fog'), night: () => forestS('night'), rain: () => forestS('rain'), fire: () => forestS('fire'), green: () => forestS('green'), ring: ringS, city: () => cityS('old'), party: () => cityS('party'), trench: () => trenchS(0), trenchN: () => trenchS(1), hq: hqS, dug: dugS, guns: gunS, sky: skyS8, case: () => hallS('case'), post: () => hallS('post'), table: () => hallS('table'), steps: () => hallS('steps'), loft: () => hallS('loft'), court: () => hallS('court'),
//@@CUTS
    [0, F8('rain', H8([[0, 6, 'idle', 'grief'], [1, 7, 'idle', 'grief'], [2, 9, 'idle', 'grief'], [3, 8, 'idle', 'grief'], [5, 10, 'sad', 'grief']]), { cam: PULL }, (c, u) => tag5(c, 'OCTOBER 6', u - 0.6, 420, 170, 76)), 1],
    [AT(0, 3.7), F8('fog', (u) => [[15, -3 + u * 0.3, -2.2, 'walk', 'calm'], [15, -0.6 + u * 0.3, -1.6, 'walk', 'calm'], [15, 1.9 + u * 0.3, -2.4, 'walk', 'calm'], [12, 4 + u * 0.3, -2.8, 'walk', 'calm'], [13, -5 + u * 0.3, -3, 'walk', 'calm']], { holes: 0, cam: LOW })],
    [AT(0, 6.7), K8('fire', 15, 'hold', 'worry', { x: 0 })],
    [AT(1), (c, u, t) => tt5(c, u, 'fire', { holes: 0 }, 'CHAPTER 8', [['FIRE', 680, 420, 'red'], ['OCTOBER 6, 1918', 780, 60]])],
    [AT(2), F8('fire', [[15, -4.4, -1.8, 'hold', 'calm', { f: 1 }], [15, -5.0, -4, 'hold', 'calm', { f: 1 }]], { holes: 0, jets: [[-4.0, -1.6, 1, 5.4], [-4.6, -3.8, 1, 4.6]], cam: PUSH })],
    [AT(2, 2.8), F8('fire', H8([[1, 7, 'panic', 'shock'], [2, 9, 'panic', 'shock'], [3, 8, 'panic', 'shock']]), { jets: [[-6.4, -2.4, 1, 5.6]], cam: LOW })],
    [AT(3), K8('fire', 2, 'idle', 'grief', { x: -240 }, (c, u) => { [0, 1, 2, 3].forEach((k) => tag5(c, 'WOUNDED', u - 0.5 - k * 0.5, 1400, 190 + k * 130, 56, (k % 2 ? 0.04 : -0.04))); })],
    [AT(3, 3.4), (c, u, t) => { crutBg8(c, u, t); }],
    [AT(3, 6.2), F8('fire', H8([[1, 2, 'cheer', 'shock'], [2, 9, 'aim', 'worry'], [3, 8, 'aim', 'worry'], [0, 6, 'aim', 'worry']]), { tr: 'x', ex: [[0.4, 3.6, -5, 1.2]], cam: TL })],
    [AT(4), F8('fire', H8([[0, 6, 'aim', 'worry'], [1, 7, 'aim', 'worry'], [2, 9, 'aim', 'worry'], [3, 8, 'aim', 'worry'], [5, 6, 'aim', 'worry']]), { tr: 'x', muz: [[-5.2, 1.1, -0.7], [-2.4, 1.1, -0.1], [0.5, 1.1, -0.5], [3.4, 1.1, -0.9]], cam: TL })],
    [AT(4, 3.0), F8('fire', (u) => [[15, -3.4, -1.8, u > 1.2 ? 'panic' : 'hold', u > 1.2 ? 'shock' : 'worry', { f: 1 }], [15, 2.8, -2.2, 'panic', 'shock'], [12, 0.2, -3, 'run', 'shock', { f: 1 }]], (u) => ({ holes: 0, tr: 1, jets: u < 1.2 ? [[-3, -1.6, 1, 3]] : [], ex: [[1.2, -3.2, -2.4, 1.2]], cam: PUSH }))],
    [AT(4, 5.6), F8('fire', H8([[0, 6, 'aim', 'worry'], [1, 7, 'aim', 'worry'], [2, 9, 'aim', 'worry', 1], [3, 8, 'aim', 'worry', 1], [4, 7, 'aim', 'worry'], [5, 0, 'idle', 'worry'], [6, 9, 'aim', 'worry', 1]]), { tr: 'x', cam: HI }, (c, u) => tag5(c, '2 HOURS', u - 0.3, 960, 170, 90, 0))],
    [AT(4, 8.0), K8('fire', 7, 'aim', 'smile', { x: 160 })],
    [AT(5), F8('rain', H8([[0, 6, 'sad', 'grief'], [1, 10, 'sad', 'grief'], [2, 9, 'sad', 'grief'], [3, 8, 'sad', 'grief'], [5, 7, 'sad', 'grief']]), { cam: HI }), 1],
    [AT(5, 2.9), K8('rain', 8, 'drink', 'grief', { x: -200 }, (c, u) => { for (let k = 0; k < 3; k++) leaf8(c, 1360 + k * 130, 330 + (k % 2) * 170, 1.4, k * 0.8 - 0.6, u - 0.2 - k * 0.2); }), 1],
    [AT(5, 5.4), F8('rain', [[7, -1.3, 0.2, 'sad', 'grief'], [9, 1.3, 0.0, 'sad', 'grief']], { holes: 0, cam: PULL }, (c) => { helmet8(c, 960, 700, 0.7); }), 1],
    [AT(6), F8('city', [[25, 0, 0.8, 'cheer', 'shock'], [26, -2, 0, 'hold', 'worry'], [27, 2, 0.2, 'hold', 'worry', { f: 1 }], [23, 3.6, -1.2, 'walk', 'worry', { f: 1 }]], { cam: PUSH })],
    [AT(6, 3.6), P8('city', news8('LOST BATTALION', 'STILL SURROUNDED', 3), { r: -0.05 })],
    [AT(7), F8('fog', (u) => [[5, -2.6 + u * 0.3, 0.5, 'trudge', 'worry'], [7, -0.8 + u * 0.3, -0.2, 'trudge', 'worry'], [9, 1.0 + u * 0.3, 0.3, 'trudge', 'worry'], [6, 2.8 + u * 0.3, -0.5, 'trudge', 'worry'], [8, -4.2 + u * 0.3, -0.8, 'trudge', 'worry']], { holes: 0, cam: TL }, (c, u) => tag5(c, '9 MEN', u - 0.5, 1460, 170, 80, 0.03)), 1],
    [AT(7, 3.6), F8('fog', [[12, -3.4, 0.2, 'aim', 'calm', { f: 1 }], [13, 3.6, 0, 'aim', 'calm'], [5, 0, 0.3, 'panic', 'shock'], [7, -1.4, -0.4, 'panic', 'shock'], [9, 1.5, -0.4, 'panic', 'shock']], { holes: 0, cam: PUSH }), 1],
    [AT(7, 5.9), F8('rain', null, { holes: 0, cam: PULL }, (c) => { [[500, 620], [730, 690], [960, 620], [1190, 690], [1420, 620]].forEach(([x, y]) => helmet8(c, x, y, 0.62)); }), 1],
    [AT(8), K8('dug', 5, 'idle', 'worry', { x: -240 }, (c, u) => tag5(c, 'HOLLINGSHEAD', u - 0.8, 1420, 290, 74, 0.04))],
    [AT(8, 3.0), F8('dug', [[14, -1.3, 0.5, 'hold', 'calm', { f: 1 }], [5, 1.2, 0.5, 'idle', 'worry'], [12, 3.2, -0.6, 'idle', 'calm']], { cam: NEAR })],
    [AT(8, 5.6), F8('fog', (u) => [[5, 1.4 - u * 0.6, 0.6, 'walk', 'worry', { f: 1 }]], { holes: 0, cam: PUSH }, (c, u, t) => { flag8(c, 1300 - u * 95, 300, t); })],
    [AT(9), P8('dug', letter8, { r: -0.03 })],
    [AT(9, 4.0), F8('dug', [[14, 0, 0.6, 'hold', 'calm']], { cam: NEAR })],
    [AT(10), K8('dug', 14, 'idle', 'worry', { x: -200 })],
    [AT(10, 2.8), (c, u, t) => { wide(c, 'fog', 1, t, { holes: 0 }, 0.3); soften(c, 0.06); flag8(c, 820, 170, t, 2.6); }],
//@@TITLE
  function title(ctx, u) { }
