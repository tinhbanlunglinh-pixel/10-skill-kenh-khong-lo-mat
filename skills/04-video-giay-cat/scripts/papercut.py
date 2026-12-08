#!/usr/bin/env python3
"""
papercut.py - bo may dung video phong cach THU CONG GIAY CAT bang code.

Y tuong: moi canh la nhieu "lop giay" (SVG) xep chong len nhau, co bong do that,
nen sang tu phia sau. May quay (camera) troi cham + parallax: lop xa di chuyen it,
lop gan di chuyen nhieu. Khong can cong cu anh/video ben ngoai.

Yeu cau: python3, playwright (chromium/google-chrome), ffmpeg.

Dung nhu thu vien:
    from papercut import Scene, render_video
    sc = Scene(duration=8, palette="hoang_hon")
    sc.add("doi_xa", sc.hills(900, 120, ramp=1), depth=0.15)
    sc.caption("Chieu que", 0.5, 7.5)
    render_video([sc], "out.mp4")

Chay thu:   python3 papercut.py demo --out demo.mp4 --quality draft
"""
import argparse, asyncio, json, math, os, random, shutil, subprocess, sys, tempfile

W_DEFAULT, H_DEFAULT = 1080, 1920
CHROME_CANDIDATES = ["/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser"]

# ---------------------------------------------------------------- palettes
# ramp: 5 mau lop giay tu XA -> GAN (xa sang va nhat, gan toi va dam). ink: mau dam nhat.
PALETTES = {
    "hoang_hon": dict(bg=["#ffe9a8", "#f0a948", "#9a4a14"], ramp=["#f3b45e", "#d98a33", "#a85a1c", "#6c3210", "#341706"],
                      ink="#2d1608", glow="#fff6d0", accent="#7a2f0e", cream="#fff1cf", shadow="#3a1600"),
    "binh_minh": dict(bg=["#fff2dc", "#f6b79a", "#9c6a8e"], ramp=["#f6bfa3", "#dc8f88", "#ad5f78", "#74406a", "#3c2046"],
                      ink="#2b1633", glow="#fff8e6", accent="#c64a52", cream="#fff5e8", shadow="#2a1030"),
    "dem": dict(bg=["#3b4a8f", "#1f2a63", "#0c1235"], ramp=["#4e62b0", "#384b8c", "#263869", "#16224a", "#080e26"],
                ink="#060a1c", glow="#fff3c4", accent="#ffd36b", cream="#f1ecd8", shadow="#02040f"),
    "rung": dict(bg=["#e9f3b8", "#8fbf5a", "#2f6a3a"], ramp=["#9fcf6a", "#6fae4e", "#3f8a43", "#276a35", "#123d22"],
                 ink="#0b2214", glow="#fbffd6", accent="#e8b23a", cream="#f6f8dc", shadow="#06180c"),
}


