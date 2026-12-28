//@@META{"format":"16:9","pad":[0.55],"ev":{},"mood":[[0,"fun",1.3,0.14,2]]}
//@@CAST
@cast L6.cast.js
//@@SETS
    space: spaceS,
//@@CUTS
    [0, (c, u, t) => { c.fillStyle = '#000'; c.fillRect(0, 0, W, H); }],
    [AT(1), (c, u, t) => { wide(c, 'space', 1, t, { v: [3.0, 0.2, 0, 1.25, -0.3, 0.3, 0.95], cam: [[0, 0.6, 8.2], [0, 0.6, 8.2], 4, [0.6, 1.9, 0]] }); c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(1400, 480, 40, 1400, 480, 900); g.addColorStop(0, 'rgba(90,120,255,.12)'); g.addColorStop(1, 'rgba(40,20,120,0)'); c.fillStyle = g; c.fillRect(0, 0, W, H); c.restore();
      const T = (s, x, y, z, col, r) => { c.save(); c.translate(x, y); c.rotate(r); c.font = `900 ${z}px Inter`; c.textAlign = 'left'; c.lineJoin = 'round'; c.lineWidth = z * 0.2; c.strokeStyle = '#0b0708'; c.strokeText(s, 0, 0); c.fillStyle = col; c.fillText(s, 0, 0); c.restore(); }; T('IT WENT', 60, 330, 250, '#fff', -0.04); T('SILENT', 60, 640, 320, '#ff4a36', -0.04); T('24 DAYS', 60, 920, 230, '#ffcf2e', -0.04); }, 1],
//@@TITLE
  function title(ctx, u) { }
