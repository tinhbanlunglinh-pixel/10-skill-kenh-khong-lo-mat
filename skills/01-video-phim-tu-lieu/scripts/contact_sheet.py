#!/usr/bin/env python3
"""Trich khung hinh tu video va ghep thanh mot tam de kiem tra nhanh.
Dung: python3 contact_sheet.py video.mp4 out.png [so_khung=8]"""
import subprocess, sys, tempfile, os
from PIL import Image

video, out = sys.argv[1], sys.argv[2]
n = int(sys.argv[3]) if len(sys.argv) > 3 else 8
dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", video]))
tmp = tempfile.mkdtemp()
ims = []
for i in range(n):
    t = dur * (i + .5) / n
    p = os.path.join(tmp, "f%d.png" % i)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(t), "-i", video, "-frames:v", "1", "-vf", "scale=360:-1", p], check=True)
    ims.append(Image.open(p))
w, h = ims[0].size
cols = min(n, 4); rows = (n + cols - 1) // cols
sheet = Image.new("RGB", (w * cols, h * rows), "white")
for i, im in enumerate(ims):
    sheet.paste(im, ((i % cols) * w, (i // cols) * h))
sheet.save(out)
print("da luu", out)
