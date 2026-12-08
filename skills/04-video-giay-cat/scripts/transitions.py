"""
transitions.py - CHUYEN CANH GIAY CAT kieu intro: nhieu tam giay xep lop, co bong do, duong khau chi, easing muot.
Moi kieu sinh chuoi PNG co alpha (phu len video). Cach dung:

    from transitions import render_transition
    n = render_transition("rem", out_dir, cover=0.6, reveal=0.8, fps=24)   # -> so khung hinh (PNG f000.png...)
    # ghep: ffmpeg overlay, bat dau tai (moc_cat - cover) giay. Cat cung dung tai moc_cat (cuoi pha 'cover').

Kieu: rem (rem giay truot ngang) | song (song vong dong tam) | quat (canh quat tia nang) |
      cua (hai canh cua khep roi mo) | mat (mong mat khep/mo) | intro (chi mo ra, khong che)
"""
import math, os, asyncio, random

W, H = 1080, 1920


def ease(x):
    x = max(0.0, min(1.0, x))
    return 4 * x ** 3 if x < .5 else 1 - (-2 * x + 2) ** 3 / 2


def _stag(t, T0, T1, n, i, order, delay):
    """tien do 0..1 cua lop i (n lop) trong cua so [T0,T1]; order: thu tu (0 = di dau)."""
    span = (T1 - T0) - delay * (n - 1)
    if span <= 0: span = 1e-3
    return ease((t - T0 - delay * order) / span)


def _wob(y, seed, amp=26):
    return amp * (math.sin(y * .011 + seed) * .6 + math.sin(y * .027 + seed * 2.3) * .3 + math.sin(y * .061 + seed * 1.7) * .1)


SHADOW = '<filter id="s" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="-10" dy="12" stdDeviation="16" flood-color="#000" flood-opacity=".42"/></filter>'
GRAIN = ('<filter id="g"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="4"/><feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .08 0"/></filter>')


def _svg(body):
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d"><defs>%s%s'
            '<radialGradient id="lg"><stop offset="0" stop-color="#fff3c0" stop-opacity="1"/><stop offset="1" stop-color="#ffd27a" stop-opacity="0"/></radialGradient></defs>%s</svg>') % (W, H, W, H, SHADOW, GRAIN, body)


# ------------------------------------------------------------ REM GIAY (truot ngang, 4 lop le nhau)
def _rem(tc, tr, C, R, intro=False):
    cols = ["#7a3b2e", "#c0613f", "#e8a25a", "#f6e3c0"]; n = 4; o = ""
    for i in range(n):
        a = 1.0 if intro else _stag(tc, 0, C, n, i, i, .07)
        b = _stag(tr, 0, R, n, i, n - 1 - i, .08)
        off = (1 - a) * (W + 80) - b * (W + 640)
        if a <= 0 or b >= 1: continue
        pts = []
        for y in range(-40, H + 80, 40): pts.append("%.1f,%d" % (off + _wob(y, i * 1.7), y))
        poly = "M" + " L".join(pts) + " L%.1f,%d L%.1f,%d Z" % (off + W + 720, H + 80, off + W + 720, -40)
        stitch = "M" + " L".join("%.1f,%d" % (off + 26 + _wob(y, i * 1.7), y) for y in range(-40, H + 80, 40))
        o += '<g filter="url(#s)"><path d="%s" fill="%s"/><path d="%s" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="4" stroke-dasharray="3 14" stroke-linecap="round"/></g>' % (poly, cols[i], stitch)
    return o


