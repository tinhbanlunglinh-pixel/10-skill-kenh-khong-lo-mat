import sys, os
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import ui, ui_story as ms
os.makedirs("/home/claude/work/uclips", exist_ok=True)
for i in [int(a) for a in sys.argv[1].split(",")]:
    ui.render_scene(ms.S[i], ms.DUR[i], f"/home/claude/work/uclips/c{i}.mp4"); print("done", i, flush=True)
