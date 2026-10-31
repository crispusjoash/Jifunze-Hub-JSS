# Third-party components in app/vendor/

All files are bundled locally (no CDN at runtime). Licence texts are kept next to the code.

## Chess (app/chess/, app/vendor/chess/)

| Component | Version | Licence | Source | Files |
|---|---|---|---|---|
| chess.js (rules, legal moves, check/mate/draw detection) | 1.4.0 | BSD-2-Clause, (c) 2025 Jeff Hlywa | https://github.com/jhlywa/chess.js | `chess/chess.min.js` (esbuild bundle of the package's CommonJS build), `chess/LICENSE-chess.js.txt` |
| js-chess-engine (computer opponent, runs in a Web Worker) | 2.4.6 | MIT, (c) 2020 Josef Jadrny | https://github.com/josefjadrny/js-chess-engine | `chess/engine-worker.js` (esbuild bundle + 12-line worker wrapper), `chess/LICENSE-js-chess-engine.txt` |
| Chessnut piece set (12 SVGs) | as shipped in lichess-org/lila `public/piece/chessnut` | Apache-2.0, (c) Alexis Luengas | https://github.com/LexLuengas/chessnut-pieces | `chess/pieces/*.svg`, `chess/LICENSE-chessnut-pieces.txt` |

The bundles were built with `esbuild --bundle --minify --format=iife` from the npm tarballs of the two libraries; no source was modified. No GPL code is used (Stockfish was deliberately not chosen).

## Chess 3D view (app/chess/chess3d.js, app/vendor/three/)

| Component | Version | Licence | Source | Files |
|---|---|---|---|---|
| three.js (WebGL renderer; tree-shaken into the bundle) | 0.160.1 | MIT, (c) 2010-2023 three.js authors | https://github.com/mrdoob/three.js | `chess/chess3d.js` (esbuild bundle of three + `chess/chess3d.src.js`), `three/LICENSE-three.txt` |

Pieces, board textures and lighting are generated in code (lathe/extrude geometry, canvas textures): no model or image files. Rebuild: `esbuild app/chess/chess3d.src.js --bundle --minify --format=iife --global-name=Chess3D --platform=browser --target=es2019 --alias:three=<three@0.160.1>/build/three.module.js --outfile=app/chess/chess3d.js`. Size added: about 0.5 MB.
