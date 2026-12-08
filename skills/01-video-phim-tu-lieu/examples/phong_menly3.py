"""'Chang trai tu que' v3 - HINH HIEN THEO TUNG CAU LOI DAN (mốc từ timings.json), chuyen canh co kieu, nhieu lop chieu sau."""
import os, sys, json, random, math
HERE = os.path.dirname(__file__)
sys.path.insert(0, os.path.join(HERE, "..", "scripts")); sys.path.insert(0, HERE)
from papercut import Scene
from figure import figure, walk, idle, sit_type, slump, sit_rest
from beats import *
from phong_menly import strip, buffalo, shops, rain, plane, skyline

FADES = [0.8, 0.9, 0.8, 0.9, 1.0]                       # do dai chuyen canh i -> i+1
TRANS = ["slideleft", "fadeblack", "circleopen", "horzclose", "fadeblack"]
START = 10.4                                           # moi canh bat dau o i*10.4 giay (khop loi dan)
DUR = [START + f for f in FADES] + [12.0]
TIMINGS = os.path.join(HERE, "timings.json")


def A(spec): return " data-anim='%s'" % json.dumps(spec, separators=(",", ":"))


def fig(sc, joints, kx, ky=None, op=None, y=1490, s=1.1, **kw):
    """Nhan vat di theo moc: kx=[[t,x],..] (toa do tuyet doi), ky=[[t,y],..] hoac y co dinh."""
    f = figure(sc.pal, 0, 0, s, joints=joints, **kw)
    ky = ky or [[0, y]]
    return move(f, kx, ky, op=op)


def hut(sc, x, y, s=1.0):
    p = sc.pal
    return ('<g transform="translate(%d %d) scale(%.2f)"><rect x="-110" y="-120" width="220" height="120" fill="%s"/><path d="M-150 -120 L0 -230 L150 -120Z" fill="%s"/>'
            '<path d="M-130 -126 L0 -216 M130 -126 L0 -216" stroke="%s" stroke-width="5" opacity=".4"/><rect x="-26" y="-92" width="52" height="92" fill="%s"/>'
            '<rect x="50" y="-96" width="44" height="40" rx="4" fill="%s"/><path d="M80 -226 q-10 -30 6 -50 q14 -20 0 -44" stroke="%s" stroke-width="8" fill="none" opacity=".6" stroke-linecap="round"%s/></g>') % (
        x, y, s, sc.c(3), sc.c(4), sc.pal["ink"], sc.pal["glow"], sc.pal["glow"], sc.pal["cream"],
        A({"dy": {"b": 0, "a": -12, "T": 3}, "op": {"b": .5, "a": .3, "T": 3}}))


def steps(sc, tops, x0=400, w=190):
    """Cac bac thang giay: tops=[y1,y2,y3] tu thap len cao; bac cuoi la san (keo dai ra phai)."""
    o = []
    for i, t in enumerate(tops):
        x = x0 + i * (w - 10)
        ww = w if i < len(tops) - 1 else 360
        o.append('<g><rect x="%d" y="%d" width="%d" height="%d" fill="%s"/><rect x="%d" y="%d" width="%d" height="16" fill="%s"/></g>' % (
            x, t, ww, 1990 - t, sc.c(2 + (i % 2)), x, t, ww, sc.c(4)))
    return o


def orb(sc, x, y, r=70):
    p = sc.pal
    return ('<g><circle cx="%d" cy="%d" r="%d" fill="url(#lglow)"/><circle cx="%d" cy="%d" r="%d" fill="%s"/>%s</g>') % (
        x, y, int(r * 2.2), x, y, r, p["glow"], star(sc, x, y, int(r * .6), p["cream"]))


def shards(sc, x, y, t0, n=10, seed=2):
    r = random.Random(seed); o = ""
    for i in range(n):
        a = i * 2 * math.pi / n + r.uniform(-.2, .2); d = r.uniform(180, 420)
        sz = r.uniform(30, 62)
        poly = '<polygon points="0,%d %d,%d %d,%d" fill="%s"/>' % (-sz, sz * .8, sz * .5, -sz * .8, sz * .5, sc.pal["glow"])
        spec = {"p": [x, y], "dx": {"k": [[t0, 0], [t0 + 1.3, d * math.cos(a)]]}, "dy": {"k": [[t0, 0], [t0 + .5, d * math.sin(a) - 60], [t0 + 1.6, d * math.sin(a) + 420]]},
                "rot": {"k": [[t0, 0], [t0 + 1.6, r.uniform(-260, 260)]]}, "op": {"k": [[t0, 0], [t0 + .05, 1], [t0 + 1.0, 1], [t0 + 1.7, 0]]}}
        o += '<g%s><g transform="translate(%d %d)">%s</g></g>' % (A(spec), x, y, poly)
    return o


