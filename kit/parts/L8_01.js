//@@META{"format":"16:9","pad":[0.9,1.1,0.8,0.8,0.8,0.8,1.0,0.8,0.8,0.9],"ev":{"boom1":[2,1.0],"boom2":[2,4.2],"boom3":[9,0.4]},"mood":[[0,"sad",2.2,0.13,0],[3,"fun",1.5,0.14,2],[5,"jig",1.7,0.13,1],[7,"fun",1.6,0.13,1],[9,"dark",1.8,0.14,1]]}
//@@CAST
@cast L8.cast.js
//@@SETS
    day: () => forestS('day'), fog: () => forestS('fog'), night: () => forestS('night'), rain: () => forestS('rain'), fire: () => forestS('fire'), green: () => forestS('green'), ring: ringS, city: () => cityS('old'), party: () => cityS('party'), trench: () => trenchS(0), trenchN: () => trenchS(1), hq: hqS, dug: dugS, guns: gunS, sky: skyS8, case: () => hallS('case'), post: () => hallS('post'), table: () => hallS('table'), steps: () => hallS('steps'), loft: () => hallS('loft'), court: () => hallS('court'),
//@@CUTS
    [0, F8('trench', [[31, -0.9, 0.2, 'aim', 'worry'], [6, 1.1, -1.4, 'idle', 'grief'], [31, -0.6, -3.4, 'walk', 'worry']], { rain: 1, cam: PUSH }), 1],
    [AT(0, 2.9), P8('trench', news8('THE GREAT WAR', '1914 - 1918', 1), { r: -0.05 }), 1],
    [AT(1), (c, u, t) => tt5(c, u, 'city', {}, 'CHAPTER 1', [['THE CITY', 480, 220], ['BOYS', 690, 260, 'red'], ['1918', 770, 64]])],
    [AT(2), (c, u, t) => { wide(c, 'trench', 1, t, {}, 0.3); soften(c, 0.2); drop(c, map8('front')(), u, { y: 450, r: 0, on: (x, w, h) => { const q = clamp((u - 0.5) / 1.6); x.beginPath(); x.rect(0, 0, w * q, h); x.save(); x.clip(); x.beginPath(); x.moveTo(430, 60); x.bezierCurveTo(560, 330, 760, 260, 900, 380); x.bezierCurveTo(1080, 480, 1160, 420, 1330, 760); x.strokeStyle = O; x.lineWidth = 34; x.stroke(); x.strokeStyle = '#c2302a'; x.lineWidth = 20; x.stroke(); x.restore(); } }); }, 1],
    [AT(2, 3.4), F8('trench', [[31, -1.1, 0.3, 'aim', 'worry'], [31, 1.0, -0.6, 'panic', 'shock'], [31, -0.5, -2.8, 'aim', 'worry']], { ex: [[0.8, 3.6, -7, 1.5]], rain: 1, cam: TL }), 1],
    [AT(3), F8('city', (u) => [[24, -2.4 + u * 0.3, 0.2, 'walk', 'smile'], [26, 2.2 - u * 0.3, -0.6, 'walk', 'calm', { f: 1 }], [27, 3.6 - u * 0.3, 0.4, 'walk', 'calm', { f: 1 }], [25, 0.2, -0.9, 'cheer', 'smile'], [22, -3.9 + u * 0.3, -1.6, 'walk', 'calm'], [23, -0.9, -3, 'walk', 'calm']], { cam: HI })],
    [AT(3, 3.4), F8('city', (u) => march8(u, 0.5, 'walk', 'smile').map((q) => (q[2] = q[2] * 0.7, q)), { cam: LOW }, (c, u) => tag5(c, 'NEW YORK CITY', u - 0.3, 960, 150, 76, 0))],
    [AT(4), K8('city', 7, 'idle', 'worry', { x: -240 })],
    [AT(4, 3.0), F8('rain', [[7, -0.8, 0.8, 'trudge', 'grief'], [9, 1.3, 0.2, 'trudge', 'worry'], [6, 3.2, -0.8, 'trudge', 'grief'], [8, -3, -0.6, 'trudge', 'worry']], { holes: 0, cam: TL }), 1],
    [AT(5), F8('city', [[22, 0.2, 0.9, 'point', 'smile'], [27, 2.0, 0.6, 'idle', 'calm', { f: 1 }]], { cam: NEAR }, (c, u) => tag5(c, 'THE BARBER', u - 0.8, 1480, 330, 80, 0.05))],
    [AT(5, 3.6), K8('city', 22, 'idle', 'worry', { x: 220 })],
    [AT(6), K8('trench', 3, 'hold', 'shock', { x: -200 })],
    [AT(6, 3.4), F8('trench', [[3, 0, 0.8, 'idle', 'worry'], [6, -1.5, -1.2, 'idle', 'calm'], [9, 1.4, -2, 'idle', 'calm']], { cam: PULL })],
    [AT(7), K8('court', 23, 'idle', 'calm', { x: -240 })],
    [AT(7, 2.6), F8('court', [[23, 0, -0.1, 'hold', 'calm']], { cam: PUSH }, (c, u) => tag5(c, 'THE LAWYER', u - 0.9, 1440, 260, 80, 0.05))],
    [AT(8), D8('court', [23, 'idle', 'calm', 0.82, 190], [24, 'idle', 'smile', 0.82, 190])],
    [AT(8, 4.2), K8('fire', 1, 'cheer', 'smile', { x: 0, dark: 0.02 }, (c, u) => tag5(c, 'ROUGH RIDER', u - 0.6, 1440, 250, 76, 0.05))],
    [AT(9), F8('guns', [[6, -5.4, 0.6, 'panic', 'worry'], [9, -1.6, 0.2, 'point', 'calm']], { fire: 1, cam: TL })],
    [AT(9, 2.8), F8('day', (u) => march8(u, 0.9, 'run', 'worry').concat([[7, -6.5 + u, -3.5, 'run', 'worry'], [8, 1 + u, -4.4, 'run', 'worry'], [6, 5 + u, -4, 'run', 'worry']]), { holes: 0, ex: [[0.5, 5, -6, 1.2], [1.8, -5, -5.5, 1.2]], cam: LOW }, (c, u) => big(c, '1.2 MILLION SOLDIERS', u - 0.3, 210, 110))],
    [AT(9, 5.6), P8('hq', news8('BIGGEST BATTLE', 'IN AMERICAN HISTORY', 2), { r: 0.04 })],
    [AT(10), F8('fog', [[0, -1.2, 1.2, 'idle', 'worry'], [1, 1.2, 1.0, 'idle', 'worry']], { holes: 0, wire: 1, cam: PULL }, (c, u) => { if (u > 2.6) push(c, u, () => metal(c, 'THE ARGONNE', 230, 160, u - 2.6)); })],
//@@TITLE
  function title(ctx, u) { }
