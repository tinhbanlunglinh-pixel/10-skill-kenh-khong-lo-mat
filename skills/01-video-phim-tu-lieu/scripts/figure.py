"""
figure.py - nhan vat giay cat CO KHOP (xuong rieng: dau, than, 2 tay x 2 doan, 2 chan x 2 doan).
Moi khop co the chuyen dong theo 2 kieu (do 'data-anim' cua papercut.py):
  - tuan hoan:  {"b": lech, "a": bien do, "T": chu ky giay, "ph": pha}
  - moc thoi gian: {"k": [[t, gia_tri], ...]}  (noi suy muot) -> dien xuat theo cau chuyen
Quy uoc goc (do): DUONG = ve phia truoc (huong nhan vat nhin); than/dau: duong = cui/nghieng ve truoc.

    from figure import figure, walk, sit_type, slump
    svg = figure(sc.pal, x=540, y=1500, s=1.0, joints=walk(1.2), hat=True, props=["bundle"])
    sc.add("nhan_vat", svg, depth=0.6)
"""
import json, math

def _mix(a, b, t):
    a = a.lstrip("#"); b = b.lstrip("#")
    ca = [int(a[i:i + 2], 16) for i in (0, 2, 4)]; cb = [int(b[i:i + 2], 16) for i in (0, 2, 4)]
    return "#%02x%02x%02x" % tuple(int(ca[i] + (cb[i] - ca[i]) * t) for i in range(3))

def _neg(A):
    if isinstance(A, (int, float)): return -A
    if "k" in A: return {"k": [[t, -v] for t, v in A["k"]]}
    d = dict(A); d["b"] = -d.get("b", 0); d["a"] = -d.get("a", 0); return d

def _anim(spec):
    return " data-anim='%s'" % json.dumps(spec, separators=(",", ":")) if spec else ""

HIP, SHO, NECK = (0, -150), (0, -262), (0, -274)
KNEE, ANK = (0, -74), (0, 0)
ELB, HAND = (0, -204), (0, -148)  # tay treo thang tu vai (0,-262): tren 58, duoi 56

