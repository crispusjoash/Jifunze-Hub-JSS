#!/bin/bash
# Rebuilds the Grade 9 content in the right order (build scripts overwrite modules, later scripts layer the Fusion-style pages and revision notes on top).
cd "$(dirname "$0")/.."
python scripts/build-s4.py && python scripts/build-s5.py && python scripts/enrich-g9.py
python scripts/pilot-42.py && python scripts/pilot-fusion.py && python scripts/fusion41.py && python scripts/notes42.py && python scripts/notes41.py && python scripts/slides4.py
python scripts/audit-g9.py | tail -2
python scripts/photoparts.py
python scripts/kit41.py
python scripts/kitmod.py
python scripts/revision.py