# =============================================================== CANH 1: Thanh Hoa
def c1():
    sc = Scene(DUR[0], "hoang_hon", pan=(-80, 90), zoom=(1.0, 1.1))
    sc.add("troi_rays", fade(rays(sc, 760, 600, op=.16), 6.0, 7.2, 0, 1), depth=0.04)
    sc.add("mat_troi", move(sc.sun(760, 600, 120), keys_y=[[0, 90], [9.5, -40]]), depth=0.05)
    sc.add("may", sc.cloud(80, 420, 1.2, 1) + sc.cloud(640, 300, .8, 1), depth=0.1, sway={"amp": 20, "period": 10})
    sc.add("chim", sc.birds(260, 760, 5), depth=.15, sway={"amp": 30, "ampy": 8, "period": 7})
    sc.add("doi_xa", sc.hills(1120, 190, 0, seed=3), depth=0.2)
    sc.add("suong1", mist(sc, 1180, 200, .22, 16), depth=0.24)
    sc.add("doi_giua", sc.hills(1290, 170, 1, seed=8, bumps=2.2), depth=0.4)
    sc.add("nha", appear(hut(sc, 900, 1300, 1.2), 1.8, "rise", dist=90, d=.8), depth=0.42)           # "Born in Thanh Hoa"
    sc.add("trau", appear(buffalo(sc, 720, 1300, 1.25), 3.5, "slider", dist=260, d=1.1), depth=0.44)    # "A country boy"
    sc.add("duong", strip(sc, 1440, 520, 2, 26), depth=0.62)
    sc.add("be", fig(sc, walk(1.25, lean=5, swing=24), [[0, -330], [.7, -240], [3.0, 380], [6.0, 470], [9.6, 540]], hat=True), depth=0.62)  # "a young man" ... "refused to stand still"
    sc.add("the_thanh_hoa", appear(tag(sc, "Thanh Hóa", 300, 360, 52, -4), 1.8, "drop", out=3.3, d=.55), depth=0.9)
    sc.add("the_tay", appear(tag(sc, "Hai bàn tay trắng", 300, 360, 46, 3), 4.7, "drop", out=6.2, d=.55), depth=0.9)
    sc.add("bui", motes(sc, 22, 500, 1500, 11, sc.pal["cream"]), depth=0.7)
    sc.add("tre", sc.bamboo(50, 1500, 36, seed=1) + sc.bamboo(180, 1300, 26, lean=2, seed=2), depth=0.88, sway={"rot": 1.2, "period": 5}, pivot=(90, 1920))
    sc.add("co", sc.grass(1920, 4, 140), depth=1.0, sway={"rot": .8, "period": 3.5}, pivot=(540, 1920))
    sc.caption("Thanh Hóa, một chàng trai", .7, 3.3, size=56)
    sc.caption("Nhà quê", 3.4, 4.5, size=58)
    sc.caption("Hai bàn tay trắng", 4.6, 6.3, size=56)
    sc.caption("Không chịu đứng yên", 6.4, DUR[0] - 0.9, size=56)
    return sc


