# Grade 7 pictures: how to add one

Grade 7 (every subject except mathematics) is planned like Grade 8: every topic gets a lead picture beat, a picture after each content beat, pictures on every notes card and a figure after each revision paragraph.
`scripts/make-plan-g7.py` builds `art/pic-plan-g7.json` (the plan the scripts read) from the existing picture pool plus per-subject fragments, and writes `art/g7-new-pics-needed.tsv`,
the list of topics that still lack fitting pictures (subject, module, topic, key, what the picture should show, svg|photo).

Subject codes: `sci` Integrated Science, `agri` Agriculture and Nutrition, `ss` Social Studies, `sw` Kiswahili, `en` English, `cre` CRE, `hre` HRE, `ire` IRE, `pt` Pre-Technical, `cas` Creative Arts and Sports.

## Workflow for one new picture

1. **Pick the rows** for your subject from `art/g7-new-pics-needed.tsv` (the `key` column is a suggestion; use a short lower-case key that is not already a file `art/web/cut/x_<key>.png`).
2. **Draw or fetch it**
   * *svg*: add a drawing to a new file `scripts/svg-pics-g7-<code>.js` in the style of `scripts/svg-pics-g8.js` / `svg-pics-g8b.js` (see `art/STYLE.md`), render with `node scripts/render-svg.js`.
   * *photo*: only properly licensed images: Wikimedia Commons CC0, public domain or CC-BY / CC-BY-SA (`scripts/fetch-commons.js`).  Never use an image with an unclear licence.
3. **Cut the background out**: `python scripts/cutout-rembg.py` (or `scripts/cut-pics.py`).  The result must be a transparent PNG at `art/web/cut/x_<key>.png`.  Look at it: no halo, no cropped subject, the thing the label says.
4. **Log the licence** for fetched images in `art/licence-log.json` (key, title, author, source URL, licence).  SVG drawings that you made need no entry.
5. **Plan fragment**: add the picture to `art/pic-plan-g7-<code>.json` (one file per subject so sessions never edit the same file):

   ```json
   {
     "pics":  {"crystals": {"label": "Salt crystals", "label_sw": "Fuwele za chumvi"}},
     "kw":    {"crystals": "crystal crystallis evaporat salt"},
     "place": {"2-1": {"t2": ["crystals"]}}
   }
   ```
   * `label_sw` is required for Kiswahili (`sw`) topics; a Kiswahili module only uses pictures that have one.
   * `kw` is a space separated list of word stems (lower case, English and Kiswahili) that tell the scripts which beats and cards the picture suits.  Use specific words; common words are ignored.
   * `place` lists, per module id and topic id (`t1`, `t2` ...), the pictures that go first on that topic.  The pool fills the rest.
6. **Apply**: `python scripts/make-plan-g7.py` (check the counts and that your rows disappear from the TSV), then `bash scripts/finish-all.sh` (it ends with `ALL FOLDERS CLEAN`; `art/pic-mismatch.tsv` lists pictures the audit removed as not matching their text).
   For a quick check of one subject use `python scripts/make-plan-g7.py; python scripts/apply-pics.py 7; python scripts/apply-pics-cards.py`.

## Rules

* A picture is only used where its words appear in the topic: check `art/pic-audit-g7.tsv` (written by `apply-pics.py 7`) to see which key was placed on which beat and whether the choice was evidence based.
* New keys used only by Grade 7 are never offered to Grade 8 or Grade 9 sections, so their content does not change.
* Do not edit `app/engine.js`, the maths builders, or another session's fragment file.
