import sys, os
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import kin, kin_story as ms
from PIL import Image
pick = [(i, 8.0) for i in range(len(ms.S))]
if len(sys.argv) > 1: pick = [(int(a.split(":")[0]), float(a.split(":")[1])) for a in sys.argv[1].split(",")]
ims = []
for i, t in pick:
    kin.still(ms.S[i], f"/home/claude/work/k10_{i}_{t}.png", t); ims.append(Image.open(f"/home/claude/work/k10_{i}_{t}.png").resize((360, 640)))
Wd = Image.new("RGB", (360 * len(ims), 640)); [Wd.paste(im, (k * 360, 0)) for k, im in enumerate(ims)]; Wd.save("/home/claude/work/k10_sheet.png")