# =============================================================== CANH 2: di lam
def c2():
    sc = Scene(DUR[1], "binh_minh", pan=(-90, 100), zoom=(1.0, 1.08))
    sc.add("mat_troi", sc.sun(250, 560, 80), depth=0.04)
    sc.add("doi_xa", sc.hills(1100, 150, 0, seed=12), depth=0.15)
    sc.add("pho_xa", shops(sc, 1290, 1, 6, -60), depth=0.3)
    sc.add("suong", mist(sc, 1250, 200, .18, 13, seed=3), depth=0.34)
    sc.add("pho_gan", shops(sc, 1420, 2, 5, -120), depth=0.45)
    # ---- cac nghe, hien theo tung tu trong loi dan
    mp = "".join(appear(bottle(sc, 190 + i * 70, 1440, 1.0 + i * .08, [sc.pal["accent"], sc.pal["cream"], sc.pal["glow"]][i]), 1.5 + i * .25, "pop", px=190 + i * 70, py=1440, d=.45) for i in range(3))
    sc.add("quay_my_pham", mp + appear('<rect x="110" y="1440" width="320" height="26" rx="6" fill="%s"/>' % sc.c(4), 1.4, "rise", dist=40, d=.4), depth=0.5)
    sc.add("quay_nha_hang", appear('<rect x="470" y="1440" width="260" height="26" rx="6" fill="%s"/>' % sc.c(4), 2.4, "rise", dist=40, d=.4)
           + appear(bowl(sc, 600, 1440, 1.2), 2.6, "pop", px=600, py=1440, d=.5), depth=0.5)
    parcels = ""
    for i, (px, py, tt) in enumerate([(840, 1440, 3.5), (840, 1356, 3.9), (850, 1272, 4.3), (720, 1440, 4.7), (730, 1356, 5.0)]):
        parcels += appear(box(sc, px, py, 1.0, [sc.pal["cream"], sc.pal["glow"], sc.pal["cream"], sc.pal["glow"], sc.pal["cream"]][i]), tt, "drop", dist=380, d=.55)
    sc.add("kien_hang", parcels, depth=0.5)
    sc.add("the_my_pham", appear(tag(sc, "Mỹ phẩm", 260, 1000, 50, -4), 1.5, "drop", out=3.3, d=.5), depth=0.9)
    sc.add("the_nha_hang", appear(tag(sc, "Nhà hàng", 600, 1000, 50, 3), 2.5, "drop", out=4.2, d=.5), depth=0.9)
    sc.add("the_san", appear(tag(sc, "Sàn thương mại điện tử", 560, 1000, 42, -2), 3.5, "drop", out=6.2, d=.5), depth=0.9)
    sc.add("lich", appear(calendar(sc, 300, 860, "3", 1.5), 5.3, "pop", px=300, py=860, out=6.4, d=.5), depth=0.9)      # "Three years"
    sc.add("cty", appear(building(sc, 930, 1440, 1.25), 6.4, "rise", dist=420, d=.8), depth=0.5)                     # "opened his own company"
    sc.add("the_cty", appear(tag(sc, "Công ty riêng", 760, 900, 48, 3), 6.5, "drop", out=8.0, d=.5), depth=0.9)
    sc.add("duong", strip(sc, 1440, 520, 3, 8), depth=0.62)
    kx = [[0, -300], [.5, -230], [9.6, 880]]
    sc.add("nguoi1", fig(sc, walk(1.5, lean=13, bow=14, swing=17, bob=3), kx, props=["sack"], prop_color=sc.c(3), op=[[0, 1], [7.8, 1], [8.2, 0]]), depth=0.62)
    sc.add("nguoi2", fig(sc, walk(1.7, lean=22, bow=26, swing=12, bob=2), kx, props=["sack"], prop_color=sc.c(3), op=[[0, 0], [7.8, 0], [8.2, 1]]), depth=0.62)
    coins = ""
    for i in range(7):
        coins += move(coin(sc, 150 + i * 130, 0, 34), keys_y=[[8.0 + i * .12, -60], [9.2 + i * .12, 1380]], op=[[8.0 + i * .12, 0], [8.1 + i * .12, 1], [9.1 + i * .12, 1], [9.3 + i * .12, 0]])
    sc.add("dong_xu", coins, depth=0.8)
    sc.add("mua", '<g%s>%s</g>' % (A({"loop": [-70, 260, .5]}), rain(sc, 70, 3, .42)), depth=0.9)
    sc.add("mua_nang", fade('<g%s>%s</g>' % (A({"loop": [-80, 300, .45]}), rain(sc, 70, 9, .5)), 7.6, 8.6, 0, 1), depth=0.95)
    sc.add("toi", '<rect width="1080" height="1920" fill="#2a1030" opacity=".18"/>', depth=0.0)
    sc.caption("Làm đủ nghề", .7, 5.2, size=56)
    sc.caption("Ba năm", 5.3, 6.3, size=58)
    sc.caption("Mở công ty riêng", 6.4, 7.9, size=54)
    sc.caption("Mỗi bước đều trả giá", 8.0, DUR[1] - .9, size=54)
    return sc


