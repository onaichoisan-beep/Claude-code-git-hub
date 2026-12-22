#!/bin/bash
# build.sh <episode>  -> eps/<episode>/bundle.js
cd "$(dirname "$0")"; npx esbuild lib/main.js --bundle --minify --alias:episode=./eps/$1/ep.js --loader:.json=json --outfile=eps/$1/bundle.js --log-level=warning
