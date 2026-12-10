"""Plansze odcinka 5 („dlaczego wydaje ci się, że wszyscy na ciebie patrzą”) – metafora: przednia kamera w telefonie
(na swoim ekranie jesteś duży i na środku, w cudzym kadrze – mała, rozmazana kropka w tle). Czasy przypięte do słów lektora."""
import json, random, re, math
from engine import *

TL = json.load(open("/home/claude/faceless/yt/odc5/timeline.json"))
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

random.seed(55)

# ─────────── rysunki kredą tylko pod ten odcinek ───────────
def phone(x, y, w, h, r=34):
    """telefon z przednią kamerą (kropka u góry) i paskiem na dole"""
    body = (f"M{x+r} {y} L{x+w-r} {y} Q{x+w} {y} {x+w} {y+r} L{x+w} {y+h-r} Q{x+w} {y+h} {x+w-r} {y+h} "
            f"L{x+r} {y+h} Q{x} {y+h} {x} {y+h-r} L{x} {y+r} Q{x} {y} {x+r} {y} Z")
    cam = ell(x + w / 2, y + 26, 8, 8) + f" M{x+w/2-40:.0f} {y+h-22} L{x+w/2+40:.0f} {y+h-22}"
    return [body, cam]
def kface(cx, cy, r=60):
    """głowa maskotki (dziurka od klucza) – sam kontur"""
    return [ell(cx, cy, r, r) + f" M{cx-r*0.55:.0f} {cy+r*0.84:.0f} L{cx-r*0.78:.0f} {cy+r*1.55:.0f} L{cx+r*0.78:.0f} {cy+r*1.55:.0f} L{cx+r*0.55:.0f} {cy+r*0.84:.0f}",
            f"M{cx-r*0.36:.0f} {cy-r*0.05:.0f} a{r*0.1:.0f} {r*0.1:.0f} 0 1 1 0.1 0 M{cx+r*0.36:.0f} {cy-r*0.05:.0f} a{r*0.1:.0f} {r*0.1:.0f} 0 1 1 0.1 0"]
def man(cx, cy, s=1.0):
    q = lambda v: round(v * s)
    return (f"M{cx-q(18)} {cy-q(60)} a{q(18)} {q(18)} 0 1 1 {q(36)} 0 a{q(18)} {q(18)} 0 1 1 {-q(36)} 0 M{cx} {cy-q(42)} L{cx} {cy+q(10)} "
            f"M{cx-q(28)} {cy-q(20)} L{cx+q(28)} {cy-q(20)} M{cx} {cy+q(10)} L{cx-q(18)} {cy+q(46)} M{cx} {cy+q(10)} L{cx+q(18)} {cy+q(46)}")
def face(cx, cy, r=50):
    return ell(cx, cy, r, r) + f" M{cx-r*0.35:.0f} {cy-r*0.1:.0f} a5 5 0 1 1 0.1 0 M{cx+r*0.35:.0f} {cy-r*0.1:.0f} a5 5 0 1 1 0.1 0 M{cx-r*0.3:.0f} {cy+r*0.35:.0f} Q{cx} {cy+r*0.55:.0f} {cx+r*0.3:.0f} {cy+r*0.35:.0f}"
def shopdoor(x, y, w=300, h=470):
    return [f"M{x} {y+h} L{x} {y} L{x+w} {y} L{x+w} {y+h} M{x+w/2:.0f} {y} L{x+w/2:.0f} {y+h}",
            f"M{x+24} {y+30} L{x+w/2-16:.0f} {y+30} L{x+w/2-16:.0f} {y+h-40} L{x+24} {y+h-40} Z M{x+w/2+16:.0f} {y+30} L{x+w-24} {y+30} L{x+w-24} {y+h-40} L{x+w/2+16:.0f} {y+h-40} Z",
            f"M{x-20} {y-100} L{x+w+20} {y-100} L{x+w+20} {y-20} L{x-20} {y-20} Z"]
def shoe(x, y):
    return f"M{x} {y} L{x} {y-46} L{x+40} {y-46} C{x+50} {y-20} {x+90} {y-22} {x+110} {y-10} L{x+110} {y} Z"
def shelf(x, y, w=260, h=380):
    d = f"M{x} {y+h} L{x} {y} L{x+w} {y} L{x+w} {y+h} "
    for i in range(1, 4):
        d += f"M{x} {y+h*i/4:.0f} L{x+w} {y+h*i/4:.0f} "
    return d
def goods(x, y, w=260, h=380):
    d = ""
    for i in range(4):
        yy = y + h * (i + 1) / 4
        xx = x + 18
        while xx < x + w - 50:
            bw = random.choice([30, 38, 46]); bh = random.choice([40, 52, 62])
            d += f"M{xx} {yy:.0f} L{xx} {yy-bh:.0f} L{xx+bw} {yy-bh:.0f} L{xx+bw} {yy:.0f} "
            xx += bw + 14
    return d
def shades(cx, cy):
    return [f"M{cx-110} {cy-20} L{cx-10} {cy-20} L{cx-20} {cy+30} C{cx-40} {cy+50} {cx-90} {cy+50} {cx-105} {cy+30} Z "
            f"M{cx+10} {cy-20} L{cx+110} {cy-20} L{cx+105} {cy+30} C{cx+90} {cy+50} {cx+40} {cy+50} {cx+20} {cy+30} Z M{cx-10} {cy-12} L{cx+10} {cy-12}",
            f"M{cx-110} {cy-18} L{cx-150} {cy-30} M{cx+110} {cy-18} L{cx+150} {cy-30}"]
def rewind(cx, cy):
    return f"M{cx} {cy-30} L{cx-50} {cy} L{cx} {cy+30} Z M{cx+50} {cy-30} L{cx} {cy} L{cx+50} {cy+30} Z"
def stain(cx, cy, r=40):
    pts = []
    for i in range(14):
        a = 2 * math.pi * i / 14; rr = r * (1.0 if i % 2 == 0 else 0.68) * random.uniform(0.85, 1.15)
        pts.append((round(cx + rr * math.cos(a)), round(cy + rr * math.sin(a))))
    pts.append(pts[0])
    return smooth(pts)
def shirt(cx, cy, s=1.0):
    q = lambda v: round(v * s)
    return (f"M{cx-q(60)} {cy-q(140)} L{cx-q(150)} {cy-q(100)} L{cx-q(190)} {cy-q(20)} L{cx-q(130)} {cy+q(5)} L{cx-q(120)} {cy-q(30)} "
            f"L{cx-q(120)} {cy+q(150)} L{cx+q(120)} {cy+q(150)} L{cx+q(120)} {cy-q(30)} L{cx+q(130)} {cy+q(5)} L{cx+q(190)} {cy-q(20)} "
            f"L{cx+q(150)} {cy-q(100)} L{cx+q(60)} {cy-q(140)} C{cx+q(40)} {cy-q(100)} {cx-q(40)} {cy-q(100)} {cx-q(60)} {cy-q(140)} Z")
def wavy(x0, y, x1, amp=30, tremble=False):
    pts = []
    n = 24
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        a = amp * math.sin(i / n * 4 * math.pi)
        if tremble and i % 2: a += random.choice([-1, 1]) * 18
        pts.append((round(x), round(y + a)))
    return smooth(pts)
def pie(cx, cy, r, frac):
    a2 = -90 + 360 * frac
    x2 = cx + r * math.cos(math.radians(a2)); y2 = cy + r * math.sin(math.radians(a2))
    wedge = f"M{cx} {cy} L{cx} {cy-r} A{r} {r} 0 {1 if frac > 0.5 else 0} 1 {x2:.1f} {y2:.1f} Z"
    hatch = ""
    a = -90 + 9
    while a < a2 - 4:
        hatch += f"M{cx + r*0.2*math.cos(math.radians(a)):.1f} {cy + r*0.2*math.sin(math.radians(a)):.1f} L{cx + r*0.93*math.cos(math.radians(a)):.1f} {cy + r*0.93*math.sin(math.radians(a)):.1f} "
        a += 9
    return ell(cx, cy, r, r), wedge, hatch
