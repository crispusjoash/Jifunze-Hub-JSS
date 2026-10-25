# Jifunze Hub — project report (for review)

Date: 2026-10-25. Location: `E:\JifunzeHub\work\ict-learning-cbc` (git repo; last commit `bb58212`; some later edits uncommitted, see section 7).

## 1. Goal
A Kenyan CBC learning app (Grade 9 first, then 8 and 7), built to feel like the old Flash course "Fusion ICT": mind-map menus, video-style lessons with play-button diagrams and arrows, owl quizzes kept in separate sections, a game and a module assessment. Notes are original, written from the KICD curriculum design objectives (specific learning outcomes and key inquiry questions). Name: Jifunze Hub. Colours: purple #24113D, amber #E8A42B, cream #FFF4DE. No Fusion logo or motto.

## 2. Technology
Static HTML/JS (no framework), content as JSON, SVG drawn diagrams, optional Electron wrapper for tests. Served by `node scripts/serve.js 5173`. Frame is 1014 x 653, scaled. Progress is saved in localStorage. Narration is pre-recorded audio clips. Python scripts build content; an Electron playthrough harness tests it (`tests/play.js`, `tools/runall.sh`).

## 3. Content done: Grade 9 Pre-Technical Studies (13 modules)
Strand 1: 1.1 Raised Platforms, 1.2 Hazardous Substances, 1.3 Self-Exploration and Careers. Strand 2: 2.1 Oblique Projection, 2.2 Visual Programming. Strand 3: 3.1 Wood, 3.2 Waste Materials. Strand 4: 4.1 Holding Tools, 4.2 Driving Tools, 4.3 Project. Strand 5: 5.1 Financial Services, 5.2 Government and Business, 5.3 Business Plan.
Each module has: one topic per KICD outcome, notes lessons, a quiz per topic (5+ questions), a key-inquiry-question notes page, a glossary, a 5-round game, and a module assessment with at least 4 questions per outcome. `scripts/audit-g9.py` compares outcome wording and coverage with the KICD PDF text and reports 0 issues. Teacher review of facts is still needed (for example Kenyan tax rates, platform names in Strand 5).

## 4. Page types and engine files (`app/`)
engine.js shell/menus/lessons; engine2 cards and question builder; engine3 sort/credits; engine4 word-by-word text and narration; engine5 presenter notes and "parts of" pages (play buttons, drawn arrows); engine6 oblique drawing; engine7 block-programming puzzles; engine8 log/stack/layer diagrams; engine9 tool diagrams and a budget/pricing page; engine10 business-plan template page and flow diagrams; engine11 animated step demos (nail, screw, nut, ladder angle, G-clamp). Kinds also include match, order, sort, hotspot, scenario, profile, locate, quiz types (mcq, image, tf, fill).

## 5. Work in the latest sessions
- Strand 4 and Strand 5 built (content, diagrams, tests). Tool icons and one scene were drawn as SVG because AI image generation through the Codex desktop app timed out.
- Grade 9 review: all 13 modules pass an automated playthrough (all lessons complete, game and assessment run, no script errors).
- "Showcase" upgrade after the user said quality was below Fusion ICT:
  - Voice-over: 924 clips made offline with Piper (voice en_GB-alan-medium), keyed by a hash of the spoken text, played for notes points, parts-of text and demo steps. Verified that every narrated text has a clip (929/929) and that clips load. Not judged by ear.
  - Captions: each notes point appears at a different position, colour and entrance, with key words underlined.
  - Real photos from Wikimedia Commons (CC0, public domain, CC BY; about 190 files) with licence log (`art/licence-log.json`) and a Picture credits screen. Used as parts-of pages with markers and as page backgrounds. The Codex-generated art was dropped by user choice.
  - Animated demos in engine11.
- Project moved from C: to E: (verified identical copy). Old C: copy not deleted (delete was blocked by a safety guard).

## 6. Known problems and honest assessment
- The user says the quality is still not at Fusion ICT level and the app still feels templated. Latest feedback: "our images are dull and not even necessary". They want every lesson to feel unique and hand-made, not a template.
- Photo backgrounds behind a cartoon character look like a collage and add little teaching value. Many auto-picked photos were only loosely relevant. About 55 were replaced by hand; some are still weak (for example toilets behind e-waste notes).
- Most lessons still come from a few page templates. The illustrated cast is four characters and a few scenes. Fusion had a bespoke animated scene per idea; that is not matched.
- Voice is a single synthetic British male voice; not judged by ear. Voice licence: model card says "see URL" (Mimic3 apope dataset); needs checking before public release.
- Strand 4/5 icons and the locality scene are simple drawn SVGs.
- Flaky test: the explore-page check sometimes fails with "no arrow drawn" when the machine is busy; it passes on retry (the test was later made to wait longer).
- Only Grade 9 Pre-Technical Studies exists. Grades 8 and 7 are not started.

## 7. State of the working tree
Last commit `bb58212`. Uncommitted and untested: bright designed page backgrounds (`brightScene()` in `app/engine.js`, `scripts/apply-bright.py` applied to 310 pages, CSS in `app/v3.css`) replacing photo backdrops. No screenshot of these was reviewed and no playthrough was run on them. Rolling back: `git checkout -- .`.

## 8. How to run
`node scripts/serve.js 5173`, open `http://localhost:5173/app/index.html`. Tests: `tools/runall.sh "0 0" "0 1" ...` (strand index, module index) using the Electron in `../ict-learning-rebuild`. Rebuild content: `python scripts/build-s4.py; python scripts/build-s5.py; python scripts/enrich-g9.py; python scripts/apply-bright.py` (or `apply-photobg.py` for photo backdrops), then `python scripts/audit-g9.py`. Narration: `tools/venv/Scripts/python.exe scripts/make-audio.py` (resumable).

## 9. Questions worth putting to a reviewer
1. How to build genuinely bespoke animated lesson scenes at scale without hand-animating each (templated but varied motion graphics, per-concept SVG animation libraries, a scene description format)?
2. How should real images be used so that each teaches (cut-out objects, labelled diagrams, side-by-side comparisons) instead of decorating?
3. Better free voice options and sync of on-screen text to the audio timing.
4. A review of the KICD alignment and the factual accuracy of the notes.
