"""'Chang trai tu que' v2 - nhan vat co khop, dang rieng tung canh. 6 canh, ~64 giay."""
import os, sys, json, random, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
from papercut import Scene
from figure import figure, walk, idle, sit_type, slump, sit_rest

D, FADE = 11.0, 0.6

def A(spec): return " data-anim='%s'" % json.dumps(spec, separators=(",", ":"))

def strip(sc, y, h, ramp, wob=0):
    return '<path d="M-40 %d Q270 %d 540 %d T1120 %d V%d H-40Z" fill="%s"/>' % (y, y - wob, y + wob * .5, y, y + h, sc.c(ramp))

def buffalo(sc, x, y, s=1.0):
    ink = sc.pal["ink"]
    return ('<g transform="translate(%d %d) scale(%.2f)" fill="%s"><ellipse cx="0" cy="-80" rx="105" ry="52"/><path d="M72 -112 Q124 -122 146 -72 Q156 -40 124 -32 Q104 -62 70 -62Z"/>'
            '<path d="M130 -96 Q150 -140 104 -146" stroke="%s" stroke-width="11" fill="none" stroke-linecap="round"/><path d="M138 -90 Q176 -112 170 -142" stroke="%s" stroke-width="11" fill="none" stroke-linecap="round"/>'
            '<rect x="-78" y="-46" width="20" height="50"/><rect x="-42" y="-46" width="20" height="50"/><rect x="34" y="-46" width="20" height="50"/><rect x="68" y="-46" width="20" height="50"/>'
            '<path d="M-100 -90 Q-136 -78 -128 -34" stroke="%s" stroke-width="8" fill="none" stroke-linecap="round"/></g>') % (x, y, s, ink, ink, ink, ink)

def shops(sc, y, ramp=1, n=5, x0=-20):
    r = random.Random(4); o = ""; x = x0
    for i in range(n):
        w = r.randint(190, 260); h = r.randint(220, 340); col = sc.c(ramp + (i % 2)); awn = [sc.pal["accent"], sc.pal["cream"], sc.pal["glow"]][i % 3]
        o += '<rect x="%d" y="%d" width="%d" height="%d" fill="%s"/><path d="M%d %d H%d L%d %d H%d Z" fill="%s"/>' % (x, y - h, w, h, col, x - 8, y - h + 70, x + w + 8, x + w - 10, y - h + 118, x + 10, awn)
        for k in range(2):
            o += '<rect x="%d" y="%d" width="56" height="70" rx="6" fill="%s" opacity=".9"/>' % (x + 26 + k * 76, y - h + 150, sc.pal["glow"])
        o += '<rect x="%d" y="%d" width="64" height="86" fill="%s" opacity=".55"/>' % (x + w - 84, y - 86, sc.pal["ink"])
        x += w + r.randint(8, 30)
    return o

def rain(sc, n=70, seed=3, op=.45):
    r = random.Random(seed); o = ""
    for _ in range(n):
        x, y = r.uniform(-100, 1180), r.uniform(-200, 1900); l = r.uniform(50, 110)
        o += '<path d="M%.0f %.0f l-14 %.0f" stroke="%s" stroke-width="3" stroke-linecap="round" opacity="%.2f"/>' % (x, y, l, sc.pal["cream"], op)
    return o

def plane(sc, s=1.0):
    c, ink = sc.pal["cream"], sc.pal["accent"]
    return ('<g transform="scale(%.2f)"><path d="M-150 0 Q-20 -34 150 -6 L170 4 Q60 22 -150 14Z" fill="%s"/><path d="M-20 -6 L-80 -90 L-48 -90 L40 -6Z" fill="%s"/>'
            '<path d="M-20 14 L-70 70 L-40 70 L40 12Z" fill="%s" opacity=".8"/><path d="M-150 0 L-176 -46 L-138 -40 L-104 -2Z" fill="%s"/>'
            '<g fill="%s">%s</g></g>') % (s, c, c, c, ink, ink, "".join('<circle cx="%d" cy="-6" r="5"/>' % (x) for x in range(-60, 90, 24)))

def skyline(sc, base, seed, lights_off, ramp=1, hmin=260, hmax=760):
    r = random.Random(seed); o = ""; x = -30
    while x < 1120:
        w = r.randint(90, 170); h = r.randint(hmin, hmax)
        o += '<rect x="%d" y="%d" width="%d" height="%d" fill="%s"/>' % (x, base - h, w, h, sc.c(ramp + (1 if r.random() < .4 else 0)))
        for wy in range(base - h + 30, base - 40, 46):
            for wx in range(x + 14, x + w - 22, 34):
                if r.random() < .62:
                    t_off = r.uniform(lights_off[0], lights_off[1])
                    spec = {"op": {"k": [[0, 1], [t_off, 1], [t_off + .6, 0]]}} if r.random() < .85 else {"op": {"b": .6, "a": .4, "T": r.uniform(1.2, 2.5)}}
                    o += '<rect x="%d" y="%d" width="16" height="24" rx="2" fill="%s"%s/>' % (wx, wy, sc.pal["glow"], A(spec))
        x += w + r.randint(-6, 14)
    return o

