import sys, os
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import phong_menly3 as pm
from papercut import render_video
q = sys.argv[2] if len(sys.argv) > 2 else "final"
render_video(pm.build(), sys.argv[1], quality=q, transitions=pm.TRANS, fades=pm.FADES)
print("xong", sys.argv[1])
