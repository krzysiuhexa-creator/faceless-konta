"""Plansze odcinka 4 („dlaczego zapominasz, po co wszedłeś do pokoju”) – metafora: zmiana sceny w teatrze
(drzwi = kurtyna, myśli = rekwizyty zgarniane za kulisy). Wszystkie czasy przypięte do słów lektora."""
import json, random, re, math
from engine import *

TL = json.load(open("/home/claude/faceless/yt/odc4/timeline.json"))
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

random.seed(44)
CUR = "rgba(224,122,106,.85)"   # kurtyna (czerwonawa kreda)

# ─────────── rysunki kredą tylko pod ten odcinek ───────────
def sofa(x, y, w=460):
    return [f"M{x} {y} L{x} {y-150} C{x} {y-185} {x+40} {y-190} {x+70} {y-160} L{x+70} {y-110} L{x+w-70} {y-110} L{x+w-70} {y-160} C{x+w-40} {y-190} {x+w} {y-185} {x+w} {y-150} L{x+w} {y} Z",
            f"M{x+70} {y-110} L{x+70} {y-60} L{x+w-70} {y-60} L{x+w-70} {y-110} M{x+w/2:.0f} {y-110} L{x+w/2:.0f} {y-60} M{x+30} {y} L{x+30} {y+26} M{x+w-30} {y} L{x+w-30} {y+26}"]
def charger(cx, cy, s=1.0):
    q = lambda v: round(v * s)
    return [f"M{cx-q(34)} {cy-q(30)} L{cx+q(34)} {cy-q(30)} L{cx+q(34)} {cy+q(36)} L{cx-q(34)} {cy+q(36)} Z M{cx-q(14)} {cy-q(30)} L{cx-q(14)} {cy-q(58)} M{cx+q(14)} {cy-q(30)} L{cx+q(14)} {cy-q(58)}",
            f"M{cx} {cy+q(36)} C{cx} {cy+q(80)} {cx+q(70)} {cy+q(60)} {cx+q(90)} {cy+q(96)} C{cx+q(105)} {cy+q(120)} {cx+q(150)} {cy+q(110)} {cx+q(170)} {cy+q(100)}"]
def door(x, y, w=200, h=470, knob=True):
    d = [f"M{x} {y+h} L{x} {y} L{x+w} {y} L{x+w} {y+h}", f"M{x+22} {y+h} L{x+22} {y+24} L{x+w-22} {y+24} L{x+w-22} {y+h}"]
    if knob: d[1] += f" M{x+w-52} {y+h*0.55:.0f} a8 8 0 1 1 0.1 0"
    return d
def fridge(cx, cy, w=230, h=520):
    x, y = cx - w / 2, cy - h / 2
    return [f"M{x:.0f} {y:.0f} L{x+w:.0f} {y:.0f} L{x+w:.0f} {y+h:.0f} L{x:.0f} {y+h:.0f} Z M{x:.0f} {y+h*0.36:.0f} L{x+w:.0f} {y+h*0.36:.0f}",
            f"M{x+w-30:.0f} {y+40:.0f} L{x+w-30:.0f} {y+h*0.3:.0f} M{x+w-30:.0f} {y+h*0.42:.0f} L{x+w-30:.0f} {y+h*0.62:.0f}"]
def curtain_lines(x0, x1, y0, y1, n=8):
    """pionowe fałdy kurtyny rysowane z góry na dół (efekt opadania)"""
    res = []
    for i in range(n):
        x = x0 + (x1 - x0) * i / (n - 1); a = 14 if i % 2 else -14
        res.append(f"M{x:.0f} {y0} C{x+a:.0f} {y0+(y1-y0)*0.3:.0f} {x-a:.0f} {y0+(y1-y0)*0.6:.0f} {x:.0f} {y1}")
    return res
def valance(x0, x1, y, n=7):
    w = (x1 - x0) / n
    return f"M{x0} {y-40} L{x1} {y-40} " + "".join(f"M{x0+i*w:.0f} {y-40} Q{x0+i*w+w/2:.0f} {y+30} {x0+(i+1)*w:.0f} {y-40} " for i in range(n))
def stage(x0, x1, top, floor):
    return [f"M{x0-30} {floor} L{x1+30} {floor} M{x0-30} {floor+40} L{x1+30} {floor+40} M{x0-30} {floor} L{x0-30} {floor+40} M{x1+30} {floor} L{x1+30} {floor+40}",
            valance(x0, x1, top),
            f"M{x0} {top} C{x0+60} {top+200} {x0+30} {floor-200} {x0+90} {floor} M{x1} {top} C{x1-60} {top+200} {x1-30} {floor-200} {x1-90} {floor}",
            f"M{x0+20} {top} C{x0+90} {top+220} {x0+60} {floor-180} {x0+130} {floor} M{x1-20} {top} C{x1-90} {top+220} {x1-60} {floor-180} {x1-130} {floor}"]
def envelope(cx, cy, w=130, h=86):
    x, y = cx - w / 2, cy - h / 2
    return [f"M{x:.0f} {y:.0f} L{x+w:.0f} {y:.0f} L{x+w:.0f} {y+h:.0f} L{x:.0f} {y+h:.0f} Z M{x:.0f} {y:.0f} L{cx:.0f} {cy+8:.0f} L{x+w:.0f} {y:.0f}"]
def teacup(cx, cy):
    return [f"M{cx-48} {cy-30} L{cx+48} {cy-30} C{cx+48} {cy+30} {cx+20} {cy+42} {cx} {cy+42} C{cx-20} {cy+42} {cx-48} {cy+30} {cx-48} {cy-30} M{cx+46} {cy-14} C{cx+80} {cy-14} {cx+78} {cy+20} {cx+40} {cy+18} M{cx-70} {cy+50} L{cx+70} {cy+50}",
            f"M{cx-15} {cy-44} C{cx-25} {cy-58} {cx-5} {cy-66} {cx-15} {cy-82} M{cx+12} {cy-44} C{cx+2} {cy-58} {cx+22} {cy-66} {cx+12} {cy-82}"]
def bulb(cx, cy):
    return [f"M{cx-24} {cy+34} C{cx-60} {cy+4} {cx-50} {cy-56} {cx} {cy-58} C{cx+50} {cy-56} {cx+60} {cy+4} {cx+24} {cy+34} L{cx+20} {cy+56} L{cx-20} {cy+56} Z M{cx-16} {cy+70} L{cx+16} {cy+70}",
            f"M{cx-90} {cy-20} l-30 -8 M{cx+90} {cy-20} l30 -8 M{cx} {cy-80} l0 -30 M{cx-66} {cy-66} l-20 -20 M{cx+66} {cy-66} l20 -20"]
def person(cx, cy, s=1.0):
    q = lambda v: round(v * s)
    return f"M{cx-q(18)} {cy-q(60)} a{q(18)} {q(18)} 0 1 1 {q(36)} 0 a{q(18)} {q(18)} 0 1 1 {-q(36)} 0 M{cx} {cy-q(42)} L{cx} {cy+q(10)} M{cx-q(28)} {cy-q(20)} L{cx+q(28)} {cy-q(20)} M{cx} {cy+q(10)} L{cx-q(18)} {cy+q(46)} M{cx} {cy+q(10)} L{cx+q(18)} {cy+q(46)}"
def clock(cx, cy, r=60):
    return [ell(cx, cy, r, r) + f" M{cx} {cy-r} l0 12 M{cx+r} {cy} l-12 0 M{cx} {cy+r} l0 -12 M{cx-r} {cy} l12 0", f"M{cx} {cy} L{cx} {cy-r*0.65:.0f} M{cx} {cy} L{cx+r*0.45:.0f} {cy+r*0.2:.0f}"]