def c1():
    sc = Scene(D, "hoang_hon", pan=(-80, 80), zoom=(1.0, 1.08))
    sc.add("mat_troi", sc.sun(760, 560, 120), depth=0.05)
    sc.add("may", sc.cloud(80, 420, 1.2, 1) + sc.cloud(640, 300, .8, 1), depth=0.1, sway={"amp": 20, "period": 10})
    sc.add("chim", sc.birds(260, 760, 5), depth=.15, sway={"amp": 30, "ampy": 8, "period": 7})
    sc.add("doi_xa", sc.hills(1120, 190, 0, seed=3), depth=0.2)
    sc.add("doi_giua", sc.hills(1290, 170, 1, seed=8, bumps=2.2), depth=0.4)
    sc.add("trau", buffalo(sc, 700, 1290, 1.3), depth=0.4)
    sc.add("duong", strip(sc, 1440, 520, 2, 26), depth=0.62)
    sc.add("be", figure(sc.pal, 440, 1480, 1.1, joints=walk(1.25, lean=5, swing=24), hat=True, props=["bundle"]), depth=0.62)
    sc.add("tre", sc.bamboo(50, 1500, 36, seed=1) + sc.bamboo(180, 1300, 26, lean=2, seed=2), depth=0.88, sway={"rot": 1.2, "period": 5}, pivot=(90, 1920))
    sc.add("co", sc.grass(1920, 4, 140), depth=1.0, sway={"rot": .8, "period": 3.5}, pivot=(540, 1920))
    sc.caption("Thanh Hóa, một chàng trai", .8, D - .8, size=58)
    return sc

def c2():
    sc = Scene(D, "binh_minh", pan=(-90, 90), zoom=(1.0, 1.07))
    sc.add("mat_troi", sc.sun(250, 560, 80), depth=0.04)
    sc.add("doi_xa", sc.hills(1100, 150, 0, seed=12), depth=0.15)
    sc.add("pho_xa", shops(sc, 1290, 1, 6, -60), depth=0.3)
    sc.add("pho_gan", shops(sc, 1420, 2, 5, -120), depth=0.45)
    sc.add("duong", strip(sc, 1440, 520, 3, 8), depth=0.62)
    sc.add("nguoi", figure(sc.pal, 520, 1490, 1.1, joints=walk(1.5, lean=13, bow=16, swing=17, bob=3), props=["sack"], prop_color=sc.c(3)), depth=0.62)
    sc.add("mua", '<g%s>%s</g>' % (A({"loop": [-70, 260, .5]}), rain(sc)), depth=0.9)
    sc.add("toi", '<rect width="1080" height="1920" fill="#2a1030" opacity=".18"/>', depth=0.0)
    sc.caption("Làm đủ nghề, trả đủ giá", .8, D - .8, size=58)
    return sc

