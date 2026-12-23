#!/bin/sh
# SVG を PNG に書き出す。使い方：sh render_all.sh [図の名前 ...]（名前を省くと、すべて書き出す）
cd "$(dirname "$0")"
if [ $# -eq 0 ]; then set -- $(ls *.svg | grep -v -- '-narrow.svg' | sed 's/\.svg$//'); fi
for n in "$@"; do echo "$n.svg"; echo "$n-narrow.svg"; done |
  xargs -P 6 -I{} sh -c 'f="{}"; node render.js "$f" "../docs/img/${f%.svg}.png"'
