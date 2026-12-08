import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import phong_menly as pm
from papercut import render_video
out = sys.argv[1]; q = sys.argv[2] if len(sys.argv) > 2 else "final"
render_video(pm.build(), out, quality=q)
print("xong", out)