def mic(cx, cy, s=1.0):
    q = lambda v: round(v * s)
    return ell(cx, cy - q(30), q(22), q(30)) + f" M{cx-q(36)} {cy-q(20)} C{cx-q(36)} {cy+q(30)} {cx+q(36)} {cy+q(30)} {cx+q(36)} {cy-q(20)} M{cx} {cy+q(22)} L{cx} {cy+q(56)} M{cx-q(24)} {cy+q(56)} L{cx+q(24)} {cy+q(56)}"
def anchor(cx, cy):
    return [f"M{cx} {cy-90} L{cx} {cy+80} M{cx-45} {cy-50} L{cx+45} {cy-50} " + ell(cx, cy - 110, 20, 20),
            f"M{cx-90} {cy+20} C{cx-80} {cy+90} {cx+80} {cy+90} {cx+90} {cy+20} M{cx-100} {cy+40} L{cx-90} {cy+20} L{cx-70} {cy+36} M{cx+100} {cy+40} L{cx+90} {cy+20} L{cx+70} {cy+36}"]
def lamp(cx, cy):
    return [f"M{cx-60} {cy-40} L{cx+40} {cy-80} L{cx+70} {cy+10} L{cx-30} {cy+50} Z M{cx-10} {cy+5} L{cx-20} {cy+110} M{cx-60} {cy+110} L{cx+20} {cy+110}",
            f"M{cx+80} {cy-10} L{cx+180} {cy-50} M{cx+80} {cy+20} L{cx+190} {cy+30} M{cx+70} {cy+50} L{cx+160} {cy+100}"]
def spot(x_top, x_bot, w_top, w_bot, t0, out=None, od=0.4, y1=880, alpha=.20):
    st = (f"position:absolute;left:0;top:0;width:1920px;height:{y1}px;visibility:hidden;"
          f"clip-path:polygon({x_top-w_top}px 0,{x_top+w_top}px 0,{x_bot+w_bot}px {y1}px,{x_bot-w_bot}px {y1}px);"
          f"background:linear-gradient(rgba(245,197,66,{alpha}),rgba(245,197,66,.06))")
    it = FADE("spot", t0, 0.6, st, out=out)
    if out is not None: it = slow(it, od)
    return it
def dot(cx, cy, r, t0, color=RED, out=None):
    st = f"position:absolute;left:{cx-r}px;top:{cy-r}px;width:{2*r}px;height:{2*r}px;border-radius:50%;background:{color};visibility:hidden"
    return FADE("rec", t0, 0.25, st, out=out)
def hair_ok(cx, cy):
    return f"M{cx-46} {cy-20} C{cx-40} {cy-70} {cx+40} {cy-70} {cx+46} {cy-20}"
def hair_bad(cx, cy):
    return f"M{cx-46} {cy-24} L{cx-40} {cy-80} L{cx-22} {cy-44} L{cx-8} {cy-92} L{cx+6} {cy-46} L{cx+24} {cy-86} L{cx+30} {cy-42} L{cx+52} {cy-70} L{cx+46} {cy-20}"
def eye(cx, cy, s=1.0):
    return ell(cx, cy, 70 * s, 40 * s) + " " + ell(cx, cy, 16 * s, 16 * s)
def camera(cx, cy):
    return [f"M{cx-80} {cy-45} L{cx-30} {cy-45} L{cx-18} {cy-68} L{cx+18} {cy-68} L{cx+30} {cy-45} L{cx+80} {cy-45} L{cx+80} {cy+55} L{cx-80} {cy+55} Z",
            ell(cx, cy + 5, 32, 32)]
def tally(x, y, n, gap=34):
    return " ".join(f"M{x+i*gap} {y} L{x+i*gap+6} {y+80}" for i in range(n))
def calc(cx, cy):
    d = f"M{cx-70} {cy-100} L{cx+70} {cy-100} L{cx+70} {cy+100} L{cx-70} {cy+100} Z M{cx-50} {cy-80} L{cx+50} {cy-80} L{cx+50} {cy-40} L{cx-50} {cy-40} Z "
    for r in range(3):
        for c in range(3):
            d += f"M{cx-46+c*36} {cy-20+r*38} l24 0 l0 24 l-24 0 Z "
    return d
def switchcam(cx, cy, r=80):
    return [arc(cx, cy, r, 200, 340), arc(cx, cy, r, 20, 160)]
def scale(x0, x1, y):
    d = f"M{x0} {y} L{x1} {y} "
    for i in range(5):
        x = x0 + (x1 - x0) * i / 4; d += f"M{x:.0f} {y-16} L{x:.0f} {y+16} "
    return d
def marker(x, y):
    return f"M{x} {y-24} L{x-18} {y-56} L{x+18} {y-56} Z"
def podium(cx, base):
    return [f"M{cx-90} {base} L{cx-70} {base-200} L{cx+70} {base-200} L{cx+90} {base} Z M{cx-110} {base-200} L{cx+110} {base-200}",
            f"M{cx+30} {base-200} L{cx+60} {base-280} " + ell(cx + 66, base - 296, 16, 16)]
def timer(cx, cy, r=56):
    return [ell(cx, cy, r, r) + f" M{cx-14} {cy-r-16} L{cx+14} {cy-r-16} M{cx} {cy-r-16} L{cx} {cy-r}", f"M{cx} {cy} L{cx} {cy-r*0.7:.0f} M{cx} {cy} L{cx+r*0.5:.0f} {cy+r*0.25:.0f}"]
def card(x, y, w=380, h=260):
    return f"M{x} {y} L{x+w} {y} L{x+w} {y+h} L{x} {y+h} Z"
def mug(cx, cy):
    return [f"M{cx-50} {cy-50} L{cx+50} {cy-50} L{cx+42} {cy+50} L{cx-42} {cy+50} Z M{cx+48} {cy-30} C{cx+90} {cy-30} {cx+90} {cy+20} {cx+44} {cy+24}",
            f"M{cx-16} {cy-64} C{cx-26} {cy-80} {cx-6} {cy-88} {cx-16} {cy-104} M{cx+14} {cy-64} C{cx+4} {cy-80} {cx+24} {cy-88} {cx+14} {cy-104}"]
def splash(cx, cy):
    return " ".join(f"M{cx + 30*math.cos(a):.0f} {cy + 30*math.sin(a):.0f} L{cx + 70*math.cos(a):.0f} {cy + 70*math.sin(a):.0f}" for a in [i * math.pi / 4 + 0.3 for i in range(8)])
def rings(cx, cy):
    return ell(cx - 26, cy, 40, 40) + " " + ell(cx + 26, cy, 40, 40)
def invite(x, y):
    return [card(x, y, 300, 200), rings(x + 150, y + 100)]
def glass(cx, cy):
    return [f"M{cx-36} {cy-70} L{cx+36} {cy-70} L{cx+28} {cy+70} L{cx-28} {cy+70} Z", f"M{cx-33} {cy-30} L{cx+33} {cy-30} M{cx+10} {cy-70} L{cx+30} {cy-120} L{cx+50} {cy-120}"]
def flash(cx, cy, r=60):
    return star(cx, cy, r, r * 0.4) + " " + " ".join(f"M{cx + r*1.3*math.cos(a):.0f} {cy + r*1.3*math.sin(a):.0f} L{cx + r*1.8*math.cos(a):.0f} {cy + r*1.8*math.sin(a):.0f}" for a in [i * math.pi / 3 for i in range(6)])
def dancer(cx, cy, s=1.0, k=0):
    q = lambda v: round(v * s)
    arms = [f"M{cx-q(40)} {cy-q(60)} L{cx} {cy-q(20)} L{cx+q(40)} {cy-q(50)}", f"M{cx-q(40)} {cy-q(10)} L{cx} {cy-q(20)} L{cx+q(44)} {cy-q(64)}"][k % 2]
    legs = [f"M{cx} {cy+q(10)} L{cx-q(26)} {cy+q(46)} M{cx} {cy+q(10)} L{cx+q(10)} {cy+q(48)}", f"M{cx} {cy+q(10)} L{cx-q(8)} {cy+q(48)} M{cx} {cy+q(10)} L{cx+q(30)} {cy+q(40)}"][k % 2]
    return f"M{cx-q(18)} {cy-q(60)} a{q(18)} {q(18)} 0 1 1 {q(36)} 0 a{q(18)} {q(18)} 0 1 1 {-q(36)} 0 M{cx} {cy-q(42)} L{cx} {cy+q(10)} {arms} {legs}"
