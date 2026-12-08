import sys, os
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import wb, wb_story as ms
from PIL import Image
pick = [(0, 9.0), (1, 8.9), (2, 8.5), (3, 8.0), (4, 6.5), (5, 8.5)]
if len(sys.argv) > 1: pick = [(int(a.split(":")[0]), float(a.split(":")[1])) for a in sys.argv[1].split(",")]
ims = []
for i, t in pick:
    wb.still(ms.S[i], f"/home/claude/work/w_{i}.png", t); ims.append(Image.open(f"/home/claude/work/w_{i}.png").resize((360, 640)))
Wd = Image.new("RGB", (360 * len(ims), 640)); [Wd.paste(im, (k * 360, 0)) for k, im in enumerate(ims)]; Wd.save("/home/claude/work/w_sheet.png")
