"""
beats.py - HIEN HINH THEO LOI DAN (beat) + the giay + vat dung ve san.
Moi ham tra ve chuoi SVG da boc <g data-anim=...> de hien/bien dung moc thoi gian (giay, tinh trong canh).

    from beats import appear, tag, move, fade, mist, motes, door, box, bottle, bowl, calendar, building, rocket, star
    sc.add("nhan", appear(tag(sc, "Mỹ phẩm", 300, 420), t=1.4, kind="drop"), depth=0.5)
Cac kieu: pop (nay phong), drop (roi xuong), rise (troi len), slide (truot tu trai), slider (truot tu phai), fade.
"""
import json, math, random


def _a(spec):
    return " data-anim='%s'" % json.dumps(spec, separators=(",", ":"))


def appear(svg, t, kind="pop", px=0, py=0, out=None, d=0.5, dist=160, final_op=1.0):
    """Hien phan tu tai giay t; neu out=giay thi bien mat sau do. (px,py)=tam phong to."""
    s = {"p": [px, py], "op": {"k": [[t, 0], [t + min(.2, d / 2), final_op]]}}
    if kind == "pop":
        s["sx"] = {"k": [[t, 0.0], [t + d * .55, 1.14], [t + d, 1.0]]}
    elif kind == "drop":
        s["dy"] = {"k": [[t, -dist], [t + d * .7, 12], [t + d, 0]]}
    elif kind == "rise":
        s["dy"] = {"k": [[t, dist], [t + d, 0]]}
    elif kind == "slide":
        s["dx"] = {"k": [[t, -dist * 2], [t + d, 0]]}
    elif kind == "slider":
        s["dx"] = {"k": [[t, dist * 2], [t + d, 0]]}
    if out is not None:
        s["op"] = {"k": [[t, 0], [t + min(.2, d / 2), final_op], [out, final_op], [out + .4, 0]]}
    return "<g%s>%s</g>" % (_a(s), svg)


def fade(svg, t0, t1, op0=1.0, op1=0.0):
    """Mo dan tu op0 -> op1 giua t0..t1."""
    return "<g%s>%s</g>" % (_a({"op": {"k": [[t0, op0], [t1, op1]]}}), svg)


def move(svg, keys_x=None, keys_y=None, op=None, px=0, py=0, rot=None):
    """Di chuyen theo moc: keys_x=[[t,dx],...], keys_y=[[t,dy],...]; op=[[t,v],..]."""
    s = {"p": [px, py]}
    if keys_x: s["dx"] = {"k": keys_x}
    if keys_y: s["dy"] = {"k": keys_y}
    if op: s["op"] = {"k": op}
    if rot: s["rot"] = {"k": rot}
    return "<g%s>%s</g>" % (_a(s), svg)


def loop_move(svg, dx, dy, T, fade_edges=True):
    """Troi lap vo tan (la, bui, mua): dich (dx,dy) moi chu ky T."""
    s = {"loop": [dx, dy, T]}
    if fade_edges: s["loopop"] = True
    return "<g%s>%s</g>" % (_a(s), svg)