# =============================================================== CANH 3: thay AI
def c3():
    sc = Scene(DUR[2], "dem", pan=(10, -10), zoom=(1.0, 1.1))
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
    sc.add("anh_sang", fade('<g%s><ellipse cx="560" cy="%d" rx="420" ry="360" fill="url(#lglow)"/></g>' % (A({"op": {"b": .8, "a": .12, "T": 2.4}}), DK - 190), .3, 1.3, 0, 1), depth=0.66)
    ai = ('<g transform="translate(700 %d)"><rect x="-80" y="-60" width="160" height="120" rx="26" fill="%s"/><text x="0" y="28" text-anchor="middle" font-family="Lora" font-weight="700" font-size="84" fill="%s">AI</text></g>' % (DK - 470, sc.pal["glow"], sc.pal["ink"]))
    sc.add("AI", appear(ai, 0.9, "pop", px=700, py=DK - 470, out=3.6, d=.6), depth=0.66)                              # "Then he saw AI"
    sparks = ""
    for i in range(9):
        x = 700 + (i * 37 % 120); T = 4.0 + (i % 3) * .5
        sparks += '<g%s><path d="M%d %d l9 -14 l9 14 l-9 14Z" fill="%s"/></g>' % (A({"loop": [(-14 if i % 2 else 16), -420, T], "loopop": True}), x, DK - 340, sc.pal["glow"])
    sc.add("tia", fade(sparks, .6, 1.6, 0, 1), depth=0.66)
    # "A world far wider than his own": qua cau + mang luoi no ra
    globe = ('<g><circle r="110" fill="%s"/><ellipse rx="46" ry="110" fill="none" stroke="%s" stroke-width="5"/><ellipse rx="100" ry="40" fill="none" stroke="%s" stroke-width="5"/><path d="M-110 0 H110 M0 -110 V110" stroke="%s" stroke-width="4"/></g>'
             % (sc.pal["accent"], sc.pal["cream"], sc.pal["cream"], sc.pal["cream"]))
    nodes = ""
    for i in range(7):
        a = i * 2 * math.pi / 7 + .3; nx, ny = 300 * math.cos(a), 210 * math.sin(a)
        nodes += appear('<path d="M0 0 L%.0f %.0f" stroke="%s" stroke-width="4" opacity=".6"/><circle cx="%.0f" cy="%.0f" r="16" fill="%s"/>' % (nx, ny, sc.pal["glow"], nx, ny, sc.pal["glow"]), 2.6 + i * .18, "pop", d=.4)
    sc.add("the_gioi", '<g transform="translate(560 760)">%s</g>' % appear('<g%s>%s</g>%s' % (A({"dy": {"b": 0, "a": 8, "T": 3}, "rot": {"b": 0, "a": 4, "T": 6}}), globe, nodes), 1.9, "pop", out=3.9, d=.9), depth=0.66)
    # "He thought: out there, people are doing great things": bong suy nghi
    bub = thought(sc, 430, 640, 600, 380)
    bubble = appear(bub, 4.1, "pop", px=330, py=830, out=7.6, d=.6)
    icons = (appear(rocket(sc, 280, 740, 1.0), 5.0, "pop", px=280, py=740, out=7.5, d=.5) + appear(star(sc, 440, 560, 54), 5.5, "pop", px=440, py=560, out=7.5, d=.5)
             + appear(building(sc, 580, 790, .85, True), 6.0, "pop", px=580, py=790, out=7.5, d=.5))
    sc.add("suy_nghi", bubble + icons, depth=0.64)
    # "I have to go there": may bay bay ra cua so + duong bay
    dash = "".join('<circle cx="%d" cy="%d" r="7" fill="%s"/>' % (140 + i * 90, 600 - 22 * math.sin(i * .6), sc.pal["glow"]) for i in range(11))
    sc.add("duong_bay", "".join(appear('<circle cx="%d" cy="%d" r="7" fill="%s"/>' % (140 + i * 90, 600 - 22 * math.sin(i * .6), sc.pal["glow"]), 7.7 + i * .1, "pop", px=140 + i * 90, py=600, d=.3) for i in range(11)), depth=0.2)
    sc.add("may_bay", move('<g transform="translate(0 560)">%s</g>' % plane(sc, .75), keys_x=[[7.6, -120], [10.6, 1250]], op=[[7.6, 0], [7.9, 1]]), depth=0.2)
    sc.add("bui", motes(sc, 18, 300, 1400, 4), depth=0.75)
    sc.caption("Rồi anh thấy AI", .5, 1.8, size=60)
    sc.caption("Một thế giới rộng hơn", 1.9, 3.9, size=54)
    sc.caption("Ngoài kia, người ta làm điều lớn", 4.1, 7.5, size=46)
    sc.caption("Anh phải ra đó", 7.7, DUR[2] - .9, size=58)
    return sc