def note_m(cx, cy):
    return f"M{cx} {cy} L{cx} {cy-50} L{cx+26} {cy-40} " + ell(cx - 10, cy, 11, 8)
def bowtie(cx, cy):
    return f"M{cx} {cy} L{cx-26} {cy-16} L{cx-26} {cy+16} Z M{cx} {cy} L{cx+26} {cy-16} L{cx+26} {cy+16} Z"
def notebook(x, y, w=260, h=180):
    return [f"M{x} {y} L{x+w} {y} L{x+w} {y+h} L{x} {y+h} Z M{x+w/2:.0f} {y} L{x+w/2:.0f} {y+h}",
            " ".join(f"M{x+20} {y+40+i*34} L{x+w/2-20:.0f} {y+40+i*34} M{x+w/2+20:.0f} {y+40+i*34} L{x+w-20} {y+40+i*34}" for i in range(4))]
def birds(x, y, n=4):
    return " ".join(f"M{x+i*70} {y-i*40} q14 -16 28 0 q14 -16 28 0" for i in range(n))
def table_(x, y, w=240):
    return f"M{x} {y} L{x+w} {y} M{x+20} {y} L{x+20} {y+70} M{x+w-20} {y} L{x+w-20} {y+70}"

# ─────────── plansze ───────────
def b01():
    tb = A(1, "zahaczasz"); tp = A(1, "o próg"); tn = A(1, "Nie przewracasz"); tr = A(1, "Robisz"); tg = A(1, "głupi podskok")
    sd = shopdoor(260, 300)
    items = [*icon(sd[2:], 0.1, 0.4, x=410), T("SKLEP", 410, 212, 0.4, size=64, cx=True),
             *icon(sd[:2], 0.6, 0.45, x=410),
             D("M150 800 L1300 800", tb - 0.3, 0.4, CH, 8, x=700),
             D("M640 800 L640 770 L820 770 L820 800", tb, 0.3, YL, 7, x=730),
             D(shoe(600, 768), tp - 0.15, 0.3, CH, 6, x=650, snd=None),
             POP("ŁUP!", 690, 560, tp + 0.1, size=130, cls="y"),
             D("M720 730 l-30 -40 M770 720 l0 -50 M820 730 l30 -40", tp + 0.25, 0.2, YL, 6, x=770, snd=None),
             T("nie przewracasz się.", 760, 120, tn - 0.05, size=64, cls="dim"),
             T("tylko mały, głupi…", 760, 220, tr - 0.05, size=64),
             D(arc(1160, 640, 130, 190, 350), tg - 0.15, 0.45, YL, 8, x=1160),
             POP("hop.", 1080, 380, tg + 0.1, size=110, cls="y", thud=0.6)]
    return dict(items=items, poses=[[0, "hips"], [tb, "trip"], [tn + 0.1, "hips"], [tr, "shrug"]],
                jumps=[tg + 0.05], shakes=[[tp + 0.1, 5]], fadeIn=0.4, resid_static=False)

def b02():
    tw = A(2, "wszyscy widzieli"); tk = A(2, "Kasjerka"); tp = A(2, "Pan przy"); tc = A(2, "Chłopak")
    ppl = [(300, tk, "kasjerka"), (660, tp, "pan od chleba"), (1020, tc, "chłopak z koszykiem")]
    items = [T("na karku…", 150, 60, S(2) + 0.05, size=80, cls="dim", cv=True),
             POP("wszyscy widzieli.", 150, 150, tw - 0.05, size=140, cls="r")]
    for x, t, lab in ppl:
        items += [D(man(x, 720, 1.6), t - 0.1, 0.35, CH, 7, x=x),
                  T(lab, x, 815, t + 0.15, size=44, cls="dim", cx=True),
                  D(" ".join(f"M{x + 20 + (1390 - x - 20) * i / 9:.0f} {570 - (570 - 440) * i / 9:.0f} L{x + 20 + (1390 - x - 20) * (i + 0.55) / 9:.0f} {570 - (570 - 440) * (i + 0.55) / 9:.0f}" for i in range(9)),
                    t + 0.3, 0.5, YL, 5, x=(x + 1390) / 2, snd=None)]
    items += [D("M1535 455 l12 -14 M1553 461 l12 -14 M1571 467 l12 -14 M1593 467 l12 -14 M1611 461 l12 -14 M1629 455 l12 -14", tc + 0.8, 0.3, RED, 5, x=1580, snd=None)]
    return dict(items=items, poses=[[S(2), "hips"], [tw, "facepalm"], [tk, "pointL"], [tc + 0.7, "hang"]])

def b03():
    ta = A(3, "jak tajny agent"); tu = A(3, "Udajesz"); tg = A(3, "w głowie"); tz = A(3, "W zwolnionym")
    xs = [150, 470, 790]
    items = [T("5 minut", 150, 50, S(3) - 0.05, size=96, cv=True),
             *[D(shelf(x, 470, 260, 380), S(3) + 0.3 + i * 0.35, 0.35, CH, 6, x=x + 130, snd="draw" if i == 0 else None) for i, x in enumerate(xs)],
             *[D(goods(x, 470, 260, 380), S(3) + 1.2 + i * 0.3, 0.5, CH, 3, x=x + 130, snd=None) for i, x in enumerate(xs)],
             T("tajny agent", 470, 60, ta - 0.05, size=84, cls="y", cv=True),
             *icon(shades(980, 110), ta + 0.4, 0.3, x=980),
             BUB("nic się nie stało…", 150, 230, tu - 0.05),
             D(card(820, 210, 480, 230), tg - 0.15, 0.4, CH, 6, x=1060),
             D(rewind(910, 325), tg + 0.2, 0.3, YL, 6, x=910, snd=None),
             T("POWTÓRKA", 990, 270, tg + 0.3, size=56),
             POP("×0,25", 1000, 340, tz - 0.05, size=76, cls="y", thud=0.5)]
    return dict(items=items, poses=[[S(3), "hips"], [ta, "hang"], [tu, "shrug"], [tg, "think"]],
                moves=[[S(3) + 0.6, ta + 0.2, MX, 1180], [ta + 0.8, tu + 0.5, 1180, MX]])

def b04():
    tpl = A(4, "plama"); tpr = A(4, "Pryszcz"); tg = A(4, "Głos"); tn = A(4, "świeci jak neon")
    items = [T("albo…", 150, 60, S(4) - 0.05, size=80, cls="dim", cv=True),
             D(shirt(330, 560, 0.85), tpl - 0.15, 0.45, CH, 7, x=330),
             D(stain(350, 580, 36), tpl + 0.25, 0.25, RED, 7, x=350, snd=None),
             T("plama", 330, 720, tpl + 0.2, size=48, cls="dim", cx=True),
             D(face(700, 560, 110), tpr - 0.1, 0.45, CH, 7, x=700),
             D(ell(730, 490, 9, 9), tpr + 0.35, 0.15, RED, 8, x=730, snd=None),
             T("pryszcz", 700, 720, tpr + 0.2, size=48, cls="dim", cx=True),
             D(wavy(930, 560, 1260, 40, tremble=True), tg - 0.05, 0.6, CH, 7, x=1100),
             T("drżący głos", 1095, 720, tg + 0.3, size=48, cls="dim", cx=True),
             POP("PATRZCIE!", 480, 150, tn - 0.1, size=150, cls="y"),
             D("M440 230 l-60 -20 M440 290 l-70 10 M1190 230 l60 -20 M1190 290 l70 10 M800 140 l0 -50", tn + 0.2, 0.25, YL, 7, x=760, snd=None)]
    return dict(items=items, poses=[[S(4), "hips"], [tpl, "pointL"], [tg, "think"], [tn, "facepalm"]], shakes=[[tn, 4]])

