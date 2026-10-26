# How Fusion ICT presents notes, and how Jifunze Hub should match it

## How this was found (fast method)
- Fusion keeps every screen's text in an XML file, and the variable names say which element shows it (`ScreenText`, `speechText_param`, `step_infoText_param`, `HintText`, `bulletArrayText`, `mcqQuestion` ...). `E:\JifunzeHub\tools\fview\xmlscan.py` classifies all **1,568 screens** of the Internet (IIE), Computer Basics (UCB) and Word courses in seconds (results in `xmlscan.json`).
- A sample of real screens was played in Ruffle (`E:\JifunzeHub\tools\fview`: `serve.js` read-only viewer, `drive.js` / `walk.js` Electron drivers, `sheet.py` contact sheets; captures in `shots/`). Fusion files were only read.
- Word's main movie stalls at 62% in Ruffle; its screens are counted from the XML only.

## Fusion's screen families (share of all 1,568 screens)
| # | Family | Share | What it looks like |
|---|---|---|---|
| 1 | **Notepad + acting picture** | ~53% | Tall notepad card on the left (decorated header strip, 2-4 short sentences, glossary words coloured and clickable). One large picture on the right that *acts out* each sentence: the text advances one idea per screen while the same picture changes (laptops light up in turn, links are drawn, a part is highlighted). |
| 2 | **Callouts on a picture** (step info boxes at coordinates) | ~16% | One big picture; each click/Next opens an info box at a set position pointing at a spot. Includes the **guided explore cluster**: pictures around a centre image, the next one ringed red, clicked ones ringed green, text box updates, Next unlocks when all are seen. |
| 3 | **Show me** (watch a demonstration) | ~8% | The task is performed on screen step by step with callouts (software simulations in Fusion). |
| 4 | **Try it** (do it yourself, with a Hint button) | ~7% | The learner performs the same steps; Hint shows where to click. |
| 5 | Quick questions (MCQ) | ~4% | Already in Jifunze Hub. |
| 6 | **Bullet reveal panel** | ~4% | "In this module, you will learn to:" / key points revealed one at a time on a panel over a scene. |
| 7 | **Story scene** ("What's happening now?") | ~3% | Opens every topic: a character in a sketch-burst room with a speech bubble sets up the problem; next screen a notepad explains what the learner will find out. |
| 8 | **Two-part text** (a/b) | ~3% | Two text blocks side by side or one after the other, for comparisons. |
| 9 | **Your Activity Zone** | end of every topic | An applied task: instruction panel + picture. |
| 10 | Module game, module assessment | per module | Tree game, buzzer prizes, Hangman, Millionaire (all four now in Jifunze Hub). |

Every topic follows the same rhythm: **story -> several notepad/acting-picture screens -> an explore or callout screen -> show me / try it -> Activity Zone -> Quick questions.** The variety comes from mixing families inside each topic, not from decoration.

## Where Jifunze Hub differs today
- Notes use one layout (the Welcome slide): all bullets on one screen and a cluster of small pictures. Fusion puts **one idea per screen with one big picture that changes**.
- No guided explore clusters, callout screens, Show me / Try it pairs, two-part comparisons or Activity Zones in the notes.

## Recommendation
Build a small "presentation kit" of page kinds, then let the build scripts choose the kind from the type of content, so every topic mixes them the way Fusion does:

| Jifunze content | Fusion family to use |
|---|---|
| Definition / explanation | 1 Notepad + acting picture (split the bullets into 3-5 screens; the picture highlights or animates the part each sentence talks about) |
| Parts of a tool, items in a group | 2 Callouts on a picture, or the guided explore cluster |
| How to use a tool / a procedure | 3 Show me (photo steps with callouts) then 4 Try it (put the steps in order on the picture, Hint button) |
| Lists (objectives, care rules, importance) | 6 Bullet reveal panel |
| Comparisons (holding vs driving, good vs poor care) | 8 Two-part text |
| Topic opener | 7 Story scene (1-2 screens, a Kenyan setting; a scenario, not a demonstration) |
| KICD suggested learning experiences | 9 Activity Zone |

Order of work: build the kit (6 new page kinds), pilot it on module 4.1, review together, then convert the other 12 modules with scripts.
