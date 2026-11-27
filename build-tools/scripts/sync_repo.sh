#!/bin/bash
# copy build tooling + hand-made data (classifications, markschemes) into the repo
S=/tmp/claude-0/-home-user-MATHS/c74cec73-a361-5bf9-b107-03993ef57cb9/scratchpad
D=/home/user/MATHS/build-tools
mkdir -p $D
cp -r $S/scripts $S/class $S/ms $D/
cp $S/PROGRESS.md $S/official_ms.json $S/pp_dups.json $S/rv_dups.json $D/ 2>/dev/null
rm -rf $D/scripts/__pycache__