def filmstrip(x0, x1, y0, y1):
    d = f"M{x0} {y0} L{x1} {y0} L{x1} {y1} L{x0} {y1} Z M{x0} {y0+26} L{x1} {y0+26} M{x0} {y1-26} L{x1} {y1-26} "
    for x in range(x0 + 20, x1 - 10, 46):
        d += f"M{x} {y0+7} l14 0 l0 12 l-14 0 Z M{x} {y1-19} l14 0 l0 12 l-14 0 Z "
    return d
def scissors(cx, cy):
    return [ell(cx - 40, cy + 34, 22, 16) + " " + ell(cx - 40, cy - 34, 22, 16),
            f"M{cx-20} {cy+26} L{cx+80} {cy-30} M{cx-20} {cy-26} L{cx+80} {cy+30}"]
def plan(x, y, cols, rows, cw, rh):
    d = ""
    for r in range(rows + 1):
        d += f"M{x} {y+r*rh} L{x+cols*cw} {y+r*rh} "
    for c in range(cols + 1):
        d += f"M{x+c*cw} {y} L{x+c*cw} {y+rows*rh} "
    return d
def doorgaps(x, y, cols, rows, cw, rh):
    """przerwy-drzwi w ścianach planu (rysowane kolorem tablicy)"""
    d = ""
    for r in range(rows):
        for c in range(1, cols):
            yy = y + r * rh + rh / 2
            d += f"M{x+c*cw} {yy-18:.0f} L{x+c*cw} {yy+18:.0f} "
    return d
def table(cx, cy, w=90):
    return f"M{cx-w/2:.0f} {cy} L{cx+w/2:.0f} {cy} M{cx-w/2+10:.0f} {cy} L{cx-w/2+10:.0f} {cy+34} M{cx+w/2-10:.0f} {cy} L{cx+w/2-10:.0f} {cy+34}"
def boxlid(cx, cy):
    return [f"M{cx-80} {cy-40} L{cx+80} {cy-40} L{cx+80} {cy+60} L{cx-80} {cy+60} Z",
            f"M{cx-92} {cy-40} L{cx-92} {cy-70} L{cx+92} {cy-70} L{cx+92} {cy-40}"]
def goggles(cx, cy):
    return [f"M{cx-130} {cy-50} L{cx+130} {cy-50} C{cx+150} {cy-50} {cx+150} {cy+50} {cx+130} {cy+50} L{cx+30} {cy+50} C{cx+15} {cy+20} {cx-15} {cy+20} {cx-30} {cy+50} L{cx-130} {cy+50} C{cx-150} {cy+50} {cx-150} {cy-50} {cx-130} {cy-50} Z",
            f"M{cx-145} {cy-10} C{cx-200} {cy-10} {cx-200} {cy+30} {cx-230} {cy+40} M{cx+145} {cy-10} C{cx+200} {cy-10} {cx+200} {cy+30} {cx+230} {cy+40}"]
def head(cx, cy, r=150):
    return [f"M{cx-r*0.35:.0f} {cy+r*1.35:.0f} L{cx-r*0.3:.0f} {cy+r*0.9:.0f} C{cx-r*1.1:.0f} {cy+r*0.8:.0f} {cx-r*1.1:.0f} {cy-r:.0f} {cx} {cy-r:.0f} C{cx+r*1.1:.0f} {cy-r:.0f} {cx+r*1.1:.0f} {cy+r*0.7:.0f} {cx+r*0.3:.0f} {cy+r*0.9:.0f} L{cx+r*0.35:.0f} {cy+r*1.35:.0f}"]
def note(x, y, w=70, h=50, r=0):
    c, s = math.cos(math.radians(r)), math.sin(math.radians(r))
    pts = [(0, 0), (w, 0), (w, h), (0, h)]
    P = [(x + px * c - py * s, y + px * s + py * c) for px, py in pts]
    return "M" + " L".join(f"{a:.0f} {b:.0f}" for a, b in P) + " Z"
def paper(x, y, w=170, h=220):
    return [f"M{x} {y} L{x+w} {y} L{x+w} {y+h} L{x} {y+h} Z"]
def phone2(cx, cy):
    return [f"M{cx-44} {cy-80} L{cx+44} {cy-80} L{cx+44} {cy+80} L{cx-44} {cy+80} Z M{cx-12} {cy+64} L{cx+12} {cy+64} M{cx-28} {cy-50} L{cx+28} {cy-50} M{cx-28} {cy-25} L{cx+16} {cy-25}"]
def shoe(x, y):
    return f"M{x} {y} L{x} {y-46} L{x+40} {y-46} C{x+50} {y-20} {x+90} {y-22} {x+110} {y-10} L{x+110} {y} Z"
def crown(cx, cy, s=1.0):
    q = lambda v: round(v * s)
    return f"M{cx-q(50)} {cy+q(30)} L{cx-q(60)} {cy-q(30)} L{cx-q(25)} {cy} L{cx} {cy-q(40)} L{cx+q(25)} {cy} L{cx+q(60)} {cy-q(30)} L{cx+q(50)} {cy+q(30)} Z"
def king(cx, base):
    """sylwetka króla na tronie (ikonka, bez twarzy)"""
    return [f"M{cx-110} {base} L{cx-110} {base-330} L{cx+110} {base-330} L{cx+110} {base} M{cx-140} {base-150} L{cx+140} {base-150}",
            ell(cx, base - 270, 34, 34) + f" M{cx-30} {base-236} L{cx-70} {base-60} L{cx+70} {base-60} L{cx+30} {base-236} M{cx-40} {base-60} L{cx-40} {base} M{cx+40} {base-60} L{cx+40} {base}",
            crown(cx, base - 320, 0.6)]
def mirror(cx, cy):
    d = ell(cx, cy, 90, 120)
    for i in range(10):
        a = math.radians(i * 36); d += f" M{cx+110*math.cos(a):.0f} {cy+140*math.sin(a):.0f} a7 7 0 1 1 0.1 0"
    return [d]
def chair(x, y):
    return f"M{x} {y} L{x} {y-90} M{x} {y-40} L{x+60} {y-40} L{x+60} {y} M{x+60} {y-40} L{x+60} {y-40}"
def ladder(x, y, h=200):
    d = f"M{x} {y} L{x+30} {y-h} M{x+70} {y} L{x+100} {y-h} "
    for i in range(1, 5):
        f = i / 5; d += f"M{x+30*f:.0f} {y-h*f:.0f} L{x+70+30*f:.0f} {y-h*f:.0f} "
    return d
def heads_row(x0, x1, y, n):
    return " ".join(f"M{x0+(x1-x0)*i/(n-1)-22:.0f} {y} a22 22 0 1 1 44 0 M{x0+(x1-x0)*i/(n-1)-40:.0f} {y+48} C{x0+(x1-x0)*i/(n-1)-34:.0f} {y+20} {x0+(x1-x0)*i/(n-1)+34:.0f} {y+20} {x0+(x1-x0)*i/(n-1)+40:.0f} {y+48}" for i in range(n))
def cloud(x0, y0, x1, y1):
    w, h = x1 - x0, y1 - y0
    return (f"M{x0+w*0.1:.0f} {y1} C{x0-w*0.05:.0f} {y1} {x0-w*0.05:.0f} {y0+h*0.45:.0f} {x0+w*0.1:.0f} {y0+h*0.4:.0f} "
            f"C{x0+w*0.08:.0f} {y0-h*0.05:.0f} {x0+w*0.4:.0f} {y0-h*0.1:.0f} {x0+w*0.45:.0f} {y0+h*0.12:.0f} "
            f"C{x0+w*0.55:.0f} {y0-h*0.12:.0f} {x0+w*0.95:.0f} {y0-h*0.05:.0f} {x0+w*0.9:.0f} {y0+h*0.38:.0f} "
            f"C{x1+w*0.06:.0f} {y0+h*0.45:.0f} {x1+w*0.04:.0f} {y1:.0f} {x0+w*0.88:.0f} {y1} Z")
