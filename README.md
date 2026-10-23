# ICT Learning - CBC Grade 7-9 (Fusion-style interactive lessons)

Offline HTML5 lesson player. Content is JSON in `content/`, art is generated in `app/art.js` (original SVG, no external images).

Run: `node scripts/serve.js` then open http://localhost:5173
Test: `node <electron>/cli.js scripts/shot.js tests/s5.json` (full playthrough of module 1.1 + screenshots in test_screenshots/)

Structure (mirrors the Fusion ICT flow): Course menu (mind-map of strands) -> Strand menu -> Module map (topics with lessons and "Quick questions")
-> separate **Module game** and **Module assessment** sections. Lesson page types: scene (animated characters + speech bubbles), notes (card + scene),
cards (flip), match, order, hotspot (spot the hazards). Quizzes use the owl and end with "topics to look at again".

Status: Grade 9 Pre-Technical Studies, module 1.1 drafted (needs teacher review). KICD design PDF kept locally in references/ (git-ignored).

v3: video-style cover with play button and logo, play posters before scenes, picture flip cards, picture / true-false / drag-the-word questions, sounds (toggle in toolbar). Open with ?nocover=1 to skip the cover in tests.