def b05():
    t0 = S(5); tj = A(5, "I jak"); tt = A(5, "transmisję"); tn = A(5, "nikt nie")
    items = [T("dziś:", 150, 70, t0 - 0.05, size=60, cls="dim"),
             T("dlaczego wydaje ci się,", 150, 140, A(5, "dlaczego") - 0.05, 0.6, size=118, cv=True),
             T("że wszyscy na ciebie patrzą?", 150, 270, A(5, "że wszyscy") - 0.05, 0.7, size=108, cls="y", cv=True),
             *icon(phone(170, 470, 230, 380), tj - 0.1, 0.35, x=285),
             dot(215, 560, 16, tt - 0.05),
             T("NA ŻYWO", 240, 540, tt + 0.05, size=36, cls="r"),
             T("widzowie:", 500, 650, tn - 0.15, size=58),
             POP("0", 790, 610, tn + 0.15, size=130, cls="y")]
    return dict(items=items, poses=[[t0, "hips"], [A(5, "dlaczego"), "wave"], [tj, "pointLlow"], [tn + 0.3, "shrug"]],
                cam=[[t0, 1.04, 700, 420, 2.5]])

def b06():
    tp = A(6, "próżność"); tpr = A(6, "przewrażliwienie"); te_ = A(6, "efekt reflektora"); tk = A(6, "prawie każdy")
    items = [T("najpierw dobra wiadomość:", 150, 60, S(6) - 0.05, size=80, cv=True),
             T("próżność", 150, 200, tp - 0.05, size=80, cv=True),
             D("M140 260 L460 230", tp + 0.5, 0.25, RED, 9, x=300),
             T("przewrażliwienie", 560, 200, tpr - 0.05, size=80, cv=True),
             D("M550 260 L1160 230", tpr + 0.7, 0.25, RED, 9, x=850),
             POP("EFEKT REFLEKTORA", 150, 340, te_ - 0.05, size=150, cls="y"),
             *icon(lamp(1160, 600), te_ + 0.4, 0.3, YL, 7, x=1160),
             D(" ".join(man(190 + i * 95, 650, 0.8) for i in range(9)), tk - 0.2, 0.9, CH, 5, x=600),
             T("prawie każdy", 400, 740, tk + 0.2, size=60, cls="y")]
    return dict(items=items, poses=[[S(6), "hips"], [S(6) + 0.2, "idea"], [tp, "shrug"], [te_, "wow"], [tk, "pointLlow"]],
                jumps=[te_ + 0.1])

def b07():
    tw = A(7, "Wyobraź"); tp = A(7, "przednią kamerę"); tn = A(7, "Na ekranie"); td = A(7, "Duże"); ts = A(7, "Na samym")
    tpl = A(7, "Każdą plamę"); tw2 = A(7, "każdy włos")
    ph = phone(480, 90, 420, 760, 46)
    kf = kface(690, 400, 150)
    items = [*icon(ph, tw - 0.05, 0.6, x=690),
             T("przednia kamera", 960, 120, tp - 0.05, size=56, cls="y"),
             D("M950 150 C850 110 780 110 712 116 M740 100 L710 116 L742 130", tp + 0.4, 0.35, YL, 6, x=830),
             *icon(kf, tn - 0.05, 0.6, x=690),
             POP("DUŻE.", 940, 300, td - 0.05, size=110),
             POP("NA ŚRODKU.", 940, 440, ts - 0.05, size=100, cls="y"),
             D(stain(760, 450, 18), tpl - 0.2, 0.2, RED, 6, x=760, snd=None),
             *icon(magnifier(760, 450, 52), tpl, 0.3, x=760),
             D("M640 255 C650 225 660 225 668 252 M690 248 C700 215 712 215 716 250", tw2 - 0.1, 0.3, CH, 5, x=690, snd=None),
             T("każdy włos", 960, 640, tw2 - 0.05, size=56, cls="dim")]
    return dict(items=items, poses=[[S(7), "hips"], [tw, "idea"], [tp, "pointL"], [td, "wow"], [tpl, "pointLlow"]],
                cam=[[tn, 1.08, 760, 450, 1.2]])

def b08():
    tw = A(8, "Tylko że"); tk = A(8, "Kasjerka"); tp = A(8, "Pan przy"); tt = A(8, "A ty"); tb = A(8, "w tle"); tm = A(8, "Mały i")
    cx = [330, 700, 1070]
    items = [T("a wszyscy wokół?", 150, 40, tw - 0.05, size=80, cv=True),
             *[D(p, tw + 0.4 + i * 0.3, 0.3, CH, 6, x=x, snd="draw" if i == 0 else None) for i, x in enumerate(cx) for p in phone(x - 140, 170, 280, 500, 32)]]
    labels = ["kasjerka", "pan od chleba", "chłopak"]
    starts = [tk, tp, tp + 1.3]
    for i, x in enumerate(cx):
        items += [D(face(x, 380, 80), starts[i] - 0.05, 0.35, CH, 6, x=x, snd="draw" if i < 2 else None),
                  T(labels[i], x, 700, starts[i] + 0.2, size=44, cls="dim", cx=True)]
    items += [D("M290 300 C300 270 360 270 370 300 M300 300 l-6 -20 l12 0", tk + 0.3, 0.2, CH, 4, x=330, snd=None),
              D("M650 300 L750 300 L740 260 L660 260 Z", tp + 0.3, 0.2, CH, 4, x=700, snd=None),
              POP("a ty?", 150, 770, tt - 0.05, size=96, cls="y")]
    corners = [(x + 95, 600) for x in cx]
    for i, (x, y) in enumerate(corners):
        items += [slow(D(kface(x, y, 11)[0], tb - 0.1 + i * 0.12, 0.2, CH, 3, x=x, snd=None), 0.4),
                  D(ell(x, y + 6, 34, 34), tb + 0.4 + i * 0.15, 0.25, YL, 5, x=x, snd=None)]
    items += [T("mały i rozmazany, przy krawędzi kadru", 430, 790, tm - 0.05, size=52)]
    return dict(items=items, poses=[[S(8), "hips"], [tw, "pointL"], [tt, "shrug"], [tb, "pointLlow"]])

def b09():
    o = S(10) - 0.1
    tm = A(9, "Mózg"); tb = A(9, "Bierze"); tz = A(9, "Za mało"); tko = A(9, "kotwicę")
    tdl = A(10, "Dlatego"); ti = A(10, "u innych"); ts = A(10, "szumem"); tj = A(10, "Jeśli w ogóle")
    items = [T("mózg nie przełączy kamery", 150, 50, tm - 0.05, size=80, cv=True, out=o),
             *icon(phone(180, 260, 220, 400, 28), tm + 0.4, 0.3, x=290, out=o),
             *icon([kface(290, 420, 50)[0]], tm + 0.9, 0.3, x=290, out=o),
             T("twój", 290, 190, tm + 1.0, size=44, cls="dim", cx=True, out=o),
             *icon(phone(1000, 260, 220, 400, 28), tb - 0.1, 0.3, x=1110, out=o),
             D(face(1110, 420, 60), tb + 0.3, 0.3, CH, 6, x=1110, out=o),
             T("cudzy", 1110, 190, tb + 0.4, size=44, cls="dim", cx=True, out=o),
             D("M430 460 L600 460 M570 440 L600 460 L570 480", A(9, "trochę") - 0.05, 0.35, YL, 8, x=520, out=o),
             D(" ".join(f"M{620 + i * 40} 460 L{640 + i * 40} 460" for i in range(9)), A(9, "trochę") + 0.4, 0.4, CH, 4, x=800, snd=None, out=o),
             T("korekta", 440, 380, A(9, "poprawia") - 0.05, size=48, cls="y", out=o),
             POP("ZA MAŁO", 560, 500, tz - 0.05, size=100, cls="r", out=o),
             *icon(anchor(290, 790), tko - 0.3, 0.35, x=290, out=o),
             T("kotwica + za słaba korekta", 430, 740, tko + 0.2, size=52, out=o),
             BOX(150, 140, 520, 430, tdl - 0.05, 0.5, inner='<div class="cv" style="position:absolute;left:24px;top:8px;font-size:54px">TWÓJ EKRAN</div>'),
             D(stain(410, 380, 110), tdl + 0.5, 0.5, RED, 9, x=410),
             BOX(780, 140, 520, 430, ti - 0.05, 0.5, inner='<div class="cv" style="position:absolute;left:24px;top:8px;font-size:54px">ICH EKRAN</div>'),
             D(ell(1150, 470, 5, 5), ti + 0.6, 0.15, RED, 6, x=1150, snd=None),
             D(ell(1150, 470, 40, 40), ts - 0.05, 0.3, YL, 5, x=1150, snd=None),
             T("szum w tle", 900, 610, ts - 0.05, size=72, cls="y", cv=True),
             T("…jeśli w ogóle to widzą.", 150, 720, tj - 0.05, size=66, cls="dim")]
    return dict(items=items, poses=[[S(9), "hips"], [tm, "think"], [tz, "facepalm"], [tko, "pointLlow"], [S(10), "hips"], [tdl, "pointL"], [tj, "shrug"]])