def eye(cx, cy):
    return ell(cx, cy, 34, 20) + f" M{cx-6} {cy} a6 6 0 1 1 12 0 a6 6 0 1 1 -12 0"
def spot(x_top, x_bot, w_top, w_bot, t0, out=None):
    st = (f"position:absolute;left:0;top:0;width:1920px;height:880px;visibility:hidden;"
          f"clip-path:polygon({x_top-w_top}px 0,{x_top+w_top}px 0,{x_bot+w_bot}px 880px,{x_bot-w_bot}px 880px);"
          f"background:linear-gradient(rgba(245,197,66,.20),rgba(245,197,66,.07))")
    return FADE("spot", t0, 0.6, st, out=out)

# ─────────── plansze ───────────
def b01():
    tp = A(1, "przypominasz"); tl = A(1, "ładowarka"); tk = A(1, "Jest w kuchni"); tw = A(1, "Wstajesz")
    items = [*icon(sofa(170, 820), 0.55, 0.45, x=400),
             T("wieczór. kanapa.", 170, 470, 0.9, size=56, cls="dim"),
             *icon(bulb(560, 380), tp - 0.1, 0.25, YL, 7, x=560),
             POP("ładowarka!", 150, 70, tl - 0.05, size=140, cls="y"),
             *icon(charger(760, 300), tl + 0.3, 0.3, x=760),
             *icon(door(980, 380), tk - 0.15, 0.3, x=1080),
             T("kuchnia", 1080, 300, tk + 0.3, size=58, cx=True),
             D("M440 600 C600 540 780 560 960 620 M920 590 L960 620 L915 645", tw - 0.05, 0.6, YL, 8, x=700)]
    return dict(items=items, poses=[[0, "hang"], [tp, "idea"], [tk, "pointL"], [tw + 0.2, "hips"]],
                moves=[[tw + 0.1, tw + 0.9, MX, 1380], [tw + 1.0, E(1) + 0.15, 1380, MX]],
                cam=[[0.2, 1.05, 760, 460, 3.0]], fadeIn=0.4, resid_static=False)

def b02():
    o2 = A(3, "Wracasz") - 0.1; tn = A(2, "I nic"); tpu = A(2, "Pustka"); tl = A(2, "Patrzysz"); to = A(3, "otwierasz"); tz = A(3, "Zamykasz")
    tq = A(3, "no tak")
    items = [T("kuchnia.", 150, 60, S(2) - 0.05, size=96, cv=True, out=o2),
             *icon(fridge(420, 560), A(2, "kuchni") - 0.1, 0.4, x=420, out=o2),
             T("…", 760, 300, tn - 0.05, 0.3, size=120, cv=True, out=tpu - 0.05),
             POP("PUSTKA.", 700, 260, tpu - 0.05, size=150, cls="r", out=o2),
             D(ell(380, 400, 18, 12) + " " + ell(460, 400, 18, 12), tl - 0.05, 0.35, YL, 6, x=420, out=o2),
             T("„podpowiesz?”", 710, 480, A(2, "jakby") - 0.05, size=60, cls="dim", out=to - 0.1),
             D("M305 300 L210 360 L210 820 L305 820", to - 0.05, 0.35, YL, 8, x=300, out=tz),
             D("M330 340 l60 30 M330 420 l70 0 M330 500 l60 -30", to + 0.2, 0.25, YL, 5, x=330, out=tz),
             T("otwórz… zamknij.", 710, 480, to + 0.2, size=60, out=o2),
             POP("klap.", 710, 600, tz - 0.05, size=96, cls="dim", thud=0.6, out=o2),
             *icon(sofa(170, 820, 420), o2 + 0.15, 0.35, x=380),
             T("no tak…", 150, 80, tq - 0.05, size=110, cv=True),
             POP("ładowarka.", 150, 220, A(3, "ładowarka") - 0.05, size=150, cls="y"),
             *icon(charger(860, 600), A(3, "ładowarka") + 0.3, 0.3, YL, x=860)]
    return dict(items=items, poses=[[S(2), "hips"], [tn, "shrug"], [tl, "think"], [to, "pointL"], [tz + 0.2, "hips"], [tq, "facepalm"]],
                shakes=[[tz + 0.05, 4]])

def b03():
    tz = A(4, "Prawie każdy"); tc = A(4, "chyba")
    crowd = []
    for r, y in enumerate([470, 610]):
        for c in range(7):
            x = 200 + c * 150 + (60 if r else 0)
            crowd.append(D(person(x, y, 1.0), tz + (r * 7 + c) * 0.06, 0.12, CH, 6, x=x, snd="draw" if (r * 7 + c) == 0 else None))
    items = [T("znasz to?", 150, 70, S(4) - 0.05, 0.5, size=140, cv=True),
             *crowd,
             *[D(check(170 + c * 300, 360, 1.1), A(4, "to zna") + c * 0.12, 0.15, YL, 7, x=200 + c * 300, snd=None) for c in range(4)],
             BUB("chyba coś mi się w głowie psuje…", 150, 740, tc - 0.05),
             POP("SKLEROZA?", 760, 120, A(4, "psuje") - 0.05, size=110, cls="r")]
    return dict(items=items, poses=[[S(4), "hips"], [A(4, "Znasz"), "wave"], [tz, "pointLlow"], [A(4, "myśli"), "think"], [A(4, "psuje"), "shrug"]])

def b04():
    t0 = S(5); tm = A(5, "żeby myśl"); tp = A(5, "przez próg")
    items = [T("dziś:", 150, 70, t0 - 0.05, size=60, cls="dim"),
             T("dlaczego zapominasz,", 150, 140, A(5, "dlaczego") - 0.05, 0.6, size=124, cv=True),
             T("po co wszedłeś do pokoju?", 150, 270, A(5, "po co") - 0.05, 0.7, size=112, cls="y", cv=True),
             D("M150 860 L1300 860", A(5, "I co zrobić") - 0.1, 0.35, CH, 7, x=700),
             *icon(door(700, 470, 190, 390, knob=False), A(5, "I co zrobić") + 0.1, 0.3, x=800),
             D(cloud(260, 560, 470, 700), tm - 0.1, 0.4, CH, 7, x=360),
             T("myśl", 310, 590, tm + 0.25, size=50, cls="y"),
             D("M400 540 C520 380 980 380 1100 560 M1060 540 L1100 560 L1104 515", tp - 0.1, 0.6, YL, 8, x=800),
             T("próg", 795, 880, tp + 0.1, size=44, cls="dim", cx=True)]
    return dict(items=items, poses=[[t0, "hips"], [A(5, "dlaczego"), "wave"], [tm, "pointLlow"], [tp + 0.4, "idea"]],
                cam=[[t0, 1.04, 700, 420, 2.5]])

def b05():
    tsk = A(6, "To nie skleroza"); tb = A(6, "brak skupienia"); tpo = A(6, "porządki"); tt = A(6, "Tylko trochę")
    items = [T("najpierw dobra wiadomość:", 150, 70, S(6) - 0.05, size=80, cv=True),
             T("skleroza", 150, 210, tsk + 0.2, size=96, cv=True),
             D("M140 280 L520 250", tb - 0.2, 0.25, RED, 9, x=330),
             T("brak skupienia", 640, 220, tb - 0.05, size=80, cv=True),
             D("M630 280 L1150 260", tb + 0.6, 0.25, RED, 9, x=890),
             POP("PORZĄDKI", 150, 380, tpo - 0.1, size=200, cls="y"),
             *icon(brain(1200, 470), tpo - 0.4, 0.3, x=1200),
             D("M1100 560 l-30 30 M1300 560 l30 30 M1200 380 l0 -36", tpo + 0.3, 0.2, YL, 6, x=1200, snd=None),
             *icon(clock(250, 720), tt - 0.2, 0.3, x=250),
             T("…tylko trochę za wcześnie.", 360, 690, tt - 0.05, size=66)]
    return dict(items=items, poses=[[S(6), "hips"], [S(6) + 0.2, "idea"], [tsk, "pointL"], [tpo, "wow"], [tt, "shrug"]],
                jumps=[tpo + 0.15])

