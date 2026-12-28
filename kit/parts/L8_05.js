//@@META{"format":"16:9","pad":[0.9,1.1,0.9,0.8,1.1,0.8,0.8,0.8,1.0,0.8,1.1],"ev":{"boom1":[2,0.4],"boom2":[2,2.6],"boom3":[4,0.6],"boom4":[4,2.4],"boom5":[5,0.2],"boom6":[5,2.6],"boom7":[7,1.0],"boom8":[9,1.0]},"mood":[[0,"fun",1.4,0.14,2],[2,"dark",1.9,0.14,1],[8,"sad",2.3,0.13,0],[9,"dark",1.8,0.13,1],[11,"sad",2.0,0.13,1]]}
//@@CAST
@cast L8.cast.js
//@@SETS
    day: () => forestS('day'), fog: () => forestS('fog'), night: () => forestS('night'), rain: () => forestS('rain'), fire: () => forestS('fire'), green: () => forestS('green'), ring: ringS, city: () => cityS('old'), party: () => cityS('party'), trench: () => trenchS(0), trenchN: () => trenchS(1), hq: hqS, dug: dugS, guns: gunS, sky: skyS8, case: () => hallS('case'), post: () => hallS('post'), table: () => hallS('table'), steps: () => hallS('steps'), loft: () => hallS('loft'), court: () => hallS('court'),
//@@CUTS
    [0, F8('day', H8([[0, 6, 'cheer', 'smile'], [1, 0, 'idle', 'smile'], [2, 9, 'cheer', 'smile'], [3, 8, 'cheer', 'smile'], [5, 7, 'cheer', 'smile']]), (u) => ({ plane: [-7 + u * 3.6, 5.4, -4.5], pr: 0.15, cam: [[0, 2.0, 7], [0, 2.0, 6.4], 5, [0, 4.6, -4]] }))],
    [AT(0, 2.3), (c, u, t) => { close(c, 'day', 6, 'cheer', 'smile', u, t, { bu: 1 + u, dark: 0.02, x: -300 }); bubble(c, "IT'S OURS!", u - 0.1, 1370, 330, 110, -1); }],
    [AT(0, 3.9), F8('sky', null, { pl: [0, 1.6, 0, 0.95, 0], mood: 'smile', pose: 'wave' })],
    [AT(1), (c, u, t) => tt5(c, u, 'day', {}, 'CHAPTER 5', [['THE WORST', 460, 200], ['MISTAKE', 690, 270, 'red'], ['OCTOBER 4, 1918', 780, 60]])],
    [AT(2), F8('guns', [[9, -1.6, 0.2, 'point', 'calm'], [6, -5.0, 0.7, 'panic', 'calm']], { fire: 1, cam: [[-1.4, 2.3, 7.4], [1, 2.5, 6.6], 6, [0.6, 3, -4]] })],
    [AT(2, 3.6), K8('guns', 9, 'cheer', 'smile', { x: 0 })],
    [AT(3), F8('hq', [[11, -1.6, 0.2, 'point', 'calm'], [6, 2.2, 0, 'idle', 'calm', { f: 1 }]], { cam: PUSH })],
    [AT(3, 2.8), (c, u, t) => { wide(c, 'hq', 1, t, {}, 0.3); soften(c, 0.2); drop(c, map8('trap')(), u, { y: 450, r: 0, k: 0.92 }); if (u > 0.6) { spot8(c, 620, 330, '#c2302a', 'WHERE THEY AIMED', u - 0.6); spot8(c, 1240, 560, '#3f7ab8', 'WHERE THE MEN WERE', u - 1.5); } }],
    [AT(4), F8('day', H8([[0, 6, 'idle', 'worry'], [1, 7, 'idle', 'worry'], [2, 9, 'idle', 'shock'], [3, 8, 'idle', 'worry']]), { ex: [[0.4, -5, -8, 1.6], [1.5, 3, -6, 1.6]], cam: PULL })],
    [AT(4, 2.2), F8('ring', null, { ex: [[0.1, -2, 0, 0.9], [0.6, 1.8, 0.5, 0.9], [1.1, 0.2, -0.6, 1]], r: 9.4, h: 7 })],
    [AT(5), F8('fire', H8([[0, 6, 'panic', 'shock'], [1, 7, 'panic', 'shock'], [2, 9, 'panic', 'shock'], [3, 8, 'panic', 'shock']]), { ex: [[0.1, -2.8, -2.2, 1.7], [0.9, 2.8, -2, 1.7], [1.8, 0, -4.6, 1.8]], cam: LOW })],
    [AT(5, 2.7), F8('fire', [lie(6, -1.6, 0.6, 'shock'), lie(7, 1.0, 0.1, 'shock'), lie(9, 3.0, 0.7, 'grief')], { holes: 0, ex: [[0.4, -3.6, -3, 1.5], [1.4, 2.2, -3.2, 1.7]], cam: TR })],
    [AT(5, 5.4), K8('fire', 7, 'panic', 'shock', { x: 0 })],
    [AT(6), (c, u, t) => { close(c, 'fire', 1, 'cheer', 'shock', u, t, { bu: 1 + u, dark: 0.06, x: -320 }); bubble(c, 'TAKE IT EASY!', u - 1.4, 1360, 260, 92, -1); bubble(c, "This won't last long!", u - 2.4, 1330, 480, 66, -1); }],
    [AT(7), F8('fire', H8([[0, 6, 'panic', 'grief'], [1, 7, 'panic', 'shock'], [2, 9, 'panic', 'shock'], [3, 8, 'aim', 'shock', 1]]), { ex: [[0.3, 3.6, -3, 1.5], [1.2, -3.4, -3.4, 1.5], [2.0, 0.6, -5, 1.4]], tr: 1, cam: HI })],
    [AT(7, 3.4), F8('rain', null, { holes: 0, cam: PUSH }, (c, u) => { [[560, 610], [960, 660], [1360, 610]].forEach(([x, y], k) => helmet8(c, x, y, 0.8)); }), 1],
    [AT(8), K8('rain', 9, 'idle', 'grief', { x: -200 }), 1],
    [AT(8, 3.3), D8('fire', [6, 'panic', 'shock', 0.8, 200], [8, 'panic', 'shock', 0.8, 200], { gap: 420 })],
    [AT(8, 6.0), F8('guns', [[9, -1.6, 0.2, 'idle', 'calm']], { fire: 1, cam: TL })],
    [AT(9), F8('fire', H8([[1, 0, 'hold', 'worry'], [2, 1, 'panic', 'shock']]), { ex: [[0.8, 4.4, -4, 1.4], [2.2, -4.4, -4, 1.4]], cam: NEAR })],
    [AT(9, 2.9), P8('fire', note8, { r: -0.04 })],
    [AT(10), P8('fire', note8, { r: -0.02, k: 1.12, y: 420, dark: 0.3 }, (c, u) => { c.save(); c.strokeStyle = '#ffd25a'; c.lineWidth = 0; c.restore(); })],
    [AT(10, 3.0), K8('fire', 0, 'hold', 'grief', { x: 0 })],
    [AT(11), F8('fire', H8([[1, 0, 'idle', 'worry'], [2, 4, 'hold', 'worry']]), { ex: [[0.6, -4.6, -4, 1.5], [2.4, 4.6, -4.4, 1.5]], cam: PUSH })],
    [AT(11, 3.6), (c, u, t) => { wide(c, 'fire', 1, t, { holes: 0 }, 0.3); soften(c, 0.08); basket8(c, u + 1.4, 2, 1.7); }],
//@@TITLE
  function title(ctx, u) { }
