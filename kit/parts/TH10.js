//@@META{"format":"16:9","look":"torch","q":1,"pad":[0.55],"ev":{},"mood":[[0,"fun",1.3,0.14,2]]}
//@@CAST
@use L9.kit.js
@use L10.kit.js
  const T9 = (c, s, x, y, z, col, r) => { c.save(); c.translate(x, y); c.rotate(r); c.font = `900 ${z}px Inter`; c.textAlign = "left"; c.lineJoin = "round"; c.lineWidth = z * 0.2; c.strokeStyle = "#0b0708"; c.strokeText(s, 0, 0); c.fillStyle = col; c.fillText(s, 0, 0); c.restore(); };
//@@SETS
@use L10.sets.js
//@@CUTS
    [0, X('track', [[9.0, 1.3, 6.0], [8.0, 1.8, 5.4], [1.5, 1.3, 0], null, 4], () => 0), 0],
    [AT(1), X('track', [[5.6, 1.7, 5.2], null, [0.2, 2.15, 1.0], null, 4, { fz: 3, ap: 0.2, ex: 1.1 }], (P, u, t) => { P.camel(1.7, 0.9, 2.05, 0.5); P.eleph(0.2, 3.1 - 5.0, 1.0, 0.6); P.du(0, 0, 6, 2); }, (c) => { T9(c, 'THE ROSE', 40, 270, 200, '#ffffff', -0.04); T9(c, 'BOWL', 40, 490, 230, '#ffffff', -0.04); T9(c, 'DID THIS?!', 40, 930, 250, '#ffcf2e', -0.04); }), 0],
//@@TITLE
