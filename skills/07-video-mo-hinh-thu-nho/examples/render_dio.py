import sys, os
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import dio, dio_story as ms
os.makedirs("/home/claude/work/dclips", exist_ok=True)
for i in [int(a) for a in sys.argv[1].split(",")]:
    dio.render_scene(ms.S[i], ms.DUR[i], f"/home/claude/work/dclips/c{i}.mp4"); print("done", i, flush=True)
