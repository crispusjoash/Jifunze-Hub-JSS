# What I learned from Fusion ICT, and how Jifunze Hub should be built to the same standard

Date: 2026-10-26. Based on reading the Fusion files directly (read-only) and watching ICT Quest run. Nothing in `E:\FusionICT` was changed.

## 1. What Fusion ICT is (facts from the files)
- **Flash 8 movies.** 5,151 `.swf` files, but only **1,717 are unique screens** (the rest are duplicate copies of the same tree). IIE (internet and email) 604, UCB (computer basics) 571, Word 470, plus Units 1.1, 1.2 and 1.5 (67 movies).
- **One movie per screen.** Course → Module → Section → Screen, for example `module1/section16/m1s16c3.swf`. A typical screen is 55–60 KB, about 10–25 frames on a short timeline, with 30–45 vector shapes, 15–17 reusable symbols, and at most 2 bitmaps.
- **A shared engine plus per-screen art.** Reusable pieces sit in an `Assets` folder (multiple choice, hint box, reveal, submit button, the guide bird). All visible text lives in separate XML files per language (`xml/en/*.xml`), so the animation and the words are separate.
- **No sound, no video.** I checked all 5,151 movies. The "video feel" comes from timeline animation only.
- **Tiny scripts.** Interactions use a few lines. A play button is a sprite that stops on a waiting frame; clicking plays it; the last frame sets `_parent[name+"Status"] = true` and calls `allVisitedStatus()`, which unlocks Next when all are visited.
- **Guided practice has a demo mode.** Practice screens contain `playDemo` and `goDemoStep(n)`: the learner first watches the activity run itself, then does it with feedback (`mcFeedback` "correct") and information boxes (`ShowInfo`).
- **Scoring and games are rare and simple.** 71 movies score, 21 use drag-and-drop, 15 use random, 9 are multiple choice. Most "games" are concept diagrams (for example a lemonade-business flow of arrows around the game cover) or practice with feedback, not arcade play.

## 2. The visual language (what makes it feel professional and unique)
1. **White stage, picture-first, very little text.** One short line, a heading in blue, key words highlighted.
2. **Round badges.** Each picture sits in a round white badge with a pale-blue border, soft shadow and a small blue label (and often a date).
3. **A recurring guide.** A real cut-out photo of a child (or adult) stands in a corner and "speaks" through hand-drawn speech bubbles with a pointer.
4. **Hub explorers.** A central picture with play buttons; each opens a branch of badges joined by lines. Next stays grey until every branch is opened.
5. **Timelines and bursts.** Badges appear one after another along a line with dates; or about 30 device badges burst around a computer.
6. **Arrow diagrams.** Thick blue arrows grow from a central picture to labelled steps.
7. **Pencil-sketch backdrops** with colour pictures on top.
8. **Software simulations.** UCB, Word and IIE rebuild Windows XP, Notepad, Word, the Print dialog, Control Panel and Gmail so the learner practises on a safe copy, with a red box showing what to click.
9. **A fixed guidance bar** ("Click on next to proceed"), home, help and menu icons, and a progress pill.
10. **Every screen has its own composition.** That uniqueness is the main thing: each page is designed, not generated from one layout.

## 3. Where Jifunze Hub fell short (honest)
- Pages came from about 20 templates and one cartoon cast, so everything looked alike.
- Captions floated over photographic backgrounds; photos were decoration, not teaching.
- Pictures were small clip-art or my own drawings, and text was sentence-heavy.
- The game was a hangman-style word game, not Fusion's demo-then-try pattern.
- No simulation pages at all, though they are a major part of Fusion.

## 4. What I have now built to match (module 4.2 pilot)
All pages are on the white Fusion stage with round badges and real cut-out pictures:
- **Hub explorer** (`hub`): Driving tools hub with four play buttons (hammers, screwdrivers, spanners, punches). Each opens real tool pictures joined by lines; Next unlocks when all four are opened.
- **Guide story** (`story`): a cut-out teacher guide with speech bubbles; badges build a timeline; the KICD notes appear as a card at the end.
- **Simulation** (`sim`): a "Workbench" window. The learner picks the right tool for a job; a red box and tick confirm it; a wrong pick shakes and explains.
- **Game** (`fgame`, "Tool Rush"): follows Fusion's activity pattern. The guide first runs a demo round, then the learner plays 8 timed rounds with a speech-bubble reaction to every answer, a score, a streak and up to three stars.
- **Directed scenes** (`beats`, engine14) for the notes pages, and an automatic layout step that nudges items apart so pictures and text do not overlap; a layout checker (`tools/lay.sh`) reports clashes.

## 5. How to build the rest to the same standard
1. **Pick an object list per module** and fetch one clean picture of each: search the web (in-house use), then remove the background with the free `rembg` model (`scripts/cutout-rembg.py`). Review every cutout; redo bad ones.
2. **Gather a cast** of cut-out people (a teacher, a boy, a girl, a worker) to act as guides.
3. **Write each module in four to six Fusion page types**: a title story, a hub explorer, a timeline or burst, a simulation (a practice that mirrors the real task), a demo-then-try game, and a short quiz. Keep the KICD notes as the card at the end of each page so coverage stays complete (`scripts/audit-g9.py` checks this).
4. **Give each page its own composition**, not the same grid. Use the layout checker before showing anything.
5. **Process per module:** pick pictures → cut out → write pages → run the layout and playthrough tests → screenshots for the user → fix.
6. **Estimate:** the 4.2 pilot is about 4 new pages plus the game. The 13 Grade 9 modules need roughly 5–8 hand-composed pages each, so this is large but repeatable, and the engine is now in place.

## 6. Open risks
- Cutout quality varies; people photos and shadows need review.
- Web pictures are used in-house only. If the app is ever shared, each picture's source (logged in `art/web-sources.json`) must be replaced or cleared.
- I have not yet viewed every one of Fusion's 1,717 screens, only the catalogue, Unit 1.1 in full, and a 51-screen sample, because rendering all of them on this machine would take many hours.
- Grades 8 and 7 are not started.
