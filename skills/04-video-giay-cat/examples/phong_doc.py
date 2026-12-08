"""'Chang trai tu que' - PHIM TU LIEU (phong cach 01): cung loi dan/moc cau/nhac, doi toan bo cach the hien."""
import os, sys, json
HERE = os.path.dirname(__file__)
sys.path.insert(0, os.path.join(HERE, "..", "scripts")); sys.path.insert(0, HERE)
import papercut
import phong_menly3 as pm

STAMPS = ["01 · QUÊ NHÀ", "02 · NHỮNG NĂM ĐI LÀM", "03 · ĐÊM, TRƯỚC MÀN HÌNH", "04 · RA THẾ GIỚI", "05 · CÁNH CỬA KHÔNG MỞ", "06 · SAU CÙNG"]
FADES = [0.8, 0.9, 0.8, 0.9, 1.0]
TRANS = ["fade", "fadeblack", "fade", "fade", "fadeblack"]   # vua phai: chi hoa tron / chim den


def DocScene(*a, **k):
    k["look"] = "doc"; k["shake"] = 5
    z = k.get("zoom", (1.0, 1.08)); k["zoom"] = (z[0], z[1] + .06)
    return papercut.Scene(*a, **k)


def build():
    pm.Scene = DocScene
    scs = [pm.c1(), pm.c2(), pm.c3(), pm.c4(), pm.c5(), pm.c6()]
    from beats import bokeh, haze
    for k, (sc, s) in enumerate(zip(scs, STAMPS)):
        sc.stamp(s, 0.7, 4.2)
        # suong khi quyen chen giua nhom xa va nhom gan -> chieu sau nhu anh that
        idx = next((j for j, l in enumerate(sc.layers) if l["depth"] >= .3), len(sc.layers))
        hy = {0: 1000, 1: 1000, 2: 900, 3: 1050, 4: 1000, 5: 1100}[k]
        sc.layers.insert(idx, dict(name="khi_quyen", svg=haze(sc, hy, 560, .38), depth=.28, sway={}, flicker={}, pivot=(sc.W / 2, sc.H)))
        # bokeh: mo phia xa + mo tien canh
        sc.add("bokeh_xa", bokeh(sc, 10, 300, 1200, 20 + k, None, 30, 70, .16), depth=.12)
        sc.add("bokeh", bokeh(sc, 7, 400, 1700, 40 + k, None, 70, 150, .2), depth=.97)
    return scs