def b10():
    t2 = A(11, "2000"); tg = A(11, "Thomas"); tu = A(11, "z Uniwersytetu"); tr = A(11, "razem z")
    items = [T("sprawdził to:", 150, 50, S(11) - 0.05, size=90, cv=True),
             POP("2000", 1000, 50, t2 - 0.05, size=150, cls="y"),
             *[D(man(x, 470, 2.0), (tg if i == 0 else tr + (i - 1) * 0.7) - 0.05, 0.35, CH, 7, x=x) for i, x in enumerate([330, 700, 1070])],
             T("Thomas Gilovich", 330, 590, tg + 0.2, size=46, cx=True),
             T("Victoria Medvec", 700, 590, A(11, "Victorią") - 0.05, size=46, cx=True),
             T("Kenneth Savitsky", 1070, 590, A(11, "Kennethem") - 0.05, size=46, cx=True),
             T("Uniwersytet Cornella, USA", 150, 720, tu - 0.05, size=56, cls="dim"),
             *icon(magnifier(1060, 760, 44), tu + 0.6, 0.3, x=1060)]
    return dict(items=items, poses=[[S(11), "hips"], [t2, "wow"], [tg, "pointL"], [tr, "pointLlow"]])

def b11():
    o = S(13) - 0.1
    tk = A(12, "koszulkę"); tp = A(12, "piosenkarza"); to = A(12, "obciachu"); tw = A(12, "W takiej"); ts = A(12, "do sali")
    tpy = A(13, "Potem"); tpo = A(13, "połowa"); tn = A(14, "naprawdę"); tc = A(14, "jednej czwartej"); t2 = A(14, "dwa razy")
    c1, w1, h1 = pie(420, 520, 160, 0.5)
    c2, w2, h2 = pie(1000, 520, 160, 0.25)
    items = [T("eksperyment z koszulką", 150, 50, S(12) - 0.05, size=80, cv=True, out=o),
             D(shirt(400, 470, 1.15), tk - 0.1, 0.5, CH, 7, x=400, out=o),
             D(mic(400, 440, 1.3), tp - 0.05, 0.35, CH, 6, x=400, out=o),
             T("piosenkarz", 400, 650, tp + 0.3, size=44, cls="dim", cx=True, out=o),
             POP("OBCIACH", 250, 230, to - 0.1, size=90, cls="r", out=o),
             *icon(shopdoor(760, 330, 200, 400)[:1], tw - 0.05, 0.3, x=860, out=o),
             D(heads_dots(1000, 1330, 380, 4, 5), ts - 0.05, 0.7, CH, 5, x=1150, out=o),
             T("sala pełna studentów", 780, 780, ts + 0.3, size=48, cls="dim", out=o),
             BUB("ile osób zauważyło twoją koszulkę?", 150, 60, tpy - 0.05),
             T("jak myślisz?", 150, 200, A(13, "jak myślisz") - 0.05, size=64, cls="dim"),
             POP("?", 640, 280, A(13, "jak myślisz") + 0.6, size=130, cls="y", out=A(13, "Odpowiedź") + 0.2),
             D(c1, A(13, "Odpowiedź") - 0.3, 0.45, CH, 7, x=420),
             D(w1, tpo - 0.15, 0.4, CH, 6, x=420, snd=None),
             D(h1, tpo + 0.2, 0.5, CH, 4, x=420, snd=None),
             T("~50% (zgadywali)", 420, 710, tpo + 0.1, size=48, cx=True),
             D(c2, tn - 0.1, 0.45, CH, 7, x=1000),
             D(w2, tc - 0.1, 0.4, YL, 7, x=1000, snd=None),
             D(h2, tc + 0.2, 0.4, YL, 5, x=1000, snd=None),
             T("~25% (naprawdę)", 1000, 710, tc + 0.1, size=48, cls="y", cx=True),
             POP("×2", 650, 450, t2 - 0.05, size=120, cls="y"),
             T("dwa razy mniej, niż się wydawało", 270, 800, t2 + 0.3, size=52)]
    return dict(items=items, poses=[[S(12), "hips"], [tk, "pointL"], [to, "facepalm"], [ts, "pointLlow"], [S(13), "hips"], [tpy, "think"], [tpo, "pointL"],
                                    [tn, "hips"], [tc, "wow"], [t2, "pointLlow"]],
                cam=[[t2 - 0.2, 1.05, 700, 520, 0.6]])

def heads_dots(x0, x1, y0, rows, cols):
    d = ""
    for r in range(rows):
        for c in range(cols):
            x = x0 + (x1 - x0) * c / (cols - 1) + (20 if r % 2 else 0); y = y0 + r * 90
            d += f"M{x-16:.0f} {y} a16 16 0 1 1 32 0 a16 16 0 1 1 -32 0 M{x-34:.0f} {y+46} L{x+34:.0f} {y+46} "
    return d

def b12():
    tw = A(15, "wstyd"); td = A(15, "dumni"); tpr = A(15, "przeceniali"); tr = A(15, "Reflektor"); tws = A(15, "na wpadki"); tsu = A(15, "sukcesy")
    items = [T("i nie chodzi tylko o wstyd.", 150, 50, S(15) - 0.05, size=80, cv=True),
             D(shirt(400, 560, 0.9), tw - 0.1, 0.4, CH, 7, x=400),
             T("OBCIACH", 400, 545, tw + 0.3, size=48, cls="r", cx=True),
             D(shirt(980, 560, 0.9), td - 0.15, 0.4, CH, 7, x=980),
             D(star(980, 530, 42, 18), td + 0.3, 0.3, YL, 6, x=980, snd=None),
             T("SUPER", 980, 590, td + 0.5, size=48, cls="y", cx=True),
             T("też przeceniali", 700, 790, tpr - 0.05, size=52, cls="dim", cx=True),
             spot(400, 400, 40, 230, tr - 0.1, y1=740),
             spot(980, 980, 40, 230, tr + 0.3, y1=740),
             T("wpadka", 400, 180, tws - 0.05, size=60, cx=True),
             T("sukces", 980, 180, tsu - 0.05, size=60, cls="y", cx=True)]
    return dict(items=items, poses=[[S(15), "hips"], [tw, "facepalm"], [td, "heart"], [tr, "wow"], [tsu, "pointL"]])