# ------------------------------------------------------------------ THE GIAY (nhan chu)
def tag(sc, text, x, y, size=44, rot=-3, color=None, w=None):
    """The giay khau chi co chu (x,y = tam). Dung de ghi tu khoa theo loi dan."""
    if getattr(sc, "look", "paper") == "doc":   # phim tu lieu: chu thich co duong dan + cham, khong the giay
        s = int(size * .78); ww = int(len(text) * s * .56 + 20)
        return ('<g transform="translate(%d %d)"><circle cx="%d" cy="%d" r="8" fill="#fff"/><path d="M%d %d L%d %d H%d" stroke="#fff" stroke-width="3" fill="none" opacity=".9"/>'
                '<text x="%d" y="%d" font-family="Montserrat" font-weight="600" font-size="%d" fill="#fff" style="paint-order:stroke;stroke:#000;stroke-opacity:.6;stroke-width:5px;stroke-linejoin:round">%s</text></g>') % (
            x, y, -ww // 2 - 14, 0, -ww // 2 - 14, 0, -ww // 2 - 14, -30, ww // 2 + 12, -ww // 2 - 2, -42, s, text.replace("&", "&amp;"))
    p = sc.pal; n = len(text); w = w or max(220, int(n * size * .58 + 90)); h = int(size * 1.9)
    col = color or p["cream"]
    return ('<g transform="translate(%d %d) rotate(%s)"><rect x="%d" y="%d" width="%d" height="%d" rx="14" fill="%s"/>'
            '<rect x="%d" y="%d" width="%d" height="%d" rx="9" fill="none" stroke="%s" stroke-width="3" stroke-dasharray="2 9" stroke-linecap="round" opacity=".55"/>'
            '<circle cx="%d" cy="%d" r="7" fill="%s" opacity=".8"/>'
            '<text x="0" y="%d" text-anchor="middle" font-family="Lora" font-style="italic" font-weight="700" font-size="%d" fill="%s">%s</text></g>') % (
        x, y, rot, -w // 2, -h // 2, w, h, col, -w // 2 + 9, -h // 2 + 9, w - 18, h - 18, p["ink"],
        -w // 2 + 20, -h // 2 + 18, p["accent"], int(size * .34), size, p["ink"], text.replace("&", "&amp;"))


# ------------------------------------------------------------------ VAT DUNG GIAY CAT (goc duoi-trai = (x,y) o chan)
def bottle(sc, x, y, s=1.0, col=None):
    p = sc.pal; c = col or p["accent"]
    return ('<g transform="translate(%d %d) scale(%.2f)"><rect x="-26" y="-110" width="52" height="110" rx="12" fill="%s"/><rect x="-16" y="-142" width="32" height="34" rx="6" fill="%s"/>'
            '<rect x="-12" y="-70" width="24" height="30" rx="5" fill="%s" opacity=".85"/><rect x="-6" y="-160" width="12" height="20" rx="4" fill="%s"/></g>') % (x, y, s, c, p["cream"], p["cream"], p["ink"])


def bowl(sc, x, y, s=1.0):
    p = sc.pal
    steam = "".join('<path d="M%d -80 q-14 -24 0 -44 q14 -20 0 -44" stroke="%s" stroke-width="7" fill="none" stroke-linecap="round" opacity=".7"%s/>' % (
        dx, p["cream"], _a({"dy": {"b": 0, "a": -10, "T": 2.2, "ph": dx / 20.}, "op": {"b": .55, "a": .3, "T": 2.2, "ph": dx / 20.}})) for dx in (-22, 4, 30))
    return ('<g transform="translate(%d %d) scale(%.2f)"><path d="M-70 -70 H70 Q66 -6 0 0 Q-66 -6 -70 -70Z" fill="%s"/><rect x="-74" y="-80" width="148" height="14" rx="7" fill="%s"/>'
            '<path d="M-40 -66 Q0 -96 40 -66Z" fill="%s"/>%s</g>') % (x, y, s, p["accent"], p["cream"], p["glow"], steam)


def box(sc, x, y, s=1.0, col=None):
    p = sc.pal; c = col or p["cream"]
    return ('<g transform="translate(%d %d) scale(%.2f)"><rect x="-60" y="-84" width="120" height="84" rx="6" fill="%s"/><rect x="-14" y="-84" width="28" height="84" fill="%s" opacity=".85"/>'
            '<rect x="-60" y="-84" width="120" height="14" fill="#000" opacity=".12"/><rect x="26" y="-54" width="26" height="30" rx="3" fill="%s" opacity=".5"/></g>') % (x, y, s, c, p["accent"], p["ink"])


def calendar(sc, x, y, label="3", s=1.0):
    p = sc.pal
    return ('<g transform="translate(%d %d) scale(%.2f)"><rect x="-80" y="-170" width="160" height="170" rx="14" fill="%s"/><path d="M-80 -170 H80 V-122 H-80Z" fill="%s"/>'
            '<circle cx="-40" cy="-176" r="9" fill="%s"/><circle cx="40" cy="-176" r="9" fill="%s"/>'
            '<text x="0" y="-26" text-anchor="middle" font-family="Lora" font-weight="700" font-size="110" fill="%s">%s</text></g>') % (x, y, s, p["cream"], p["accent"], p["ink"], p["ink"], p["ink"], label)


def building(sc, x, y, s=1.0, flag=True):
    p = sc.pal; ink = p["ink"]
    wins = "".join('<rect x="%d" y="%d" width="26" height="34" rx="3" fill="%s"/>' % (wx, wy, p["glow"]) for wy in (-300, -240, -180, -120) for wx in (-60, -14, 32))
    fl = ('<path d="M0 -392 V-340" stroke="%s" stroke-width="6"/><path d="M0 -392 L58 -376 L0 -360Z" fill="%s"%s/>' % (ink, p["accent"], _a({"rot": {"b": 0, "a": 5, "T": 1.6}, "p": [0, -380]}))) if flag else ""
    return '<g transform="translate(%d %d) scale(%.2f)"><rect x="-84" y="-340" width="168" height="340" rx="6" fill="%s"/>%s<rect x="-24" y="-70" width="48" height="70" fill="%s"/>%s</g>' % (x, y, s, p["cream"], wins, ink, fl)


def door(sc, x, y, s=1.0, locked=False, glow=False):
    """Canh cua go lon (x = giua, y = chan)."""
    p = sc.pal
    g = ('<ellipse cx="0" cy="-150" rx="260" ry="260" fill="url(#lglow)" opacity=".9"/>' if glow else "")
    lock = ('<g transform="translate(0 -170)"><rect x="-22" y="-8" width="44" height="38" rx="7" fill="%s"/><path d="M-13 -8 V-24 Q0 -42 13 -24 V-8" stroke="%s" stroke-width="7" fill="none"/></g>' % (p["accent"], p["accent"])) if locked else ""
    return ('<g transform="translate(%d %d) scale(%.2f)">%s<rect x="-96" y="-360" width="192" height="360" rx="10" fill="%s"/><path d="M-96 -360 Q0 -430 96 -360Z" fill="%s"/>'
            '<rect x="-74" y="-336" width="148" height="326" rx="6" fill="%s"/><rect x="-60" y="-320" width="54" height="130" rx="4" fill="#000" opacity=".12"/><rect x="6" y="-320" width="54" height="130" rx="4" fill="#000" opacity=".12"/>'
            '<circle cx="46" cy="-170" r="9" fill="%s"/>%s</g>') % (x, y, s, g, p["cream"], p["cream"], p["accent"], p["cream"], lock)


def rocket(sc, x, y, s=1.0):
    p = sc.pal
    return ('<g transform="translate(%d %d) rotate(-35) scale(%.2f)"><path d="M0 -150 Q46 -80 36 20 H-36 Q-46 -80 0 -150Z" fill="%s"/><circle cx="0" cy="-72" r="17" fill="%s"/>'
            '<path d="M-36 -10 L-70 40 L-36 24Z M36 -10 L70 40 L36 24Z" fill="%s"/><path d="M-18 24 Q0 90 18 24Z" fill="%s"/></g>') % (x, y, s, p["cream"], p["accent"], p["accent"], p["glow"])


def star(sc, x, y, r=40, col=None):
    p = sc.pal; c = col or p["glow"]; pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5; rr = r if i % 2 == 0 else r * .45
        pts.append("%.1f,%.1f" % (x + rr * math.cos(a), y + rr * math.sin(a)))
    return '<polygon points="%s" fill="%s"/>' % (" ".join(pts), c)


def coin(sc, x, y, r=34):
    p = sc.pal
    return '<g><circle cx="%d" cy="%d" r="%d" fill="%s"/><circle cx="%d" cy="%d" r="%d" fill="none" stroke="%s" stroke-width="5" opacity=".5"/></g>' % (x, y, r, p["glow"], x, y, int(r * .68), p["ink"])


def thought(sc, x, y, w=520, h=360):
    """Bong suy nghi (x,y = tam bong); 3 cham nho tro xuong ben duoi-trai."""
    p = sc.pal
    return ('<g transform="translate(%d %d)"><ellipse cx="0" cy="0" rx="%d" ry="%d" fill="%s" opacity=".96"/><ellipse cx="-%d" cy="%d" rx="%d" ry="%d" fill="%s" opacity=".96"/>'
            '<circle cx="-%d" cy="%d" r="26" fill="%s"/><circle cx="-%d" cy="%d" r="16" fill="%s"/></g>') % (
        x, y, w // 2, h // 2, p["cream"], w // 2 - 60, h // 2 - 10, w // 4, h // 5, p["cream"], w // 2 + 20, h // 2 + 50, p["cream"], w // 2 + 60, h // 2 + 110, p["cream"])


# ------------------------------------------------------------------ CHIEU SAU: suong, bui bay, tia sang
def mist(sc, y, h=260, op=.22, T=14, col=None, seed=1):
    op = op * .45   # suong mong hon de cac lop giay ro net
    """Dai suong troi ngang cham (tang chieu sau)."""
    c = col or sc.pal["cream"]; r = random.Random(seed); o = ""
    for i in range(5):
        x = r.randint(-300, 1000); w = r.randint(500, 900)
        o += '<ellipse cx="%d" cy="%d" rx="%d" ry="%d" fill="%s" opacity="%.2f"/>' % (x, y + r.randint(-h // 3, h // 3), w, r.randint(h // 3, h // 2), c, op * r.uniform(.6, 1))
    return '<g%s>%s</g>' % (_a({"dx": {"b": 0, "a": 90, "T": T}}), o)


def motes(sc, n=26, y0=300, y1=1500, seed=5, col=None, r0=3, r1=8):
    """Bui sang / canh hoa troi cham (nhieu phan tu, moi cai chu ky rieng)."""
    c = col or sc.pal["glow"]; r = random.Random(seed); o = ""
    for i in range(n):
        x, y = r.uniform(0, 1080), r.uniform(y0, y1); T = r.uniform(7, 14)
        o += '<g%s><circle cx="%.0f" cy="%.0f" r="%.1f" fill="%s"/></g>' % (_a({"loop": [r.uniform(-90, 90), r.uniform(-160, -60), T], "loopop": .85, "dx": {"b": 0, "a": 14, "T": r.uniform(2, 4), "ph": i}}), x, y, r.uniform(r0, r1), c)
    return o


def rays(sc, cx, cy, n=9, length=1700, op=.14, T=18):
    """Tia sang xoe tu mat troi (quay cham)."""
    c = sc.pal["glow"]; o = ""
    for i in range(n):
        a = i * 360 / n
        o += '<path d="M%d %d L%d %d L%d %d Z" fill="%s" opacity="%.2f" transform="rotate(%.1f %d %d)"/>' % (cx, cy, cx - 70, cy - length, cx + 70, cy - length, c, op, a, cx, cy)
    return '<g%s>%s</g>' % (_a({"rot": {"b": 0, "a": 6, "T": T}, "p": [cx, cy]}), o)


# ------------------------------------------------------------------ PHIM TU LIEU: bokeh + suong theo do xa
def bokeh(sc, n=14, y0=200, y1=1500, seed=3, col=None, r0=40, r1=110, op=.22):
    """Cac vong sang mo (bokeh) troi cham, tao chat anh phim."""
    c = col or sc.pal["glow"]; r = random.Random(seed); o = ""
    for i in range(n):
        x, y, rr = r.uniform(-40, 1120), r.uniform(y0, y1), r.uniform(r0, r1); T = r.uniform(9, 18)
        o += '<g%s><circle cx="%.0f" cy="%.0f" r="%.0f" fill="%s" opacity="%.2f"/><circle cx="%.0f" cy="%.0f" r="%.0f" fill="none" stroke="%s" stroke-opacity="%.2f" stroke-width="3"/></g>' % (
            _a({"loop": [r.uniform(-120, 120), r.uniform(-60, 60), T], "loopop": 1.0, "dy": {"b": 0, "a": 10, "T": r.uniform(3, 6), "ph": i}}), x, y, rr, c, op * r.uniform(.5, 1), x, y, rr, c, op * 1.4)
    return o


def haze(sc, y, h=520, op=.4):
    """Dai suong khi quyen (atmospheric perspective): mau nen troi, mo dan len va xuong."""
    c = sc.pal["bg"][0]
    return ('<defs><linearGradient id="hz%d" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="%s" stop-opacity="0"/><stop offset=".5" stop-color="%s" stop-opacity="%.2f"/>'
            '<stop offset="1" stop-color="%s" stop-opacity="0"/></linearGradient></defs><rect x="-60" y="%d" width="1200" height="%d" fill="url(#hz%d)"/>') % (y, c, c, op, c, y, h, y)
