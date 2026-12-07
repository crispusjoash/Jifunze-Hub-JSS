#!/bin/bash
# Runs the finishing steps for all the subjects in the order they depend on each other, then checks every content folder.
#   scripts/finish-all.sh            post-processing only (modules as currently built)
#   scripts/finish-all.sh --rebuild  rebuild every module from its source first (slow), then post-process
# Order and why:
#   1. build            build scripts overwrite the module JSON, so they must come first (--rebuild is best effort and was not run end to end)
#   2. rv-enrich        completes every revision note and adds the labelled key-point diagrams (Kiswahili gets Swahili captions)
#   3. apply-pics       pictures (Grade 9 plan, then Grade 8, then Grade 7 from art/pic-plan-g7.json that make-plan-g7.py merges from the per-subject fragments, see art/G7-PICTURES.md); it needs the revision paragraphs from step 2 and leaves worked-example boards alone
#   4. add-worked       worked examples and model answers (boards, cards, revision notes); after the pictures so no picture beat lands inside them
#   4c. apply-linedraw    black-and-white line drawings (art/web/cut/ld_*, made by node scripts/linedraw.js) on cards and 'Draw it' figures in revision notes
#   4b. apply-pics-cards  every notes card (including the worked-example cards) gets pictures beside the notepad
#   5. swlabels         Swahili names for picture labels, captions, titles and intros in the Kiswahili modules
#   6. mathcheck        layout check of every content folder (text or lines off the board, unreadable beats)
cd "$(dirname "$0")/.." || exit 1
export PYTHONIOENCODING=utf-8
set -e
if [ "$1" = "--rebuild" ]; then
  for k in sw en cre ire hre ar9 ar7 ar8 zh9 zh7 zh8 de9 de7 de8 fr9 fr7 fr8; do python scripts/build-lang.py $k > /dev/null; done
  for b in build-arts build-sci build-agri build-ss; do python scripts/$b.py > /dev/null; done
  bash scripts/rebuild-g9.sh
  python scripts/build-math.py > /dev/null
  python scripts/build-math8.py > /dev/null
  python scripts/build-math7.py > /dev/null
  for k in cre7 ire7 hre7 ss7 en7 en8 sw7 sw8 cre8 ire8 hre8 ss8 pt7 pt8 ag8 ag7 is8 is7 cas8 cas7; do python scripts/build-lang.py $k > /dev/null; done
fi
python scripts/rv-enrich.py
python scripts/apply-pics.py
python scripts/apply-pics.py 8
python scripts/make-plan-g7.py > /dev/null
python scripts/apply-pics.py 7
python scripts/add-worked.py
python scripts/scidia.py
python scripts/apply-pics-cards.py
python scripts/apply-linedraw.py
python scripts/apply-mirrors.py
python scripts/apply-solids.py
python scripts/prune-pics.py
python scripts/add-rev-diagrams.py
python scripts/apply-g9-review.py
python scripts/apply-pic-review.py
python scripts/swlabels.py
python scripts/retitle.py
python scripts/audit-pics.py --fix
python scripts/apply-pic-fill.py
python scripts/fix-question-data.py
python scripts/balance-truefalse.py
python scripts/fix-drawing-cards.py
python scripts/rebuild-grade8-frames.py --grades 7 8 9
python scripts/build-pretech-strand1.py
node scripts/build-visual-support.cjs
python scripts/repair-visual-demonstrations.py
python scripts/build-jss-models.py
python scripts/repair-language-display.py
python scripts/repair-language-alignment.py
python scripts/repair-topic-coverage.py
python scripts/build-guided-practice.py
python scripts/repair-content-structures.py
python scripts/repair-worked-references.py
python scripts/repair-reference-context.py
python scripts/build-atom-study-cards.py
python scripts/sync-card-revisions.py
python scripts/repair-quiz-references.py
python scripts/repair-assessment-outcomes.py
python scripts/repair-maths-table-display.py
node scripts/build-reviewed-context-visuals.cjs
python scripts/apply-context-review.py
python scripts/repair-release-content.py
python scripts/repair-board-text.py --apply
python scripts/repair-content-structures.py
python scripts/sync-card-revisions.py
python scripts/rebuild-grade8-frames.py --grades 7 8 9 --files-from test_screenshots/release-repairs/board-text.json
node scripts/linedraw.js
node scripts/build-anatomy-diagrams.cjs
node scripts/build-maths-tables.cjs
node scripts/test-maths-core.cjs
python scripts/repair-anatomy-references.py
python scripts/build-jss-note-visuals.py
python scripts/build-jss-review-index.py
python scripts/validate-cards.py
python scripts/validate-release-repairs.py
python scripts/audit-repair-coverage.py
set +e
bad=0
for d in content/grade7/* content/grade8/* content/grade9/*; do
  name=$(basename "$d"); [ "$name" = "_prekit" ] && continue
  out=$(CHECK_DIR=../${d#content/} python scripts/mathcheck.py 2>&1 | grep -v " 0 problems")
  if [ -n "$out" ]; then echo "== $d"; echo "$out" | head -20; bad=1; fi
done
[ $bad = 0 ] && echo "ALL FOLDERS CLEAN" || echo "SOME FOLDERS HAVE LAYOUT PROBLEMS (see above)"
exit $bad
