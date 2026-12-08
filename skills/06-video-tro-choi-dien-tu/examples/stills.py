import sys, os
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import px, px_story as ms
from PIL import Image
pick = [(0, 9.0), (1, 9.0), (2, 8.5), (3, 9.0), (4, 7.5), (5, 8.5)]
if len(sys.argv) > 1: pick = [(int(a.split(":")[0]), float(a.split(":")[1])) for a in sys.argv[1].split(",")]
ims = []
for i, t in pick:
    px.still(ms.S[i], f"/home/claude/work/p_{i}_{t}.png", t); ims.append(Image.open(f"/home/claude/work/p_{i}_{t}.png").resize((360, 640)))
Wd = Image.new("RGB", (360 * len(ims), 640)); [Wd.paste(im, (k * 360, 0)) for k, im in enumerate(ims)]; Wd.save("/home/claude/work/p_sheet.png")
