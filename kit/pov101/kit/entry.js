import {loadTex,loadSkies,R} from './core.js';
await Promise.all([new FontFace('Bangers','url(node_modules/@fontsource/bangers/files/bangers-latin-400-normal.woff2)').load(),new FontFace('Montserrat','url(node_modules/@fontsource/montserrat/files/montserrat-latin-800-normal.woff2)',{weight:'800'}).load()]).then(f=>f.forEach(x=>document.fonts.add(x)));
await loadTex();await loadSkies(R);
await import('./main.js');
