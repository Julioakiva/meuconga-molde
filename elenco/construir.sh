#!/bin/bash
# Junta o código dos personagens 3D (pasta src) num arquivo só: elenco/elenco3d.js. Só precisa rodar se mexer em src/.
set -e; cd "$(dirname "$0")"; [ -d node_modules/three ] || npm install --no-audit --no-fund
npx esbuild src/index.js --bundle --minify --format=iife --legal-comments=inline --outfile=elenco3d.js --log-level=warning
