#!/bin/bash
# sh.sh <fractions> <ep...>   refresh imports, make sheets for several episodes at once, join them in /tmp/join.png
cd "$(dirname "$0")/.."; q=$1; shift
for e in "$@"; do (python3 lib/mkep.py $e -; ./sheet.sh $e $q 2>&1 | grep -E "rror|frames" -A3 | head -6) & done; wait
python3 lib/keys.py "$@"
python3 /tmp/join.py /tmp/join.png "$@"
