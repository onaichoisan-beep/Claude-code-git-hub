#!/usr/bin/env bash
# One-time setup for the NEET-MBBS editing system in a fresh Claude cloud session.
# Usage: bash NEET-MBBS/setup.sh [scratch_dir]
set -euo pipefail
S=${1:-$HOME/neet-mbbs-work}
mkdir -p "$S/edit/fonts" "$S/assets"

# 1. Python env with the libraries the engine uses
if [ ! -x /opt/alab/bin/python ]; then python3 -m venv /opt/alab; fi
/opt/alab/bin/pip install -q numpy pillow pillow-heif soundfile librosa fonttools gdown

# 2. Fonts (Ubuntu from Google Fonts; Inter + Noto Color Emoji are usually preinstalled)
cd "$S/edit/fonts"
UA="Mozilla/5.0 (Windows NT 6.1) AppleWebKit/537.2 (KHTML, like Gecko) Chrome/22.0.1216.0 Safari/537.2"
get() { curl -sSfL "https://fonts.googleapis.com/css2?family=Ubuntu:$1" -A "$UA" | grep -o "https://[^)]*" | head -1; }
curl -sSfL -o m.woff  "$(get 'wght@500')"
curl -sSfL -o mi.woff "$(get 'ital,wght@1,500')"
/opt/alab/bin/python - <<'EOF'
from fontTools.ttLib import TTFont
for a, b in [("m.woff", "Ubuntu-Medium.ttf"), ("mi.woff", "Ubuntu-MediumItalic.ttf")]:
    t = TTFont(a); t.flavor = None; t.save(b)
EOF

# 3. Footage from the creator's Google Drive folder (~1.5 GB)
cd "$S/assets"
/opt/alab/bin/gdown --folder --continue "https://drive.google.com/drive/folders/1evPdvN3AHBinl2gRElAAk-G63sEwpc_7" || true
# 3b. New 2nd-year B-rolls (separate Drive folder), placed next to the old clips so the editor finds them
mkdir -p "$S/assets/_new" && cd "$S/assets/_new"
/opt/alab/bin/gdown --folder --continue "https://drive.google.com/drive/folders/1fqdEIq-4qI-3cpnVY7e2RuhUmEDxFiBQ" || true
for d in "$S/assets/_new"/*/; do [ -d "$d" ] && cp -rn "$d" "$S/assets/money spent/"; done

echo "Ready. Scratch dir: $S"
echo "Render: /opt/alab/bin/python -I videos/med-expenses/textedit.py <edit.py> \"$S/assets/money spent\" \"$S/edit\" out.mp4"
echo "Note: the ward clip needs re-blurring if used: videos/med-expenses/tools/blur_heads.py (makes WARD_blurred.mp4)."