def b13():
    t2 = A(16, "Dwa lata"); tg = A(16, "gorszych dniach"); tw = A(16, "włosy"); tl = A(16, "Ludzie byli"); tn = A(16, "niż widzieli")
    xs = [330, 700, 1070]
    items = [POP("2002", 150, 40, t2 - 0.05, size=140, cls="y"),
             T("Gilovich + inny zespół", 520, 80, A(16, "z innym") - 0.1, size=56, cls="dim"),
             T("gorsze dni wyglądu", 150, 230, tg - 0.05, size=64)]
    for i, x in enumerate(xs):
        t = tw - 0.3 + i * 0.35
        items += [D(card(x - 140, 320, 280, 300), t, 0.3, CH, 6, x=x, snd="draw" if i == 0 else None),
                  D(ell(x, 490, 50, 56), t + 0.3, 0.25, CH, 6, x=x, snd=None),
                  D(hair_bad(x, 470) if i == 1 else hair_ok(x, 470), t + 0.6, 0.25, RED if i == 1 else CH, 6, x=x, snd=None)]
    items += [T("dzień 1", 330, 630, tw + 0.2, size=40, cls="dim", cx=True), T("dzień 2", 700, 630, tw + 0.5, size=40, cls="r", cx=True),
              T("dzień 3", 1070, 630, tw + 0.8, size=40, cls="dim", cx=True),
              T("myśleli: „wszyscy widzą”", 150, 720, tl - 0.05, size=54),
              D(eye(1050, 760, 0.8), tn - 0.3, 0.35, CH, 6, x=1050),
              BUB("hm? nie zauważyłem", 800, 820, tn + 0.1)]
    return dict(items=items, poses=[[S(16), "hips"], [t2, "pointL"], [tw, "pointLlow"], [tl, "think"], [tn, "shrug"]])

def b14():
    tc = A(17, "Cudzej"); ta = A(17, "Ale możesz"); t3 = A(17, "trzy sposoby")
    names = ["policz i podziel", "kamera widza", "nazwij to"]
    items = [T("cudzej kamery nie włączysz.", 150, 50, tc - 0.05, size=96, cv=True),
             T("ale możesz zerknąć na siebie z cudzego kadru.", 150, 190, ta - 0.05, size=54, cls="y")]
    for i in range(3):
        x = 330 + i * 380
        items += [*icon(camera(x, 450), ta + 0.6 + i * 0.3, 0.2, x=x),
                  POP(["I", "II", "III"][i], x - 25 - 12 * i, 560, t3 - 0.1 + i * 0.25, size=110, cls="y"),
                  T(names[i], x, 700, ta + 1.0 + i * 0.3, size=44, cx=True)]
    return dict(items=items, poses=[[S(17), "hips"], [tc, "shrug"], [ta, "idea"], [t3, "pointLlow"]])

def b15():
    oA = S(19) - 0.1; oB = S(20) - 0.1
    tk = A(18, "Kiedy w głowie"); tz = A(18, "zatrzymaj"); ti = A(18, "Ile osób"); tp = A(18, "Policz konkretne")
    tpa = A(19, "Pamiętasz"); tzg = A(19, "zgadywali"); tzm = A(19, "zauważyło"); tm = A(19, "Twój mózg"); tzr = A(19, "zrób ją")
    tzd = A(20, "Zadanie na dziś"); tpo = A(20, "policz osoby"); tpd = A(20, "podziel wynik"); tpr = A(20, "To nie jest"); tko = A(20, "To po prostu")
    c1, w1, h1 = pie(420, 500, 150, 0.5)
    c2, w2, h2 = pie(980, 500, 150, 0.25)
    items = [T("sposób 1:", 150, 40, S(18) - 0.05, size=72, cls="dim", cv=True),
             T("policz i podziel", 430, 40, A(18, "policz i") - 0.05, size=96, cls="y", cv=True),
             # A
             POP("WSZYSCY", 150, 200, tk - 0.05, size=150, cls="r", out=oA),
             D("M140 330 L760 240", tz - 0.05, 0.3, CH, 10, x=450, out=oA),
             T("ile osób naprawdę patrzyło?", 150, 420, ti - 0.05, size=64, out=oA),
             *[D(face(240 + i * 170, 640, 55), tp - 0.4 + i * 0.15, 0.2, CH, 5, x=240 + i * 170, snd="draw" if i == 0 else None, out=oA) for i in range(3)],
             D(tally(860, 600, 3, 40), tp + 0.3, 0.45, YL, 9, x=900, out=oA),
             T("= 3", 1000, 610, tp + 0.8, size=80, cls="y", cv=True, out=oA),
             # B
             T("pamiętasz koszulkę?", 150, 190, tpa - 0.05, size=60, cls="dim", out=oB),
             D(c1, tzg - 0.2, 0.4, CH, 6, x=420, out=oB), D(w1, tzg + 0.2, 0.3, CH, 5, x=420, snd=None, out=oB),
             D(h1, tzg + 0.5, 0.4, CH, 3, x=420, snd=None, out=oB),
             T("zgadywali", 420, 670, tzg + 0.3, size=44, cx=True, out=oB),
             D("M600 500 L780 500 M750 480 L780 500 L750 520", tzm - 0.05, 0.3, YL, 8, x=690, out=oB),
             T("korekta", 690, 420, tzm + 0.2, size=44, cls="y", cx=True, out=oB),
             D(c2, tzm + 0.3, 0.4, CH, 6, x=980, out=oB), D(w2, tzm + 0.7, 0.3, YL, 6, x=980, snd=None, out=oB),
             D(h2, tzm + 1.0, 0.3, YL, 4, x=980, snd=None, out=oB),
             T("naprawdę", 980, 670, tzm + 0.9, size=44, cls="y", cx=True, out=oB),
             T("mózg nie dokończył korekty…", 150, 760, tm - 0.05, size=54, out=oB),
             T("zrób ją za niego.", 900, 760, tzr - 0.05, size=54, cls="y", out=oB),
             # C
             T("zadanie na dziś:", 150, 190, tzd - 0.05, size=70, cls="y", cv=True),
             T("„wszyscy widzieli” → policz osoby", 150, 300, tpo - 0.05, size=56),
             POP("3 : 2 = 1,5", 180, 420, tpd - 0.05, size=150, cls="y"),
             *icon([calc(1150, 520)], tpd + 0.6, 0.5, x=1150),
             T("to nie prawo natury.", 150, 650, tpr - 0.05, size=58, cls="dim"),
             T("to korekta, której nie zrobiła twoja głowa.", 150, 740, tko - 0.05, size=58)]
    return dict(items=items, poses=[[S(18), "hips"], [tk, "facepalm"], [tz, "pointL"], [tp, "pointLlow"], [S(19), "hips"], [tzg, "think"], [tzm, "pointL"],
                                    [tzr, "idea"], [S(20), "hips"], [tzd, "wave"], [tpd, "wow"], [tpr, "shrug"]])