# =============================================================== CANH 4: tung buoc ra the gioi
def c4():
    sc = Scene(DUR[3], "binh_minh", pan=(-60, 150), zoom=(1.0, 1.14))
    sc.add("rays", fade(rays(sc, 740, 700, op=.12), 5.0, 6.5, 0, 1), depth=0.04)
    sc.add("mat_troi", sc.sun(740, 700, 140), depth=0.04)
    sc.add("may", sc.cloud(60, 520, 1.0, 0) + sc.cloud(640, 800, .8, 0), depth=.1, sway={"amp": 30, "period": 9})
    sc.add("may_bay", '<g%s><g transform="translate(0 420)">%s</g></g>' % (A({"loop": [1500, -80, 10.5], "dx": -250}), plane(sc, .9)), depth=0.12)
    sc.add("thanh_pho", skyline(sc, 1130, 7, (30, 40), 0, 120, 360).replace('width="16" height="24"', 'width="9" height="13"'), depth=0.18)
    for i, (y, a, r) in enumerate([(1180, 150, 0), (1290, 140, 1), (1390, 120, 2)]):
        sc.add("doi%d" % i, sc.hills(y, a, r, seed=20 + i, bumps=2.0 + i * .3), depth=0.22 + i * .15)
        if i == 0: sc.add("suong", mist(sc, 1210, 220, .2, 15, seed=7), depth=0.3)
    sc.add("duong", strip(sc, 1490, 440, 3, 14), depth=0.62)
    tops = [1400, 1310, 1220, 1130]
    st = steps(sc, tops, 400, 190)
    tt = [2.0, 3.1, 4.3, 5.3]
    bl = "".join(appear(b, tt[i], "drop", dist=520, d=.6) for i, b in enumerate(st))
    sc.add("bac_thang", bl, depth=0.62)
    sc.add("cua", appear(door(sc, 1020, 1130, .95, glow=True), 5.6, "pop", px=1020, py=1130, d=.9), depth=0.62)    # "the door would open"
    kx = [[0.2, -150], [2.0, 330], [2.5, 480], [3.4, 500], [3.9, 650], [4.6, 670], [5.0, 830], [5.7, 850], [6.2, 930], [9.6, 975]]
    ky = [[0, 1490], [2.0, 1490], [2.5, 1400], [3.4, 1400], [3.9, 1310], [4.6, 1310], [5.0, 1220], [5.7, 1220], [6.2, 1130], [9.8, 1130]]
    sc.add("nguoi", fig(sc, walk(1.0, lean=9, swing=27, bob=5), kx, ky, props=["suitcase", "backpack"], prop_color=sc.pal["accent"], s=1.05), depth=0.62)
    sc.add("t1", appear(tag(sc, "Công cụ", 495, 1330, 38, -3), 2.5, "drop", d=.5, dist=140), depth=0.62)
    sc.add("t2", appear(tag(sc, "Thị trường", 675, 1240, 38, 3), 3.6, "drop", d=.5, dist=140), depth=0.62)
    sc.add("t3", appear(tag(sc, "Đối tác", 855, 1150, 38, -3), 4.8, "drop", d=.5, dist=140), depth=0.62)
    sc.add("bui", motes(sc, 22, 400, 1500, 13), depth=0.7)
    sc.add("co", sc.grass(1920, 4, 130), depth=1.0, sway={"rot": .8, "period": 3.5}, pivot=(540, 1920))
    sc.caption("Anh học từng chút", .5, 1.9, size=56)
    sc.caption("Từng công cụ, từng thị trường", 2.0, 4.2, size=44)
    sc.caption("Từng đối tác", 4.3, 5.4, size=56)
    sc.caption("Đến đủ gần, cánh cửa sẽ mở", 5.5, DUR[3] - .9, size=48)
    return sc


