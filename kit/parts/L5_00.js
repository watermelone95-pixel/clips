//@@META{"format":"16:9","title":0,"pad":[0.4,0.4,0.4,0.4],"ev":{"boom":[1,2.7],"clunk":[4,0.4]},"mood":[[0,"fun",1.5,0.14,2],[1,"dark",1.8,0.13,1],[2,"hope",1.7,0.13,1],[3,"jig",1.6,0.13,2]]}
//@@CAST
@cast L5.cast.js
//@@SETS
    yard: yardS, house: houseS, refuge: refugeS, museum: museumS, mount: mountainS, day: () => jungleS('day'), reef: reefS, deep: deepS,
//@@CUTS
    [0, (c, u, t) => { const x = lerp(-3.4, 1.2, u / 2.2); wide(c, 'yard', u, t, { who: [[43, x, 1.4, 'run', 'calm', { k: 1.25, sp: 1.4 }], [44, x + 2.3, 1.1, 'run', 'shock', { k: 0.8 }], [45, x + 3.4, 0.5, 'run', 'shock', { k: 0.76, off: 5 }], [44, x + 4.4, 1.4, 'run', 'shock', { k: 0.72, off: 2 }]], cam: [[-1, 1.6, 6.2], [0.8, 1.7, 5.4], 3, [0.3, 2.8, -3]] }); }],
    [AT(0, 2.2), (c, u, t) => wide(c, 'house', u, t, { who: [[43, 0, -2.4, 'idle', 'calm', { y: 0.62, k: 0.72 }], [26, -2.1, -0.6, 'wave', 'smile', { k: 0.68 }], [24, 2.7, -0.9, 'idle', 'smile']] })],
    [AT(0, 4.4), (c, u, t) => { duo(c, 'yard', [27, 'up', 'shock'], [43, 'idle', 'calm'], u, t, { bu: 2 + u }); }],
    [AT(1), (c, u, t) => close(c, 'house', 43, 'idle', 'calm', u, t, { bu: 1 + u, dark: 0.04 })],
    [AT(1, 2.6), (c, u, t) => { close(c, 'refuge', 43, 'idle', 'shock', u, t, { bu: 1 + u, dark: 0.02, x: -240, z: 1.12, y: 360 }); stampW(c, 'WILDCAT', u - 0.2, 1430, 330, 150); }],
    [AT(1, 4.6), (c, u, t) => wide(c, 'refuge', u, t, { who: [[43, lerp(-2.4, 1, u / 2.2), 0.9, 'run', 'calm', { k: 1.15 }]] })],
    [AT(2), (c, u, t) => { wide(c, 'day', 1, t, {}, 0.3); soften(c, 0.1); push(c, u, () => [[38, -620, 560], [39, 0, 380], [42, 620, 560]].forEach(([id, x], k) => { if (u > k * 0.25) face(c, id, 'idle', 'smile', t, x, { z: 0.6, y: 200 }); })); big(c, '2026', u - 0.9, 130, 150); }],
    [AT(2, 3.2), (c, u, t) => wide(c, 'reef', u, t, { who: [[39, 0.1, -1.2, 'side', 'calm', { y: 0.3, k: 1.0 }], [46, -2.4 + u * 0.5, 0, 'side', 'calm', { y: 1, k: 0.9 }], [47, 2.5 + u * 0.4, -0.5, 'side', 'calm', { y: 1.6, k: 0.9, off: 4 }]] })],
    [AT(2, 6.0), (c, u, t) => wide(c, 'house', u, t, { who: [[43, 0, 0.7, 'walk', 'calm', { k: 1.2 }]], cam: [[-0.8, 1.6, 5.4], [0.5, 1.7, 4.7], 3, [0, 2.7, -3]] })],
    [AT(3), (c, u, t) => wide(c, 'museum', u, t, { jar: 32, jk: 1.25, cam: [[-0.4, 2.2, 3.7], [0.2, 2.2, 3.1], 2, [0, 3.4, -1]] })],
    [AT(3, 0.95), (c, u, t) => { wide(c, 'day', 1, t, {}, 0.3); soften(c, 0.25); drop(c, blurA(), u + 0.2, { y: 450, r: -0.04 }); }],
    [AT(3, 2.1), (c, u, t) => wide(c, 'mount', u, t, { cup: 1, bugs: 1, cam: [[-0.6, 1.7, 4.6], [0.2, 1.7, 4.1], 2, [0, 2.1, 0]], who: [[41, lerp(-2.6, -1, u), 1, 'run', 'calm', { k: 1 }]] })],
    [AT(3, 3.4), (c, u, t) => close(c, 'house', 43, 'paw', 'smile', u, t, { bu: 1 + u, dark: 0.04 })],
    [AT(4), (c, u, t) => { wide(c, 'deep', 1, t, {}, 0.3); soften(c, 0.25); push(c, u, () => { metal(c, '7 NEW ANIMALS', 300, 170, u); metal(c, 'HIDING IN', 500, 130, u); metal(c, 'PLAIN SIGHT', 690, 190, u, 'red'); }); }],
    [AT(4, 1.9), (c, u, t) => { close(c, 'refuge', 43, 'idle', 'smile', u, t, { bu: 1 + u, dark: 0.02, x: -200 }); tag5(c, 'NUMBER 1', u - 0.2, 1430, 330, 100, 0.05); }],
//@@TITLE
  function blurA() { return sheet('blurA', 900, 640, '#5f9a6a', (x, w, h) => { const v = document.createElement('canvas'); v.width = w; v.height = h; const c = v.getContext('2d'); c.fillStyle = '#8ac08a'; c.fillRect(0, 0, w, h); for (let k = 0; k < 50; k++) { c.fillStyle = ['#3f7038', '#548a42', '#a8d090', '#336030'][k % 4]; c.beginPath(); c.ellipse(R(k) * w, R(k + 60) * h, 60 + R(k + 9) * 60, 40 + R(k + 5) * 40, R(k) * 3, 0, TAU); c.fill(); } c.fillStyle = '#5f4a34'; c.fillRect(0, 490, w, 44); c.drawImage(ART.sprite(42, 'side', 0, 'calm', [0, 0, 640, 1280], 0.5), 330, 90, 220, 440); x.save(); x.filter = 'blur(26px)'; x.drawImage(v, 0, 0); x.restore(); x.lineWidth = 46; x.strokeStyle = '#f4efe2'; x.strokeRect(20, 20, w - 40, h - 40); }); }
  function title(ctx, u) { }