# ------------------------------------------------------------ SONG VONG (dong tam tu mot diem, dem)
def _song(tc, tr, C, R):
    cols = ["#0d1030", "#1a2058", "#2a3a82", "#43559c", "#1c2260"]; n = 5; o = ""; cx, cy = 540, 1000
    for i in range(n):
        a = _stag(tc, 0, C, n, i, i, .06); b = _stag(tr, 0, R, n, i, n - 1 - i, .07)
        r = 2100 * a * (1 - b)
        if r < 2: continue
        o += '<g filter="url(#s)"><circle cx="%d" cy="%d" r="%.1f" fill="%s"/><circle cx="%d" cy="%d" r="%.1f" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="4" stroke-dasharray="3 13" stroke-linecap="round"/></g>' % (cx, cy, r, cols[i], cx, cy, max(2, r - 22))
    # trang non o tam khi che kin
    if tc >= C and tr < R:
        m = ease(min(1, (tc - C * .7) / (C * .3))) if tr <= 0 else 1 - ease(tr / (R * .6))
    else:
        m = ease((tc - C * .55) / (C * .45)) if tc < C else 0
    if m > 0.01:
        o += '<g opacity="%.2f" transform="translate(%d %d) scale(%.2f)"><circle r="120" fill="#f3e2a4"/><circle cx="52" cy="-22" r="104" fill="#43559c"/></g>' % (m, cx - 20, cy, .8 + .2 * m)
    return o


# ------------------------------------------------------------ QUAT TIA NANG (canh quat xoay mo ra)
def _quat(tc, tr, C, R):
    n = 14; o = ""; cx, cy = 540, 980; cols = ["#f4b34f", "#fbe3a0", "#e98a45", "#fff1c9"]
    prog = (tc / C if C else 1) * .5 + (.5 + tr / R * .5 if R else 0)
    rot = 70 * ((tc / C) if tc < C else 1) + 55 * (tr / R if R else 0)
    for k in range(n):
        a = ease((tc - .03 * k) / max(1e-3, C - .03 * (n - 1))) if tc < C else 1
        b = ease((tr - .035 * k) / max(1e-3, R - .035 * (n - 1)))
        half = (360 / n / 2 + 1.2) * a * (1 - b)
        if half < .05: continue
        th = k * 360 / n + rot
        p0 = (cx, cy); L = 2400
        p1 = (cx + L * math.cos(math.radians(th - half)), cy + L * math.sin(math.radians(th - half)))
        p2 = (cx + L * math.cos(math.radians(th + half)), cy + L * math.sin(math.radians(th + half)))
        o += '<path d="M%d,%d L%.1f,%.1f L%.1f,%.1f Z" fill="%s"/>' % (cx, cy, p1[0], p1[1], p2[0], p2[1], cols[k % 4])
    o = '<g filter="url(#s)">%s</g>' % o
    # nhan mat troi o tam
    s = ease(tc / C) * (1 - ease(tr / R * 1.4)) if C and R else 1
    if s > .02: o += '<g transform="translate(%d %d) scale(%.2f)"><circle r="150" fill="url(#lg)"/><circle r="70" fill="#fff6d6"/></g>' % (cx, cy, s)
    return o


# ------------------------------------------------------------ HAI CANH CUA (khep -> mo, anh sang khe giua)
def _cua(tc, tr, C, R):
    a = ease(tc / C) if C else 1; b = ease(tr / R) if R else 0
    if tr > 0: a = 1
    shift = (1 - a) * (W / 2 + 40) + b * (W / 2 + 40)      # dich ra ngoai
    o = ""
    # anh sang tran ra o khe khi mo
    if b > 0 and b < 1:
        gap = shift - 6
        o += '<rect x="%.1f" y="0" width="%.1f" height="%d" fill="url(#lg)" opacity="%.2f"/>' % (W / 2 - gap - 90, 2 * gap + 180, H, .9 * (1 - b))
    for side in (-1, 1):
        x0 = (0 if side == -1 else W / 2) + side * shift
        wd = W / 2 + 4
        pan = ('<g filter="url(#s)"><rect x="%.1f" y="0" width="%.1f" height="%d" fill="#7b4426"/>'
               '<rect x="%.1f" y="90" width="%.1f" height="%d" rx="12" fill="#9a5a33"/><rect x="%.1f" y="150" width="%.1f" height="%d" rx="10" fill="#8a4d2b"/>'
               '<rect x="%.1f" y="90" width="%.1f" height="%d" rx="12" fill="none" stroke="#fbe3b4" stroke-opacity=".55" stroke-width="4" stroke-dasharray="3 13" stroke-linecap="round"/>'
               '<circle cx="%.1f" cy="1000" r="26" fill="#f1c25e"/><circle cx="%.1f" cy="1000" r="12" fill="#c8922c"/></g>') % (
            x0, wd, H, x0 + 44, wd - 88, H - 180, x0 + 80, wd - 160, H - 300, x0 + 44, wd - 88, H - 180,
            x0 + (wd - 60 if side == -1 else 60), x0 + (wd - 60 if side == -1 else 60))
        o += pan
    return o


