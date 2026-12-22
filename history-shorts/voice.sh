#!/bin/bash
# voice.sh <episode>   needs KPY (python with kokoro-onnx) and KDIR (folder with the kokoro model files)
cd "$(dirname "$0")"; ${KPY:-python3} lib/make_vo.py eps/$1 ${KDIR:?} && python3 lib/align.py eps/$1
