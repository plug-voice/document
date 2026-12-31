#!/usr/bin/env python3
"""画面の画像（タイル）を横に並べて、1枚にする。 sheet.py <shotsのフォルダ> <出力> [開始 終了] [縮小率]"""
import sys, glob
from PIL import Image
d, out = sys.argv[1], sys.argv[2]
a = int(sys.argv[3]) if len(sys.argv) > 3 else 1; b = int(sys.argv[4]) if len(sys.argv) > 4 else 99
sc = float(sys.argv[5]) if len(sys.argv) > 5 else 0.5
fs = sorted(glob.glob(d + '/*.phone.*.png'))[a - 1:b]
ims = [Image.open(f).convert('RGB') for f in fs]
ims = [i.resize((int(i.width * sc), int(i.height * sc)), Image.LANCZOS) for i in ims]
W = sum(i.width for i in ims) + 16 * (len(ims) - 1); H = max(i.height for i in ims)
c = Image.new('RGB', (W, H), (200, 200, 200)); x = 0
for i in ims: c.paste(i, (x, 0)); x += i.width + 16
c.save(out); print(out, c.size, len(fs))
