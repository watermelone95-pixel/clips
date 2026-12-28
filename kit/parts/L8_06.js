//@@META{"format":"16:9","pad":[0.9,1.1,0.9,0.8,1.0,1.1,0.8,0.9,1.1,0.8,1.1,0.8],"ev":{"boom1":[0,4.2],"boom2":[3,0.6],"boom3":[6,1.2],"boom4":[6,3.4],"gun1":[8,2.2]},"mood":[[0,"dark",1.8,0.14,1],[3,"sad",2.0,0.13,0],[5,"fun",1.6,0.13,1],[6,"dark",1.7,0.14,1],[7,"hope",1.5,0.15,2],[10,"hope",1.9,0.13,0],[11,"jig",1.9,0.12,1],[12,"sad",2.2,0.13,0]]}
//@@CAST
@cast L8.cast.js
//@@SETS
    day: () => forestS('day'), fog: () => forestS('fog'), night: () => forestS('night'), rain: () => forestS('rain'), fire: () => forestS('fire'), green: () => forestS('green'), ring: ringS, city: () => cityS('old'), party: () => cityS('party'), trench: () => trenchS(0), trenchN: () => trenchS(1), hq: hqS, dug: dugS, guns: gunS, sky: skyS8, case: () => hallS('case'), post: () => hallS('post'), table: () => hallS('table'), steps: () => hallS('steps'), loft: () => hallS('loft'), court: () => hallS('court'),