def c3():
    sc = Scene(D, "dem", pan=(10, -10), zoom=(1.0, 1.08))
    F, DK = 1480, 1305
    sc.add("tuong", '<rect width="1080" height="%d" fill="%s"/>' % (F, sc.c(1)), depth=0.0)
    win = ('<rect x="740" y="200" width="300" height="440" rx="14" fill="%s"/><rect x="756" y="216" width="268" height="408" fill="%s"/>' % (sc.c(4), sc.pal["bg"][1])
           + sc.moon(850, 330, 52) + "".join('<path d="M%d %d l5 8 l-5 8 l-5 -8Z" fill="%s"/>' % (x, y, sc.pal["glow"]) for x, y in [(790, 270), (960, 300), (900, 480), (800, 520), (990, 560)])
           + '<path d="M890 216 V624 M756 420 H1024" stroke="%s" stroke-width="10"/>' % sc.c(4))
    sc.add("cua_so", win, depth=0.08)
    sc.add("san", '<rect y="%d" width="1080" height="500" fill="%s"/>' % (F, sc.c(3)), depth=0.3)
    sc.add("ban", '<rect x="330" y="%d" width="710" height="24" rx="6" fill="%s"/><rect x="370" y="%d" width="24" height="%d" fill="%s"/><rect x="990" y="%d" width="24" height="%d" fill="%s"/>' % (DK, sc.c(4), DK + 24, F - DK - 24, sc.c(4), DK + 24, F - DK - 24, sc.c(4)), depth=0.5)
    sc.add("ghe", '<rect x="100" y="1395" width="200" height="24" rx="8" fill="%s"/><rect x="190" y="1419" width="20" height="%d" fill="%s"/><rect x="130" y="%d" width="140" height="14" rx="6" fill="%s"/>' % (sc.c(4), F - 1419, sc.c(4), F - 10, sc.c(4)), depth=0.55)
    sc.add("nguoi", figure(sc.pal, 220, F, 1.25, joints=sit_type(0.5, 14)), depth=0.6)
    sc.add("laptop", '<rect x="410" y="%d" width="230" height="14" rx="4" fill="%s"/><path d="M628 %d L690 %d L712 %d L650 %d Z" fill="%s"/><path d="M634 %d L688 %d L694 %d L640 %d Z" fill="%s"/>' % (DK - 14, sc.pal["cream"], DK - 14, DK - 340, DK - 336, DK - 8, sc.c(4), DK - 16, DK - 326, DK - 326, DK - 14, sc.pal["glow"]), depth=0.62)
    sc.add("anh_sang", '<g%s><ellipse cx="560" cy="%d" rx="420" ry="360" fill="url(#lglow)"/></g>' % (A({"op": {"b": .8, "a": .12, "T": 2.4}}), DK - 190), depth=0.66)
    sparks = ""
    for i in range(9):
        x = 700 + (i * 37 % 120); T = 4.0 + (i % 3) * .5
        sparks += '<g%s><path d="M%d %d l9 -14 l9 14 l-9 14Z" fill="%s"/></g>' % (A({"loop": [(-14 if i % 2 else 16), -420, T], "loopop": True}), x, DK - 340, sc.pal["glow"])
    sc.add("tia", sparks, depth=0.66)
    globe = ('<g%s><circle r="110" fill="%s"/><ellipse rx="46" ry="110" fill="none" stroke="%s" stroke-width="5"/><ellipse rx="100" ry="40" fill="none" stroke="%s" stroke-width="5"/><path d="M-110 0 H110 M0 -110 V110" stroke="%s" stroke-width="4"/></g>'
             % (A({"sx": {"k": [[0, 0], [4, 0], [6.2, 1]]}, "p": [0, 0], "dy": {"b": 0, "a": 8, "T": 3}}), sc.pal["accent"], sc.pal["cream"], sc.pal["cream"], sc.pal["cream"]))
    sc.add("qua_cau", '<g transform="translate(560 760)">%s</g>' % globe, depth=0.66)
    sc.caption("Rồi anh thấy AI", .8, D - .8, size=62)
    return sc

def c4():
    sc = Scene(D, "binh_minh", pan=(-100, 100), zoom=(1.0, 1.08))
    sc.add("mat_troi", sc.sun(740, 700, 140), depth=0.04)
    sc.add("may", sc.cloud(60, 520, 1.0, 0) + sc.cloud(640, 800, .8, 0), depth=.1, sway={"amp": 30, "period": 9})
    sc.add("may_bay", '<g%s><g transform="translate(0 420)">%s</g></g>' % (A({"loop": [1500, -80, 10.5], "dx": -250}), plane(sc, .9)), depth=0.12)
    sc.add("thanh_pho", skyline(sc, 1130, 7, (30, 40), 0, 120, 360).replace('width="16" height="24"', 'width="9" height="13"'), depth=0.18)
    for i, (y, a, r) in enumerate([(1180, 150, 0), (1290, 140, 1), (1390, 120, 2)]):
        sc.add("doi%d" % i, sc.hills(y, a, r, seed=20 + i, bumps=2.0 + i * .3), depth=0.22 + i * .15)
    sc.add("duong", strip(sc, 1440, 520, 3, 14), depth=0.65)
    sc.add("nguoi", figure(sc.pal, 500, 1490, 1.15, joints=walk(1.0, lean=9, swing=27, bob=5), props=["suitcase", "backpack"], prop_color=sc.pal["accent"]), depth=0.65)
    sc.add("co", sc.grass(1920, 4, 130), depth=1.0, sway={"rot": .8, "period": 3.5}, pivot=(540, 1920))
    sc.caption("Từng bước ra thế giới", .8, D - .8, size=58)
    return sc

