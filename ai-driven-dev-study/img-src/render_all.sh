#!/bin/sh
# すべての SVG を PNG に書き出す。使い方：sh render_all.sh
cd "$(dirname "$0")"
for f in *.svg; do node render.js "$f" "../docs/img/${f%.svg}.png"; done
