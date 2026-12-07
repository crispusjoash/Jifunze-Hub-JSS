# Third-party components in app/vendor/

All files are bundled locally (no CDN at runtime). Licence texts are kept next to the code.

## Chess (app/chess/, app/vendor/chess/)

| Component | Version | Licence | Source | Files |
|---|---|---|---|---|
| chess.js (rules, legal moves, check/mate/draw detection) | 1.4.0 | BSD-2-Clause, (c) 2025 Jeff Hlywa | https://github.com/jhlywa/chess.js | `chess/chess.min.js` (esbuild bundle of the package's CommonJS build), `chess/LICENSE-chess.js.txt` |
| js-chess-engine (computer opponent, runs in a Web Worker) | 2.4.6 | MIT, (c) 2020 Josef Jadrny | https://github.com/josefjadrny/js-chess-engine | `chess/engine-worker.js` (legacy bundle retained); active bundle: `../chess/opponent-worker.js`, source wrapper: `../chess/opponent-worker.src.js`, `chess/LICENSE-js-chess-engine.txt` |
| Chessnut piece set (12 SVGs) | as shipped in lichess-org/lila `public/piece/chessnut` | Apache-2.0, (c) Alexis Luengas | https://github.com/LexLuengas/chessnut-pieces | `chess/pieces/*.svg`, `chess/LICENSE-chessnut-pieces.txt` |

The bundles were built with `esbuild --bundle --minify --format=iife` from the npm tarballs of the two libraries; no source was modified. No GPL code is used (Stockfish was deliberately not chosen).

## Chess 3D view (app/chess/chess3d.js, app/vendor/three/)

| Component | Version | Licence | Source | Files |
|---|---|---|---|---|
| three.js (WebGL renderer; tree-shaken into the bundle) | 0.160.1 | MIT, (c) 2010-2023 three.js authors | https://github.com/mrdoob/three.js | `chess/chess3d.js` (esbuild bundle of three + `chess/chess3d.src.js`), `three/LICENSE-three.txt` |

The procedural fallback uses project-generated geometry and textures. The preferred artwork in `app/chess/assets/titans/` and `app/chess/titans-ui/` comes from the operator-supplied Microsoft Chess Titans resources (Windows 7 version 6.1.7600.16385). It includes converted models, textures, UI thumbnails and PCM sound files. Those resources are separate from the MIT/BSD/Apache components above; this notice does not grant a licence to them. No original Windows executable or DLL is included in the application.

`app/chess/titans-shaders.js` ports the supplied plain-text shader equations to WebGL. Native runtime uniform overrides, camera parameters, exact animation timing and the original opponent implementation were not recovered. The portable rules/opponent implementations remain the libraries listed above.

Rebuild with `node scripts/build-chess.cjs`, setting `CHESS_BUILD_MODULES` to a directory containing esbuild 0.25.12, three 0.160.1 and js-chess-engine 2.4.6. Asset provenance is recorded in `app/chess/assets/titans/` and `app/chess/titans-ui/SOURCE.json`.