def figure(pal, x, y, s=1.0, flip=False, joints=None, hat=False, props=(), shirt=True, prop_color=None, hat_color=None):
    j = joints or {}
    ink = pal["ink"]; far = _mix(ink, "#ffffff", .22); hole = pal["glow"]
    pc = prop_color or pal["accent"]; hc = hat_color or pal["cream"]

    def G(name, inner, pivot, sign=-1):
        spec = {}
        A = j.get(name)
        if A is not None:
            spec["rot"] = A if sign > 0 else _neg(A)
            spec["p"] = list(pivot)
        return "<g%s>%s</g>" % (_anim(spec), inner)

    def limb(p0, p1, w, col):
        return '<path d="M%d %d L%d %d" stroke="%s" stroke-width="%d" stroke-linecap="round" fill="none"/>' % (p0[0], p0[1], p1[0], p1[1], col, w)

    def leg(up, lo, col):
        foot = '<path d="M-13 -10 L24 -10 Q34 -10 34 0 L-13 0Z" fill="%s"/>' % col
        shin = G(lo, limb(KNEE, (0, -10), 24, col) + foot, KNEE)
        return G(up, limb(HIP, KNEE, 30, col) + shin, HIP)

    def arm(up, lo, col, front):
        extra = ""
        if front:
            if "suitcase" in props:
                extra += '<g><rect x="-26" y="-148" width="52" height="64" rx="8" fill="%s"/><rect x="-14" y="-160" width="28" height="14" rx="6" fill="none" stroke="%s" stroke-width="6"/><path d="M-26 -118 H26" stroke="%s" stroke-width="4" opacity=".5"/></g>' % (pc, col, pal["ink"])
            if "lantern" in props:
                extra += '<g><circle cx="0" cy="-118" r="70" fill="url(#lglow)"/><rect x="-18" y="-146" width="36" height="52" rx="16" fill="%s"/><rect x="-8" y="-154" width="16" height="9" rx="3" fill="%s"/></g>' % (pc, col)
            if "flute" in props:
                extra += '<rect x="-8" y="-158" width="110" height="10" rx="5" fill="%s" transform="rotate(-70 0 -150)"/>' % col
        lower = G(lo, limb(ELB, HAND, 19, col) + '<circle cx="0" cy="-146" r="12" fill="%s"/>' % col + extra, ELB)
        return G(up, limb(SHO, ELB, 22, col) + lower, SHO)

    # than + dau
    torso = '<path d="M-30 -146 Q-36 -210 -30 -258 Q0 -282 32 -258 Q38 -208 30 -146 Q0 -136 -30 -146Z" fill="%s"/>' % ink
    if shirt:
        dots = ""
        for r in range(6):
            for c in range(4):
                px = -18 + c * 12 + (6 if r % 2 else 0); py = -232 + r * 15
                dots += '<path d="M%d %d l4 4 l-4 4 l-4 -4Z"/>' % (px, py)
        torso += '<g fill="%s" opacity=".85">%s</g>' % (hole, dots)
    bag = ""
    if "bundle" in props:
        bag = '<path d="M-34 -262 Q-92 -256 -86 -212 Q-84 -186 -36 -190Z" fill="%s"/><path d="M-60 -262 L-30 -240 M-58 -192 L-30 -214" stroke="%s" stroke-width="5"/>' % (pc, ink)
    if "sack" in props:
        bag = '<path d="M-30 -270 Q-120 -250 -112 -180 Q-106 -140 -34 -150Z" fill="%s"/><path d="M-100 -230 Q-70 -214 -40 -226" stroke="%s" stroke-width="4" fill="none" opacity=".5"/>' % (pc, ink)
    if "backpack" in props:
        bag = '<rect x="-64" y="-266" width="46" height="84" rx="16" fill="%s"/><rect x="-56" y="-240" width="30" height="20" rx="6" fill="%s" opacity=".5"/>' % (pc, ink)
    head = '<rect x="-8" y="-282" width="20" height="18" fill="%s"/><circle cx="8" cy="-304" r="27" fill="%s"/><path d="M36 -306 l9 8 l-9 4Z" fill="%s"/>' % (ink, ink, ink)
    head += '<path d="M-22 -312 Q-4 -340 26 -322 Q10 -332 -10 -310Z" fill="#000" opacity=".4"/>'
    if hat:
        head += '<path d="M-56 -308 L10 -372 L76 -308 Q10 -296 -56 -308Z" fill="%s"/><path d="M-34 -312 L10 -358 M10 -372 L10 -300 M42 -312 L10 -358" stroke="%s" stroke-width="3" opacity=".4"/><path d="M-4 -300 Q14 -272 34 -300" stroke="%s" stroke-width="3" fill="none" opacity=".8"/>' % (hc, ink, ink)
    head_g = G("head", head, NECK, +1)
    upper = arm("armB_up", "armB_lo", far, False) + torso + bag + head_g + arm("armF_up", "armF_lo", ink, True)
    lean = G("lean", upper, HIP, +1)
    body_anim = {}
    if "body" in j: body_anim = {"dy": j["body"]}
    body = "<g%s>%s%s%s</g>" % (_anim(body_anim), leg("legB_up", "legB_lo", far), lean, leg("legF_up", "legF_lo", ink))
    return '<g transform="translate(%d %d) scale(%.3f %.3f)">%s</g>' % (x, y, -s if flip else s, s, body)

