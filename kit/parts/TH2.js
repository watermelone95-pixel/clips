//@@META{"format":"16:9","pad":[0.55],"ev":{},"mood":[[0,"dark",1.3,0.14,2]]}
//@@CAST
@cast L2.cast.js
//@@SETS
    raft() { return raftSet(); },
//@@CUTS
    [0, (c, u, t) => { c.fillStyle = '#000'; c.fillRect(0, 0, W, H); }],
    [AT(1), (c, u, t) => { wide(c, 'raft', 3, t, { man: 0, empty: 1, m: 'storm', drop: 0.9 }); soften(c, 0.05); const g = c.createRadialGradient(1380, 470, 60, 1380, 470, 1000); g.addColorStop(0, 'rgba(120,220,240,.7)'); g.addColorStop(0.5, 'rgba(20,90,120,.35)'); g.addColorStop(1, 'rgba(4,10,24,.85)'); c.fillStyle = g; c.fillRect(0, 0, W, H); c.save(); c.shadowColor = 'rgba(190,240,255,.9)'; c.shadowBlur = 60; const S = ART.sprite(42, 'idle', 0, 'shock', [0, 20, 640, 760], 3); c.drawImage(S, 880, -335, 1200, 1425); c.shadowBlur = 40; const P = ART.sprite(37, 'panic', 0, 'shock', [40, 0, 560, 560], 3); c.drawImage(P, 700, 640, 640, 640); c.restore();
      const T = (s, x, y, z, col, r) => { c.save(); c.translate(x, y); c.rotate(r); c.font = `900 ${z}px Inter`; c.textAlign = 'left'; c.textBaseline = 'alphabetic'; c.lineJoin = 'round'; c.lineWidth = z * 0.2; c.strokeStyle = '#0b0708'; c.strokeText(s, 0, 0); c.fillStyle = col; c.fillText(s, 0, 0); c.restore(); }; T('HE', 60, 340, 310, '#fff', -0.04); T('SURVIVED', 60, 590, 205, '#ffcf2e', -0.04); T('THIS', 60, 890, 290, '#fff', -0.04); }],
//@@TITLE
  function title(ctx, u) { }