class Scene:
    """Mot canh: nen sang + cac lop giay + chu thich. Toa do mac dinh 1080x1920."""

    def __init__(self, duration=8.0, palette="hoang_hon", size=(W_DEFAULT, H_DEFAULT),
                 pan=(-30, 30), zoom=(1.0, 1.08), seed=1, look="paper", shake=0):
        self.W, self.H = size
        self.duration = float(duration)
        self.pal = PALETTES[palette] if isinstance(palette, str) else palette
        self.pan, self.zoom = pan, zoom
        self.layers, self.captions = [], []
        self.look, self.shake = look, shake      # look: "paper" (giay cat) | "doc" (phim tu lieu)
        self.rng = random.Random(seed)

    # ---- khai bao ----------------------------------------------------
    def add(self, name, svg, depth=0.5, sway=None, flicker=None, pivot=None):
        """depth 0=xa nhat(it di chuyen) .. 1=gan nhat(di chuyen nhieu).
        sway={'amp':px,'rot':do,'period':giay,'phase':0}  flicker={'amp':0..1,'period':giay}
        pivot=(x,y) tam xoay trong toa do lop (vd goc tre)."""
        self.layers.append(dict(name=name, svg=svg, depth=depth, sway=sway or {}, flicker=flicker or {},
                                pivot=pivot or (self.W / 2, self.H)))
        return self

    def caption(self, text, t0, t1, y=None, size=64):
        self.captions.append(dict(text=text, t0=t0, t1=t1, y=y if y is not None else self.H - 330, size=size))
        return self

    def stamp(self, text, t0, t1):
        """Dong thong tin goc tren-trai (kieu phim tu lieu): vd '01 · QUE NHA'."""
        self.captions.append(dict(text=text, t0=t0, t1=t1, y=150, size=30, kind="stamp"))
        return self

    # ---- ham ve san (tra ve chuoi SVG) ------------------------------
    def c(self, i):  # mau lop giay theo bac 0(xa)..4(gan)
        return self.pal["ramp"][max(0, min(4, i))]

    def hills(self, y, amp, ramp=1, seed=None, bumps=3.0, highlight=True):
        """Doi nui la lop giay cat long luon. y = muc nen, amp = do cao song."""
        r = random.Random(seed if seed is not None else self.rng.random())
        W, H = self.W, self.H
        ph = [r.uniform(0, 6.28) for _ in range(3)]
        pts = []
        for x in range(-40, W + 80, 20):
            k = x / W
            h = (math.sin(k * bumps * 3.14 + ph[0]) * .55 + math.sin(k * bumps * 6.9 + ph[1]) * .3 + math.sin(k * 13 + ph[2]) * .15)
            pts.append((x, y - amp * (h * .5 + .5)))
        d = "M-40 %d " % (H + 60) + " ".join("L%d %.1f" % p for p in pts) + " L%d %d Z" % (W + 80, H + 60)
        out = '<path d="%s" fill="%s"/>' % (d, self.c(ramp))
        if highlight:
            edge = "M" + " L".join("%d %.1f" % p for p in pts)
            out += '<path d="%s" fill="none" stroke="#fff" stroke-opacity=".28" stroke-width="4" transform="translate(0 2)"/>' % edge
        return out

    def sun(self, cx, cy, r, halo=True):
        o = ""
        if halo:
            o += '<circle cx="%d" cy="%d" r="%d" fill="%s" opacity=".22"/>' % (cx, cy, r * 1.9, self.pal["glow"])
            o += '<circle cx="%d" cy="%d" r="%d" fill="%s" opacity=".4"/>' % (cx, cy, r * 1.4, self.pal["glow"])
        return o + '<circle cx="%d" cy="%d" r="%d" fill="%s"/>' % (cx, cy, r, self.pal["glow"])

    def moon(self, cx, cy, r):
        """Trang luoi liem bang mask (khong de lo mau nen)."""
        mid = "mm%d_%d" % (cx, cy)
        o = ('<mask id="%s"><rect x="%d" y="%d" width="%d" height="%d" fill="#fff"/><circle cx="%.0f" cy="%.0f" r="%.0f" fill="#000"/></mask>'
             % (mid, cx - r * 3, cy - r * 3, r * 6, r * 6, cx + r * .42, cy - r * .12, r * .82))
        o += '<circle cx="%d" cy="%d" r="%d" fill="%s" opacity=".14"/>' % (cx, cy, r * 2.1, self.pal["glow"])
        o += '<circle cx="%d" cy="%d" r="%d" fill="%s" opacity=".2"/>' % (cx, cy, r * 1.5, self.pal["glow"])
        return o + '<circle cx="%d" cy="%d" r="%d" fill="%s" mask="url(#%s)"/>' % (cx, cy, r, self.pal["glow"], mid)

    def stars(self, n=40, y0=60, y1=900, seed=3):
        r = random.Random(seed); o = ""
        for _ in range(n):
            x, y, s = r.uniform(30, self.W - 30), r.uniform(y0, y1), r.uniform(7, 16)
            o += '<path d="M%.0f %.0f L%.0f %.0f L%.0f %.0f L%.0f %.0f Z" fill="%s"/>' % (x, y - s, x + s * .38, y, x, y + s, x - s * .38, y, self.pal["glow"])
        return o

    def cloud(self, x, y, s=1.0, ramp=0):
        o = '<g transform="translate(%d %d) scale(%.2f)" fill="%s">' % (x, y, s, self.c(ramp))
        for cx, cy, r in [(0, 0, 60), (70, -26, 76), (150, -4, 62), (210, 10, 46), (-52, 14, 40)]:
            o += '<circle cx="%d" cy="%d" r="%d"/>' % (cx, cy, r)
        return o + '<rect x="-80" y="10" width="330" height="56" rx="28"/></g>'

    def bamboo(self, x, height=1500, w=34, nodes=9, lean=0, leaves=True, ramp=4, seed=None):
        r = random.Random(seed if seed is not None else x)
        col, ink = self.c(ramp), self.pal["ink"]
        top = self.H - height
        o = '<g fill="%s"><rect x="%d" y="%d" width="%d" height="%d" rx="%d" transform="rotate(%.1f %d %d)"/>' % (col, x, top, w, height + 80, w // 3, lean, x, self.H)
        for k in range(1, nodes):
            yy = top + k * height / nodes
            o += '<rect x="%d" y="%d" width="%d" height="14" rx="6" fill="%s" transform="rotate(%.1f %d %d)"/>' % (x - 4, yy, w + 8, ink, lean, x, self.H)
        o += "</g>"
        if leaves:
            for k in range(1, nodes, 2):
                yy = top + k * height / nodes
                side = 1 if (k // 2) % 2 == 0 else -1
                for j in range(3):
                    a = side * (20 + j * 22) + r.uniform(-10, 10) + (0 if side > 0 else 180)
                    L = r.uniform(150, 230)
                    o += '<path d="M%d %d q%.0f -%.0f %.0f 0 q-%.0f %.0f -%.0f 0Z" fill="%s" transform="rotate(%.0f %d %d)"/>' % (
                        x + w / 2, yy, L * .5, L * .2, L, L * .5, L * .2, L, col, a - 90 if side > 0 else a - 90, x + w / 2, yy)
        return o

    def grass(self, y=None, ramp=4, h=130, step=22):
        y = y if y is not None else self.H
        r = random.Random(7); o = '<g fill="%s">' % self.c(ramp)
        for x in range(-20, self.W + 40, step):
            hh = h * r.uniform(.55, 1.25)
            o += '<path d="M%d %d Q%d %d %d %d Q%d %d %d %d Z"/>' % (x, y + 40, x + 5, y - hh / 2, x + 12 + r.uniform(-8, 12), y - hh, x + 18, y - hh / 2, x + 26, y + 40)
        return o + "</g>"

    def kite(self, x, y, s=1.0, tail=True):
        ac, cr = self.pal["accent"], self.pal["cream"]
        o = '<g transform="translate(%d %d) scale(%.2f)"><path d="M0 -100 L62 0 L0 135 L-62 0Z" fill="%s"/><path d="M0 -100 V135 M-62 0 H62" stroke="%s" stroke-width="5"/><path d="M0 -55 L28 0 L0 55 L-28 0Z" fill="%s"/>' % (x, y, s, ac, cr, cr)
        if tail:
            o += '<path d="M0 135 q-34 70 8 140 q34 56 -8 120" stroke="%s" stroke-width="4" fill="none"/>' % self.pal["ink"]
            for i, (tx, ty) in enumerate([(-8, 205), (4, 285), (-6, 360)]):
                o += '<path d="M%d %d l22 -12 l0 26Z" fill="%s"/>' % (tx, ty, ac)
        return o + "</g>"

    def lantern(self, x, y, s=1.0):
        return ('<g transform="translate(%d %d) scale(%.2f)"><circle r="110" fill="url(#lglow)"/><rect x="-26" y="-34" width="52" height="72" rx="22" fill="%s"/>'
                '<rect x="-12" y="-44" width="24" height="12" rx="4" fill="%s"/><path d="M-10 38 v26 M0 38 v34 M10 38 v26" stroke="%s" stroke-width="4"/></g>') % (
            x, y, s, self.pal["accent"], self.pal["ink"], self.pal["accent"])

    def birds(self, x, y, n=5, s=1.0):
        r = random.Random(11); o = '<g fill="none" stroke="%s" stroke-width="5" stroke-linecap="round">' % self.pal["ink"]
        for _ in range(n):
            bx, by, k = x + r.uniform(0, 260), y + r.uniform(-60, 60), r.uniform(.6, 1.2) * s
            o += '<path d="M%.0f %.0f q%.0f %.0f %.0f %.0f q%.0f -%.0f %.0f %.0f"/>' % (bx, by, 14 * k, -16 * k, 28 * k, 0, 14 * k, 16 * k, 28 * k, 0)
        return o + "</g>"

    def boy_flute(self, x, y, s=1.0):
        """Chu be chan trau thoi sao (hinh bong, khoet hoa van tren ao). (x,y)=goc tren dau."""
        ink, hole = self.pal["ink"], self.pal["glow"]
        o = '<g transform="translate(%d %d) scale(%.2f)">' % (x, y, s)
        o += '<path d="M-60 180 Q-80 400 -40 520 L-20 520 L0 330 L30 520 L60 520 Q90 400 70 180Z" fill="%s"/>' % ink
        o += '<path d="M-70 200 Q-100 300 -70 360 L-40 350 L-20 220Z" fill="%s"/>' % ink
        o += '<path d="M70 190 Q150 160 210 120 L222 140 Q160 190 86 240Z" fill="%s"/>' % ink
        o += '<circle cx="0" cy="110" r="62" fill="%s"/><path d="M-70 100 Q0 10 70 100 Q40 70 0 70 Q-40 70 -70 100Z" fill="#000" opacity=".35"/>' % ink
        o += '<path d="M-40 90 Q-56 40 -20 30" stroke="%s" stroke-width="22" fill="none" stroke-linecap="round"/>' % ink
        o += '<rect x="196" y="112" width="130" height="14" rx="7" fill="%s" transform="rotate(-24 196 112)"/>' % ink
        o += '<g fill="%s" opacity=".9">' % hole
        for rr in range(8):
            for cc in range(5):
                px = -42 + cc * 24 + (12 if rr % 2 else 0); py = 210 + rr * 28
                if -58 + rr * 3 < px < 62 - rr:
                    o += '<path d="M%d %d l7 7 l-7 7 l-7 -7Z"/>' % (px, py - 7)
        return o + '<circle cx="12" cy="112" r="7"/></g></g>'

    def vignette(self):
        return ('<rect width="%d" height="%d" fill="url(#vig)"/>' % (self.W, self.H))


# ---------------------------------------------------------------- rendering
def _defs(sc, quality):
    p = sc.pal
    rough = quality == "final"
    f = ""
    if sc.look == "doc":
        for i in range(5):  # nhoe xa/gan (do sau truong anh) + chat lieu nhieu de bot phang; nhan vat/mat phang nhan = net
            std = [3.4, 1.7, 0, 0, 6.0][i]
            blur = ('<feGaussianBlur in="SourceGraphic" stdDeviation="%s" result="bl"/>' % std) if std else '<feOffset in="SourceGraphic" dx="0" dy="0" result="bl"/>'
            tex = ('<feTurbulence type="fractalNoise" baseFrequency=".42" numOctaves="2" seed="%d" result="nz"/>'
                   '<feColorMatrix in="nz" type="matrix" values="1 0 0 0 0  1 0 0 0 0  1 0 0 0 0  0 0 0 0 1" result="ng"/>'
                   '<feComposite in="bl" in2="ng" operator="arithmetic" k1=".34" k2=".82" k3="0" k4="0" result="tx"/>'
                   '<feComposite in="tx" in2="bl" operator="in"/>') % (i + 3)
            f += '<filter id="sh%d" x="-10%%" y="-10%%" width="120%%" height="120%%" color-interpolation-filters="sRGB">%s%s</filter>' % (i, blur, tex)
        f += ('<filter id="bloom" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB">'
              '<feComponentTransfer in="SourceGraphic" result="hi"><feFuncR type="linear" slope="2.6" intercept="-1.55"/><feFuncG type="linear" slope="2.6" intercept="-1.55"/><feFuncB type="linear" slope="2.6" intercept="-1.55"/></feComponentTransfer>'
              '<feGaussianBlur in="hi" stdDeviation="34" result="b1"/><feGaussianBlur in="hi" stdDeviation="10" result="b2"/>'
              '<feMerge result="bm"><feMergeNode in="b1"/><feMergeNode in="b2"/></feMerge><feBlend in="SourceGraphic" in2="bm" mode="screen"/></filter>'
              '<filter id="mott" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".0035 .006" numOctaves="3" seed="11"/>'
              '<feColorMatrix type="matrix" values="1 0 0 0 0  1 0 0 0 0  1 0 0 0 0  0 0 0 0 1"/></filter>')
    else:
      for i in range(5):  # giay xep lop: bong tiep xuc SAC + bong khuech tan + vien sang canh tren (nhin ro tung lop)
        d = 2 + i * 3
        disp = ('<feTurbulence type="fractalNoise" baseFrequency="0.02" numOctaves="2" seed="%d" result="n"/>'
                '<feDisplacementMap in="SourceGraphic" in2="n" scale="2.5" result="d"/>' % (i + 2)) if rough else ""
        src = "d" if rough else "SourceGraphic"
        f += ('<filter id="sh%d" x="-8%%" y="-8%%" width="116%%" height="116%%" color-interpolation-filters="sRGB">%s'
              '<feGaussianBlur in="%s" stdDeviation="%d" result="b1"/><feOffset in="b1" dx="%d" dy="%d" result="o1"/>'
              '<feFlood flood-color="%s" flood-opacity=".42"/><feComposite in2="o1" operator="in" result="amb"/>'
              '<feGaussianBlur in="%s" stdDeviation="1.1" result="b2"/><feOffset in="b2" dx="%.1f" dy="%.1f" result="o2"/>'
              '<feFlood flood-color="%s" flood-opacity=".7"/><feComposite in2="o2" operator="in" result="con"/>'
              '<feOffset in="%s" dy="3" result="up"/><feComposite in="%s" in2="up" operator="out" result="rimA"/>'
              '<feFlood flood-color="#ffffff" flood-opacity=".42"/><feComposite in2="rimA" operator="in" result="rim"/>'
              '<feMerge><feMergeNode in="amb"/><feMergeNode in="con"/><feMergeNode in="%s"/><feMergeNode in="rim"/></feMerge></filter>') % (
            i, disp, src, 3 + i * 2, d, d * 1.6, p["shadow"], src, 1.5 + i * .6, 2.5 + i * 1.0, p["shadow"], src, src, src)
    grain = ('<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency=".75" numOctaves="3" seed="8"/>'
             '<feColorMatrix values="0 0 0 0 .25  0 0 0 0 .12  0 0 0 0 0  0 0 0 .5 0"/></filter>')
    return ('<defs><radialGradient id="bgr" cx=".5" cy=".42" r=".85"><stop offset="0" stop-color="%s"/><stop offset=".55" stop-color="%s"/><stop offset="1" stop-color="%s"/></radialGradient>'
            '<radialGradient id="lglow"><stop offset="0" stop-color="%s" stop-opacity=".75"/><stop offset="1" stop-color="%s" stop-opacity="0"/></radialGradient><radialGradient id="vig" cx=".5" cy=".5" r=".75"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".28"/></radialGradient>%s%s</defs>') % (
        p["bg"][0], p["bg"][1], p["bg"][2], p["glow"], p["glow"], f, grain)


HTML = """<!doctype html><html><head><meta charset="utf-8"><style>html,body{margin:0;background:#000}svg{display:block}</style></head><body>
<svg id="root" xmlns="http://www.w3.org/2000/svg" width="__W__" height="__H__" viewBox="0 0 __W__ __H__">
__DEFS__
<rect width="__W__" height="__H__" fill="url(#bgr)"/>
__BEGINBLOOM__
__LAYERS__
__ENDBLOOM__<rect width="__W__" height="__H__" fill="url(#vig)"/>
<rect width="__W__" height="__H__" filter="url(#grain)" opacity=".2"/>
__CAPS__
</svg>
<script>
const W=__W__,H=__H__,DUR=__DUR__,PAN=__PAN__,ZOOM=__ZOOM__,L=__LDATA__,C=__CDATA__;
const ease=x=>x<.5?2*x*x:1-Math.pow(-2*x+2,2)/2;
function setT(t){
  const u=Math.min(1,t/DUR),e=ease(u),z=ZOOM[0]+(ZOOM[1]-ZOOM[0])*e,px=PAN[0]+(PAN[1]-PAN[0])*e;
  L.forEach((l,i)=>{
    const el=document.getElementById('L'+i),d=l.depth,s=1+(z-1)*(.4+.6*d),sw=l.sway||{},fl=l.flicker||{};
    const per=sw.period||4,ph=sw.phase||0,w=Math.sin(2*Math.PI*t/per+ph);
    const SK=__SHAKE__,kx=SK*(Math.sin(t*2.3)*.6+Math.sin(t*5.7+1)*.4)*(.5+d),ky=SK*(Math.sin(t*1.9+2)*.6+Math.sin(t*6.3)*.4)*(.5+d);
    const dx=-px*d+(sw.amp||0)*w+kx,dy=(sw.ampy||0)*Math.cos(2*Math.PI*t/per+ph)+ky,rot=(sw.rot||0)*w;
    el.setAttribute('transform',`translate(${W/2} ${H/2}) scale(${s}) translate(${-W/2+dx} ${-H/2+dy}) rotate(${rot} ${l.pivot[0]} ${l.pivot[1]})`);
    if(fl.amp){el.setAttribute('opacity',1-fl.amp*(.5+.5*Math.sin(2*Math.PI*t/(fl.period||2)+i)));}
  });
  C.forEach((c,i)=>{const el=document.getElementById('C'+i),f=.45;let o=0;
    if(t>=c.t0&&t<=c.t1){o=Math.min(1,(t-c.t0)/f,(c.t1-t)/f);}
    el.setAttribute('opacity',Math.max(0,o));el.setAttribute('transform','translate(0 '+(14*(1-Math.max(0,o)))+')');});
}
const ANIM=[...document.querySelectorAll('[data-anim]')].map(e=>({e,s:JSON.parse(e.getAttribute('data-anim'))}));
function val(A,t){ if(A===undefined||A===null) return 0; if(typeof A==='number') return A;
  if(A.k){const k=A.k; if(t<=k[0][0]) return k[0][1]; if(t>=k[k.length-1][0]) return k[k.length-1][1];
    for(let i=0;i<k.length-1;i++){ if(t>=k[i][0]&&t<=k[i+1][0]){const u=(t-k[i][0])/(k[i+1][0]-k[i][0]),m=u*u*(3-2*u); return k[i][1]+(k[i+1][1]-k[i][1])*m;} } }
  return (A.b||0)+(A.a||0)*Math.sin(2*Math.PI*t/(A.T||1)+(A.ph||0)); }
function animEls(t){ ANIM.forEach(o=>{const s=o.s,px=(s.p||[0,0]);
  let dx=val(s.dx,t),dy=val(s.dy,t);
  if(s.loop){const u=((t/s.loop[2])%1+1)%1; dx+=s.loop[0]*u; dy+=s.loop[1]*u;}
  const r=val(s.rot,t),sx=s.sx===undefined?1:val(s.sx,t);
  o.e.setAttribute('transform',`translate(${dx} ${dy}) rotate(${r} ${px[0]} ${px[1]}) translate(${px[0]} ${px[1]}) scale(${sx} ${s.sy===undefined?sx:val(s.sy,t)}) translate(${-px[0]} ${-px[1]})`);
  if(s.loopop&&s.loop){const u=((t/s.loop[2])%1+1)%1; o.e.setAttribute('opacity',Math.sin(Math.PI*u)*(s.loopop===true?1:s.loopop));}
  else if(s.op!==undefined) o.e.setAttribute('opacity',Math.max(0,Math.min(1,val(s.op,t)))); }); }
const _setT=setT; setT=function(t){_setT(t); animEls(t);};
setT(0);
</script></body></html>"""


def _caption_svg(sc, i, c):
    p = sc.pal
    if sc.look == "doc":
        t = c["text"].replace("&", "&amp;").replace("<", "&lt;")
        if c.get("kind") == "stamp":
            return ('<g id="C%d" opacity="0"><rect x="72" y="%d" width="46" height="4" fill="#fff" opacity=".9"/>'
                    '<text x="72" y="%d" font-family="Montserrat" font-weight="600" font-size="%d" letter-spacing="5" fill="#fff" opacity=".92" style="text-shadow:0 2px 8px #000">%s</text></g>') % (i, c["y"] - 34, c["y"], c["size"], t)
        y = c["y"]; s = c["size"]
        return ('<g id="C%d" opacity="0"><rect x="72" y="%d" width="7" height="%d" fill="%s"/>'
                '<text x="100" y="%d" font-family="Montserrat" font-weight="600" font-size="%d" fill="#fff" style="paint-order:stroke;stroke:#000;stroke-opacity:.55;stroke-width:6px;stroke-linejoin:round">%s</text></g>') % (
            i, y - int(s * .95), int(s * 1.35), p["accent"], y + int(s * .1), s, t)
    n = len(c["text"]); w = min(sc.W - 120, max(360, int(n * c["size"] * .55 + 120)))
    h = int(c["size"] * 1.9); x = (sc.W - w) / 2; y = c["y"]
    return ('<g id="C%d" opacity="0"><g filter="url(#sh3)"><rect x="%d" y="%d" width="%d" height="%d" rx="18" fill="%s"/>'
            '<rect x="%d" y="%d" width="%d" height="%d" rx="12" fill="none" stroke="%s" stroke-width="3" stroke-dasharray="2 10" stroke-linecap="round" opacity=".6"/></g>'
            '<text x="%d" y="%d" text-anchor="middle" font-family="Lora" font-style="italic" font-weight="700" font-size="%d" fill="%s">%s</text></g>') % (
        i, x, y, w, h, p["cream"], x + 12, y + 12, w - 24, h - 24, p["ink"], sc.W / 2, y + h * .66, c["size"], p["ink"],
        c["text"].replace("&", "&amp;").replace("<", "&lt;"))


DOC_OVERLAY = """<defs><linearGradient id="bar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity=".55"/><stop offset="1" stop-color="#000" stop-opacity="0"/></linearGradient>
<radialGradient id="leak" cx=".15" cy=".1" r=".8"><stop offset="0" stop-color="#ff9a4a" stop-opacity=".55"/><stop offset="1" stop-color="#ff9a4a" stop-opacity="0"/></radialGradient></defs>
<rect id="LEAK" width="__W__" height="__H__" fill="url(#leak)" style="mix-blend-mode:screen" opacity=".35"/>
<rect width="__W__" height="170" fill="url(#bar)"/><rect y="__HB__" width="__W__" height="170" fill="url(#bar)" transform="rotate(180 __WH__ __HB2__)"/>
<g id="DUST" fill="#fff"></g><g id="SCR" stroke="#fff" stroke-width="2"></g>"""
DOC_JS = """
const DUST=document.getElementById('DUST'),SCR=document.getElementById('SCR'),LEAK=document.getElementById('LEAK');
function hash(n){const s=Math.sin(n*127.1)*43758.5453;return s-Math.floor(s);}
function docFx(t){ if(!DUST) return; const f=Math.floor(t*12);
  let d='';for(let i=0;i<46;i++){const h=hash(i+f*1.7);if(h>.62){d+=`<circle cx="${hash(i*3.1+f)*W}" cy="${hash(i*5.7+f*.3)*H}" r="${1+hash(i+9)*2.6}" opacity="${.25+hash(i+f)*.5}"/>`;}}
  DUST.innerHTML=d; let s='';if(hash(f*3.3)>.7){const x=hash(f*9.1)*W;s=`<line x1="${x}" y1="0" x2="${x+hash(f)*10-5}" y2="${H}" opacity=".16"/>`;} SCR.innerHTML=s;
  LEAK.setAttribute('opacity',.22+.2*Math.sin(t*.7)+.08*Math.sin(t*2.9)); }
"""

def scene_html(sc, quality="final"):
    layers = ""
    for i, l in enumerate(sc.layers):
        bucket = min(4, int(l["depth"] * 5))
        if sc.look == "doc" and bucket == 4 and l["name"] not in ("co", "tre", "bui", "bokeh"): bucket = 3   # chi nhoe tien canh thuc vat
        layers += '<g id="L%d"><g filter="url(#sh%d)">%s</g></g>\n' % (i, bucket, l["svg"])
    caps = "".join(_caption_svg(sc, i, c) for i, c in enumerate(sc.captions))
    ldata = json.dumps([dict(depth=l["depth"], sway=l["sway"], flicker=l["flicker"], pivot=list(l["pivot"])) for l in sc.layers])
    cdata = json.dumps([dict(t0=c["t0"], t1=c["t1"]) for c in sc.captions])
    doc = ""; grain = ".2"; begin = ""; end = ""
    html = HTML
    if sc.look == "doc":
        doc = (DOC_OVERLAY.replace("__HB2__", str(sc.H - 85)).replace("__HB__", str(sc.H - 170)).replace("__WH__", str(sc.W // 2)))
        grain = ".34"
        begin = '<g id="SCENE" filter="url(#bloom)">'; end = '</g><rect width="%d" height="%d" filter="url(#mott)" style="mix-blend-mode:soft-light" opacity=".42"/>' % (sc.W, sc.H)
        html = html.replace("</script></body>", DOC_JS + "const _s2=setT; setT=function(t){_s2(t); docFx(t);}; setT(0);\n</script></body>")
        html = html.replace("html,body{margin:0;background:#000}svg{display:block}", "html,body{margin:0;background:#000}svg{display:block;filter:contrast(1.1) saturate(.82) sepia(.1)}")
    return (html.replace("__BEGINBLOOM__", begin).replace("__ENDBLOOM__", end).replace("__DOC__", doc).replace("__GRAIN__", grain).replace("__SHAKE__", str(sc.shake)).replace("__W__", str(sc.W)).replace("__H__", str(sc.H)).replace("__DEFS__", _defs(sc, quality))
            .replace("__LAYERS__", layers).replace("__CAPS__", caps).replace("__DUR__", str(sc.duration))
            .replace("__PAN__", json.dumps(list(sc.pan))).replace("__ZOOM__", json.dumps(list(sc.zoom)))
            .replace("__LDATA__", ldata).replace("__CDATA__", cdata))


async def _render_frames(sc, outdir, fps, quality):
    from playwright.async_api import async_playwright
    exe = next((c for c in CHROME_CANDIDATES if os.path.exists(c)), None)
    html_path = os.path.join(outdir, "scene.html")
    open(html_path, "w", encoding="utf-8").write(scene_html(sc, quality))
    n = int(round(sc.duration * fps))
    async with async_playwright() as p:
        kw = dict(args=["--no-sandbox"])
        if exe: kw["executable_path"] = exe
        b = await p.chromium.launch(**kw)
        scale = 0.5 if quality == "draft" else 1
        pg = await b.new_page(viewport={"width": sc.W, "height": sc.H}, device_scale_factor=scale)
        await pg.goto("file://" + html_path)
        await pg.wait_for_timeout(300)
        for f in range(n):
            await pg.evaluate("setT(%f)" % (f / fps))
            await pg.screenshot(path=os.path.join(outdir, "f%05d.jpg" % f), type="jpeg", quality=96 if quality == "final" else 80)
        await b.close()
    return n


def render_scene(sc, out_mp4, fps=24, quality="final", keep=None):
    tmp = keep or tempfile.mkdtemp(prefix="pc_")
    os.makedirs(tmp, exist_ok=True)
    asyncio.run(_render_frames(sc, tmp, fps, quality))
    vf = "scale=%d:%d:flags=lanczos,format=yuv420p" % (sc.W, sc.H)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps), "-i", os.path.join(tmp, "f%05d.jpg"),
                    "-vf", vf, "-c:v", "libx264", "-preset", "veryfast", "-crf", "18" if quality == "final" else "26", out_mp4], check=True)
    if not keep: shutil.rmtree(tmp, ignore_errors=True)
    return out_mp4


def render_video(scenes, out_mp4, fps=24, quality="final", fade=0.6, audio=None, transitions=None, fades=None):
    """Render nhieu canh, noi bang xfade. transitions = ten xfade tung moi noi (vd 'slideleft','circleopen','fadeblack');
    fades = do dai tung chuyen canh (giay). Do dai canh i nen = start_next - start_i + fades[i] de khop loi dan."""
    tmp = tempfile.mkdtemp(prefix="pcv_"); clips = []
    for i, sc in enumerate(scenes):
        clip = os.path.join(tmp, "s%d.mp4" % i); render_scene(sc, clip, fps, quality); clips.append(clip)
    out_tmp = os.path.join(tmp, "joined.mp4")
    if len(clips) == 1:
        shutil.copy(clips[0], out_tmp)
    else:
        inputs = []; [inputs.extend(["-i", c]) for c in clips]
        flt, last, acc = "", "[0:v]", scenes[0].duration
        for i in range(1, len(clips)):
            f = (fades[i - 1] if fades else fade); tr = (transitions[i - 1] if transitions else "fade")
            off = acc - f
            nxt = "[v%d]" % i
            flt += "%s[%d:v]xfade=transition=%s:duration=%s:offset=%s%s;" % (last, i, tr, f, off, nxt)
            last = nxt; acc = off + scenes[i].duration
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + inputs + ["-filter_complex", flt.rstrip(";"), "-map", last,
                        "-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p", out_tmp], check=True)
    if audio:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", out_tmp, "-i", audio, "-map", "0:v", "-map", "1:a",
                        "-c:v", "copy", "-c:a", "aac", "-shortest", out_mp4], check=True)
    else:
        shutil.copy(out_tmp, out_mp4)
    shutil.rmtree(tmp, ignore_errors=True)
    return out_mp4


