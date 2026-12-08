import sys, os
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import phong_menly3 as pm
from papercut import render_scene
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
scs = pm.build()
for i in map(int, sys.argv[2].split(",")):
    render_scene(scs[i], os.path.join(out, "s%d.mp4" % i), 24, "final"); print("clip", i, flush=True)
