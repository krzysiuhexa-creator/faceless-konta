"""Plansze odcinka 3 („dlaczego innym dajesz świetne rady, a sobie żadnych”) – metafora: kibic na trybunach vs zawodnik na boisku.
Wszystkie czasy przypięte do słów lektora. Kompozycje i rysunki nowe, z silnika tylko narzędzia."""
import json, random, re, math
from engine import *

TL = json.load(open("/home/claude/faceless/yt/odc3/timeline.json"))
F = {f["id"]: f for f in TL["frags"]}
S = lambda i: F[i]["t0"]
E = lambda i: F[i]["t1"]

def A(fid, phrase, n=1):
    txt = F[fid]["text"]; c = -1
    for _ in range(n):
        c = txt.index(phrase, c + 1)
    rows = F[fid]["map"]
    for cs, ce, ts, te in rows:
        if cs <= c < ce:
            return round(ts + (c - cs) / max(1, ce - cs) * (te - ts), 3)
    return rows[-1][3]

def te(items):
    m = 0
    for it in items:
        if not it: continue
        s = it["s"]
        t0 = float(re.search(r'data-t0="__T([\d.]+)__"', s).group(1)) if 'data-t0="__T' in s else it["t"]
        du = float(re.search(r'data-du="([\d.]+)"', s).group(1)) if 'data-du="' in s else 0
        m = max(m, t0 + du)
    return m

def slow(item, od):
    item["s"] = item["s"].replace('data-od="0.4"', f'data-od="{od}"'); return item

def with_out(item, t, od=0.4):
    """znikanie dla elementów bez parametru out (np. licznik)"""
    item["s"] = item["s"].replace(' data-k=', f' data-out="__T{t:.3f}__" data-od="{od}" data-k=', 1); return item

random.seed(33)
GR = "rgba(237,235,228,.18)"   # mgła / kurz kredą

# ─────────── nowe rysunki kredą (tylko pod ten odcinek) ───────────
def rrect(x, y, w, h, r=24):
    return (f"M{x+r} {y} L{x+w-r} {y} Q{x+w} {y} {x+w} {y+r} L{x+w} {y+h-r} Q{x+w} {y+h} {x+w-r} {y+h} "
            f"L{x+r} {y+h} Q{x} {y+h} {x} {y+h-r} L{x} {y+r} Q{x} {y} {x+r} {y}")
def phone_big(x, y, w, h):
    return [rrect(x, y, w, h, 46), f"M{x+w/2-40:.0f} {y+30} L{x+w/2+40:.0f} {y+30} M{x+w/2-30:.0f} {y+h-34} L{x+w/2+30:.0f} {y+h-34}"]
def clock(cx, cy, r, hour):
    a = math.radians(hour * 30 - 90)
    ticks = " ".join(f"M{cx + r*0.82*math.cos(math.radians(k*30)):.0f} {cy + r*0.82*math.sin(math.radians(k*30)):.0f} "
                     f"L{cx + r*0.94*math.cos(math.radians(k*30)):.0f} {cy + r*0.94*math.sin(math.radians(k*30)):.0f}" for k in range(0, 12, 3))
    return [ell(cx, cy, r, r) + " " + ticks,
            f"M{cx} {cy} L{cx} {cy - r*0.74:.0f} M{cx} {cy} L{cx + r*0.5*math.cos(a):.0f} {cy + r*0.5*math.sin(a):.0f}"]
def crown(cx, cy, s=1.0):
    q = lambda v: round(v * s)
    return (f"M{cx-q(70)} {cy+q(35)} L{cx-q(70)} {cy-q(30)} L{cx-q(35)} {cy+q(2)} L{cx} {cy-q(48)} L{cx+q(35)} {cy+q(2)} "
            f"L{cx+q(70)} {cy-q(30)} L{cx+q(70)} {cy+q(35)} Z M{cx-q(70)} {cy+q(18)} L{cx+q(70)} {cy+q(18)}")
def king(cx, cy, s=1.0):
    q = lambda v: round(v * s)
    return [ell(cx, cy - q(110), q(42), q(42)),
            crown(cx, cy - q(172), 0.55 * s),
            f"M{cx-q(36)} {cy-q(62)} L{cx-q(112)} {cy+q(150)} L{cx+q(112)} {cy+q(150)} L{cx+q(36)} {cy-q(62)} "
            f"M{cx+q(70)} {cy+q(20)} L{cx+q(140)} {cy-q(90)} M{cx+q(128)} {cy-q(108)} a{q(14)} {q(14)} 0 1 1 {q(24)} {q(18)}"]
def scales(cx, cy, s=1.0):
    q = lambda v: round(v * s)
    return [f"M{cx} {cy+q(90)} L{cx} {cy-q(80)} M{cx-q(60)} {cy+q(90)} L{cx+q(60)} {cy+q(90)} M{cx-q(120)} {cy-q(60)} L{cx+q(120)} {cy-q(60)}",
            f"M{cx-q(120)} {cy-q(60)} L{cx-q(160)} {cy+q(10)} L{cx-q(80)} {cy+q(10)} Z M{cx+q(120)} {cy-q(60)} L{cx+q(80)} {cy+q(10)} L{cx+q(160)} {cy+q(10)} Z"]
def person(cx, cy, s=1.0):
    q = lambda v: round(v * s)
    return (ell(cx, cy - q(42), q(16), q(16)) +
            f" M{cx} {cy-q(26)} L{cx} {cy+q(12)} M{cx-q(20)} {cy-q(12)} L{cx+q(20)} {cy-q(12)} M{cx} {cy+q(12)} L{cx-q(14)} {cy+q(44)} M{cx} {cy+q(12)} L{cx+q(14)} {cy+q(44)}")
def field(x, y, w, h):
    mx, my = x + w / 2, y + h / 2
    return [f"M{x} {y} L{x+w} {y} L{x+w} {y+h} L{x} {y+h} Z M{mx:.0f} {y} L{mx:.0f} {y+h}",
            ell(mx, my, h * 0.17, h * 0.17) +
            f" M{x} {my-h*0.25:.0f} L{x+w*0.11:.0f} {my-h*0.25:.0f} L{x+w*0.11:.0f} {my+h*0.25:.0f} L{x} {my+h*0.25:.0f}"
            f" M{x+w} {my-h*0.25:.0f} L{x+w*0.89:.0f} {my-h*0.25:.0f} L{x+w*0.89:.0f} {my+h*0.25:.0f} L{x+w} {my+h*0.25:.0f}"]
