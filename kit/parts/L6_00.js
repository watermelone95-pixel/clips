//@@META{"format":"16:9","title":0,"pad":[0.5,0.5,0.5],"ev":{"boom":[0,3.0]},"mood":[[0,"dark",2.1,0.13,0],[2,"jig",1.8,0.13,1],[3,"hope",1.8,0.13,1]]}
//@@CAST
@cast L6.cast.js
//@@SETS
    space: spaceS, office: officeS, arch: archS, dish: dishS, room: roomS70,
//@@CUTS
    [0, (c, u, t) => wide(c, 'space', u, t, { v: [0.4, 0.4, 0, 1.25], dust: 1, pan: 1, cam: [[-1.4, 0.2, 8.6], [0.8, 0.6, 7], 4, [0.2, 1.7, 0]] }), 1],
    [AT(0, 2.7), (c, u, t) => { wide(c, 'office', u, t, { scr: 'tone', who: [[8, -1.6, -0.4, 'panic', 'shock'], [12, 0.4, -0.9, 'ear', 'worry'], [11, 2.3, -0.4, 'panic', 'shock']] }); }],
    [AT(0, 5.0), (c, u, t) => { wide(c, 'space', u, t, { v: [-1.6, 0.8, -3, 0.62], pl: [['sun', 8.6, 3.2, -30, 0.35]], cam: [[0, 0.4, 7], [0, 0.6, 9.4], 3, [0, 1.8, -3]] }); big(c, '16 BILLION MILES', u - 0.3, 860 - 640, 130); }, 1],
    [AT(1), (c, u, t) => close(c, 'office', 12, 'idle', 'worry', u, t, { bu: 1 + u, dark: 0.08, x: -240 })],
    [AT(1, 2.0), (c, u, t) => { wide(c, 'dish', u, t, { out: 1 }); tag5(c, '1 DAY TO GET THERE', u - 0.4, 1380, 190, 62, 0.03); }],
    [AT(1, 4.6), (c, u, t) => { wide(c, 'space', u, t, { v: [2.4, 1.2, -1, 0.9], wave: [0.4, 1.4, -1, -6, 0.6], pl: [['sun', -13, 3.6, -30, 0.4]] }); tag5(c, '1 DAY TO COME BACK', u - 0.3, 560, 190, 62, -0.03); }, 1],
    [AT(2), (c, u, t) => wide(c, 'arch', u, t, { who: [[11, lerp(-3, -1.5, u / 2), 0.2, 'walk', 'worry'], [9, 1.6, -0.1, 'point', 'calm', { f: 1 }]] })],
    [AT(2, 1.9), (c, u, t) => { wide(c, 'arch', 1, t, {}, 0.3); soften(c, 0.25); drop(c, oldp(), u, { y: 470, r: -0.05 }); }],
    [AT(3), (c, u, t) => { wide(c, 'space', u, t, { v: [0.2, 0.2, 0, 1.3, -0.35 + u * 0.1], dust: 1, pan: 1.5 }); push(c, u, () => { metal(c, 'VOYAGER 1', 260, 190, u); }); }, 1],
    [AT(3, 3.0), (c, u, t) => { wide(c, 'space', 1, t, {}, 0.3); soften(c, 0.1); discW(c, 960, 460, 330, t); [0, 1, 2, 3].forEach((k) => { const q = (u * 0.6 + k * 0.25) % 1; hrt(c, 960 + [-520, 540, -430, 460][k], 760 - q * 500, 40, 1 - q); }); }, 1],
//@@TITLE
  function hrt(c, x, y, s, a) { c.save(); c.globalAlpha = a; c.translate(x, y); c.scale(s / 30, s / 30); c.fillStyle = '#ff6a7a'; c.strokeStyle = O; c.lineWidth = 6; const p = new Path2D('M0 30Q-44 -2 -30 -26Q-12 -44 0 -18Q12 -44 30 -26Q44 -2 0 30Z'); c.stroke(p); c.fill(p); c.restore(); }
  function oldp() { return sheet('oldp', 820, 700, '#e8d8a8', (x, w) => { txt(x, 'VOYAGER 1', w / 2, 90, 76, '#2b2018', '900', 'Cinzel', 640); txt(x, '1981', w / 2, 180, 90, '#8f2620', '900'); x.fillStyle = 'rgba(50,36,24,.55)'; for (let k = 0; k < 10; k++) x.fillRect(90, 260 + k * 38, 640 - R(k) * 190, 11); x.strokeStyle = 'rgba(120,70,30,.4)'; x.lineWidth = 14; x.beginPath(); x.arc(660, 560, 74, 0, TAU); x.stroke(); }); }
  function title(ctx, u) { }
