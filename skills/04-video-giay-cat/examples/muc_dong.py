"""Video mau: 'Chieu que' - chu be thoi sao, dieu, tre, hoang hon -> dem. 2 canh x 6 giay."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
from papercut import Scene


def canh_hoang_hon():
    sc = Scene(duration=6, palette="hoang_hon", pan=(-40, 40), zoom=(1.0, 1.09))
    sc.add("mat_troi", sc.sun(760, 520, 120), depth=0.05)
    sc.add("may", sc.cloud(120, 380, 1.2, 1) + sc.cloud(640, 250, 0.9, 1), depth=0.1,
           sway={"amp": 18, "period": 9})
    sc.add("chim", sc.birds(180, 640, 5), depth=0.18, sway={"amp": 26, "ampy": 8, "period": 6})
    sc.add("doi_xa", sc.hills(1040, 220, ramp=0, seed=3), depth=0.2)
    sc.add("doi_giua", sc.hills(1230, 200, ramp=1, seed=8, bumps=2.2), depth=0.4)
    sc.add("doi_gan", sc.hills(1420, 160, ramp=2, seed=5, bumps=2.6), depth=0.6)
    sc.add("tre_trai", sc.bamboo(70, 1500, 36, seed=1) + sc.bamboo(190, 1300, 26, lean=2, seed=2) + sc.bamboo(20, 1650, 24, seed=3),
           depth=0.85, sway={"rot": 1.2, "period": 5}, pivot=(100, 1920))
    sc.add("dieu", sc.kite(830, 760, 1.0), depth=0.5, sway={"amp": 14, "ampy": 10, "rot": 4, "period": 4}, pivot=(830, 900))
    sc.add("be_thoi_sao", sc.boy_flute(520, 980, 0.95), depth=0.7)
    sc.add("co_truoc", sc.grass(1920, 4, 170), depth=1.0, sway={"rot": 0.8, "period": 3.5}, pivot=(540, 1920))
    sc.caption("Chiều quê", 0.6, 5.4)
    return sc


def canh_dem():
    sc = Scene(duration=6, palette="dem", pan=(30, -30), zoom=(1.08, 1.0))
    sc.add("sao", sc.stars(55, 60, 1000), depth=0.03, flicker={"amp": 0.45, "period": 2.4})
    sc.add("trang", sc.moon(300, 420, 130), depth=0.06)
    sc.add("may", sc.cloud(560, 600, 1.1, 0), depth=0.1, sway={"amp": 20, "period": 10})
    sc.add("doi_xa", sc.hills(1100, 200, ramp=0, seed=4), depth=0.2)
    sc.add("doi_giua", sc.hills(1290, 190, ramp=1, seed=9, bumps=2.4), depth=0.4)
    sc.add("den_long", sc.lantern(250, 1150, 1.2) + sc.lantern(840, 1010, 0.9), depth=0.55,
           sway={"amp": 8, "ampy": 6, "period": 4}, flicker={"amp": 0.25, "period": 1.7})
    sc.add("doi_gan", sc.hills(1470, 150, ramp=2, seed=6), depth=0.65)
    sc.add("tre_phai", sc.bamboo(900, 1400, 34, lean=-2, seed=4) + sc.bamboo(1010, 1600, 30, seed=5), depth=0.85,
           sway={"rot": 1.2, "period": 5.5}, pivot=(950, 1920))
    sc.add("co_truoc", sc.grass(1920, 4, 170), depth=1.0, sway={"rot": 0.8, "period": 3.5}, pivot=(540, 1920))
    sc.caption("Đêm xuống, tiếng sáo còn vang", 0.6, 5.4, size=56)
    return sc


def build():
    return [canh_hoang_hon(), canh_dem()]