# =============================================================== CANH 5: vo mong
def c5():
    sc = Scene(DUR[4], "dem", pan=(0, 40), zoom=(1.0, 1.12))
    sc.add("sao", sc.stars(14, 60, 700, seed=9), depth=0.03, flicker={"amp": .8, "period": 3})
    # nhung "dieu lon lao": 3 qua cau sang troi di roi tat dan
    o1 = appear(move(orb(sc, 250, 560), keys_y=[[4.2, 0], [5.3, -120]]), 4.3, "pop", px=250, py=560, out=5.0, d=.5)
    o2 = appear(move(orb(sc, 560, 420), keys_y=[[4.4, 0], [6.1, -160]]), 4.5, "pop", px=560, py=420, out=5.8, d=.5)
    o3 = appear(move(orb(sc, 840, 640), keys_y=[[4.6, 0], [6.8, -140]]), 4.7, "pop", px=840, py=640, out=6.6, d=.5)
    sc.add("dieu_lon", o1 + o2 + o3, depth=0.1)
    sc.add("thanh_pho_xa", skyline(sc, 1330, 31, (4.3, 7.4), 1, 220, 700), depth=0.2)
    sc.add("suong", mist(sc, 1300, 220, .16, 12, seed=4), depth=0.26)
    sc.add("thanh_pho_gan", skyline(sc, 1460, 77, (4.5, 7.6), 2, 200, 620), depth=0.38)
    sc.add("duong", strip(sc, 1440, 520, 3, 0), depth=0.6)
    sc.add("tuong_nha", '<rect x="580" y="1010" width="460" height="480" fill="%s"/>%s' % (sc.c(3), "".join('<rect x="%d" y="%d" width="40" height="52" rx="4" fill="#000" opacity=".25"/>' % (x, y) for x in (610, 700, 880, 970) for y in (1050, 1160))), depth=0.62)
    dx_, dy_ = 770, 1490
    d_closed = door(sc, dx_, dy_, .85)
    sc.add("cua", appear(move(d_closed, rot=[[2.5, 0], [2.62, -2.5], [2.8, 2.2], [2.95, -1.6], [3.1, 1.0], [3.3, 0]], px=dx_, py=dy_), 1.9, "pop", px=dx_, py=dy_, d=.7), depth=0.62)  # "No door opens"
    sc.add("khoa", appear('<g transform="translate(%d %d)"><rect x="-26" y="-6" width="52" height="46" rx="8" fill="%s"/><path d="M-15 -6 V-24 Q0 -44 15 -24 V-6" stroke="%s" stroke-width="8" fill="none"/></g>' % (dx_, dy_ - 190, sc.pal["accent"], sc.pal["accent"]), 3.3, "pop", px=dx_, py=dy_ - 170, d=.5), depth=0.62)
    sc.add("den", '<rect x="440" y="1010" width="14" height="440" fill="%s"/><path d="M440 1012 q-70 -10 -80 40" stroke="%s" stroke-width="12" fill="none"/>' % (sc.c(4), sc.c(4)), depth=0.6)
    lamp = '<g%s><ellipse cx="300" cy="1330" rx="330" ry="330" fill="url(#lglow)"/></g>' % A({"op": {"k": [[0, .95], [6.8, .95], [8.6, .25]]}})
    sc.add("hao_quang", lamp, depth=0.6, flicker={"amp": .5, "period": 1.3})
    kx = [[0.2, -200], [1.9, 400], [9.6, 400]]
    sc.add("di", fig(sc, walk(1.2, lean=11, bow=10, swing=22, bob=3), kx, props=["suitcase"], prop_color=sc.c(3), op=[[0, 1], [1.7, 1], [2.1, 0]]), depth=0.64)
    sc.add("dung", fig(sc, idle(3.0, 6), [[0, 400]], props=["suitcase"], prop_color=sc.c(3), op=[[0, 0], [1.7, 0], [2.1, 1], [6.5, 1], [7.0, 0]]), depth=0.64)
    sc.add("guc", fig(sc, slump(0.2, 3.0), [[0, 400]], props=["suitcase"], prop_color=sc.c(3), op=[[0, 0], [6.5, 0], [7.0, 1]]), depth=0.64)
    sc.add("mua", '<g%s>%s</g>' % (A({"loop": [-70, 260, .5]}), rain(sc, 90, 5, .35)), depth=0.9)
    sc.add("mua2", fade('<g%s>%s</g>' % (A({"loop": [-80, 300, .45]}), rain(sc, 90, 8, .4)), 6.5, 8.0, 0, 1), depth=0.95)
    sc.caption("Không ai chờ sẵn", .5, 1.8, size=58)
    sc.caption("Không cánh cửa nào mở sẵn", 1.9, 4.2, size=48)
    sc.caption("Điều lớn lao không đứng đợi", 4.3, 6.8, size=48)
    sc.caption("Chưa từng đợi ai", 7.0, DUR[4] - 1.0, size=58)
    return sc


