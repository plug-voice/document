#!/bin/sh
# すべての SVG を PNG に書き出す。使い方：sh render_all.sh
cd "$(dirname "$0")"
ls *.svg | sed 's/\.svg$//' | xargs -P 4 -I{} node render.js {}.svg ../docs/img/{}.png