def b06():
    tt = A(7, "teatr"); td = A(7, "Twój dzień"); ts = A(7, "osobna scena"); tr = A(7, "rekwizyty")
    tr1 = A(7, "to, co robisz"); tr2 = A(7, "o czym myślisz"); tr3 = A(7, "za minutę")
    st = stage(200, 1260, 160, 740)
    items = [D(st[0], tt - 0.1, 0.5, CH, 7, x=730),
             D(st[1], tt + 0.3, 0.7, CUR, 7, x=730),
             D(st[2], tt + 0.6, 0.9, CUR, 7, x=730),
             D(st[3], tt + 0.9, 0.9, CUR, 5, x=730, snd=None),
             T("twój dzień = przedstawienie", 400, 220, td - 0.05, size=56),
             T("każda chwila = scena", 400, 300, ts - 0.25, size=64, cls="y"),
             T("rekwizyty:", 400, 410, tr - 0.05, size=86, cv=True),
             *icon(charger(480, 640), tr1 - 0.05, 0.25, YL, 7, x=480),
             T("co robisz", 470, 795, tr1 + 0.2, size=40, cls="dim", cx=True),
             *icon(envelope(730, 660), tr2 - 0.05, 0.3, x=730),
             T("o czym myślisz", 730, 795, tr2 + 0.2, size=40, cls="dim", cx=True),
             *icon(teacup(990, 650), tr3 - 0.25, 0.25, x=990),
             T("co za minutę", 1000, 795, tr3 + 0.1, size=40, cls="dim", cx=True)]
    return dict(items=items, poses=[[S(7), "hips"], [tt, "wave"], [td, "pointL"], [tr, "pointLlow"], [tr3, "heart"]],
                cam=[[tt - 0.1, 1.06, 730, 470, 1.5]])

def b07():
    tk = A(8, "opada kurtyna"); te_ = A(8, "Ekipa"); tz = A(8, "za kulisy"); tn = A(8, "Nic nie ginie"); tl = A(8, "Leży")
    s0 = S(8)
    props = [*icon(charger(320, 660, 0.8), s0 + 0.1, 0.15, YL, 6, x=320, out=te_ + 0.6),
             *icon(envelope(520, 680, 110, 74), s0 + 0.3, 0.15, x=520, out=te_ + 0.8),
             *icon(teacup(720, 690), s0 + 0.45, 0.15, x=720, out=te_ + 1.0)]
    for p in props: p["ev"] = None
    items = [D("M150 760 L880 760 M150 150 L880 150", s0 - 0.05, 0.35, CH, 7, x=500),
             D("M930 150 L930 760", s0 + 0.15, 0.3, CH, 7, x=930),
             T("scena", 160, 790, s0 + 0.3, size=46, cls="dim"),
             *props,
             *[D(p, tk - 0.1, 0.9, CUR, 7, x=520, snd="draw" if i == 0 else None) for i, p in enumerate(curtain_lines(170, 860, 152, 758, 9))],
             D(arc(930, 600, 210, 200, 330), te_ + 0.2, 0.6, YL, 7, x=930),
             T("kulisy", 990, 170, tz - 0.05, size=72, cv=True),
             *icon(charger(1040, 650, 0.7), tz + 0.15, 0.15, YL, 6, x=1040),
             *icon(envelope(1180, 690, 100, 66), tz + 0.35, 0.15, x=1180),
             *icon(teacup(1110, 520), tz + 0.55, 0.15, x=1110),
             POP("nic nie ginie.", 150, 20, tn - 0.05, size=110, cls="y"),
             T("…tylko trudniej sięgnąć.", 160, 850, A(8, "trudniej") - 0.4, size=50)]
    return dict(items=items, poses=[[s0, "hips"], [tk, "pointL"], [te_, "give"], [tn, "wow"], [tl, "shrug"]])

def b08():
    td = A(9, "A drzwi"); tk = A(9, "właśnie kurtyna"); tn = A(9, "Nowy pokój"); tl = A(9, "A twoja ładowarka")
    items = [T("drzwi", 150, 60, td - 0.05, size=120, cv=True),
             *icon(door(560, 330, 240, 500, knob=False), td + 0.1, 0.35, x=680),
             T("= kurtyna", 470, 60, tk - 0.05, size=120, cls="y", cv=True),
             *[D(p, tk + 0.2, 0.7, CUR, 6, x=680, snd="draw" if i == 0 else None) for i, p in enumerate(curtain_lines(595, 765, 360, 828, 6))],
             T("pokój 1", 200, 330, tn - 0.3, size=56, cls="dim"),
             T("nowy pokój", 860, 330, tn - 0.05, size=56),
             T("nowa scena", 860, 410, A(9, "nowa scena") - 0.05, size=64, cls="y"),
             *icon(charger(300, 600), tl - 0.1, 0.25, x=300),
             D(ell(330, 640, 120, 120), tl + 0.5, 0.45, YL, 6, x=330),
             T("zostaje za kulisami", 160, 800, A(9, "za kulisami") - 0.05, size=46, cls="dim")]
    return dict(items=items, poses=[[S(9), "hips"], [td, "pointL"], [tn, "idea"], [tl, "pointLlow"], [A(9, "tej poprzedniej"), "shrug"]],
                cam=[[tk, 1.08, 640, 520, 0.6]])

def b09():
    tg = A(10, "granicą"); tc = A(10, "ciągły dzień"); tk = A(10, "na kawałki"); to = A(10, "ogarnąć"); td = A(10, "A drzwi")
    xs = [470, 790, 1110]
    items = [T("psychologowie mówią:", 150, 60, S(10) - 0.05, size=56, cls="dim"),
             POP("granica zdarzenia", 150, 120, tg - 0.05, size=130, cls="y"),
             T("ciągły dzień", 150, 330, tc - 0.05, size=62),
             D(filmstrip(150, 1300, 420, 580), tc + 0.1, 1.6, CH, 5, x=720),
             *[D(f"M{x} 395 L{x} 605", tk + i * 0.35, 0.2, RED, 8, x=x, snd=None) for i, x in enumerate(xs)],
             T("łatwiej ogarnąć kawałki", 560, 330, to - 0.4, size=50, cls="dim"),
             *icon(door(1060, 640, 100, 190, knob=False), td - 0.1, 0.25, YL, 6, x=1110),
             *icon(scissors(860, 730), td + 0.3, 0.25, x=860),
             T("drzwi = wyraźne cięcie", 150, 700, td - 0.05, size=76, cv=True),
             D("M1110 395 L1110 605", A(10, "wyraźne cięcie") - 0.05, 0.25, YL, 14, x=1110)]
    return dict(items=items, poses=[[S(10), "hips"], [tg, "wow"], [tc, "pointL"], [tk, "pointLlow"], [td, "idea"]],
                shakes=[[A(10, "wyraźne cięcie") + 0.2, 5]])