# =============================================================== CANH 6: dau mo / doi tay
def c6():
    sc = Scene(DUR[5], "dem", pan=(0, 0), zoom=(1.0, 1.08))
    sc.add("sao", sc.stars(70, 60, 1100, seed=21), depth=0.03, flicker={"amp": .35, "period": 2.6})
    sc.add("trang", fade(sc.moon(300, 360, 105), 6, 12, 1, .35), depth=0.06)
    sc.add("binh_minh", fade('<ellipse cx="540" cy="1290" rx="800" ry="340" fill="url(#lglow)"/>', 3.8, 12, 0, .9), depth=0.1)
    sc.add("rays", fade(rays(sc, 540, 1290, 11, 1900, .16, 24), 5.5, 11, 0, 1), depth=0.1)
    sc.add("doi_xa", sc.hills(1230, 180, 0, seed=41), depth=0.2)
    sc.add("suong", mist(sc, 1300, 240, .2, 17, seed=9), depth=0.3)
    sc.add("doi_gan", sc.hills(1400, 160, 1, seed=43), depth=0.4)
    sc.add("chim", move(sc.birds(0, 640, 6, 1.2), keys_x=[[8.0, -300], [12, 1300]], op=[[8, 0], [8.4, 1]]), depth=0.12)
    sc.add("san", strip(sc, 1470, 450, 2, 6), depth=0.6)
    sc.add("vali", '<rect x="410" y="1380" width="250" height="92" rx="14" fill="%s"/><rect x="500" y="1362" width="70" height="22" rx="9" fill="none" stroke="%s" stroke-width="8"/>' % (sc.pal["accent"], sc.c(4)), depth=0.62)
    sc.add("den", '<circle cx="800" cy="1420" r="210" fill="url(#lglow)"/><rect x="780" y="1408" width="40" height="64" rx="18" fill="%s"/><rect x="792" y="1398" width="16" height="12" rx="3" fill="%s"/>' % (sc.pal["accent"], sc.c(4)), depth=0.64, flicker={"amp": .2, "period": 2.2})
    sc.add("nguoi", appear(figure(sc.pal, 510, 1472, 1.15, joints=sit_rest()), 0.6, "rise", dist=70, d=.9), depth=0.63)      # "sat down"
    # giac mo: qua cau sang tren dau -> vo (2.3)
    dream = orb(sc, 720, 1000, 80)
    sc.add("giac_mo", appear(move(dream, op=[[0, 1], [2.3, 1], [2.4, 0]]), 0.9, "pop", px=720, py=1000, d=.7), depth=0.64)
    sc.add("manh_vo", shards(sc, 720, 1000, 2.3, 11), depth=0.64)
    # "his two hands were still there": vung sang quanh ban tay
    sc.add("ban_tay", fade('<ellipse cx="600" cy="1355" rx="200" ry="130" fill="url(#lglow)"/>', 3.7, 4.8, 0, 1), depth=0.64, flicker={"amp": .25, "period": 2.4})
    sc.add("bui", motes(sc, 26, 500, 1500, 17), depth=0.72)
    sc.add("co", sc.grass(1920, 4, 120), depth=1.0, sway={"rot": .8, "period": 3.5}, pivot=(540, 1920))
    sc.caption("Chàng trai ngồi lại", .6, 2.0, size=56)
    sc.caption("Mộng đã vỡ", 2.1, 3.5, size=60)
    sc.caption("Còn đôi tay thì vẫn còn đó", 3.7, 10.2, size=52)
    return sc


def build():
    return [c1(), c2(), c3(), c4(), c5(), c6()]


def srt_times():
    return [[(s, a + i * START, b + i * START) for s, a, b in sc] for i, sc in enumerate(json.load(open(TIMINGS, encoding="utf-8")))]
