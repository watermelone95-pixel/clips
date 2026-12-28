//@@META{"format":"16:9","pad":[0.55],"ev":{},"mood":[[0,"fun",1.3,0.14,2]]}
//@@CAST
@cast L8.cast.js
//@@SETS
    fire: () => forestS('fire'),
//@@CUTS
    [0, (c, u, t) => { c.fillStyle = '#000'; c.fillRect(0, 0, W, H); }],
    [AT(1), (c, u, t) => { wide(c, 'fire', 0.9, t, { holes: 0, ex: [[0.2, -4, -4, 2], [0.5, 0.6, -5, 2]], who: Array.from({ length: 12 }, (_, k) => [k % 2 ? 12 : 13, -7 + k * 1.25, -2.6 - (k % 3) * 0.7, 'aim', 'calm', { f: k < 6, k: 1.15 }]), cam: [[0, 1.4, 5], [0, 1.4, 5], 4, [0, 3, -4]] }); const g = c.createLinearGradient(0, 0, W, 0); g.addColorStop(0, 'rgba(10,4,4,.72)'); g.addColorStop(0.55, 'rgba(10,4,4,.1)'); c.fillStyle = g; c.fillRect(0, 0, W, H);
      const s = ART.sprite(0, 'idle', 0, 'shock', [0, 20, 640, 760], 2.6); c.save(); c.shadowColor = 'rgba(255,170,60,.9)'; c.shadowBlur = 60; c.drawImage(s, 850, 20, 1230, 1461); c.restore(); c.save(); c.shadowColor = 'rgba(255,230,160,1)'; c.shadowBlur = 50; c.drawImage(ART.sprite(19, 'idle', 0, 'shock', [0, 560, 640, 720], 1.6), 700, 560, 480, 540); c.restore();
      const T = (s, x, y, z, col, r) => { c.save(); c.translate(x, y); c.rotate(r); c.font = `900 ${z}px Inter`; c.textAlign = 'left'; c.lineJoin = 'round'; c.lineWidth = z * 0.2; c.strokeStyle = '#0b0708'; c.strokeText(s, 0, 0); c.fillStyle = col; c.fillText(s, 0, 0); c.restore(); }; T('550 MEN', 50, 310, 230, '#fff', -0.04); T('1 PIGEON', 50, 560, 215, '#ffcf2e', -0.04); T('LEFT', 50, 830, 250, '#ff4a36', -0.04); }],
//@@TITLE
  function title(ctx, u) { }
