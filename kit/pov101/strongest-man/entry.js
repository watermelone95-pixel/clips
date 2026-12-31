import {loadTex,loadSkies,R} from './core.js';
await Promise.all([new FontFace('Bangers','url(node_modules/@fontsource/bangers/files/bangers-latin-400-normal.woff2)').load(),new FontFace('Montserrat','url(node_modules/@fontsource/montserrat/files/montserrat-latin-800-normal.woff2)',{weight:'800'}).load()]).then(f=>f.forEach(x=>document.fonts.add(x)));
const T0=performance.now(),lg=m=>console.log('T',m,Math.round(performance.now()-T0));window.lg=lg;await loadTex();lg('tex');await loadSkies(R);lg('sky');await import('./build.js');lg('build');
await import('./main.js');

lg('main');