#!/bin/bash
# build.sh <episode>  -> eps/<episode>/bundle.js
cd "$(dirname "$0")"; M=lib/main.js; [ -f eps/$1/main.js ] && M=eps/$1/main.js; npx esbuild $M --bundle --minify --alias:episode=./eps/$1/ep.js --loader:.json=json --outfile=eps/$1/bundle.js --log-level=warning