def b10():
    o = S(12) - 0.1; tr = A(11, "Gabriel"); ty = A(11, "W 2011"); t3 = A(11, "trzy eksperymenty")
    tb = A(12, "pięćdziesięcioma"); tp = A(12, "Brali przedmiot"); tc = A(12, "Czasem przez drzwi"); ts = A(12, "tę samą odległość")
    items = [T("sprawdzili to:", 150, 60, S(11) - 0.05, size=90, cv=True, out=o),
             T("Gabriel Radvansky i zespół", 150, 190, tr - 0.05, size=64, out=o),
             T("Uniwersytet Notre Dame, USA", 155, 275, A(11, "z Uniwersytetu") - 0.05, size=44, cls="dim", out=o),
             POP("2011", 150, 380, ty - 0.05, size=180, cls="y", out=o),
             *[BOX(600 + i * 230, 450, 180, 200, t3 + i * 0.25, 0.4, out=o,
                   inner=f'<div class="cv" style="position:absolute;inset:0;text-align:center;font-size:120px;line-height:190px">{i + 1}</div>') for i in range(3)],
             T("eksperymenty ze studentami", 600, 690, A(11, "studentami") - 0.3, size=48, cls="dim", out=o),
             *icon(magnifier(1180, 240), tr + 0.4, 0.3, x=1180, out=o),
             T("eksperyment 1: wirtualny budynek", 150, 60, S(12) + 0.05, size=66),
             D(plan(150, 190, 5, 3, 130, 110), A(12, "wirtualnym") - 0.1, 1.0, CH, 5, x=480),
             D(doorgaps(150, 190, 5, 3, 130, 110), A(12, "wirtualnym") + 0.9, 0.3, "#20252a", 9, x=480, snd=None),
             CNT(880, 230, 55, tb - 0.05, 1.0, size=150, pre="", suf=""),
             T("pokoi", 900, 390, tb + 0.6, size=60, cls="dim"),
             D(table(215, 285, 70) + " " + table(345, 285, 70), tp - 0.05, 0.3, CH, 5, x=280),
             D("M215 270 L345 270", tp + 0.5, 0.25, YL, 7, x=280, snd=None),
             D("M150 600 L560 600 L560 800 L150 800 Z M355 600 L355 670 M355 730 L355 800", tc - 0.05, 0.4, CH, 6, x=350),
             D("M200 700 L510 700 M480 680 L510 700 L480 720", tc + 0.4, 0.3, YL, 7, x=350),
             T("przez drzwi", 165, 812, tc + 0.4, size=42),
             D("M700 600 L1110 600 L1110 800 L700 800 Z", ts - 0.05, 0.4, CH, 6, x=900),
             D("M750 700 L1060 700 M1030 680 L1060 700 L1030 720", ts + 0.4, 0.3, YL, 7, x=900),
             T("jeden pokój, ta sama droga", 715, 812, A(12, "w obrębie") - 0.05, size=42)]
    return dict(items=items, poses=[[S(11), "hips"], [tr, "pointL"], [ty, "wow"], [S(12), "hips"], [tb, "pointLlow"], [tc, "pointL"], [ts, "think"]])

def b11():
    tm = A(13, "mylili się"); t2 = A(13, "dwa, trzy"); ts = A(13, "Mimo że droga")
    items = [BUB("co niesiesz?", 150, 70, A(13, "co niosą") - 0.1),
             BUB("co odłożyłeś?", 560, 70, A(13, "co przed chwilą") - 0.1),
             T("pomyłki", 160, 330, tm - 0.4, size=52, cls="dim"),
             D("M260 380 L260 800 L960 800", tm - 0.3, 0.4, CH, 7, x=600),
             BAR(330, 800, 200, 140, tm - 0.05, 0.5),
             BAR(650, 800, 200, 390, tm + 0.3, 0.7, yellow=True),
             T("bez drzwi", 430, 815, tm + 0.1, size=44, cx=True),
             T("przez drzwi", 750, 815, tm + 0.5, size=44, cls="y", cx=True),
             POP("×2–3", 980, 360, t2 - 0.05, size=160, cls="y"),
             T("w niektórych pomiarach", 985, 330, t2 + 0.3, size=34, cls="dim"),
             T("= ta sama droga", 980, 620, ts - 0.05, size=62),
             T("rysunek poglądowy", 1000, 900, tm + 0.6, size=30, cls="dim")]
    return dict(items=items, poses=[[S(13), "hips"], [A(13, "pytano"), "think"], [tm, "pointLlow"], [t2, "wow"], [ts, "shrug"]],
                jumps=[t2 + 0.1], cam=[[t2 - 0.2, 1.06, 820, 520, 0.6]])

def b12():
    o = S(15) - 0.1; tb = A(14, "Przedmioty"); td = A(14, "prawdziwe drzwi"); tp = A(14, "powtórzył")
    tw = A(15, "wracała"); tn = A(15, "nie poprawiała"); tl = A(15, "Liczyło się"); ta = A(15, "a nie to")
    items = [T("eksperyment 2: prawdziwe pokoje", 150, 60, S(14) - 0.05, size=66, out=o),
             *icon(boxlid(330, 400), tb - 0.05, 0.3, x=330, out=o),
             T("przedmiot w pudełku", 200, 500, tb + 0.4, size=44, cls="dim", out=o),
             *icon(door(640, 230, 190, 400), td - 0.2, 0.3, x=735, out=o),
             D("M430 380 C520 330 660 330 760 400", td + 0.3, 0.4, YL, 7, x=600, out=o),
             D(check(950, 380, 2.0), tp - 0.05, 0.3, YL, 10, x=980, out=o),
             T("efekt powtórzony", 950, 460, tp + 0.2, size=56, cls="y", out=o),
             T("eksperyment 3: powrót", 150, 60, S(15) + 0.05, size=66),
             BOX(150, 220, 330, 240, S(15) + 0.3, 0.4, inner='<div class="cv" style="position:absolute;left:24px;top:14px;font-size:60px">pokój 1</div>'),
             BOX(600, 220, 330, 240, S(15) + 0.6, 0.4, inner='<div class="cv" style="position:absolute;left:24px;top:14px;font-size:60px">pokój 2</div>'),
             D("M400 380 C460 360 600 360 680 380 M650 362 L680 380 L650 400", A(15, "wracała") - 0.4, 0.4, CH, 7, x=540),
             D("M760 430 C700 520 420 520 330 440 M362 440 L330 440 L340 470", tw + 0.3, 0.6, YL, 8, x=540),
             T("wraca tam, gdzie zaczął", 160, 520, A(15, "wszystko się") - 0.05, size=48, cls="dim"),
             T("lepiej?", 1000, 270, A(15, "I co") - 0.05, size=96, cv=True),
             D("M990 350 L1260 320", tn - 0.05, 0.25, RED, 9, x=1120),
             T("liczy się, przez ile nowych drzwi przeszedłeś,", 150, 650, tl - 0.05, size=56),
             T("nie to, gdzie stoisz.", 150, 740, ta - 0.05, size=86, cls="y", cv=True)]
    return dict(items=items, poses=[[S(14), "hips"], [tb, "pointL"], [tp, "wow"], [S(15), "hips"], [tw, "pointL"], [tn, "shrug"], [tl, "idea"]])

