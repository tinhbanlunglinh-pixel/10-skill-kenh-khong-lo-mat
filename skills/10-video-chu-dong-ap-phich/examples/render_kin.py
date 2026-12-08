import sys, os
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import kin, kin_story as ms
os.makedirs("/home/claude/work/kclips", exist_ok=True)
for i in [int(a) for a in sys.argv[1].split(",")]:
    kin.render_scene(ms.S[i], ms.DUR[i], f"/home/claude/work/kclips/c{i}.mp4"); print("done", i, flush=True)
