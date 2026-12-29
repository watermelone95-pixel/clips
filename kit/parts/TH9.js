//@@META{"format":"16:9","look":"dusk","q":1,"pad":[0.55],"ev":{},"mood":[[0,"fun",1.3,0.14,2]]}
//@@CAST
@use L9.kit.js
  const T9 = (c, s, x, y, z, col, r) => { c.save(); c.translate(x, y); c.rotate(r); c.font = `900 ${z}px Inter`; c.textAlign = "left"; c.lineJoin = "round"; c.lineWidth = z * 0.2; c.strokeStyle = "#0b0708"; c.strokeText(s, 0, 0); c.fillStyle = col; c.fillText(s, 0, 0); c.restore(); };
//@@SETS
@use L9.sets.js
//@@CUTS
    [0, X('far', [[-8, -3, 17], [-5, -1, 15], [0, 0.6, 0], null, 4.6], (P, u, t) => P.go(t, 1)), 0],
    [AT(1), X('face', [[-0.31, 0.0, 0.98], null, [-0.27, -0.02, 0], null, 4, { ap: 0.4, fz: 0.5, ex: 1.12 }], (P, u, t) => P.water(0.6, 2.2, { mood: 'shock', gaze: [0, 0.35], night: 0.25 }), (c) => { T9(c, 'WATER', 50, 300, 250, '#ffffff', -0.04); T9(c, 'IN HIS', 50, 560, 235, '#ffcf2e', -0.04); T9(c, 'HELMET!', 50, 830, 235, '#ff4a36', -0.04); }), 0],
//@@TITLE
