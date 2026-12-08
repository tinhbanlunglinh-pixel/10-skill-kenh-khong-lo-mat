import subprocess, sys, os, shutil
S = 10.4; D = [S]*5 + [12.0]
spec = [("intro", 0, 0, 1.2, 29), ("rem", 1, .6, .8, 34), ("song", 2, .6, .8, 34), ("quat", 3, .5, .9, 34), ("cua", 4, .7, .8, 36), ("mat", 5, .7, 1.1, 43)]
def run(cmd): subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + cmd, check=True)
os.makedirs("pieces", exist_ok=True)
# 1) cat cung cac canh tai moc loi dan
inp = []; flt = ""
for i in range(6): inp += ["-i", "clips/s%d.mp4" % i]
for i in range(6): flt += "[%d:v]trim=0:%s,setpts=PTS-STARTPTS,fps=24[v%d];" % (i, D[i], i)
flt += "".join("[v%d]" % i for i in range(6)) + "concat=n=6:v=1:a=0[b]"
run(inp + ["-filter_complex", flt, "-map", "[b]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "15", "-pix_fmt", "yuv420p", "base.mp4"])
# 2) cac doan: khong chuyen canh (copy lai) + doan co phu PNG
enc = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-r", "24"]
lst = []; cur = 0.0; idx = 0
for k, (kind, i, c, r, nf) in enumerate(spec):
    start = 0.0 if kind == "intro" else i * S - c
    if start - cur > 1e-3:
        f = "pieces/p%02d.mp4" % idx; idx += 1
        run(["-ss", "%.4f" % cur, "-t", "%.4f" % (start - cur), "-i", "base.mp4"] + enc + [f]); lst.append(f)
    f = "pieces/p%02d.mp4" % idx; idx += 1
    run(["-ss", "%.4f" % start, "-t", "%.4f" % (nf / 24.0), "-i", "base.mp4", "-framerate", "24", "-i", "tr/t%d/f%%03d.png" % k,
         "-filter_complex", "[0:v]format=rgba[a];[1:v]format=rgba[b];[a][b]overlay=format=auto:shortest=1,format=yuv420p[o]", "-map", "[o]"] + enc + [f]); lst.append(f)
    cur = start + nf / 24.0
if 64.0 - cur > 1e-3:
    f = "pieces/p%02d.mp4" % idx; run(["-ss", "%.4f" % cur, "-i", "base.mp4"] + enc + [f]); lst.append(f)
open("pieces/list.txt", "w").write("".join("file '%s'\n" % os.path.basename(x) for x in lst))
run(["-f", "concat", "-safe", "0", "-i", "pieces/list.txt", "-i", "mix7.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", sys.argv[1]])
print("ok")