# ------------------------------------------------------------ MONG MAT (khep/mo, vien am)
def _mat(tc, tr, C, R):
    a = ease(tc / C) if C else 1; b = ease(tr / R) if R else 0
    r = 1500 * (1 - a) if tr <= 0 else 1500 * b
    cx, cy = 540, 1000
    d = "M0,0 H%d V%d H0 Z M%.1f,%d a%.1f,%.1f 0 1,0 %.1f,0 a%.1f,%.1f 0 1,0 %.1f,0 Z" % (W, H, cx - r, cy, r, r, 2 * r, r, r, -2 * r)
    o = '<path d="%s" fill="#07080f" fill-rule="evenodd"/>' % d
    if 4 < r < 1450:
        o += '<circle cx="%d" cy="%d" r="%.1f" fill="none" stroke="#e9a46a" stroke-opacity=".8" stroke-width="10"/><circle cx="%d" cy="%d" r="%.1f" fill="none" stroke="#fff" stroke-opacity=".4" stroke-width="4" stroke-dasharray="3 13" stroke-linecap="round"/>' % (cx, cy, r, cx, cy, r + 26)
    return o


KINDS = {"rem": _rem, "song": _song, "quat": _quat, "cua": _cua, "mat": _mat}


def frames(kind, cover, reveal, fps=24):
    n = int(round((cover + reveal) * fps)); out = []
    for f in range(n):
        t = f / fps
        tc = min(t, cover) if kind != "intro" else 0
        tr = max(0.0, t - cover)
        if kind == "intro":
            out.append(_svg(_rem(0, t, 0, reveal, intro=True)))
        else:
            out.append(_svg(KINDS[kind](tc, tr, cover, reveal)))
    return out


def render_transition(kind, out_dir, cover=0.6, reveal=0.8, fps=24, quality_scale=1.0):
    os.makedirs(out_dir, exist_ok=True)
    svgs = frames(kind, cover, reveal, fps)
    async def go():
        from playwright.async_api import async_playwright
        exe = next((c for c in ("/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser") if os.path.exists(c)), None)
        async with async_playwright() as p:
            kw = dict(args=["--no-sandbox"])
            if exe: kw["executable_path"] = exe
            b = await p.chromium.launch(**kw)
            pg = await b.new_page(viewport={"width": W, "height": H})
            await pg.set_content('<html><body style="margin:0;background:transparent"><div id="x"></div></body></html>')
            for i, s in enumerate(svgs):
                await pg.evaluate("s=>{document.getElementById('x').innerHTML=s}", s)
                await pg.screenshot(path=os.path.join(out_dir, "f%03d.png" % i), omit_background=True)
            await b.close()
    asyncio.run(go())
    return len(svgs)


if __name__ == "__main__":
    import sys
    k = sys.argv[1]; d = sys.argv[2]
    print(render_transition(k, d, float(sys.argv[3]) if len(sys.argv) > 3 else .6, float(sys.argv[4]) if len(sys.argv) > 4 else .8))