//@@CUTS
    [0, K8('fire', 4, 'hold', 'worry', { x: -240 }, (c, u) => tag5(c, 'OMER RICHARDS', u - 0.5, 1420, 290, 74, 0.04))],
    [AT(0, 2.6), F8('fire', [[4, -0.7, 0.4, 'hold', 'worry'], [18, 0.9, -1.4, 'idle', 'calm', { k: 0.8 }], [18, 2.2, -1.8, 'idle', 'calm', { k: 0.8, f: 1 }]], { holes: 0, ex: [[1.6, 2.8, -1.6, 1.6]], cam: NEAR })],
    [AT(0, 5.1), K8('fire', 4, 'panic', 'shock', { x: 0 })],
    [AT(1), (c, u, t) => tt5(c, u, 'fire', { holes: 0 }, 'CHAPTER 6', [['THE LAST', 460, 200], ['PIGEON', 690, 280, 'red'], ['3:00 IN THE AFTERNOON', 780, 56]])],
    [AT(2), F8('fire', (u) => [[4, -1.4, 0.2, 'reach', 'shock'], [18, -0.2 + u * 1.5, 0.3, 'run', 'shock', { y: 1.0 + u * 1.1, k: 0.62, f: 1, sp: 3.4 }]], { holes: 0, cam: PULL })],
    [AT(3), K8('fire', 18, 'sit', 'calm', { y: 500, dark: 0.06, z: 0.86, x: -60 })],
    [AT(3, 2.2), F8('ring', null, { ex: [[0.2, -1.6, 0.3, 0.9], [0.9, 1.7, 0, 0.9]], r: 9.8, h: 6.8 })],
    [AT(4), (c, u, t) => { whole8(c, 'fire', 19, u, t, { x: 60 }); tag5(c, 'THE NOTE', u - 0.7, 560, 740, 66, -0.05); }],
    [AT(4, 3.0), F8('fire', (u) => [[4, -1.8, 0.3, 'cheer', 'worry'], [19, -0.8 + Math.sin(u * 2.6) * 1.9, -0.3, 'run', 'calm', { y: 1.5 + u * 0.6, k: 0.6, sp: 3.4, f: Math.cos(u * 2.6) > 0 }]], { holes: 0, cam: [[0, 2, 6.2], [0, 2.4, 6.2], 4, [0, 4, -4]] })],
    [AT(4, 5.6), (c, u, t) => { branch8(c, 'fire', u, t, 'idle', 0); }],
    [AT(5), F8('fire', [[4, -1.8, 0.4, 'cheer', 'shock'], [6, -0.3, 0.2, 'cheer', 'shock'], [7, 1.2, 0.4, 'cheer', 'shock'], [1, 2.6, 0.0, 'cheer', 'shock']], { holes: 0, cam: LOW }, (c, u) => { bubble(c, 'FLY!', u - 0.2, 700, 210, 90, -1); bubble(c, 'GO!', u - 0.7, 1240, 190, 90, 1); })],
    [AT(5, 2.2), (c, u, t) => { branch8(c, 'fire', u, t, 'idle', 0); stones8(c, u); }],
    [AT(6), (c, u, t) => { branch8(c, 'fire', u, t, 'idle', 0, 1); }],
    [AT(6, 3.2), (c, u, t) => { branch8(c, 'fire', u, t, 'idle', Math.sin(u * 30) * 0.07, 2); }],
    [AT(7), F8('fire', (u) => [[4, -2.4, 0.2, 'cheer', 'smile'], [19, 1.6 - u * 1.0, 0.6, 'run', 'calm', { y: 0.4 + u * 0.55, k: 1.0, sp: 3.6 }]], { holes: 0, cam: LOW })],
    [AT(8), F8('fire', inWoods(8, 12, -2.4, 'idle', 1).map((q) => (q[3] = 'point', q[4] = 'shock', q)), { holes: 0, cam: [[1.6, 1.6, 5.4], [0.4, 1.8, 4.6], 4, [0, 3.6, -4]] })],
    [AT(8, 2.0), (c, u, t) => fly8(c, u, t, 'fire', 'shot')],
    [AT(8, 4.4), K8('fire', 6, 'panic', 'grief', { x: 0 })],
    [AT(8, 6.0), (c, u, t) => fly8(c, u, t, 'fire', 'up')],
    [AT(9), (c, u, t) => { skyBird8(c, u, t); tag5(c, '25 MILES IN 25 MINUTES', u - 0.5, 960, 170, 72, 0); }],
    [AT(9, 3.3), F8('loft', (u) => [[19, u < 0.7 ? 3.2 - u * 3 : 1.1, -1.2, u < 0.7 ? 'run' : 'idle', 'calm', { k: 1.0, y: u < 0.7 ? 1.6 - u * 2.2 : 0, sp: u < 0.7 ? 3 : 1 }], [9, -1.6, 0.1, 'panic', 'shock']], { cam: NEAR })],
    [AT(9, 6.3), (c, u, t) => { wide(c, 'hq', 1, t, {}, 0.3); soften(c, 0.2); drop(c, map8('trap')(), u, { y: 450, r: 0, k: 0.92 }); spot8(c, 1100, 470, '#3f7ab8', 'THEY ARE HERE!', u - 0.6); }],
    [AT(9, 9.0), K8('hq', 11, 'ear', 'shock', { x: 0 })],
    [AT(10), F8('case', null, { cam: PUSH })],
    [AT(10, 3.6), K8('green', 20, 'sit', 'worry', { y: 500, dark: 0.02, z: 0.86, x: 0 })],
    [AT(10, 6.6), (c, u, t) => { whole8(c, 'loft', 20, u, t, { x: -60 }); tag5(c, 'A WOODEN LEG', u - 0.3, 1440, 800, 66, 0.04); }],
    [AT(11), F8('case', [[30, -2.6, 0.2, 'point', 'worry']], { cam: TL })],
    [AT(11, 3.2), P8('case', () => sheet('rec8', 1060, 660, '#efe6c8', (x, w) => { txt(x, 'PIGEON RECORDS, 1918', w / 2, 90, 60, '#2b2018', '900', 'Inter', 900); for (let k = 0; k < 7; k++) { x.fillStyle = 'rgba(50,40,30,.5)'; x.fillRect(90, 170 + k * 62, 500 - R(k) * 120, 14); x.fillRect(660, 170 + k * 62, 300 - R(k + 5) * 90, 14); } }), { r: 0.03 }, (c, u) => stampW(c, 'NO PROOF', u - 1.4, 960, 470, 150))],
    [AT(12), (c, u, t) => whole8(c, 'trench', 19, u, t, { ex: 'worry', o: { rain: 1 } }), 1],
    [AT(12, 4.2), (c, u, t) => { skyBird8(c, u, t, 1); push(c, u, () => metal(c, 'HERO UNKNOWN', 230, 130, u - 0.8)); }],
//@@TITLE
  function title(ctx, u) { }