def still(sc, out_png, t=0.0, quality="final"):
    """Xuat 1 khung hinh de kiem tra nhanh (khong can render ca video)."""
    async def go():
        from playwright.async_api import async_playwright
        tmp = tempfile.mkdtemp(prefix="pcs_"); hp = os.path.join(tmp, "s.html")
        open(hp, "w", encoding="utf-8").write(scene_html(sc, quality))
        exe = next((c for c in CHROME_CANDIDATES if os.path.exists(c)), None)
        async with async_playwright() as p:
            kw = dict(args=["--no-sandbox"]);
            if exe: kw["executable_path"] = exe
            b = await p.chromium.launch(**kw); pg = await b.new_page(viewport={"width": sc.W, "height": sc.H})
            await pg.goto("file://" + hp); await pg.wait_for_timeout(300)
            await pg.evaluate("setT(%f)" % t); await pg.screenshot(path=out_png); await b.close()
        shutil.rmtree(tmp, ignore_errors=True)
    asyncio.run(go()); return out_png


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["demo"]); ap.add_argument("--out", default="demo.mp4")
    ap.add_argument("--quality", default="draft", choices=["draft", "final"])
    a = ap.parse_args()
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "examples"))
    import muc_dong
    render_video(muc_dong.build(), a.out, quality=a.quality)
    print("xong:", a.out)
