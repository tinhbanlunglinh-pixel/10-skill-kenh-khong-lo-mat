import sys, os
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import mg, mg_story2 as ms
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
for i in map(int, sys.argv[2].split(",")):
    mg.render_scene(ms.S[i], ms.DUR[i], os.path.join(out, "s%d.mp4" % i)); print("clip", i, flush=True)
