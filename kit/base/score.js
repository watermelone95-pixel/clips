(function () {
  const node = typeof require !== 'undefined';
  const U = node ? require('./engine/util') : globalThis.U;
  const FPS = 30, FORMAT = U.pickFormat('9:16'), [W, H] = U.formatSize(FORMAT), SAFE = U.safeArea(W, H);
  const lines = [["This man survived two atomic bombs.", 3.1], ["His name was Tsutomu Yamaguchi.", 3.05], ["In August 1945, he was in Hiroshima on a work trip. It was his last day there.", 6.1], ["Then, the sky turned white. He was less than two miles away.", 4.25], ["Badly burned, his eardrums ruptured, he spent the night in a shelter.", 4.65], ["The next day, he made it onto a train home. To Nagasaki.", 4.42], ["On August 9th, covered in bandages, he went to work, and told his boss that a single bomb had destroyed a whole city.", 7.65], ["His boss thought he was crazy.", 2.45], ["And then, the room turned white again.", 2.62], ["Somehow, he survived. So did his wife.", 3.1], ["For decades, he rarely spoke about it in public. Then, as an old man, he asked the world to never let it happen again.", 7.55], ["He lived to be 93.", 2.27]];
  // extra seconds of picture after each line: longer holds at the two flashes
  const PAD = [0.45, 0.5, 0.5, 1.1, 0.5, 0.5, 0.45, 0.45, 1.3, 0.5, 0.6, 0], LEAD = 0.15, starts = []; let at = 0;
  lines.forEach(([, d], i) => { starts.push(at); at = Math.round((at + d + PAD[i]) * FPS) / FPS; });
  const DURATION = Math.round((at + 1.9) * FPS) / FPS;
  const ev = { title: starts[1], flash1: starts[3] + 1.05, flash2: starts[8] + 1.35 };
  const markers = {}; starts.slice(1).forEach((t, i) => { markers['s' + (i + 1)] = { t }; }); Object.assign(markers, ev);
  const SCORE = { FPS, FORMAT, W, H, SAFE, DURATION, LEAD, starts, lines, ev, markers };
  if (node) module.exports = SCORE; else globalThis.SCORE = SCORE;
})();