def b16():
    oA = S(22) - 0.1; oB = S(23) - 0.1
    tsw = A(21, "przełącz się"); tz = A(21, "Zadaj sobie"); tc = A(21, "co ja myślę"); tpo = A(21, "się potknie")
    t01 = A(22, "2001"); tsa = A(22, "Kenneth"); t4 = A(22, "czterech"); tl = A(22, "Ludzie zaliczali"); tt = A(22, "towarzyskie"); tpz = A(22, "porażki")
    tk = A(22, "I za każdym"); to = A(22, "niż wystawiali")
    td = A(23, "Dlaczego"); tty = A(23, "Ty widzisz"); twi = A(23, "Widz widzi"); ttr = A(23, "trudne"); tzm = A(23, "zmęczenie"); tpe = A(23, "pech")
    tza = A(23, "Zadanie"); tl2 = A(23, "Zwykle łagodnie")
    items = [T("sposób 2:", 150, 40, S(21) - 0.05, size=72, cls="dim", cv=True),
             T("kamera widza", 430, 40, tsw + 0.3, size=96, cls="y", cv=True),
             # A
             *icon(switchcam(330, 400, 110), tsw - 0.05, 0.4, YL, 8, x=330, out=oA),
             *icon(camera(330, 405), tsw + 0.5, 0.25, x=330, out=oA),
             BUB("co ja myślę, kiedy ktoś obok się potknie?", 150, 620, tc - 0.1, out=oA),
             D(man(900, 400, 1.6), tpo - 0.6, 0.3, CH, 6, x=900, out=oA),
             D("M840 480 L790 520 M960 470 L1020 430", tpo - 0.2, 0.2, CH, 6, x=900, snd=None, out=oA),
             T("ups!", 980, 290, tpo, size=64, cls="dim", out=oA),
             # B
             POP("2001", 150, 170, t01 - 0.05, size=130, cls="y", out=oB),
             T("Savitsky, Epley, Gilovich", 470, 200, tsa - 0.05, size=56, out=oB),
             T("4 badania", 470, 280, t4 - 0.05, size=56, cls="dim", out=oB),
             BOX(150, 390, 440, 170, tt - 0.1, 0.4, out=oB, inner='<div style="position:absolute;left:22px;top:50px;font-size:42px;white-space:nowrap">gafa przy ludziach</div>'),
             BOX(640, 390, 460, 170, tpz - 0.05, 0.4, out=oB, inner='<div style="position:absolute;left:22px;top:50px;font-size:42px;white-space:nowrap">porażka w zadaniu</div>'),
             T("spodziewali się:", 150, 620, tk - 0.05, size=50, out=oB),
             D(scale(560, 1160, 660), tk + 0.4, 0.4, CH, 6, x=860, out=oB),
             D(marker(600, 660), tk + 0.9, 0.2, RED, 7, x=600, snd=None, out=oB),
             T("surowo", 560, 690, tk + 1.0, size=40, cls="r", out=oB),
             T("obserwatorzy:", 150, 760, to - 0.05, size=50, cls="y", out=oB),
             D(scale(560, 1160, 800), to + 0.3, 0.4, CH, 6, x=860, out=oB),
             D(marker(900, 800), to + 0.8, 0.2, YL, 7, x=900, snd=None, out=oB),
             T("łagodniej", 850, 830, to + 0.9, size=40, cls="y", out=oB),
             # C
             T("dlaczego?", 150, 180, td - 0.05, size=80, cv=True),
             BOX(560, 380, 300, 200, tty - 0.05, 0.4, inner='<div style="position:absolute;left:30px;top:60px;font-size:54px">wpadka</div>'),
             BOX(330, 260, 760, 440, twi - 0.05, 0.6, yellow=True),
             T("trudne zadanie", 360, 290, ttr - 0.05, size=46),
             T("zmęczenie", 880, 620, tzm - 0.05, size=46),
             T("zwykły pech", 360, 620, tpe - 0.1, size=46),
             T("zadanie: jak oceniłbyś kogoś innego?", 150, 730, tza - 0.05, size=56),
             POP("ŁAGODNIE.", 150, 810, tl2 - 0.05, size=110, cls="y")]
    return dict(items=items, poses=[[S(21), "hips"], [tsw, "idea"], [tc, "think"], [tpo, "shrug"], [S(22), "hips"], [t01, "pointL"], [tl, "facepalm"],
                                    [tk, "pointLlow"], [S(23), "hips"], [td, "think"], [twi, "wow"], [tza, "pointL"], [tl2, "heart"]],
                cam=[[twi - 0.1, 0.94, 760, 520, 1.0], [tza - 0.2, 1.0, 960, 540, 0.6]])

def b17():
    oA = S(25) - 0.1; oB = S(26) - 0.1
    tg = A(24, "Głośno"); tt = A(24, "to tylko"); tb = A(24, "Brzmi"); tsp = A(24, "Sprawdźmy")
    t03 = A(25, "2003"); tsa = A(25, "Savitsky i"); tpr = A(25, "przemówienie"); tbez = A(25, "prawie bez"); tcz = A(25, "Części"); tzd = A(25, "że zdenerwowanie")
    tci = A(26, "Ci studenci"); tsp2 = A(26, "spokojniej"); tsl = A(26, "słuchacze"); tza = A(26, "Zadanie"); tw = A(26, "widzą mnie")
    items = [T("sposób 3:", 150, 40, S(24) - 0.05, size=72, cls="dim", cv=True),
             T("nazwij to", 430, 40, A(24, "nazwij") - 0.05, size=96, cls="y", cv=True),
             # A
             spot(1580, 1580, 50, 260, S(24) + 0.2, out=tt + 1.2, od=1.2),
             spot(1580, 1580, 50, 260, tt + 1.2, out=oA, alpha=.09),
             BUB("to tylko efekt reflektora.", 150, 300, tt - 0.1, out=oA),
             T("(głośno albo w myślach)", 170, 420, tg - 0.05, size=46, cls="dim", out=oA),
             T("brzmi zbyt prosto?", 150, 600, tb - 0.05, size=72, cv=True, out=oA),
             POP("sprawdźmy.", 700, 590, tsp - 0.05, size=96, cls="y", out=oA),
             # B
             POP("2003", 150, 170, t03 - 0.05, size=130, cls="y", out=oB),
             T("Savitsky i Gilovich", 470, 200, tsa - 0.05, size=56, out=oB),
             *icon(podium(380, 760), tpr - 0.1, 0.35, x=380, out=oB),
             T("przemówienie", 260, 790, tpr + 0.5, size=44, cls="dim", out=oB),
             *icon(timer(700, 500), tbez - 0.1, 0.3, x=700, out=oB),
             T("prawie bez przygotowania", 520, 600, tbez + 0.4, size=44, cls="dim", out=oB),
             D(man(1080, 650, 1.5), tcz - 0.05, 0.3, CH, 6, x=1080, out=oB),
             D(card(830, 360, 400, 110), tzd - 0.2, 0.3, YL, 6, x=1010, out=oB),
             T("„nerwy widać słabiej,", 850, 372, tzd + 0.1, size=36, cls="y", out=oB),
             T("niż myślisz”", 850, 415, tzd + 0.5, size=36, cls="y", out=oB),
             # C
             D(card(150, 190, 500, 240), tci - 0.05, 0.4, CH, 6, x=380),
             T("sami o sobie", 190, 220, tci + 0.3, size=56),
             D(arrow_up(380, 410, 100), tci + 0.8, 0.3, YL, 9, x=380, snd=None),
             T("spokojniej", 420, 320, tsp2 - 0.05, size=44, cls="y"),
             D(card(720, 190, 500, 240), tsl - 0.05, 0.4, CH, 6, x=930),
             T("słuchacze", 760, 220, tsl + 0.2, size=56),
             D(arrow_up(970, 410, 100), tsl + 0.6, 0.3, YL, 9, x=930, snd=None),
             T("zadanie:", 150, 520, tza - 0.05, size=66, cls="y", cv=True),
             BOX(150, 620, 1100, 160, tw - 0.3, 0.5, yellow=True),
             T("widzą mnie dużo słabiej, niż myślę.", 190, 660, tw - 0.05, 0.8, size=74, cls="y", cv=True)]
    return dict(items=items, poses=[[S(24), "hips"], [A(24, "nazwij"), "idea"], [tt, "heart"], [tb, "shrug"], [tsp, "pointL"], [S(25), "hips"], [t03, "pointL"],
                                    [tbez, "think"], [tzd, "give"], [S(26), "hips"], [tci, "pointL"], [tsl, "wow"], [tw, "heart"]])

