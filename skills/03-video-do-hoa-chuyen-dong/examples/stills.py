import sys, os
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import mg, mg_story2 as ms
from PIL import Image
pick = [(0, 9.4), (1, 7.0), (2, 6.5), (3, 6.5), (4, 5.0), (5, 7.5)]
if len(sys.argv) > 1: pick = [(int(a.split(":")[0]), float(a.split(":")[1])) for a in sys.argv[1].split(",")]
ims = []
for i, t in pick:
    mg.still(ms.S[i], f"/home/claude/work/m_{i}.png", t); ims.append(Image.open(f"/home/claude/work/m_{i}.png").resize((360, 640)))
Wd = Image.new("RGB", (360 * len(ims), 640)); [Wd.paste(im, (k * 360, 0)) for k, im in enumerate(ims)]; Wd.save("/home/claude/work/m_sheet.png")
