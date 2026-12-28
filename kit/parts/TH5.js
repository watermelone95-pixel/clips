//@@META{"format":"16:9","pad":[0.55],"ev":{},"mood":[[0,"fun",1.3,0.14,2]]}
//@@CAST
@cast L5.cast.js
//@@SETS
    house: () => { const s = roomW(['#c98a5a', '#e8c090'], '#e0b070', '#a5603c', ['#ffe8bc', 1.4, [-4, 10, 9]], ['#f6e6c4', '#7a5034', 1.15], { z: -4.6, wain: '#3f8a8a', surf: 0, wins: [[-5.4, 2, 2.2, 2.2], [6.6, 2, 2.2, 2.2]] }); return { s, at: () => cam([0, 2, 5], [0, 2, 5], 0, [0, 3, -4]) }; },
//@@CUTS
    [0, (c, u, t) => { c.fillStyle = '#000'; c.fillRect(0, 0, W, H); }],
    [AT(1), (c, u, t) => { wide(c, 'house', 3, t, {}); soften(c, 0.1); const g = c.createRadialGradient(1380, 520, 60, 1380, 520, 1100); g.addColorStop(0, 'rgba(255,225,120,.85)'); g.addColorStop(0.5, 'rgba(230,110,30,.4)'); g.addColorStop(1, 'rgba(30,6,10,.88)'); c.fillStyle = g; c.fillRect(0, 0, W, H); const w = 1500; c.save(); c.shadowColor = 'rgba(255,240,180,.95)'; c.shadowBlur = 60; c.drawImage(ART.sprite(43, 'idle', 0, 'shock', [0, 60, 640, 640], 3), 1370 - w / 2, -40, w, w); c.restore();
      const T = (s, x, y, z, col, r) => { c.save(); c.translate(x, y); c.rotate(r); c.font = `900 ${z}px Inter`; c.textAlign = 'left'; c.lineJoin = 'round'; c.lineWidth = z * 0.2; c.strokeStyle = '#0b0708'; c.strokeText(s, 0, 0); c.fillStyle = col; c.fillText(s, 0, 0); c.restore(); }; T('NOT A', 60, 340, 290, '#fff', -0.04); T('HOUSE', 60, 640, 280, '#ffcf2e', -0.04); T('CAT', 60, 950, 330, '#ff4a36', -0.04); }],
//@@TITLE
  function title(ctx, u) { }