def b13():
    o = S(17) - 0.1; t21 = A(16, "2021"); tg = A(16, "goglach"); te_ = A(16, "Efekt pojawił"); tl = A(16, "liczyli")
    tz = A(17, "zapchana"); tk = A(17, "kiedy nie jest")
    notes = [note(270 + (i % 3) * 82, 470 + (i // 3) * 64, 70, 48, random.uniform(-14, 14)) for i in range(9)]
    items = [T("dla uczciwości:", 150, 60, S(16) - 0.05, size=96, cls="y", cv=True),
             POP("2021", 150, 180, t21 - 0.05, size=150),
             T("inny zespół, inne laboratorium", 520, 210, t21 + 0.5, size=46, cls="dim", out=o),
             *icon(goggles(900, 380), tg - 0.1, 0.35, x=900, out=o),
             T("głowa wolna:", 150, 560, te_ - 0.05, size=62, out=o),
             T("brak efektu", 560, 560, te_ + 0.5, size=62, cls="dim", out=o),
             T("głowa zajęta:", 150, 660, A(16, "mieli w głowie") - 0.05, size=62, out=o),
             T("efekt drzwi!", 560, 660, A(16, "coś jeszcze") - 0.05, size=62, cls="y", out=o),
             BUB("100… 97… 94…", 960, 650, tl - 0.05, out=o),
             *icon(head(420, 560, 170), S(17) + 0.05, 0.4, x=420),
             *[D(n, tz - 0.2 + i * 0.07, 0.1, CH, 5, x=420, snd=None) for i, n in enumerate(notes)],
             D(note(560, 820, 70, 48, 25), tz + 0.6, 0.15, YL, 6, x=560, snd=None),
             T("zapchana głowa", 760, 420, tz - 0.05, size=84, cv=True),
             T("= drzwi szkodzą najbardziej", 760, 530, A(17, "szkodzą") + 0.2, size=48, cls="dim"),
             POP("kiedy nie jest?", 760, 650, tk - 0.05, size=100, cls="y")]
    return dict(items=items, poses=[[S(16), "hips"], [t21, "pointL"], [te_, "think"], [tl, "pointLlow"], [S(17), "hips"], [tz, "facepalm"], [tk, "shrug"]])

def b14():
    tk = A(18, "kurtyny"); ta = A(18, "Ale możesz"); t3 = A(18, "trzy sposoby")
    names = ["na głos", "jedna rzecz", "wróć głową"]
    items = [T("kurtyny nie zatrzymasz.", 150, 60, tk - 0.05, size=96, cv=True),
             T("ale rekwizyt możesz przenieść na nową scenę.", 150, 200, ta - 0.05, size=56, cls="y"),
             *[D(f"M{150+i*400} 460 L{500+i*400} 460 L{500+i*400} 760 L{150+i*400} 760 Z M{150+i*400} 520 L{500+i*400} 520", ta + 0.4 + i * 0.2, 0.35, CH, 6, x=320 + i * 400) for i in range(3)],
             *[POP(["I", "II", "III"][i], 290 + i * 400 - (i * 15), 540, t3 - 0.1 + i * 0.25, size=120, cls="y") for i in range(3)],
             *[T(names[i], 325 + i * 400, 690, t3 + 0.25 + i * 0.2, size=40, cx=True) for i in range(3)],
             *icon(charger(1220, 360, 0.7), ta + 0.3, 0.2, YL, 6, x=1220)]
    return dict(items=items, poses=[[S(18), "hips"], [tk, "shrug"], [ta, "idea"], [t3, "pointLlow"]])

def b15():
    oA = S(20) - 0.1; oB = S(21) - 0.1
    tz = A(19, "zanim"); tg = A(19, "na głos"); tl = A(19, "Ładowarka")
    tw = A(20, "Waterloo"); tp = A(20, "efektem produkcji"); t10 = A(20, "2010"); tgl = A(20, "na głos"); tc = A(20, "po cichu")
    tn = A(21, "naklejką"); te_ = A(21, "Ekipa"); tzd = A(21, "Zadanie na dziś"); t3 = A(21, "trzech wyjściach")
    words = ["klucze", "mleko", "ładowarka"]
    items = [T("sposób 1:", 150, 50, S(19) - 0.05, size=72, cls="dim", cv=True),
             T("powiedz to na głos", 430, 50, tg - 0.05, size=96, cls="y", cv=True),
             # A
             T("zanim przejdziesz przez próg…", 150, 210, tz - 0.05, size=56, out=oA),
             *icon(door(940, 330, 210, 470), tz + 0.4, 0.3, x=1040, out=oA),
             D("M150 800 L1300 800", tz + 0.2, 0.3, CH, 6, x=700, out=oA),
             BUB("ładowarka!", 420, 380, tl - 0.1, out=oA),
             D("M640 480 C720 540 820 560 920 560", tl + 0.3, 0.3, YL, 6, x=780, out=oA),
             T("krótko. jedno słowo.", 160, 620, A(19, "Krótko") - 0.05, size=64, cls="dim", out=oA),
             # B
             T("Uniwersytet Waterloo, Kanada", 150, 200, tw - 0.05, size=50, cls="dim", out=oB),
             POP("efekt produkcji", 150, 270, tp - 0.05, size=130, cls="y", out=oB),
             POP("2010", 1050, 230, t10 - 0.05, size=100, out=oB),
             T("na głos", 200, 450, tgl - 0.05, size=60, cls="y", out=oB),
             *[T(w, 210, 540 + i * 80, tgl + 0.3 + i * 0.25, size=56, out=oB) for i, w in enumerate(words)],
             T("po cichu", 700, 450, tc - 0.6, size=60, cls="dim", out=oB),
             *[slow(T(w, 710, 540 + i * 80, tc - 0.3 + i * 0.1, size=56, cls="dim", out=tc + 0.6), 1.8) for i, w in enumerate(words)],
             T("pamiętane lepiej", 210, 790, A(20, "pamiętali") - 0.05, size=46, cls="y", out=oB),
             # C
             *icon(charger(330, 400), S(21) + 0.1, 0.25, x=330),
             D(star(380, 300, 40, 17), tn - 0.1, 0.3, YL, 7, x=380),
             T("rekwizyt z naklejką", 160, 560, tn + 0.1, size=56, cls="y"),
             *[D(p, te_ - 0.2, 0.5, CUR, 6, x=700, snd=None) for p in curtain_lines(620, 780, 230, 540, 5)],
             T("ekipa go nie przeoczy", 840, 360, te_ - 0.05, size=52),
             T("zadanie na dziś:", 150, 660, tzd - 0.05, size=62, cls="y", cv=True),
             T("3 wyjścia z pokoju → 1 słowo półgłosem", 150, 750, t3 - 0.05, size=46),
             *[D(door(1060 + i * 100, 650, 76, 150, knob=False)[0], t3 + 0.4 + i * 0.25, 0.2, CH, 5, x=1100 + i * 100, snd=None) for i in range(3)],
             *[D(check(1075 + i * 100, 740, 1.0), A(21, "po co idziesz") + i * 0.2, 0.15, YL, 6, x=1100 + i * 100, snd=None) for i in range(3)]]
    return dict(items=items, poses=[[S(19), "hips"], [tz, "pointL"], [tl, "wave"], [S(20), "hips"], [tp, "wow"], [tgl, "pointLlow"], [tc, "shrug"],
                                    [S(21), "hips"], [tn, "pointL"], [tzd, "idea"]],
                jumps=[tl + 0.1])

def slow(item, od):
    item["s"] = item["s"].replace('data-od="0.4"', f'data-od="{od}"'); return item

def b16():
    o = S(23) - 0.1; tl = A(22, "Nie z ładowarką"); tm = A(22, "mailem"); tz = A(22, "listą zakupów"); tn = A(22, "naraz")
    tb = A(23, "Drzwi mieszały"); tzp = A(23, "zapisz resztę"); tt = A(23, "w telefonie"); tj = A(23, "z jedną")
    items = [T("sposób 2:", 150, 50, S(22) - 0.05, size=72, cls="dim", cv=True),
             T("jedna rzecz w głowie", 430, 50, A(22, "z jedną rzeczą") - 0.05, size=96, cls="y", cv=True),
             *icon(door(1060, 330, 200, 480), S(22) + 0.4, 0.3, x=1160),
             D("M150 810 L1300 810", S(22) + 0.2, 0.3, CH, 6, x=700, snd=None),
             *icon(charger(330, 420), tl + 0.1, 0.2, x=330, out=o),
             *icon(envelope(560, 330), tm - 0.05, 0.2, x=560, out=o),
             *icon(paper(740, 300, 120, 160), tz - 0.05, 0.25, x=800, out=o),
             D("M600 420 C610 500 620 560 630 610", tn + 0.1, 0.4, RED, 5, x=630, out=o),
             D("M800 470 C810 530 820 580 830 620", tn + 0.2, 0.4, RED, 5, x=830, out=o),
             T("nie: wszystko naraz", 150, 680, tl - 0.05, size=80, cv=True, out=o),
             T("badanie z 2021:", 150, 190, A(23, "Pamiętasz") - 0.05, size=52, cls="dim"),
             T("głowa zajęta → drzwi mieszają", 150, 260, tb - 0.05, size=62),
             *icon(paper(170, 420, 170, 220), tzp - 0.1, 0.25, x=250),
             T("mail", 200, 450, tzp + 0.3, size=40, cls="dim"), T("zakupy", 200, 520, tzp + 0.5, size=40, cls="dim"),
             *icon(phone2(470, 530), tt - 0.1, 0.25, x=470),
             *icon(charger(800, 520), tj - 0.3, 0.25, YL, 7, x=800),
             POP("JEDNA.", 640, 690, tj - 0.05, size=130, cls="y")]
    return dict(items=items, poses=[[S(22), "hips"], [A(22, "z jedną rzeczą"), "pointL"], [tn, "facepalm"], [S(23), "hips"], [tb, "think"], [tzp, "pointLlow"], [tj, "wow"]],
                shakes=[[tn + 0.3, 4]])

def b17():
    oA = S(25) - 0.1; oB = S(26) - 0.1
    tk = A(24, "w kuchni"); tnz = A(24, "Nie zawracaj"); tw = A(24, "Wróć głową")
    t79 = A(25, "1979"); ti = A(25, "w innym pokoju"); twy = A(25, "wyobrazili"); tts = A(25, "tyle samo")
    tl = A(26, "Liczy się"); tzd = A(26, "Zadanie"); t3 = A(26, "trzy sekundy"); tq1 = A(26, "Gdzie"); tq2 = A(26, "Co robiłeś"); tq3 = A(26, "O czym")
    tr = A(26, "rekwizyt wraca")
    items = [T("sposób 3:", 150, 50, S(24) - 0.05, size=72, cls="dim", cv=True),
             T("wróć głową, nie nogami", 430, 50, tw - 0.05, size=96, cls="y", cv=True),
             # A
             *icon(fridge(280, 560, 170, 400), tk - 0.1, 0.3, x=280, out=oA),
             BUB("…po co?", 420, 300, A(24, "nie wiesz po co") - 0.05, out=oA),
             D(shoe(560, 720) + " " + shoe(700, 730), tnz - 0.05, 0.35, CH, 6, x=640, out=oA),
             D(cross(600, 600, 4.0), tnz + 0.4, 0.3, RED, 9, x=660, out=oA),
             *icon(head(1060, 470, 110), tw - 0.3, 0.3, x=1060, out=oA),
             D(arc(1060, 450, 70, -20, 230), tw + 0.2, 0.4, YL, 7, x=1060, out=oA),
             # B
             POP("1979", 150, 170, t79 - 0.05, size=130, cls="y", out=oB),
             T("psycholog Steven Smith", 470, 200, A(25, "Steven") - 0.05, size=60, out=oB),
             BOX(150, 380, 380, 280, A(25, "przypominają") - 0.2, 0.4, out=oB,
                 inner='<div style="position:absolute;left:20px;top:10px;font-size:44px">pokój nauki</div>'),
             D(table(340, 560, 160), A(25, "przypominają") + 0.2, 0.3, CH, 6, x=340, out=oB),
             BOX(720, 380, 380, 280, ti - 0.05, 0.4, out=oB, inner='<div style="position:absolute;left:20px;top:10px;font-size:44px">inny pokój</div>'),
             D(person(820, 590, 1.1), ti + 0.4, 0.3, CH, 6, x=820, out=oB),
             D(cloud(880, 440, 1060, 560) + " M870 520 a8 8 0 1 1 0.1 0", twy - 0.1, 0.4, YL, 6, x=960, out=oB),
             D("M920 520 L1020 520 L1020 470 L920 470 Z", twy + 0.4, 0.2, YL, 4, x=960, snd=None, out=oB),
             POP("=", 585, 460, tts - 0.05, size=120, cls="y", out=oB),
             T("tyle samo słów, co na miejscu", 150, 720, tts + 0.1, size=60, cls="y", out=oB),
             # C
             T("liczy się scena, nie miejsce.", 150, 180, tl - 0.05, size=84, cv=True),
             T("zadanie:", 150, 320, tzd - 0.05, size=60, cls="y", cv=True),
             CNT(960, 280, 3, t3 - 0.05, 0.6, size=150, pre="", suf=" s"),
             *icon(clock(1280, 360, 50), t3 + 0.3, 0.2, x=1240),
             T("gdzie siedziałeś?", 200, 410, tq1 - 0.05, size=58),
             T("co robiłeś?", 200, 490, tq2 - 0.05, size=58),
             T("o czym pomyślałeś przed wstaniem?", 200, 570, tq3 - 0.05, size=58),
             *[D(p, tq3 + 1.2, 0.6, CUR, 6, x=400, snd=None, out=tr - 0.05) for p in curtain_lines(200, 600, 680, 860, 6)],
             *icon(charger(760, 750), tr - 0.05, 0.25, YL, 7, x=760),
             T("wraca sam.", 920, 720, tr + 0.3, size=80, cls="y", cv=True)]
    return dict(items=items, poses=[[S(24), "hips"], [tk, "think"], [tnz, "pointLlow"], [tw, "idea"], [S(25), "hips"], [t79, "pointL"], [tts, "wow"],
                                    [S(26), "hips"], [tl, "heart"], [tq1, "think"], [tr, "wow"]])

def b18():
    t27 = S(27); tr = A(27, "Ma jedną"); tl = A(27, "list"); tk = A(27, "królowi")
    t1 = A(28, "Pierwszy akt"); t2 = A(28, "drugi akt"); tg = A(28, "Kurtyna w górę"); td = A(28, "kurtyna w dół")
    tb = A(28, "biega"); tc = A(28, "krzesła"); tde = A(28, "dekoracjach")
    o = S(28) - 0.1
    items = [FADE("vig", t27 - 0.2, 0.8),
             T("krótka historia", 150, 50, t27 + 0.05, size=84, cv=True, out=tr - 0.2),
             T("rola: akt III → list dla króla", 150, 50, tr - 0.05, size=64, out=o),
             *icon(mirror(380, 450), tr + 0.4, 0.4, x=380, out=o),
             T("garderoba", 300, 640, tr + 0.8, size=46, cls="dim", out=o),
             *icon(envelope(760, 470, 160, 106), tl - 0.1, 0.3, YL, 7, x=760, out=o),
             D(crown(1080, 470, 1.2), tk - 0.1, 0.35, YL, 7, x=1080, out=o),
             T("akt I", 150, 60, t1 - 0.05, size=96, cv=True),
             T("akt II", 420, 60, t2 - 0.05, size=96, cv=True),
             D("M150 760 L1300 760", t1 + 0.2, 0.3, CH, 6, x=700, snd=None),
             *[slow(D(p, tg - 0.1, 0.4, CUR, 6, x=700, snd=None, out=tg + 0.5), 0.3) for p in curtain_lines(160, 1290, 200, 758, 10)],
             *[D(p, td - 0.05, 0.6, CUR, 6, x=700, snd="draw" if i == 0 else None, out=tb - 0.1) for i, p in enumerate(curtain_lines(160, 1290, 200, 758, 10))],
             T("za kulisami:", 150, 200, tb - 0.05, size=60, cls="dim"),
             D(chair(300, 750) + " " + chair(420, 750), tc - 0.05, 0.4, CH, 6, x=360),
             D(ladder(700, 755, 260), tde - 0.1, 0.4, CH, 6, x=750),
             T("biega, przestawia, pomaga", 150, 280, tc + 0.3, size=52)]
    return dict(items=items, poses=[[t27, "hips"], [tr, "pointL"], [tk, "heart"], [S(28), "hips"], [t1, "pointLlow"], [td, "shrug"], [tc, "give"]],
                moves=[[tb, tb + 0.9, MX, 1100], [tb + 1.0, tb + 1.8, 1100, 1350], [tb + 1.9, tde + 0.8, 1350, MX]])

def b19():
    t29 = S(29); tw = A(29, "Wchodzi"); tn = A(29, "nie pamięta"); tk = A(29, "List ma"); tp = A(29, "w głowie pustka"); ts = A(29, "Cała sala")
    t30 = S(30); tg = A(30, "Garderoba"); tl = A(30, "Lustro"); tko = A(30, "kopertę"); ta = A(30, "trzeci akt")
    tki = A(30, "Sięga"); tpo = A(30, "Podaje"); tb = A(30, "brawo")
    o = t30 - 0.1
    MXS = 1110
    items = [FADE("vig", t29 - 0.2, 0.8),
             T("akt III", 150, 40, t29 - 0.05, size=96, cls="y", cv=True),
             *icon(king(290, 830), t29 + 0.2, 0.35, x=290),
             T("król", 290, 850, t29 + 1.2, size=40, cls="dim", cx=True),
             D("M150 860 L1300 860", t29 + 0.1, 0.3, CH, 6, x=700, snd=None),
             spot(MXS, MXS, 50, 230, tw + 0.6, out=tb),
             BUB("…?", 940, 140, tn - 0.05, out=o),
             T("list: w kieszeni", 470, 230, tk - 0.05, size=50, out=o),
             T("w głowie: pustka", 470, 300, tp - 0.05, size=50, cls="r", out=o),
             D(heads_row(480, 820, 795, 5), ts - 0.1, 0.4, CH, 5, x=650, out=o),
             T("cała sala czeka…", 470, 380, ts + 0.1, size=50, cls="dim", out=o),
             D(cloud(460, 130, 930, 560), t30 + 0.2, 0.6, YL, 6, x=680),
             T("garderoba", 540, 175, tg - 0.05, size=48),
             *icon(mirror(610, 390), tl - 0.1, 0.3, x=620),
             *icon(envelope(810, 330, 110, 74), tko - 0.1, 0.25, YL, 6, x=780),
             T("„trzeci akt”", 735, 420, ta - 0.05, size=50, cls="y"),
             D("M990 600 C820 660 640 640 470 600 M500 580 L470 600 L502 622", tpo - 0.05, 0.5, YL, 8, x=700),
             *icon(envelope(440, 600, 90, 60), tpo + 0.3, 0.2, YL, 6, x=520),
             POP("klap klap!", 560, 640, tb - 0.05, size=90, cls="y"),
             D(heads_row(480, 820, 795, 5), tb + 0.1, 0.4, CH, 5, x=650, snd=None)]
    return dict(items=items, poses=[[t29, "hips"], [tw + 1.3, "hang"], [tn, "shrug"], [tk, "pointDown"], [ts, "hang"], [t30, "think"], [tki, "pointDown"],
                                    [tpo, "give"], [tb, "wow"]],
                moves=[[tw, tw + 1.3, MX, MXS], [max(tpo + 0.9, E(30) - 1.3), E(30) - 0.05, MXS, MX]])

def b20():
    tl = A(31, "Ukryta lekcja"); tn = A(31, "nic nie"); tm = A(31, "Ta myśl"); tc = A(31, "Czasem"); tw = A(31, "wrócić do sceny")
    items = [T("ukryta lekcja:", 150, 60, tl - 0.05, size=84, cls="y", cv=True),
             T("nic nie zgubiłeś.", 150, 170, tn - 0.05, 0.6, size=104, cv=True),
             T("ta myśl czeka za kurtyną.", 150, 300, tm - 0.05, 0.8, size=92, cv=True),
             *[D(p, tm + 0.6, 0.5, CUR, 5, x=1240, snd=None) for p in curtain_lines(1150, 1330, 120, 300, 5)],
             T("czasem wystarczy na chwilę", 150, 460, tc - 0.05, 0.8, size=84, cls="y", cv=True),
             T("wrócić do sceny,", 150, 570, tw - 0.05, 0.6, size=104, cls="y", cv=True),
             T("na której się pojawiła.", 150, 690, A(31, "na której") - 0.05, 0.7, size=104, cls="y", cv=True)]
    return dict(items=items, poses=[[S(31), "hips"], [tn, "heart"], [tm, "think"], [tw, "idea"]], cam=[[S(31), 1.04, 760, 460, 5.0]])

def b21():
    tz = A(32, "To tylko zmiana"); tnx = A(32, "A w następnym"); tp = A(32, "patrzą")
    eyes = [(1000, 600), (1150, 560), (1280, 640), (1060, 720), (1220, 760), (930, 790)]
    items = [*icon(fridge(330, 440, 180, 420), S(32) - 0.05, 0.3, x=330),
             BUB("…", 520, 220, A(32, "z pustką") - 0.05),
             *[D(p, tz - 0.1, 0.7, CUR, 6, x=330, snd="draw" if i == 0 else None) for i, p in enumerate(curtain_lines(180, 480, 180, 660, 7))],
             T("to tylko zmiana sceny.", 600, 360, tz - 0.05, 0.7, size=84, cls="y", cv=True),
             T("w następnym odcinku:", 150, 700, tnx - 0.05, size=48, cls="dim"),
             T("dlaczego wydaje ci się,", 150, 760, A(32, "dlaczego wydaje") - 0.05, size=56, cls="y"),
             T("że wszyscy na ciebie patrzą?", 150, 830, A(32, "że wszyscy") - 0.05, size=56, cls="y"),
             *[D(eye(x, y), tp - 0.4 + i * 0.1, 0.15, CH, 5, x=x, snd=None) for i, (x, y) in enumerate(eyes)]]
    return dict(items=items, poses=[[S(32), "hips"], [A(32, "nie martw"), "heart"], [tnx, "pointLlow"], [tp, "shrug"]])

BUILD = [("b01", 1, b01), ("b02", 3, b02), ("b03", 4, b03), ("b04", 5, b04), ("b05", 6, b05), ("b06", 7, b06), ("b07", 8, b07),
         ("b08", 9, b08), ("b09", 10, b09), ("b10", 12, b10), ("b11", 13, b11), ("b12", 15, b12), ("b13", 17, b13), ("b14", 18, b14),
         ("b15", 21, b15), ("b16", 23, b16), ("b17", 26, b17), ("b18", 28, b18), ("b19", 30, b19), ("b20", 31, b20), ("b21", 32, b21)]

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
    cl = curtain_lines(1070, 1350, 120, 700, 6)
    out = Board("outro", start, start + 8.0,
                [T("ukryta lekcja", 150, 140, start + 0.3, size=130, cls="y", cv=True), T("do zobaczenia w następnym odcinku.", 155, 300, start + 1.0, size=56, cls="dim"),
                 D(valance(1050, 1370, 120, 4), start + 1.4, 0.5, CUR, 6, x=1200),
                 *[D(p, start + 1.8, 0.9, CUR, 5, x=980, snd=None) for p in cl]],
                poses=[[start, "hips"], [start + 0.6, "wave"], [start + 4.5, "hips"]], fadeOut=1.2)
    boards.append(out)
    return boards

if __name__ == "__main__":
    for b in build():
        print(f"{b.name:6s} {b.start:7.2f} → {b.end:7.2f} ({b.end - b.start:5.2f}s) erase {b.erase}")