# ------------------------------------------------------------- dang di san
def walk(T=1.1, lean=5, bow=0, swing=26, bob=4, load=False):
    """Di bo tu nhien. T = chu ky mot buoc doi (giay). load=True: tay truoc cam vat nang, tay ngan hon."""
    P = math.pi
    jj = {
        "legF_up": {"b": 0, "a": swing, "T": T, "ph": 0}, "legB_up": {"b": 0, "a": swing, "T": T, "ph": P},
        "legF_lo": {"b": -13, "a": -13, "T": T, "ph": P / 2 + .2}, "legB_lo": {"b": -13, "a": -13, "T": T, "ph": P / 2 + P + .2},
        "armF_up": {"b": 0, "a": -swing * .85, "T": T, "ph": 0}, "armB_up": {"b": 0, "a": swing * .85, "T": T, "ph": 0},
        "armF_lo": {"b": 16, "a": 9, "T": T, "ph": 0.6}, "armB_lo": {"b": 18, "a": 9, "T": T, "ph": P + .6},
        "lean": {"b": lean, "a": 1.2, "T": T / 2}, "head": {"b": bow, "a": 2, "T": T / 2, "ph": 1},
        "body": {"b": -bob, "a": -bob, "T": T / 2, "ph": P / 2},
    }
    if load:
        jj["armF_up"] = {"b": 6, "a": -4, "T": T, "ph": 0}; jj["armF_lo"] = {"b": 4, "a": 3, "T": T, "ph": 0}
    return jj

def idle(T=3.2, head=0):
    return {"body": {"b": 0, "a": 2, "T": T}, "head": {"b": head, "a": 2.5, "T": T * 1.3, "ph": 1}, "lean": {"b": 1, "a": 1, "T": T},
            "armF_up": {"b": 6, "a": 2, "T": T}, "armF_lo": {"b": 12, "a": 3, "T": T}, "armB_up": {"b": -5, "a": 2, "T": T}, "armB_lo": {"b": 10, "a": 2, "T": T}}

def sit_type(T=0.55, bow=12):
    """Ngoi ghe go may tinh: tay gõ phim (dao dong nho), dau cui nhin man hinh."""
    return {"body": 76, "legF_up": 88, "legF_lo": -86, "legB_up": 80, "legB_lo": -84,
            "lean": {"b": 14, "a": 1.2, "T": 3.0}, "head": {"b": bow, "a": 2.5, "T": 2.4, "ph": 1},
            "armF_up": {"b": 32, "a": 2, "T": 2.2}, "armF_lo": {"b": 78, "a": 6, "T": T},
            "armB_up": {"b": 28, "a": 2, "T": 2.2, "ph": 1}, "armB_lo": {"b": 82, "a": 6, "T": T, "ph": 2.6}}

def slump(t0=2.0, t1=7.0, T=3.5):
    """Dung yen roi guc dan: dau cui, vai xuong, tay buong thong (vo mong)."""
    return {"body": {"k": [[0, 0], [t0, 0], [t1, 6]]},
            "head": {"k": [[0, 2], [t0, 2], [t1, 34]]}, "lean": {"k": [[0, 1], [t0, 1], [t1, 13]]},
            "armF_up": {"k": [[0, 8], [t0, 8], [t1, -4]]}, "armF_lo": {"k": [[0, 12], [t0, 12], [t1, 0]]},
            "armB_up": {"k": [[0, -4], [t0, -4], [t1, -8]]}, "armB_lo": {"k": [[0, 10], [t0, 10], [t1, 2]]},
            "legF_up": 0, "legB_up": -3, "legF_lo": 0, "legB_lo": 0}

def sit_rest(open_hands=True, T=3.5):
    """Ngoi nghi tren vali, dau cui nhin ban tay minh (canh ket)."""
    return {"body": 76, "legF_up": 84, "legF_lo": -80, "legB_up": 78, "legB_lo": -82,
            "lean": {"b": 20, "a": 1.2, "T": T}, "head": {"b": 30, "a": 1.5, "T": T * 1.2, "ph": 1},
            "armF_up": {"b": 40, "a": 1.5, "T": T}, "armF_lo": {"b": 98, "a": 3, "T": T, "ph": 1},
            "armB_up": {"b": 34, "a": 1.5, "T": T, "ph": .5}, "armB_lo": {"b": 102, "a": 3, "T": T, "ph": 1.6}}