def b18():
    o = S(28) - 0.1
    tw = A(27, "wesele"); tr = A(27, "Rano"); tch = A(27, "chlap"); tp = A(27, "Plama")
    ts = A(28, "szklankę"); tz = A(28, "zdjęciu"); tb = A(28, "bokiem"); tg = A(28, "grają"); tst = A(28, "przy stole"); tn = A(28, "żeby nikt")
    items = [FADE("vig", S(27) - 0.2, 0.8),
             T("krótka historia", 150, 40, S(27) + 0.05, size=84, cv=True, out=o),
             *icon(invite(170, 220), tw - 0.1, 0.35, YL, 6, x=320, out=o),
             T("wesele kuzyna", 180, 440, tw + 0.3, size=48, cls="dim", out=o),
             *icon(mug(640, 360), tr - 0.1, 0.3, x=640, out=o),
             POP("chlap!", 560, 520, tch - 0.05, size=110, cls="r", out=o),
             D(splash(700, 430), tch + 0.05, 0.2, RED, 6, x=700, snd=None, out=o),
             D(shirt(1060, 330, 0.7), tp - 0.3, 0.4, CH, 7, x=1060),
             D(stain(1060, 340, 34), tp + 0.2, 0.3, RED, 8, x=1060, snd=None),
             T("na samym środku", 1060, 450, A(27, "na samym") - 0.05, size=44, cls="r", cx=True, out=o),
             # F28
             *icon(glass(300, 400), ts - 0.1, 0.3, x=300),
             T("sok jak tarcza", 180, 520, ts + 0.3, size=44, cls="dim"),
             D(flash(640, 290, 50), tz - 0.05, 0.3, YL, 6, x=620),
             T("pstryk – bokiem", 520, 420, tb - 0.05, size=48),
             D("M880 800 L1350 800", tg - 0.3, 0.3, CH, 6, x=1050, snd=None),
             *[D(dancer(940 + i * 125, 720, 1.1, i), tg - 0.1 + i * 0.12, 0.2, CH, 6, x=940 + i * 125, snd="draw" if i == 0 else None) for i in range(4)],
             *[D(note_m(980 + i * 130, 600 - (i % 2) * 30), tg + 0.6 + i * 0.12, 0.15, YL, 5, x=900 + i * 150, snd=None) for i in range(3)],
             D(table_(1450, 760, 260), tst - 0.1, 0.3, CH, 6, x=1580),
             T("…żeby nikt nie zobaczył plamy", 150, 660, tn - 0.05, size=46, cls="r")]
    return dict(items=items, poses=[[S(27), "hips"], [tw, "wave"], [tch, "facepalm"], [tp, "pointL"], [S(28), "hips"], [ts, "give"], [tz, "hang"], [tg, "hang"]],
                shakes=[[tch + 0.05, 4]])

def b19():
    tk = A(29, "Pod koniec"); ts = A(29, "szkoda"); tm = A(29, "Myślałem")
    td = A(30, "spogląda"); tw = A(30, "dawno wyschła"); tn = A(30, "Nikt jej"); tt = A(30, "Tylko ona")
    items = [FADE("vig", S(29) - 0.2, 0.8),
             D(table_(1450, 760, 260), S(29) - 0.05, 0.3, CH, 6, x=1580, snd=None),
             D(man(1200, 640, 1.8), tk - 0.05, 0.35, CH, 7, x=1200, out=td),
             D(bowtie(1200, 590), tk + 0.5, 0.2, YL, 6, x=1200, snd=None, out=td),
             T("kuzyn", 1200, 740, tk + 0.6, size=44, cls="dim", cx=True, out=td),
             BUB("szkoda, że nie tańczyłaś.", 280, 140, ts - 0.05),
             BUB("myślałem, że się nudzisz.", 280, 260, tm - 0.05),
             D(shirt(420, 620, 0.75), td - 0.05, 0.35, CH, 6, x=420),
             slow(D(stain(420, 620, 40), td + 0.4, 0.25, RED, 7, x=420, snd=None, out=tw), 1.6),
             D(stain(420, 620, 40), tw + 0.4, 0.4, "rgba(237,235,228,.22)", 4, x=420, snd=None),
             T("plama dawno wyschła.", 650, 470, tw - 0.05, size=56),
             T("nikt jej nie widział.", 650, 560, tn - 0.05, size=56, cls="y"),
             spot(1580, 1580, 40, 220, tt - 0.1, y1=870),
             T("tylko ona patrzyła.", 650, 650, tt - 0.05, size=56, cls="dim")]
    return dict(items=items, poses=[[S(29), "hang"], [ts, "hang"], [tm, "shrug"], [td, "pointDown"], [tn, "think"], [tt, "hang"]])

def b20():
    tl = A(31, "Ukryta lekcja"); tk = A(31, "każdy patrzy"); tw = A(31, "we własny"); ta = A(31, "A skoro"); tm = A(31, "możesz")
    items = [T("ukryta lekcja:", 150, 60, tl - 0.05, size=84, cls="y", cv=True),
             T("każdy patrzy", 150, 170, tk - 0.05, 0.6, size=110, cv=True),
             T("we własny kadr.", 150, 290, tw - 0.05, 0.7, size=110, cv=True),
             *icon(phone(1060, 160, 170, 290, 24), tw + 0.3, 0.3, x=1145),
             D(kface(1145, 280, 40)[0], tw + 0.9, 0.3, CH, 5, x=1145, snd=None),
             T("a skoro nikt cię nie ogląda,", 150, 470, ta - 0.05, 0.9, size=88, cls="y", cv=True),
             T("możesz spokojnie zatańczyć.", 150, 590, tm - 0.05, 0.9, size=104, cls="y", cv=True),
             *[D(note_m(400 + i * 220, 820 - (i % 2) * 40), E(31) - 0.6 + i * 0.1, 0.15, YL, 5, x=400 + i * 220, snd=None) for i in range(4)]]
    return dict(items=items, poses=[[S(31), "hips"], [tk, "think"], [ta, "heart"], [tm, "wow"]], jumps=[E(31) - 0.5],
                cam=[[S(31), 1.04, 760, 460, 5.0]])

def b21():
    tn = A(32, "Następnym"); tp = A(32, "przypomnij"); tna = A(32, "Na środku"); tnx = A(32, "A w następnym"); td = A(32, "dlaczego zapominasz")
    items = [T("wszystkie oczy?", 150, 50, tn + 0.3, size=84, cv=True),
             *[D(eye(250 + i * 180, 240, 0.55), tn + 0.6 + i * 0.12, 0.15, CH, 5, x=250 + i * 180, snd=None) for i in range(4)],
             *icon(phone(170, 330, 200, 340, 26), tp - 0.05, 0.3, x=270),
             D(kface(270, 470, 55)[0], tp + 0.4, 0.3, YL, 6, x=270, snd=None),
             T("przednia kamera", 420, 420, tp + 0.2, size=56, cls="dim"),
             T("na środku jesteś tylko", 420, 500, tna - 0.05, size=66, cls="y"),
             T("na swoim ekranie.", 420, 580, A(32, "na swoim") - 0.05, size=66, cls="y"),
             T("w następnym odcinku:", 150, 720, tnx - 0.05, size=48, cls="dim"),
             T("dlaczego zapominasz to, czego się uczyłeś?", 150, 790, td - 0.05, size=56, cls="y"),
             *icon(notebook(1060, 290, 240, 160), tnx + 0.2, 0.3, x=1140),
             D(birds(1130, 250, 4), td + 0.4, 0.6, CH, 5, x=1200, snd=None)]
    return dict(items=items, poses=[[S(32), "hips"], [tn + 0.3, "shrug"], [tp, "pointL"], [tna, "heart"], [tnx, "pointLlow"]])

BUILD = [("b01", 1, b01), ("b02", 2, b02), ("b03", 3, b03), ("b04", 4, b04), ("b05", 5, b05), ("b06", 6, b06), ("b07", 7, b07),
         ("b08", 8, b08), ("b09", 10, b09), ("b10", 11, b10), ("b11", 14, b11), ("b12", 15, b12), ("b13", 16, b13), ("b14", 17, b14),
         ("b15", 20, b15), ("b16", 23, b16), ("b17", 26, b17), ("b18", 28, b18), ("b19", 30, b19), ("b20", 31, b20), ("b21", 32, b21)]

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
                 *icon(phone(1060, 120, 200, 360, 28), start + 1.4, 0.4, x=1160),
                 dot(1095, 190, 12, start + 2.4), T("NA ŻYWO", 1115, 172, start + 2.5, size=30, cls="r", snd=False),
                 D(kface(1160, 300, 48)[0], start + 2.0, 0.4, CH, 5, x=1160, snd=None)],
                poses=[[start, "hips"], [start + 0.6, "wave"], [start + 4.5, "hips"]], fadeOut=1.2)
    boards.append(out)
    return boards

if __name__ == "__main__":
    for b in build():
        print(f"{b.name:6s} {b.start:7.2f} → {b.end:7.2f} ({b.end - b.start:5.2f}s) erase {b.erase}")