def crowd(x0, x1, ys, step=58, skip=None):
    d = ""
    for r, y in enumerate(ys):
        for x in range(x0 + (r % 2) * step // 2, x1, step):
            if skip and skip(x, y): continue
            d += ell(x, y, 11, 11) + " "
    return d
def heart(cx, cy, s=1.0):
    q = lambda v: round(v * s)
    return (f"M{cx} {cy+q(60)} C{cx-q(90)} {cy} {cx-q(80)} {cy-q(70)} {cx-q(30)} {cy-q(62)} C{cx-q(10)} {cy-q(60)} {cx} {cy-q(40)} {cx} {cy-q(30)} "
            f"C{cx} {cy-q(40)} {cx+q(10)} {cy-q(60)} {cx+q(30)} {cy-q(62)} C{cx+q(80)} {cy-q(70)} {cx+q(90)} {cy} {cx} {cy+q(60)} Z")
def crack(cx, cy, h=110):
    return f"M{cx} {cy-h/2:.0f} L{cx-14} {cy-h/6:.0f} L{cx+12} {cy+h/10:.0f} L{cx-10} {cy+h/2:.0f}"
def two_heads(cx, cy):
    return ell(cx - 30, cy - 10, 22, 22) + " " + ell(cx + 30, cy - 10, 22, 22) + f" M{cx-62} {cy+40} C{cx-50} {cy+10} {cx-10} {cy+10} {cx} {cy+40} C{cx+10} {cy+10} {cx+50} {cy+10} {cx+62} {cy+40}"
def fork(cx, cy):
    return (f"M{cx-60} {cy+30} L{cx-10} {cy+30} L{cx+40} {cy-20} M{cx-10} {cy+30} L{cx+50} {cy+40}"
            f" M{cx+18} {cy-22} L{cx+40} {cy-20} L{cx+36} {cy+2} M{cx+30} {cy+26} L{cx+50} {cy+40} L{cx+32} {cy+54}")
def lectern(cx, cy):
    return [f"M{cx-110} {cy-70} L{cx+110} {cy-50} M{cx-80} {cy-62} L{cx-56} {cy+130} L{cx+56} {cy+130} L{cx+80} {cy-56}",
            f"M{cx+40} {cy-66} L{cx+70} {cy-130} M{cx+60} {cy-140} a12 12 0 1 1 22 10"]
def thermo(cx, cy):
    return ell(cx, cy + 80, 32, 32) + f" M{cx-15} {cy+52} L{cx-15} {cy-130} Q{cx} {cy-150} {cx+15} {cy-130} L{cx+15} {cy+52}"
def ticket(x, y, w, h):
    return [f"M{x} {y} L{x+w} {y} L{x+w} {y+h/2-26:.0f} A26 26 0 0 0 {x+w} {y+h/2+26:.0f} L{x+w} {y+h} L{x} {y+h} L{x} {y+h/2+26:.0f} A26 26 0 0 0 {x} {y+h/2-26:.0f} Z",
            " ".join(f"M{x+w-min(150, w//3)} {yy} L{x+w-min(150, w//3)} {yy+18}" for yy in range(int(y + 14), int(y + h - 14), 36))]
def mirror(x, y, w, h):
    return [rrect(x, y, w, h, 120), f"M{x+40} {y+h+10} L{x+w/2:.0f} {y+h-14} L{x+w-40} {y+h+10}"]
def figure(cx, cy):
    """mała maskotka kredą: głowa z dziurką od klucza"""
    return [ell(cx, cy, 52, 52) + f" M{cx} {cy-14} a12 12 0 1 1 0.1 0 M{cx-8} {cy-4} L{cx-14} {cy+24} L{cx+14} {cy+24} L{cx+8} {cy-4}",
            f"M{cx} {cy+52} L{cx} {cy+190} M{cx} {cy+90} L{cx-60} {cy+140} M{cx} {cy+90} L{cx+60} {cy+140} M{cx} {cy+190} L{cx-40} {cy+260} M{cx} {cy+190} L{cx+40} {cy+260}"]
def sheet(x, y, w, h):
    return [f"M{x} {y} L{x+w-50} {y} L{x+w} {y+50} L{x+w} {y+h} L{x} {y+h} Z M{x+w-50} {y} L{x+w-50} {y+50} L{x+w} {y+50}",
            " ".join(f"M{x+40} {yy} L{x+w-60 - (yy * 7) % 90} {yy}" for yy in range(y + 120, y + h - 30, 52))]
def cloud(cx, cy, rx=150, ry=80):
    return (f"M{cx-rx} {cy+ry*0.4:.0f} C{cx-rx*1.3:.0f} {cy-ry*0.2:.0f} {cx-rx*0.8:.0f} {cy-ry:.0f} {cx-rx*0.35:.0f} {cy-ry*0.7:.0f} "
            f"C{cx-rx*0.2:.0f} {cy-ry*1.4:.0f} {cx+rx*0.5:.0f} {cy-ry*1.3:.0f} {cx+rx*0.55:.0f} {cy-ry*0.6:.0f} "
            f"C{cx+rx*1.2:.0f} {cy-ry*0.8:.0f} {cx+rx*1.3:.0f} {cy+ry*0.3:.0f} {cx+rx*0.8:.0f} {cy+ry*0.5:.0f} "
            f"C{cx+rx*0.5:.0f} {cy+ry*1.1:.0f} {cx-rx*0.6:.0f} {cy+ry*1.1:.0f} {cx-rx} {cy+ry*0.4:.0f} Z")
def megaphone(cx, cy):
    return f"M{cx} {cy-18} L{cx-90} {cy-60} L{cx-90} {cy+60} L{cx} {cy+18} Z M{cx} {cy-18} L{cx+30} {cy-18} L{cx+30} {cy+18} L{cx} {cy+18} M{cx+10} {cy+18} L{cx+20} {cy+50}"
def seat(x, y):
    return f"M{x} {y} L{x} {y+120} M{x} {y+70} L{x+110} {y+70} L{x+110} {y+120} M{x+6} {y+8} L{x+100} {y+30} L{x+100} {y+70}"
def door(x, y, w, h):
    return [f"M{x} {y+h} L{x} {y} L{x+w} {y} L{x+w} {y+h}", ell(x + w - 40, y + h * 0.55, 10, 10) + f" M{x+w-46} {y+h*0.55+6:.0f} L{x+w-52} {y+h*0.55+34:.0f} L{x+w-28} {y+h*0.55+34:.0f} L{x+w-34} {y+h*0.55+6:.0f}"]
def bookk(cx, cy):
    return [f"M{cx-80} {cy-55} L{cx+80} {cy-55} L{cx+80} {cy+55} L{cx-80} {cy+55} Z M{cx-62} {cy-55} L{cx-62} {cy+55}",
            f"M{cx-40} {cy-20} L{cx+55} {cy-20} M{cx-40} {cy+5} L{cx+40} {cy+5}"]
def arrow(x0, y0, x1, y1, shorten=0, head=26):
    L = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / L, (y1 - y0) / L
    x0, y0, x1, y1 = x0 + ux * shorten, y0 + uy * shorten, x1 - ux * shorten, y1 - uy * shorten
    a = math.atan2(uy, ux)
    h1 = (x1 - head * math.cos(a - 0.5), y1 - head * math.sin(a - 0.5)); h2 = (x1 - head * math.cos(a + 0.5), y1 - head * math.sin(a + 0.5))
    return f"M{x0:.0f} {y0:.0f} L{x1:.0f} {y1:.0f} M{h1[0]:.0f} {h1[1]:.0f} L{x1:.0f} {y1:.0f} L{h2[0]:.0f} {h2[1]:.0f}"
def dot(x, y, r=16):
    return ell(x, y, r, r)

# ─────────── plansze ───────────
def b01():
    tp = A(1, "Przyjaciółka"); ts = A(1, "Spokojnie")
    items = [*icon(phone_big(180, 150, 470, 720), 0.1, 0.45, x=400),
             *icon(clock(830, 240, 82, 1), 0.3, 0.35, x=830),
             T("1:00 w nocy", 950, 200, 0.6, 0.5, size=72, cv=True),
             T("przyjaciółka:", 215, 200, tp - 0.05, size=36, cls="dim"),
             BOX(205, 255, 420, 150, tp + 0.4, 0.5,
                 inner='<div style="position:absolute;left:22px;top:16px;font-size:34px;line-height:1.55">on znowu nie odpisuje.<br>co mam robić?</div>'),
             CNT(760, 420, 30, A(1, "trzydzieści") - 0.05, 0.8, size=150, pre="", suf=" s"),
             T("i wiesz wszystko.", 770, 600, A(1, "wiesz wszystko") - 0.05, 0.6, size=84, cls="y", cv=True),
             D(rrect(240, 545, 380, 230, 30), ts - 0.25, 0.35, YL, 6, x=430),
             T("spokojnie.", 275, 565, ts - 0.05, size=40, cls="y"),
             T("nie pisz teraz.", 275, 630, A(1, "Nie pisz") - 0.05, size=40, cls="y"),
             T("pogadajcie jutro.", 275, 695, A(1, "Pogadajcie") - 0.05, size=40, cls="y"),
             D(check(700, 720, 1.6), A(1, "Pogadajcie") + 0.6, 0.3, YL, 9, x=720)]
    return dict(items=items, poses=[[0, "hang"], [tp, "think"], [A(1, "A ty"), "idea"], [ts, "give"]],
                cam=[[0.2, 1.04, 700, 460, 4.0]], fadeIn=0.4, resid_static=False)

def b02():
    o2 = S(3) - 0.1; tz = A(2, "znika"); tw = A(2, "trzy wiadomości")
    items = [T("tydzień później…", 150, 70, S(2) - 0.05, 0.6, size=84, cv=True, out=o2),
             T("to samo dzieje się tobie.", 155, 195, A(2, "to samo") - 0.05, size=52, cls="dim", out=o2),
             D(crown(330, 420, 1.2), A(2, "mądry doradca") - 0.2, 0.4, YL, 8, x=330, out=tz + 0.3),
             T("mądry doradca", 330, 500, A(2, "mądry doradca") + 0.1, size=48, cx=True, out=tz + 0.3),
             POP("znika.", 200, 600, tz - 0.05, size=110, cls="r", out=o2),
             *icon(phone_big(760, 150, 440, 700), A(2, "Piszesz") - 0.4, 0.35, x=980, out=o2),
             *[BOX(850, 250 + i * 140, 300, 100, tw + i * 0.45, 0.3, yellow=True, out=o2,
                   inner=f'<div class="y" style="position:absolute;left:24px;top:14px;font-size:46px">{s}</div>')
               for i, s in enumerate(["jesteś?", "halo?", "??"])],
             POP("3:00", 880, 690, A(2, "do trzeciej") - 0.05, size=96, cls="r", out=o2),
             T("dla innych:", 150, 80, S(3) - 0.05, size=80, cv=True),
             D(crown(380, 330, 1.4), S(3) + 0.3, 0.4, YL, 9, x=380),
             T("mędrzec", 270, 420, A(3, "mędrcem") - 0.05, size=70, cls="y"),
             D("M700 90 L700 560", A(3, "Dla siebie") - 0.3, 0.3, CH, 5, x=700),
             T("dla siebie:", 780, 80, A(3, "Dla siebie") - 0.05, size=80, cv=True),
             POP("?", 920, 210, A(3, "nie bardzo") - 0.25, size=240, cls="r"),
             T("no… nie bardzo.", 790, 470, A(3, "no,") - 0.05, size=54, cls="dim")]
    return dict(items=items, poses=[[S(2), "hips"], [A(2, "mądry doradca"), "idea"], [tz, "facepalm"], [tw, "pointLlow"], [S(3), "pointL"], [A(3, "nie bardzo"), "shrug"]],
                shakes=[[tz + 0.05, 5]])

def b03():
    tp = A(4, "paradoks")
    items = [T("ten problem ma nazwę.", 150, 100, S(4) - 0.05, 0.6, size=84, cv=True),
             T("psychologowie mówią:", 155, 230, A(4, "Psychologowie") - 0.05, size=52, cls="dim"),
             POP("PARADOKS", 150, 330, tp - 0.05, size=190, cls="y"),
             T("SALOMONA", 165, 560, A(4, "Salomona") - 0.05, 0.6, size=170, cv=True),
             D("M160 760 C420 745 620 770 860 750", A(4, "Salomona") + 0.6, 0.3, YL, 9, x=500)]
    return dict(items=items, poses=[[S(4), "hips"], [A(4, "Psychologowie"), "think"], [tp, "wow"], [A(4, "Salomona"), "pointL"]],
                shakes=[[tp + 0.05, 6]], cam=[[tp - 0.2, 1.07, 640, 520, 1.6]])

def b04():
    o5 = S(6) - 0.1; tl = A(5, "Ludzie"); tr = A(6, "rozpadło")
    items = [*icon(king(320, 520), S(5) - 0.05, 0.4, x=320),
             T("Salomon", 320, 690, A(5, "Salomon") + 0.4, size=72, cv=True, cx=True),
             T("biblijny król", 580, 100, A(5, "biblijny") - 0.05, size=66, out=o5),
             T("symbol mądrości", 580, 190, A(5, "symbol") - 0.05, size=66, cls="y", out=o5),
             *icon(scales(920, 450), tl - 0.3, 0.35, x=920, out=o5),
             *[D(person(x, 640), A(5, "przychodzili") + i * 0.2, 0.25, CH, 6, x=x, out=o5) for i, x in enumerate([620, 740, 1100, 1220])],
             T("najtrudniejsze spory", 620, 750, A(5, "najtrudniejsze") - 0.05, size=52, cls="dim", out=o5),
             T("a jego własne życie?", 580, 90, S(6) - 0.05, 0.6, size=84, cv=True),
             BOX(590, 240, 250, 100, A(6, "Według Biblii") - 0.1, 0.4,
                 inner='<div style="position:absolute;left:30px;top:14px;font-size:50px">1 Krl 11</div>'),
             T("setki żon", 900, 250, A(6, "setki żon") - 0.05, size=72, cls="y"),
             D(rrect(600, 420, 640, 300, 90), A(6, "królestwo") - 0.2, 0.5, CH, 7, x=920),
             T("królestwo", 920, 530, A(6, "królestwo") + 0.2, size=56, cx=True, out=tr + 0.2),
             D("M920 400 L890 480 L950 560 L900 640 L940 740", tr - 0.05, 0.35, RED, 9, x=920),
             D(crack(320, 345, 70), tr + 0.1, 0.2, RED, 8, x=320),
             T("po jego śmierci", 640, 770, A(6, "po jego śmierci") - 0.05, size=44, cls="dim"),
             POP("2 części", 980, 760, A(6, "dwie części") - 0.05, size=80, cls="r")]
    return dict(items=items, poses=[[S(5), "hips"], [S(5) + 0.3, "pointL"], [tl, "pointLlow"], [S(6), "think"], [tr, "facepalm"]],
                shakes=[[tr + 0.1, 6]])

def b05():
    td = A(7, "Doradca"); tn = A(7, "Tylko nie")
    K = (700, 520); ppl = [(260, 330), (260, 720), (1140, 330), (1140, 720)]
    items = [T("najmądrzejszy człowiek swoich czasów", 150, 60, S(7) - 0.05, 0.9, size=60),
             *icon(king(700, 520, 0.8), S(7) + 0.1, 0.3, x=700),
             *[D(person(x, y), S(7) + 0.6 + i * 0.12, 0.2, CH, 6, x=x) for i, (x, y) in enumerate(ppl)],
             *[D(arrow(K[0], K[1] - 60, x, y, shorten=110), td + i * 0.22, 0.25, YL, 7, x=x) for i, (x, y) in enumerate(ppl)],
             T("doradca dla wszystkich.", 330, 170, td + 0.3, size=54, cls="y"),
             D("M720 650 C740 740 880 770 900 700 C920 630 800 610 790 690 C780 770 700 810 600 770", tn - 0.2, 0.7, RED, 7, x=760),
             POP("?", 500, 660, tn + 0.5, size=110, cls="r"),
             T("tylko nie dla siebie.", 380, 880, tn - 0.05, 0.6, size=76, cls="y", cv=True)]
    return dict(items=items, poses=[[S(7), "hips"], [td, "pointL"], [tn, "shrug"]])

def b06():
    t0 = S(8)
    items = [T("dziś:", 150, 100, t0 - 0.05, size=60, cls="dim"),
             T("dlaczego innym dajesz", 150, 180, A(8, "dlaczego") - 0.05, 0.7, size=124, cv=True),
             T("świetne rady, a sobie żadnych?", 150, 320, A(8, "świetne") - 0.05, 0.8, size=92, cls="y", cv=True),
             T("i jak pożyczyć tę mądrość samemu sobie", 155, 500, A(8, "I jak") - 0.05, size=54, cls="dim"),
             D("M300 700 C700 620 1150 680 1080 780 C1020 860 620 840 380 800 M380 800 L410 772 M380 800 L414 822", A(8, "samemu") - 0.4, 0.9, YL, 9, x=700)]
    return dict(items=items, poses=[[t0, "hips"], [A(8, "dlaczego"), "wave"], [A(8, "I jak"), "idea"]],
                cam=[[t0, 1.05, 700, 400, 2.5]])

def b07():
    tg = A(9, "głupiejesz"); tm = A(9, "Ten sam mózg"); tz = A(9, "Zmienia"); to = A(9, "odległość")
    items = [T("najpierw jedno:", 150, 70, S(9) - 0.05, 0.5, size=90, cv=True),
             POP("GŁUPI?", 150, 210, tg - 0.05, size=150),
             D("M140 340 L640 260", A(9, "kiedy chodzi") + 0.1, 0.25, RED, 11, x=400),
             *icon(brain(320, 600), tm - 0.3, 0.3, x=320),
             T("ten sam mózg", 320, 680, tm + 0.1, size=46, cx=True),
             *icon(bookk(660, 600), A(9, "ta sama wiedza") - 0.2, 0.25, x=660),
             T("ta sama wiedza", 660, 680, A(9, "ta sama wiedza") + 0.1, size=46, cx=True),
             T("zmienia się tylko:", 800, 200, tz - 0.05, size=54, cls="dim"),
             D("M800 400 L1300 400 M800 375 L800 425 M1300 375 L1300 425 " + " ".join(f"M{x} 400 L{x} 385" for x in range(850, 1300, 50)), tz + 0.4, 0.5, CH, 6, x=1050),
             POP("ODLEGŁOŚĆ", 790, 450, to - 0.05, size=130, cls="y")]
    return dict(items=items, poses=[[S(9), "hips"], [tg, "shrug"], [tm, "pointLlow"], [to, "wow"]],
                shakes=[[to + 0.05, 6]])

def b08():
    tk = A(10, "Kibic"); tb = A(10, "całe boisko"); tw = A(10, "wolnego"); td = A(10, "dziurę"); tkr = A(10, "krzyczy")
    t11 = S(11); t3 = A(11, "trzy metry"); tn = A(11, "Nie dlatego")
    FX, FY, FW, FH = 200, 360, 1050, 500
    whites = [(330, 520), (560, 760), (700, 620), (1000, 480)]
    reds = [(900, 450), (900, 560), (900, 760), (790, 600), (1120, 650)]
    items = [T("wyobraź sobie mecz.", 150, 70, S(10) - 0.05, 0.6, size=90, cv=True, out=tkr - 0.1),
             D("M200 250 L1250 250 M200 290 L1250 290 M200 330 L1250 330", tk - 0.4, 0.4, CH, 4, x=700, snd=None),
             D(crowd(220, 1240, [238, 278, 318], skip=lambda x, y: abs(x - 300) < 40 and y == 278), tk - 0.2, 0.6, CH, 4, x=700),
             D(dot(300, 278, 14), tk + 0.1, 0.2, YL, 9, x=300),
             T("kibic: widzi całe boisko", 790, 180, tb - 0.05, size=44, cls="y", out=t11),
             *icon(field(FX, FY, FW, FH), tb - 0.1, 0.8, x=720),
             *[D(dot(x, y), A(10, "Widzi wolnego") - 0.5 + i * 0.06, 0.12, CH, 8, x=x, snd=None) for i, (x, y) in enumerate(whites)],
             *[D(dot(x, y), A(10, "Widzi wolnego") - 0.3 + i * 0.06, 0.12, RED, 8, x=x, snd=None) for i, (x, y) in enumerate(reds)],
             D(dot(724, 642, 9), A(10, "Widzi wolnego") - 0.2, 0.1, YL, 7, x=724, snd=None),
             D(ell(330, 520, 46, 46), tw - 0.05, 0.3, YL, 7, x=330),
             T("wolny!", 380, 440, tw + 0.2, size=44, cls="y"),
             D(ell(905, 660, 40, 60), td - 0.05, 0.3, YL, 6, x=905),
             T("dziura", 960, 690, td + 0.2, size=44, cls="y"),
             BUB("podaj!", 200, 90, tkr + 0.2, out=t11 - 0.1, cls="y"),
             D(ell(700, 620, 95, 95), t3 - 0.1, 0.4, YL, 8, x=700),
             T("3 m", 800, 500, t3 + 0.2, size=60, cls="y", cv=True),
             *[D(f"M{x0} {y} L{x1} {y}", t3 + 0.7 + i * 0.1, 0.35, GR, 90, x=(x0 + x1) / 2, snd="rub" if i == 0 else None)
               for i, (x0, x1, y) in enumerate([(210, 1240, 420), (210, 1240, 470), (210, 580, 620), (820, 1240, 620), (210, 1240, 770), (210, 1240, 830)])],
             D("M640 560 l-6 16 M760 556 l8 16 M660 680 l-10 10", A(11, "zmęczenie") - 0.1, 0.3, CH, 5, x=700),
             T("nie gorszy.", 150, 70, tn - 0.05, size=76, cv=True),
             T("jest w środku.", 560, 60, A(11, "w środku") - 0.05, 0.5, size=96, cls="y", cv=True)]
    return dict(items=items, poses=[[S(10), "hips"], [tk, "pointL"], [tw, "pointLlow"], [tkr, "wow"], [t11, "think"], [tn, "heart"]],
                cam=[[t11 + 0.2, 1.8, 700, 620, 0.8], [tn - 0.3, 1.0, 960, 540, 0.6]])

def b09():
    o12 = S(13) - 0.1; tc = A(12, "Cudzy"); tw = A(12, "Własny"); te_ = A(12, "emocje"); tk = A(13, "krok w tył")
    items = [T("z twoimi problemami tak samo:", 150, 70, S(12) - 0.05, size=62, out=o12),
             D("M200 480 L560 480 L560 420 L620 420 M200 540 L620 540 M200 420 L500 420 L500 360 L620 360", tc - 0.4, 0.4, CH, 6, x=400, out=o12),
             D(crowd(230, 600, [340, 400, 460]), tc - 0.1, 0.3, CH, 4, x=400, out=o12),
             T("TRYBUNY", 400, 570, tc - 0.05, size=76, cv=True, cx=True, out=o12),
             T("cudzy problem", 400, 670, A(12, "problem oglądasz") - 0.05, size=48, cls="dim", cx=True, out=o12),
             *icon(field(800, 300, 460, 220), tw - 0.4, 0.3, x=1030, out=o12),
             D(person(1000, 420), tw - 0.1, 0.2, CH, 6, x=1000, out=o12),
             T("BOISKO", 1030, 570, tw - 0.05, size=76, cv=True, cls="y", cx=True, out=o12),
             T("twój problem", 1030, 670, A(12, "przeżywasz") - 0.05, size=48, cls="dim", cx=True, out=o12),
             D(cloud(1090, 400, 170, 90), te_ - 0.1, 0.5, RED, 7, x=1090, out=o12),
             T("emocje", 1180, 220, te_ + 0.3, size=48, cls="r", out=o12),
             T("ten krok w tył to:", 150, 90, tk - 0.05, size=76, cv=True),
             POP("DYSTANS DO SIEBIE", 150, 220, A(13, "dystansem") - 0.05, size=120, cls="y"),
             T("patrzysz na swoją sytuację", 150, 450, A(13, "To patrzenie") - 0.05, size=56),
             T("jak na cudzą.", 150, 540, A(13, "jakby dotyczyła") - 0.05, 0.5, size=96, cls="y", cv=True),
             *icon(steps(1100, 760), tk + 0.2, 0.3, x=1100)]
    return dict(items=items, poses=[[S(12), "hips"], [tc, "pointL"], [tw, "pointLlow"], [te_, "facepalm"], [S(13), "hips"], [A(13, "dystansem"), "wow"]],
                moves=[[tk + 0.1, tk + 0.9, MX, 1740], [tk + 1.4, tk + 2.4, 1740, MX]])

def b10():
    o14 = S(15) - 0.1; t7 = A(14, "prawie siedemset")
    items = [T("Igor Grossmann", 150, 70, A(14, "Igor") - 0.05, 0.6, size=84, cv=True, out=o14),
             T("i Ethan Kross", 150, 170, A(14, "Ethan") - 0.05, 0.5, size=84, cv=True, out=o14),
             *icon(magnifier(1060, 230), A(14, "Sprawdzili") + 0.2, 0.3, x=1060, out=o14),
             POP("2014", 150, 320, A(14, "2014") - 0.05, size=150, cls="y", out=o14),
             T("3 eksperymenty", 560, 350, A(14, "trzy eksperymenty") - 0.05, size=64, out=o14),
             T("Psychological Science", 565, 440, A(14, "trzy eksperymenty") + 0.5, size=38, cls="dim", out=o14),
             CNT(150, 540, 693, t7 - 0.05, 1.2, size=150, pre="", suf="", out=o14),
             T("osób", 470, 580, A(14, "osób") - 0.05, size=72, out=o14),
             *[D(person(x, 800, 0.9), A(14, "wzięło") - 0.2 + i * 0.05, 0.1, CH, 5, x=x, snd=None, out=o14) for i, x in enumerate(range(220, 1300, 90))],
             T("wyobraź sobie zdradę…", 150, 70, S(15) - 0.05, 0.6, size=84, cv=True),
             BOX(180, 250, 500, 420, A(15, "Jedni") - 0.1, 0.5),
             T("zdradza cię:", 215, 280, A(15, "Jedni") + 0.2, size=46, cls="dim"),
             T("twój partner", 215, 350, A(15, "zdradza ich") - 0.05, size=58),
             D(heart(430, 540, 0.9), A(15, "zdradza ich") + 0.3, 0.4, RED, 7, x=430),
             D(crack(430, 530, 100), A(15, "partner.") + 0.1, 0.2, RED, 7, x=430),
             BOX(760, 250, 520, 420, A(15, "Drudzy") - 0.1, 0.5, yellow=True),
             T("zdradzony:", 795, 280, A(15, "Drudzy") + 0.2, size=46, cls="dim"),
             T("twój przyjaciel", 795, 350, A(15, "najlepszy") - 0.05, size=58, cls="y"),
             D(heart(1020, 540, 0.9), A(15, "przyjaciel.") - 0.3, 0.4, RED, 7, x=1020),
             D(crack(1020, 530, 100), A(15, "przyjaciel.") + 0.1, 0.2, RED, 7, x=1020),
             T("TY", 430, 700, A(15, "Jedni") + 0.4, size=72, cv=True, cx=True),
             T("PRZYJACIEL", 1020, 700, A(15, "Drudzy") + 0.4, size=72, cv=True, cls="y", cx=True)]
    return dict(items=items, poses=[[S(14), "hips"], [A(14, "Igor"), "pointL"], [t7, "wow"], [S(15), "think"], [A(15, "Jedni"), "pointLlow"], [A(15, "Drudzy"), "pointL"]],
                shakes=[[t7 + 1.2, 5]])

def b11():
    rows = [("widzą, czego nie wiedzą?", "Czy widzą"), ("biorą pod uwagę drugą stronę?", "Czy biorą"),
            ("szukają kompromisu?", "Czy szukają"), ("wierzą, że to się może zmienić?", "Czy wierzą")]
    items = [T("jak mądrze o tym myślą?", 150, 70, S(16) - 0.05, 0.7, size=88, cv=True)]
    for i, (txt, ph) in enumerate(rows):
        y = 250 + i * 150; t = A(16, ph)
        if i == 0: items.append(POP("?", 210, y - 30, t - 0.25, size=110, cls="y", thud=0.5))
        elif i == 1: items.append(D(two_heads(240, y + 40), t - 0.3, 0.35, YL, 6, x=240))
        elif i == 2: items += icon(scales(240, y + 40, 0.42), t - 0.3, 0.2, YL, 6, x=240)
        else: items.append(D(fork(240, y + 30), t - 0.3, 0.3, YL, 7, x=240))
        items += [T(txt, 350, y, t - 0.05, size=56), D(check(1220, y + 40, 1.3), t + 0.9, 0.2, YL, 8, x=1220, snd="tick")]
    return dict(items=items, poses=[[S(16), "hips"], [A(16, "Czy widzą"), "pointL"], [A(16, "Czy szukają"), "think"], [A(16, "Czy wierzą"), "pointLlow"]])

def b12():
    o17 = S(18) - 0.1; tf = A(17, "O problemie"); tj = A(17, "niż o własnym"); t60 = A(17, "po sześćdziesiątce"); tr = A(18, "równie mądrze")
    BASE = 840
    items = [T("wynik?", 150, 60, S(17) - 0.05, size=96, cv=True, out=o17),
             D("M180 840 L1260 840 M180 840 L180 470", S(17) + 0.2, 0.4, CH, 6, x=700),
             BAR(360, BASE, 110, 330, tf + 0.3, 0.5, yellow=True), T("przyjaciel", 415, 455, tf + 0.5, size=34, cls="y", cx=True),
             BAR(230, BASE, 110, 200, tj - 0.05, 0.5), T("ja", 285, 585, tj + 0.2, size=40, cx=True),
             T("o przyjacielu: mądrzej niż o sobie", 150, 190, tf - 0.05, size=56, cls="y", out=o17),
             T("20–40 lat", 415, 860, A(17, "młodzi") - 0.05, size=40, cx=True),
             BAR(760, BASE, 110, 200, t60 - 0.1, 0.5), T("ja", 815, 585, t60 + 0.1, size=40, cx=True),
             BAR(890, BASE, 110, 330, t60 + 0.1, 0.5, yellow=True), T("przyjaciel", 945, 455, t60 + 0.3, size=34, cls="y", cx=True),
             T("60–80 lat", 945, 860, t60 + 0.2, size=40, cx=True),
             T("z wiekiem: bez zmian", 150, 280, A(17, "Z wiekiem") - 0.05, size=52, cls="dim", out=o17),
             T("rysunek poglądowy", 150, 930, S(17) + 0.6, size=30, cls="dim"),
             T("ale jedna rzecz to usuwała:", 150, 60, S(18) - 0.05, 0.6, size=80, cv=True),
             T("trzecia osoba: „dlaczego on tak się czuje?”", 150, 190, A(18, "w trzeciej") - 0.05, size=50, cls="y"),
             T("zamiast „dlaczego ja?”", 150, 275, A(18, "a nie") - 0.05, size=46, cls="dim"),
             D("M140 305 L640 300", A(18, "rozumowali") - 0.2, 0.2, RED, 7, x=400),
             BAR(490, BASE, 110, 330, tr - 0.3, 0.5, yellow=True), T("ja jako „on”", 545, 400, tr, size=34, cls="y", cx=True),
             BAR(1020, BASE, 110, 330, tr - 0.1, 0.5, yellow=True), T("ja jako „on”", 1075, 400, tr + 0.2, size=34, cls="y", cx=True),
             POP("=", 1180, 560, tr + 0.6, size=130, cls="y")]
    return dict(items=items, poses=[[S(17), "hips"], [tf, "pointL"], [tj, "pointLlow"], [A(17, "Z wiekiem"), "think"], [S(18), "idea"], [tr, "wow"]],
                jumps=[tr + 0.6])

def b13():
    t3 = A(19, "trzy sposoby")
    items = [T("mądrość: masz.", 150, 70, S(19) - 0.05, 0.5, size=88, cv=True),
             D(check(700, 120, 1.6), A(19, "masz") + 0.4, 0.25, YL, 9, x=700),
             T("wejdź na trybuny", 150, 200, A(19, "wejść") - 0.05, size=66, cls="y"),
             D("M200 860 L200 720 L500 720 L500 580 L800 580 L800 440 L1100 440 L1100 860 Z", S(19) + 0.4, 0.9, CH, 8, x=650),
             *[POP(n, x, y, t3 - 0.1 + i * 0.3, size=110, cls="y" if i == 2 else "") for i, (n, x, y) in
               enumerate([("I", 320, 600), ("II", 600, 460), ("III", 880, 320)])]]
    return dict(items=items, poses=[[S(19), "hips"], [A(19, "masz"), "heart"], [t3, "pointL"]])

def b14():
    o20 = S(21) - 0.1; tk = A(20, "Kasia"); tp = A(21, "przemówieniem"); tm = A(21, "mniej się")
    items = [POP("I.", 150, 80, A(20, "Sposób pierwszy") - 0.05, size=120),
             T("mów do siebie po imieniu", 300, 105, A(20, "mów do siebie") - 0.05, size=62, cls="y"),
             T("kiedy się denerwujesz:", 160, 240, A(20, "kiedy się") - 0.05, size=48, cls="dim", out=o20),
             BUB("co ja mam zrobić?", 180, 340, A(20, "co ja mam") - 0.05, out=o20),
             D("M170 395 L640 375", A(20, "tylko") - 0.1, 0.25, RED, 9, x=400, out=o20),
             BUB("Kasia, co teraz zrobisz?", 380, 500, tk - 0.05, out=o20, cls="y"),
             D(arrow(300, 450, 370, 530), tk - 0.3, 0.2, YL, 6, x=330, out=o20),
             POP("7 badań", 150, 240, A(21, "siedmiu") - 0.05, size=110, cls="y"),
             CNT(560, 245, 585, A(21, "prawie sześciuset") - 0.05, 1.0, size=110, pre="", suf=""),
             T("osób", 840, 280, A(21, "osobach") - 0.05, size=62),
             T("Kross i in., 2014", 160, 380, A(21, "Zespół") + 0.5, size=38, cls="dim"),
             *icon(lectern(320, 680), tp - 0.4, 0.3, x=320),
             T("przemówienie", 320, 830, tp, size=40, cx=True, cls="dim"),
             D(thermo(660, 660), tp + 0.2, 0.4, CH, 6, x=660),
             D("M660 735 L660 540", tp + 0.5, 0.4, RED, 14, x=660, out=tm + 0.1),
             D("M660 735 L660 680", tm + 0.1, 0.3, YL, 14, x=660),
             T("mniej stresu", 720, 640, tm + 0.1, size=48, cls="y"),
             BOX(1000, 520, 260, 200, A(21, "niezależni") - 0.1, 0.4,
                 inner='<div class="cv y" style="position:absolute;inset:0;text-align:center;font-size:150px;line-height:190px">+</div>'),
             T("ocena z zewnątrz:", 990, 450, A(21, "niezależni") + 0.2, size=36, cls="dim"),
             T("wypadli lepiej", 995, 750, A(21, "wypadli lepiej") - 0.05, size=46, cls="y")]
    return dict(items=items, poses=[[S(20), "hips"], [A(20, "co ja mam"), "facepalm"], [tk, "idea"], [S(21), "hips"], [A(21, "siedmiu"), "pointL"], [tm, "pointLlow"], [A(21, "wypadli"), "wow"]])

def b15():
    tb = A(22, "bilet"); tz = A(22, "Zadanie")
    items = [T("własne imię =", 150, 80, S(22) - 0.05, 0.5, size=88, cv=True),
             *icon(ticket(180, 220, 820, 300), tb - 0.3, 0.45, YL, 7, x=590),
             T("bilet", 220, 245, tb, size=48, cls="dim"),
             T("TRYBUNY", 220, 300, tb + 0.2, 0.5, size=120, cv=True, cls="y"),
             T("miejsce: twoje imię", 220, 440, tb + 0.6, size=44),
             D(star(930, 370, 40, 17), tb + 0.8, 0.3, YL, 6, x=930),
             T("na chwilę: kibic we własnym meczu", 150, 570, A(22, "kibicem") - 0.4, size=54),
             T("zadanie na dziś:", 150, 680, tz - 0.05, 0.5, size=80, cls="y", cv=True),
             T("przy stresie 1 pytanie do siebie po imieniu", 150, 790, A(22, "przy najbliższym") - 0.05, size=48)]
    return dict(items=items, poses=[[S(22), "hips"], [tb, "pointL"], [A(22, "kibicem"), "heart"], [tz, "idea"]],
                cam=[[tb, 1.06, 640, 380, 2.0]])

def b16():
    o23 = S(24) - 0.1; tq = A(23, "co bym"); tz = A(24, "Zadanie"); tp = A(24, "A potem")
    items = [POP("II.", 150, 80, A(23, "Sposób drugi") - 0.05, size=120),
             T("zrób z siebie przyjaciela", 310, 105, A(23, "zrób z siebie") - 0.05, size=62, cls="y"),
             *icon(mirror(940, 240, 340, 560), A(23, "Zapytaj") - 0.4, 0.35, x=1110),
             *icon(figure(1110, 370), A(23, "Zapytaj"), 0.35, x=1110),
             T("kumpel?", 1110, 830, tq + 0.3, size=48, cx=True, cls="dim"),
             BUB("co bym powiedział kumplowi?", 170, 300, tq - 0.05, out=o23),
             T("…gdyby przyszedł z tym samym?", 190, 420, A(23, "gdyby") - 0.05, size=46, cls="dim", out=o23),
             T("o przyjacielu myślisz mądrzej", 160, 240, A(24, "O przyjacielu") - 0.05, size=50),
             T("→ użyj paradoksu", 160, 320, A(24, "użyj go") - 0.05, 0.4, size=76, cls="y", cv=True),
             *icon(sheet(180, 450, 560, 330), tz - 0.3, 0.35, x=460),
             T("drogi kumplu…", 220, 470, A(24, "napisz sobie") - 0.05, 0.5, size=64, cv=True),
             D("M760 560 C860 480 920 470 960 500 M760 700 C860 760 920 740 950 690 M760 700 L790 676 M760 700 L792 716", tp - 0.2, 0.5, YL, 7, x=860),
             T("przeczytaj jak od niego", 180, 810, A(24, "przeczytaj") - 0.05, size=52, cls="y")]
    return dict(items=items, poses=[[S(23), "hips"], [A(23, "Zapytaj"), "pointL"], [tq, "think"], [S(24), "hips"], [A(24, "użyj go"), "idea"], [tz, "pointLlow"]])

def b17():
    o25 = S(26) - 0.1; to = A(26, "odsłania"); tz = A(26, "Zadanie")
    qs = [("NIE WIEM", "czego tu nie wiem?", "Czego tu"), ("DRUGA STRONA", "jak widzi to druga strona?", "Jak widzi"),
          ("KOMPROMIS", "gdzie jest kompromis?", "Gdzie jest"), ("PRZYSZŁOŚĆ", "jak to się może potoczyć?", "Jak to się")]
    items = [POP("III.", 150, 80, A(25, "Sposób trzeci") - 0.05, size=120),
             T("4 pytania badaczy", 340, 105, A(25, "cztery pytania") - 0.05, size=62, cls="y")]
    for i, (k, q, ph) in enumerate(qs):
        y = 270 + i * 130; t = A(25, ph)
        items += [T(k, 160, y, t - 0.1, size=52, cls="y", out=o25), T(q, 570, y, t + 0.1, size=52, out=o25)]
    FX, FY, FW, FH = 180, 260, 700, 500
    items += [*icon(field(FX, FY, FW, FH), S(26) - 0.05, 0.4, x=530),
              *[D(dot(x, y, 14), S(26) + 0.4, 0.1, c, 8, x=x, snd=None) for x, y, c in
                [(300, 360, YL), (420, 620, CH), (640, 420, RED), (700, 650, RED), (780, 520, CH)]]]
    quads = [(FX, FY), (FX + FW // 2, FY), (FX, FY + FH // 2), (FX + FW // 2, FY + FH // 2)]
    for i, (qx, qy) in enumerate(quads):
        d = " ".join(f"M{qx+20} {yy} L{qx+FW//2-20} {yy}" for yy in range(qy + 40, qy + FH // 2, 70))
        items.append(slow(D(d, S(26) + 0.2 + i * 0.05, 0.2, "rgba(237,235,228,.30)", 80, x=qx + 170, snd="rub" if i == 0 else None,
                            out=to + 0.2 + i * 0.45), 0.6))
        items.append(T(["nie wiem", "druga strona", "kompromis", "przyszłość"][i], qx + 20, (qy + 8 if i < 2 else qy + FH // 2 - 55), to + 0.3 + i * 0.45, size=32, cls="y"))
    items += [T("zadanie:", 960, 260, tz - 0.05, size=76, cls="y", cv=True),
              T("1 decyzja", 960, 370, A(26, "przy jednej") - 0.05, size=56),
              T("× 4 odpowiedzi", 960, 450, A(26, "wszystkie cztery") - 0.05, size=56),
              T("na kartce,", 960, 570, A(26, "Na kartce") - 0.05, size=56, cls="y"),
              T("nie w głowie.", 960, 650, A(26, "nie w głowie") - 0.05, size=56, cls="dim")]
    return dict(items=items, poses=[[S(25), "hips"], [A(25, "Czego tu"), "pointL"], [A(25, "Jak to się"), "think"], [S(26), "hips"], [to, "pointLlow"], [tz, "idea"]])

def b18():
    t27 = S(27); tl = A(27, "Lewa"); tsz = A(27, "Strzelaj"); tu = A(27, "Uważaj"); tr = A(27, "zawsze")
    t28 = S(28); tw = A(28, "wpuszcza"); tpi = A(28, "Piłka"); tpo = A(28, "popycha"); tn = A(28, "nie widzi"); tb = A(28, "Biega")
    t29 = S(29); th = A(29, "podnosi"); tpu = A(29, "puste miejsce"); tq = A(29, "co bym")
    t30 = S(30); tg = A(30, "I podaje")
    o27, o28, o29 = t28 - 0.1, t29 - 0.1, t30 - 0.1
    FX, FY, FW, FH = 150, 430, 1060, 440
    items = [FADE("vig", t27 - 0.2, 0.8),
             T("krótka historia", 150, 70, t27 + 0.05, 0.5, size=84, cv=True, out=tl - 0.1),
             *icon(field(FX, FY, FW, FH), t27 + 0.2, 0.6, x=680),
             D("M1300 600 L1900 600 M1300 700 L1900 700 M1300 800 L1900 800 M1300 600 L1300 900", t27 + 0.4, 0.5, CH, 5, x=1600),
             D(seat(1525, 660), t27 + 0.7, 0.3, CH, 6, x=1580, snd=None),
             *[D(dot(x, y), t27 + 0.9 + i * 0.05, 0.1, c, 8, x=x, snd=None) for i, (x, y, c) in
               enumerate([(260, 560, YL), (520, 700, CH), (700, 520, CH), (820, 640, RED), (900, 760, RED), (1000, 520, RED)])],
             D(megaphone(1450, 430), t27 + 1.0, 0.3, CH, 6, x=1450, out=tw + 0.3),
             BUB("lewa wolna!", 860, 120, tl - 0.05, out=o27),
             BUB("strzelaj!", 1000, 240, tsz - 0.05, out=o27),
             BUB("uważaj z tyłu!", 560, 300, tu - 0.05, out=o27),
             D(ell(260, 560, 40, 40), tl + 0.2, 0.25, YL, 6, x=260, out=o27),
             T("i zawsze ma rację.", 150, 70, tr - 0.05, size=64, cls="y", out=o27),
             D(check(745, 115, 1.4), tr + 0.6, 0.2, YL, 8, x=760, out=o27),
             T("aż trener wpuszcza ją na boisko", 150, 70, tw - 0.05, size=60, out=tpi - 0.1),
             T("piłka. hałas.", 150, 70, tpi - 0.05, size=70, cv=True, out=o28),
             D(cloud(820, 640, 230, 110), tpi + 0.1, 0.6, GR, 30, x=820, snd="rub", out=o28),
             D("M640 860 l20 -80 M680 860 l-10 -90 M960 860 l-16 -80 M1000 860 l10 -90 M560 860 l14 -70", tpi + 0.4, 0.3, CH, 7, x=800, out=o28),
             POP("nie widzi nic.", 150, 170, tn - 0.05, size=96, cls="r", out=o28),
             T("co bym sobie teraz krzyknęła?", 150, 160, tq - 0.05, 0.8, size=64, cls="y", out=o29 + 0.05),
             D("M870 420 L1560 680", th + 0.1, 0.5, YL, 4, x=1200, out=o29 + 0.05),
             D(ell(1580, 720, 110, 90), tpu - 0.1, 0.4, YL, 7, x=1580, out=o29 + 0.05),
             T("puste miejsce", 1320, 500, tpu + 0.2, size=48, cls="y", out=o29 + 0.05),
             T("spokój.", 150, 70, t30 - 0.05, 0.4, size=88, cv=True),
             T("rozgląda się.", 470, 90, A(30, "Rozgląda") - 0.05, size=56, cls="dim"),
             D(arrow(760, 760, 260, 580, shorten=30), tg + 0.1, 0.5, YL, 9, x=500),
             D(dot(300, 600, 12), tg + 0.6, 0.15, CH, 8, x=300)]
    return dict(items=items, poses=[[t27, "hips"], [t27 + 0.9, "pointL"], [tl, "pointLlow"], [tsz, "pointL"], [tr, "heart"], [t28, "hips"],
                                    [tpo, "trip"], [tpo + 0.6, "hips"], [tn, "facepalm"], [tb, "hips"], [th, "wave"], [tq, "think"], [t30, "hips"], [tg, "pointLlow"]],
                moves=[[tw + 0.2, tw + 2.0, MX, 820], [tb, tb + 0.9, 820, 640], [tb + 1.0, tb + 1.8, 640, 820], [tg + 0.7, E(30) + 0.35, 820, MX]],
                shakes=[[tpo + 0.1, 8]])

def b19():
    tc = A(31, "Czasem")
    items = [T("ukryta lekcja:", 150, 70, S(31) - 0.05, size=84, cls="y", cv=True),
             T("nie brakuje ci mądrości.", 150, 180, A(31, "nie brakuje") - 0.05, 0.8, size=90, cv=True),
             T("brakuje ci miejsca na trybunach.", 150, 310, A(31, "Brakuje ci") - 0.05, 0.9, size=84, cv=True),
             T("czasem wystarczy jeden krok w tył,", 150, 470, tc - 0.05, size=60, cls="dim"),
             T("żeby zobaczyć całe boisko.", 150, 570, A(31, "żeby zobaczyć") - 0.05, 0.9, size=104, cls="y", cv=True),
             *icon(field(160, 740, 520, 160), A(31, "całe boisko") + 0.3, 0.4, YL, 5, x=420)]
    return dict(items=items, poses=[[S(31), "hips"], [A(31, "Brakuje ci"), "think"], [tc, "hips"], [A(31, "żeby zobaczyć"), "heart"]],
                moves=[[tc + 0.6, tc + 1.4, MX, 1740], [tc + 1.6, tc + 2.6, 1740, MX]], cam=[[S(31), 1.04, 760, 420, 4.0]])

def b20():
    tt = A(32, "Ty możesz"); tnx = A(32, "A w następnym")
    items = [D(crown(250, 210, 0.9), S(32) - 0.05, 0.35, YL, 7, x=250),
             T("Salomon: doradca dla wszystkich.", 370, 170, S(32) + 0.1, size=54),
             T("ty: możesz doradzać też sobie.", 150, 320, tt - 0.05, 0.9, size=84, cls="y", cv=True),
             *icon(ticket(1100, 280, 220, 110), tt + 0.8, 0.25, YL, 5, x=1200),
             T("w następnym odcinku:", 150, 560, tnx - 0.05, size=48, cls="dim"),
             T("dlaczego zapominasz,", 150, 630, A(32, "dlaczego zapominasz") - 0.05, size=64, cls="y"),
             T("po co wszedłeś do pokoju?", 150, 720, A(32, "po co") - 0.05, size=64, cls="y"),
             *icon(door(1020, 520, 200, 360), tnx + 0.3, 0.35, x=1120),
             POP("?", 1250, 520, A(32, "pokoju") + 0.3, size=110, cls="r")]
    return dict(items=items, poses=[[S(32), "hips"], [tt, "heart"], [tnx, "pointLlow"], [A(32, "pokoju"), "think"]])

BUILD = [("b01", 1, b01), ("b02", 3, b02), ("b03", 4, b03), ("b04", 6, b04), ("b05", 7, b05), ("b06", 8, b06), ("b07", 9, b07),
         ("b08", 11, b08), ("b09", 13, b09), ("b10", 15, b10), ("b11", 16, b11), ("b12", 18, b12), ("b13", 19, b13), ("b14", 21, b14),
         ("b15", 22, b15), ("b16", 24, b16), ("b17", 26, b17), ("b18", 30, b18), ("b19", 31, b19), ("b20", 32, b20)]

def build():
    boards, start = [], 0.0
    for name, last, fn in BUILD:
        kw = fn()
        items = [i for i in kw.pop("items") if i]
        moves_end = max([m[1] for m in kw.get("moves", [])] + [0])
        es = max(E(last) + 0.06, te(items) + 0.05, moves_end + 0.05)
        erase = [round(es, 3), round(es + 0.68, 3)]
        end = round(es + 0.72, 3)
        boards.append(Board(name, round(start, 3), end, items, erase=erase, **kw))
        start = end
    out = Board("outro", start, start + 8.0,
                [T("ukryta lekcja", 150, 140, start + 0.3, size=130, cls="y", cv=True), T("do zobaczenia w następnym odcinku.", 155, 300, start + 1.0, size=56, cls="dim"),
                 *icon(field(160, 470, 640, 260), start + 1.6, 0.5, CH, 5, x=480),
                 D(dot(330, 600, 14), start + 2.8, 0.15, YL, 8, x=330, snd=None)],
                poses=[[start, "hips"], [start + 0.6, "wave"], [start + 4.5, "hips"]], fadeOut=1.2)
    boards.append(out)
    return boards

if __name__ == "__main__":
    bs = build()
    for b in bs:
        nxt = None
        print(f"{b.name:6s} {b.start:7.2f} → {b.end:7.2f} ({b.end - b.start:5.2f}s) erase {b.erase}")
    print("total", round(bs[-1].end, 2), "audio", TL["total"])