def c5():
    sc = Scene(D, "dem", pan=(0, 0), zoom=(1.0, 1.1))
    sc.add("sao", sc.stars(14, 60, 700, seed=9), depth=0.03, flicker={"amp": .8, "period": 3})
    sc.add("thanh_pho_xa", skyline(sc, 1330, 31, (1.5, 8.5), 1, 220, 700), depth=0.2)
    sc.add("thanh_pho_gan", skyline(sc, 1460, 77, (2.5, 9), 2, 200, 620), depth=0.38)
    sc.add("duong", strip(sc, 1440, 520, 3, 0), depth=0.6)
    sc.add("den", '<rect x="690" y="1010" width="14" height="440" fill="%s"/><path d="M690 1012 q-70 -10 -80 40" stroke="%s" stroke-width="12" fill="none"/>' % (sc.c(4), sc.c(4)), depth=0.6)
    sc.add("hao_quang", '<g%s><ellipse cx="520" cy="1330" rx="330" ry="330" fill="url(#lglow)"/></g>' % A({"op": {"b": .9, "a": .08, "T": 2.1}}), depth=0.6, flicker={"amp": .5, "period": 1.3})
    sc.add("nguoi", figure(sc.pal, 450, 1490, 1.05, joints=slump(2.0, 7.5), props=["suitcase"], prop_color=sc.c(3)), depth=0.64)
    sc.add("mua", '<g%s>%s</g>' % (A({"loop": [-70, 260, .5]}), rain(sc, 90, 5, .35)), depth=0.9)
    sc.caption("Không cánh cửa nào mở sẵn", .8, D - .8, size=54)
    return sc

def c6():
    sc = Scene(D + 1, "dem", pan=(0, 0), zoom=(1.0, 1.06))
    sc.add("sao", sc.stars(70, 60, 1100, seed=21), depth=0.03, flicker={"amp": .35, "period": 2.6})
    sc.add("trang", sc.moon(300, 360, 105), depth=0.06)
    sc.add("binh_minh", '<g%s><ellipse cx="540" cy="1290" rx="760" ry="300" fill="url(#lglow)"/></g>' % A({"op": {"k": [[0, 0], [7, 0], [12, .6]]}}), depth=0.1)
    sc.add("doi_xa", sc.hills(1230, 180, 0, seed=41), depth=0.2)
    sc.add("doi_gan", sc.hills(1400, 160, 1, seed=43), depth=0.4)
    sc.add("san", strip(sc, 1470, 450, 2, 6), depth=0.6)
    sc.add("vali", '<rect x="410" y="1380" width="250" height="92" rx="14" fill="%s"/><rect x="500" y="1362" width="70" height="22" rx="9" fill="none" stroke="%s" stroke-width="8"/>' % (sc.pal["accent"], sc.c(4)), depth=0.62)
    sc.add("den", '<circle cx="800" cy="1420" r="210" fill="url(#lglow)"/><rect x="780" y="1408" width="40" height="64" rx="18" fill="%s"/><rect x="792" y="1398" width="16" height="12" rx="3" fill="%s"/>' % (sc.pal["accent"], sc.c(4)), depth=0.64, flicker={"amp": .2, "period": 2.2})
    sc.add("nguoi", figure(sc.pal, 510, 1472, 1.15, joints=sit_rest()), depth=0.63)
    sc.add("co", sc.grass(1920, 4, 120), depth=1.0, sway={"rot": .8, "period": 3.5}, pivot=(540, 1920))
    sc.caption("Mộng vỡ. Đôi tay còn đó.", .8, D - .2, size=56)
    return sc

def build():
    return [c1(), c2(), c3(), c4(), c5(), c6()]

LINES = [
 "Có một chàng trai. Sinh ra ở Thanh Hóa. Nhà quê. Không có gì trong tay. Chỉ có một điều: anh không chịu đứng yên.",
 "Anh đi làm. Làm mỹ phẩm. Làm nhà hàng. Làm bán hàng trên sàn thương mại điện tử. Ba năm. Rồi mở công ty riêng. Mỗi bước đều phải trả giá.",
 "Rồi anh thấy AI. Thấy một thế giới rộng hơn. Anh nghĩ: ở ngoài kia, người ta đang làm những điều lớn lao. Anh phải ra đó.",
 "Anh học từng chút. Từng công cụ. Từng thị trường. Từng đối tác. Anh tin rằng chỉ cần đến đủ gần, cánh cửa sẽ mở.",
 "Nhưng không ai chờ sẵn. Không cánh cửa nào mở chỉ vì anh đến. Những điều lớn lao hóa ra không đứng đợi ở đâu cả. Chúng chưa từng đứng đợi ai.",
 "Chàng trai ngồi lại. Mộng đã vỡ. Còn đôi tay thì vẫn còn đó.",
]

def srt_times():
    t, out = 0.0, []
    for sc in build():
        out.append((t + .6, t + sc.duration - .3)); t += sc.duration - FADE
    return out
