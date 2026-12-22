#!/bin/bash
# bundles src/main.js -> src/bundle.js (needs: npm i three@0.170 esbuild)
cd "$(dirname "$0")"; npx esbuild src/main.js --bundle --minify --loader:.json=json --outfile=src/bundle.js --log-level=warning
