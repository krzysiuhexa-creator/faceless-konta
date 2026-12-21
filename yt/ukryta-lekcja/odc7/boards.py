"""Plansze odcinka 7 („dlaczego nie umiesz posiedzieć 10 minut bez telefonu”) – metafora: umysł jak szczeniak.
Szczeniak jest stworzony do węszenia i zaczepiania świata; zamknięty w pustym pokoju skomli, a telefon to ktoś,
kto rzuca mu piłkę co 3 sekundy, więc szczeniak nigdy nie uczy się bawić sam. Czasy przypięte do słów lektora.
Wszystkie rysunki narysowane od nowa pod ten odcinek; badacze tylko jako ikonki z podpisem (bez podobizn)."""
import json, random, re, math
from engine import *

TL = json.load(open("/home/claude/faceless/yt/odc7/timeline.json"))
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

random.seed(77)

# ─────────── rysunki kredą tylko pod ten odcinek ───────────
def rect(x, y, w, h):
    return f"M{x} {y} L{x+w} {y} L{x+w} {y+h} L{x} {y+h} Z"
def person(cx, cy, s=1.0):
    """sylwetka-ikonka badacza: głowa + tułów (bez podobizny)"""
    q = lambda v: round(v * s)
    return (ell(cx, cy - q(70), q(30), q(30)) + f" M{cx-q(60)} {cy+q(60)} C{cx-q(60)} {cy-q(10)} {cx-q(40)} {cy-q(30)} {cx} {cy-q(30)} "
            f"C{cx+q(40)} {cy-q(30)} {cx+q(60)} {cy-q(10)} {cx+q(60)} {cy+q(60)}")
def stick(cx, cy, s=1.0):
    q = lambda v: round(v * s)
    return (f"M{cx-q(18)} {cy-q(60)} a{q(18)} {q(18)} 0 1 1 {q(36)} 0 a{q(18)} {q(18)} 0 1 1 {-q(36)} 0 M{cx} {cy-q(42)} L{cx} {cy+q(10)} "
            f"M{cx-q(28)} {cy-q(20)} L{cx+q(28)} {cy-q(20)} M{cx} {cy+q(10)} L{cx-q(18)} {cy+q(46)} M{cx} {cy+q(10)} L{cx+q(18)} {cy+q(46)}")
def phone(x, y, w=110, h=200):
    r = 18
    return (f"M{x+r} {y} L{x+w-r} {y} Q{x+w} {y} {x+w} {y+r} L{x+w} {y+h-r} Q{x+w} {y+h} {x+w-r} {y+h} L{x+r} {y+h} Q{x} {y+h} {x} {y+h-r} "
            f"L{x} {y+r} Q{x} {y} {x+r} {y} Z M{x+w/2-20:.0f} {y+h-16} L{x+w/2+20:.0f} {y+h-16}")
def puppy(cx, cy, s=1.0):
    """szczeniak kredą z boku: ciało z łapkami, głowa z klapniętym uchem i noskiem, ogon"""
    q = lambda v: round(v * s)
    body = (f"M{cx-q(90)} {cy} C{cx-q(100)} {cy-q(60)} {cx+q(30)} {cy-q(70)} {cx+q(70)} {cy-q(40)} "
            f"C{cx+q(90)} {cy-q(20)} {cx+q(80)} {cy+q(20)} {cx+q(60)} {cy+q(24)} L{cx-q(70)} {cy+q(24)} C{cx-q(90)} {cy+q(20)} {cx-q(95)} {cy+q(10)} {cx-q(90)} {cy} "
            f"M{cx-q(60)} {cy+q(20)} L{cx-q(62)} {cy+q(70)} M{cx-q(30)} {cy+q(22)} L{cx-q(28)} {cy+q(70)} "
            f"M{cx+q(30)} {cy+q(22)} L{cx+q(32)} {cy+q(70)} M{cx+q(58)} {cy+q(20)} L{cx+q(62)} {cy+q(70)}")
    head = (ell(cx + q(96), cy - q(70), q(46), q(40)) + f" M{cx+q(136)} {cy-q(62)} C{cx+q(170)} {cy-q(60)} {cx+q(172)} {cy-q(40)} {cx+q(140)} {cy-q(38)} "
            f"M{cx+q(70)} {cy-q(104)} C{cx+q(40)} {cy-q(110)} {cx+q(36)} {cy-q(60)} {cx+q(60)} {cy-q(50)} "
            f"M{cx+q(104)} {cy-q(80)} a5 5 0 1 1 0.1 0 M{cx+q(164)} {cy-q(52)} a6 6 0 1 1 0.1 0")
    tail = f"M{cx-q(88)} {cy-q(20)} C{cx-q(120)} {cy-q(40)} {cx-q(120)} {cy-q(80)} {cx-q(100)} {cy-q(96)}"
    return [body, head, tail]
def wag(cx, cy, s=1.0):
    q = lambda v: round(v * s)
    return f"M{cx-q(140)} {cy-q(90)} q-14 -6 -24 4 M{cx-q(146)} {cy-q(60)} q-16 0 -24 12 M{cx-q(130)} {cy-q(118)} q-10 -10 -22 -6"
def ball(cx, cy, r=28):
    return ell(cx, cy, r, r) + f" M{cx-r} {cy} C{cx-r/2:.0f} {cy-r/2:.0f} {cx+r/2:.0f} {cy+r/2:.0f} {cx+r} {cy}"
def seats(x, y, n=4, w=130):
    d = ""
    for i in range(n):
        xx = x + i * w
        d += f"M{xx} {y} L{xx+w-20} {y} M{xx+6} {y} L{xx+6} {y-110} L{xx+w-26} {y-110} L{xx+w-26} {y} M{xx+20} {y} L{xx+20} {y+70} M{xx+w-40} {y} L{xx+w-40} {y+70} "
    return d
def display(x, y, w=260, h=150):
    return rect(x, y, w, h) + " " + rect(x + 16, y + 16, w - 32, h - 32) + f" M{x+w/2:.0f} {y} L{x+w/2:.0f} {y-60}"
def elevator(x, y, w=420, h=520):
    m = x + w / 2
    return [rect(x, y, w, h) + f" M{m:.0f} {y} L{m:.0f} {y+h}",
            rect(x + w / 2 - 80, y - 90, 160, 64) + f" M{x+w+30} {y+200} a16 16 0 1 1 0.1 0 M{x+w+30} {y+260} a16 16 0 1 1 0.1 0"]
def lock(cx, cy):
    """otwarta kłódka"""
    return rect(cx - 40, cy - 10, 80, 64) + f" M{cx-26} {cy-10} L{cx-26} {cy-40} C{cx-26} {cy-80} {cx+26} {cy-80} {cx+26} {cy-56}"
def table(x, y, w=520):
    return f"M{x} {y} L{x+w} {y} M{x+20} {y} L{x+40} {y+160} M{x+w-20} {y} L{x+w-40} {y+160}"
def chair(x, y, s=1.0):
    q = lambda v: round(v * s)
    return f"M{x} {y} L{x} {y-q(220)} M{x} {y-q(100)} L{x+q(130)} {y-q(100)} L{x+q(130)} {y} M{x+q(14)} {y-q(100)} L{x+q(14)} {y}"
def clock(cx, cy, r=60):
    return [ell(cx, cy, r, r), f"M{cx} {cy} L{cx} {cy-r*0.7:.0f} M{cx} {cy} L{cx+r*0.5:.0f} {cy}"]
def ages(x, y):
    """trzy ikonki ludzi w różnym wieku: z czapką z daszkiem, zwykła, z laską"""
    a = stick(x, y, 1.1) + f" M{x-20} {y-72} C{x-20} {y-92} {x+20} {y-92} {x+20} {y-72} L{x+44} {y-70}"
    b = stick(x + 420, y, 1.2)
    c = stick(x + 840, y + 6, 1.1) + f" M{x+862} {y-16} L{x+880} {y+54} M{x+870} {y-22} C{x+878} {y-30} {x+890} {y-26} {x+888} {y-16}"
    return [a, b, c]
def room_top(x, y, w=560, h=420):
    return rect(x, y, w, h) + f" M{x+w} {y+140} L{x+w} {y+260} M{x+w} {y+140} A120 120 0 0 1 {x+w-120} {y+260}"
def paws(pts):
    return " ".join(f"M{x-6} {y} a6 6 0 1 1 0.1 0 M{x-12} {y-14} a3 3 0 1 1 0.1 0 M{x} {y-16} a3 3 0 1 1 0.1 0 M{x+10} {y-12} a3 3 0 1 1 0.1 0" for x, y in pts)
def cloud(cx, cy, w=160, h=80):
    return (f"M{cx-w/2:.0f} {cy+h/4:.0f} C{cx-w/2-20:.0f} {cy-h/4:.0f} {cx-w/4:.0f} {cy-h/2-10:.0f} {cx-w/8:.0f} {cy-h/3:.0f} "
            f"C{cx:.0f} {cy-h/2-24:.0f} {cx+w/3:.0f} {cy-h/2-10:.0f} {cx+w/3:.0f} {cy-h/4:.0f} C{cx+w/2+20:.0f} {cy-h/4:.0f} {cx+w/2+16:.0f} {cy+h/4+10:.0f} {cx+w/2-10:.0f} {cy+h/4:.0f} Z")
def house(cx, by, w=420, h=280):
    x0, x1 = cx - w / 2, cx + w / 2
    return [f"M{x0:.0f} {by} L{x0:.0f} {by-h} L{x1:.0f} {by-h} L{x1:.0f} {by} Z M{x0-40:.0f} {by-h} L{cx:.0f} {by-h-170} L{x1+40:.0f} {by-h}",
            rect(round(cx - w * 0.36), by - h + 50, round(w * 0.72), round(h * 0.55)) + f" M{cx:.0f} {by-h+50} L{cx:.0f} {by-h+50+round(h*0.55)}"]
def note(x, y):
    return f"M{x} {y} L{x} {y-60} L{x+40} {y-70} L{x+40} {y-10} M{x-14} {y} a14 10 0 1 1 0.1 0 M{x+26} {y-10} a14 10 0 1 1 0.1 0"
def zap(x, y, s=1.0):
    q = lambda v: round(v * s)
    return f"M{x} {y} L{x-q(30)} {y+q(60)} L{x+q(4)} {y+q(56)} L{x-q(20)} {y+q(120)} L{x+q(40)} {y+q(40)} L{x+q(6)} {y+q(44)} L{x+q(26)} {y} Z"
def device(x, y):
    return [rect(x, y, 200, 120) + f" M{x+30} {y+40} L{x+170} {y+40} M{x+30} {y+80} L{x+110} {y+80}",
            f"M{x+200} {y+60} C{x+280} {y+60} {x+260} {y+180} {x+360} {y+170}"]
def coin(cx, cy, r=30):
    return ell(cx, cy, r, r) + f" M{cx} {cy-r*0.6:.0f} L{cx} {cy+r*0.6:.0f}"
def button(cx, cy):
    return [f"M{cx-110} {cy} L{cx+110} {cy} L{cx+90} {cy-30} L{cx-90} {cy-30} Z", f"M{cx-56} {cy-30} C{cx-56} {cy-90} {cx+56} {cy-90} {cx+56} {cy-30}"]
def toys(x, y):
    stick_ = f"M{x} {y} L{x+170} {y-40} M{x+90} {y-20} L{x+120} {y-60}"
    rope = f"M{x+300} {y-30} C{x+350} {y-90} {x+390} {y+30} {x+440} {y-30} M{x+290} {y-40} l-14 -12 M{x+290} {y-40} l-16 6 M{x+450} {y-24} l14 -10 M{x+450} {y-24} l14 8"
    bone = (f"M{x+640} {y-40} L{x+780} {y-40} M{x+640} {y-10} L{x+780} {y-10} M{x+640} {y-40} a16 16 0 1 0 -6 16 a16 16 0 1 0 6 14 "
            f"M{x+780} {y-40} a16 16 0 1 1 6 16 a16 16 0 1 1 -6 14")
    return [stick_, rope, bone]
def thermo(cx, by, h=380, lvl=0.5):
    return [f"M{cx-24} {by-20} L{cx-24} {by-h} C{cx-24} {by-h-34} {cx+24} {by-h-34} {cx+24} {by-h} L{cx+24} {by-20} " + ell(cx, by + 20, 44, 44),
            f"M{cx} {by} L{cx} {by-int(h*lvl)}"]
def scale_(cx, cy, tilt=4):
    a = math.radians(tilt)
    lx, ly = cx - 240 * math.cos(a), cy + 240 * math.sin(a); rx, ry = cx + 240 * math.cos(a), cy - 240 * math.sin(a)
    return [f"M{cx} {cy+260} L{cx} {cy} M{cx-90} {cy+260} L{cx+90} {cy+260} M{lx:.0f} {ly:.0f} L{rx:.0f} {ry:.0f}",
            f"M{lx:.0f} {ly:.0f} L{lx-70:.0f} {ly+120:.0f} L{lx+70:.0f} {ly+120:.0f} Z M{rx:.0f} {ry:.0f} L{rx-70:.0f} {ry+120:.0f} L{rx+70:.0f} {ry+120:.0f} Z"]
def timer(cx, cy, r=70):
    return [ell(cx, cy, r, r) + f" M{cx-16} {cy-r-24} L{cx+16} {cy-r-24} M{cx} {cy-r-24} L{cx} {cy-r}", f"M{cx} {cy} L{cx+r*0.45:.0f} {cy-r*0.55:.0f}"]
def bigbook(x, y, w=300, h=380):
    return [rect(x, y, w, h) + f" M{x+26} {y} L{x+26} {y+h}", " ".join(f"M{x+60} {y+60+i*44} L{x+w-30} {y+60+i*44}" for i in range(7))]
def cupfoam(cx, by, s=1.0):
    q = lambda v: round(v * s)
    return f"M{cx-q(60)} {by-q(150)} L{cx+q(60)} {by-q(150)} L{cx+q(40)} {by} L{cx-q(40)} {by} Z M{cx-q(64)} {by-q(150)} L{cx+q(64)} {by-q(150)}"
def headphones(cx, cy):
    return f"M{cx-80} {cy+40} C{cx-80} {cy-80} {cx+80} {cy-80} {cx+80} {cy+40} " + rect(cx - 100, cy + 10, 40, 80) + " " + rect(cx + 60, cy + 10, 40, 80)
def sink(cx, cy):
    return f"M{cx-90} {cy} L{cx+90} {cy} C{cx+90} {cy+80} {cx-90} {cy+80} {cx-90} {cy} M{cx+40} {cy} L{cx+40} {cy-80} L{cx} {cy-80} M{cx} {cy-80} L{cx} {cy-60}"
def shower(cx, cy):
    return f"M{cx-60} {cy+80} L{cx-60} {cy-80} L{cx} {cy-80} M{cx-30} {cy-90} L{cx+30} {cy-90} L{cx+20} {cy-70} L{cx-20} {cy-70} Z " + " ".join(f"M{cx-14+i*14} {cy-56} l{-4+i*4} 40" for i in range(3))
def basket(cx, cy):
    return f"M{cx-80} {cy-40} L{cx+80} {cy-40} L{cx+60} {cy+50} L{cx-60} {cy+50} Z M{cx-50} {cy-40} C{cx-50} {cy-110} {cx+50} {cy-110} {cx+50} {cy-40} M{cx-70} {cy} L{cx+70} {cy}"
def kubek(cx, by, s=1.0):
    q = lambda v: round(v * s)
    return (f"M{cx-q(46)} {by-q(90)} L{cx+q(46)} {by-q(90)} L{cx+q(40)} {by} L{cx-q(40)} {by} Z M{cx+q(44)} {by-q(70)} "
            f"C{cx+q(84)} {by-q(70)} {cx+q(84)} {by-q(24)} {cx+q(42)} {by-q(24)} M{cx-q(14)} {by-q(110)} C{cx-q(26)} {by-q(126)} {cx-q(2)} {by-q(140)} {cx-q(14)} {by-q(160)}")
def wagon(x, y, w=1100, h=520):
    d = rect(x, y, w, h) + f" M{x} {y+h-90} L{x+w} {y+h-90}"
    win = rect(x + 60, y + 60, 460, 300) + " " + rect(x + w - 520, y + 60, 460, 300)
    whe = " ".join(ell(x + xx, y + h + 30, 36, 36) for xx in (140, 280, w - 280, w - 140))
    return [d, win, whe]
def poles(x0, y0, n=4, gap=110):
    return " ".join(f"M{x0+i*gap} {y0} L{x0+i*gap} {y0+130} M{x0+i*gap-20} {y0+20} L{x0+i*gap+20} {y0+20}" for i in range(n)) + f" M{x0-40} {y0+30} C{x0+60} {y0+60} {x0+200} {y0+60} {x0+(n-1)*gap+40} {y0+30}"
def battery(x, y, w=200, h=90, lvl=0.0):
    d = rect(x, y, w, h) + " " + rect(x + w, round(y + h / 3), 16, round(h / 3))
    return [d] + ([rect(x + 14, y + 14, round((w - 28) * lvl), h - 28)] if lvl > 0 else [])
def bulb(cx, cy):
    return [f"M{cx-24} {cy+50} C{cx-24} {cy+20} {cx-60} {cy} {cx-60} {cy-40} C{cx-60} {cy-100} {cx+60} {cy-100} {cx+60} {cy-40} C{cx+60} {cy} {cx+24} {cy+20} {cx+24} {cy+50} Z M{cx-24} {cy+66} L{cx+24} {cy+66}",
            f"M{cx} {cy-115} L{cx} {cy-145} M{cx-80} {cy-90} L{cx-104} {cy-110} M{cx+80} {cy-90} L{cx+104} {cy-110} M{cx-90} {cy-30} L{cx-120} {cy-30} M{cx+90} {cy-30} L{cx+120} {cy-30}"]
def charger(cx, cy):
    return rect(cx - 30, cy - 40, 60, 70) + f" M{cx-14} {cy-40} L{cx-14} {cy-66} M{cx+14} {cy-40} L{cx+14} {cy-66} M{cx} {cy+30} C{cx} {cy+90} {cx+80} {cy+60} {cx+90} {cy+110}"
def calendar_page(x, y, w=260, h=280):
    return rect(x, y, w, h) + f" M{x} {y+70} L{x+w} {y+70} M{x+60} {y-20} L{x+60} {y+20} M{x+w-60} {y-20} L{x+w-60} {y+20}"
def alien_hat(cx, cy):
    """„ja z jutra”: patyczak w kapeluszu, z czułkami – jak obcy"""
    return (stick(cx, cy, 1.4) + f" M{cx-46} {cy-104} L{cx+46} {cy-104} M{cx-26} {cy-104} L{cx-26} {cy-140} L{cx+26} {cy-140} L{cx+26} {cy-104} "
            f"M{cx-14} {cy-140} L{cx-34} {cy-176} M{cx+14} {cy-140} L{cx+34} {cy-176} M{cx-40} {cy-180} a6 6 0 1 1 0.1 0 M{cx+28} {cy-180} a6 6 0 1 1 0.1 0")
def columns(x, base, hs, w=120, gap=60):
    return " ".join(rect(x + i * (w + gap), base - h, w, h) for i, h in enumerate(hs))

# ─────────── plansze ───────────
def b01():
    tk = A(1, "Kolejka"); tn = A(1, "Na tablicy"); tt = A(1, "a ty masz"); tr = A(1, "Ręka sama"); tz = A(1, "Nawet nie")
    items = [T("kolejka w przychodni", 150, 40, max(0.15, tk - 0.05), size=80, cv=True),
             D(seats(170, 760, 5, 150), max(0.2, tk + 0.3), 0.6, CH, 6, x=520),
             *icon([display(820, 230, 300, 170)], tn - 0.3, 0.35, x=970),
             POP("42", 915, 250, tn + 0.9, size=110, cls="y"),
             T("twój numerek:", 190, 290, tt - 0.05, size=52, cls="dim"),
             D(rect(250, 380, 200, 130), tt + 0.2, 0.3, CH, 6, x=350, snd=None),
             POP("57", 295, 392, tt + 0.6, size=96),
             D("M1180 520 C1260 600 1340 620 1420 640 M1386 612 L1420 640 L1384 664", tr - 0.1, 0.55, YL, 7, x=1300),
             T("…kiedy?", 940, 520, tz - 0.05, size=72, cls="y", cv=True)]
    return dict(items=items, poses=[[0, "hips"], [tn, "pointL"], [tt, "think"], [tr, "heart"], [tz, "shrug"]], fadeIn=0.4, resid_static=False)

def b02():
    tw = A(2, "Winda"); td = A(2, "Dwa piętra"); ts = A(2, "dziesięć sekund"); tp = A(2, "I już"); tc = A(2, "chociaż")
    items = [POP("winda.", 150, 30, tw - 0.05, size=110, thud=0.5),
             *icon(elevator(220, 290, 400, 500), tw + 0.3, 0.35, x=420),
             T("2 → 4", 355, 205, td - 0.05, size=48, cls="y", cv=True),
             *icon(clock(860, 330, 70), ts - 0.2, 0.25, x=860),
             T("0:10", 950, 300, ts + 0.2, size=70, cv=True),
             D(phone(780, 480, 150, 260), tp - 0.15, 0.35, CH, 6, x=855),
             D(cloud(855, 600, 90, 50), tp + 0.4, 0.3, CH, 4, x=855, snd=None),
             D(phone(1080, 480, 150, 260), tc - 0.1, 0.35, CH, 6, x=1155, snd=None),
             D(cloud(1155, 600, 90, 50), tc + 0.3, 0.3, CH, 4, x=1155, snd=None),
             T("=", 975, 560, tc + 0.2, size=90, cv=True, snd=False),
             POP("BEZ ZMIAN", 800, 770, tc + 1.4, size=84, cls="y")]
    return dict(items=items, poses=[[S(2), "hips"], [tw, "pointL"], [tp, "think"], [tc, "shrug"]])

def b03():
    tc = A(3, "celowo"); to = A(3, "Odkładasz"); tm = A(3, "Minuta"); tz = A(3, "I znowu"); tob = A(3, "Odblokowany")
    items = [T("a czasem… celowo.", 150, 40, S(3) - 0.05, size=84, cv=True),
             D(table(180, 640, 620), to - 0.3, 0.4, CH, 7, x=490),
             D(rect(390, 600, 210, 36), to + 0.2, 0.3, CH, 6, x=490, snd=None),
             T("ekranem w dół", 360, 520, to + 0.6, size=44, cls="dim"),
             T("„w spokoju coś przemyśleć”", 150, 170, to + 1.2, size=52),
             *icon(timer(1000, 420, 80), tm - 0.25, 0.25, x=1000),
             POP("1:00", 1110, 330, tm - 0.05, size=96, cls="y"),
             D("M600 600 C700 520 820 560 860 500", tz - 0.1, 0.35, YL, 5, x=740, snd=None),
             D(phone(840, 560, 130, 220), tz + 0.15, 0.3, CH, 6, x=905),
             D(lock(905, 670), tob - 0.15, 0.3, YL, 6, x=905, snd=None),
             T("odblokowany.", 1000, 760, tob - 0.05, size=60, cls="y", cv=True)]
    return dict(items=items, poses=[[S(3), "hips"], [to, "pointLlow"], [tm, "think"], [tz, "facepalm"], [tob, "shrug"]], shakes=[[tz + 0.2, 3]])

def b04():
    td = A(4, "dlaczego"); tdz = A(4, "dziesięciu minut"); ti = A(4, "I co zrobić"); tc = A(4, "cisza")
    items = [T("dziś:", 150, 26, S(4) - 0.05, size=56, cls="dim"),
             T("dlaczego nie umiesz posiedzieć", 150, 120, td - 0.05, 0.8, size=104, cv=True),
             T("10 minut bez telefonu?", 150, 240, tdz - 0.05, 0.6, size=104, cls="y", cv=True),
             D(chair(300, 800, 1.1), ti - 0.4, 0.35, CH, 7, x=370),
             *icon(clock(640, 580, 70), ti + 0.05, 0.22, x=640),
             T("10:00", 720, 550, ti + 0.5, size=60, cv=True),
             D(rect(480, 790, 190, 40), ti + 0.7, 0.3, CH, 5, x=575, snd=None),
             POP("CISZA", 920, 640, tc - 0.05, size=130, cls="y")]
    return dict(items=items, poses=[[S(4), "hips"], [td, "wave"], [ti, "idea"], [tc, "heart"]], cam=[[S(4), 1.04, 700, 420, 2.5]])

def b05():
    tl = A(5, "Łatwo"); tt = A(5, "Tylko że"); t18 = A(5, "osiemnastu"); t77 = A(5, "siedemdziesięciu"); tn = A(5, "Nie tylko")
    items = [T("to przez smartfony?", 150, 40, tl - 0.05, size=96, cv=True),
             D("M175 640 L1250 640", tt + 0.2, 0.6, CH, 6, x=700),
             *icon(ages(260, 520), tt + 0.6, 0.3, x=700),
             POP("18", 200, 660, t18 - 0.05, size=96, cls="y", thud=0.5),
             POP("77", 1060, 660, t77 - 0.05, size=96, cls="y", thud=0.5),
             T("lat", 1190, 690, t77 + 0.5, size=52, cls="dim"),
             T("nie tylko pokolenie ekranów", 300, 810, tn - 0.05, size=56)]
    return dict(items=items, poses=[[S(5), "hips"], [tl, "shrug"], [tt, "pointL"], [t77, "pointLlow"], [tn, "think"]])

def b06():
    ts = A(6, "słaba wola"); tw = A(6, "wada"); tp = A(6, "Tak po prostu"); ta = A(6, "A jak działa"); tz = A(6, "zabierze")
    o = tz - 0.2
    items = [T("słaba wola", 170, 60, ts - 0.05, size=96, cv=True),
             D("M160 130 L620 90", ts + 0.7, 0.25, RED, 10, x=390),
             T("twoje pokolenie", 170, 190, tw - 0.05, size=96, cv=True),
             D("M160 260 L780 220", tw + 0.9, 0.25, RED, 10, x=470),
             POP("TAK DZIAŁA UMYSŁ", 170, 340, tp - 0.05, size=110, cls="y"),
             D(rect(300, 540, 800, 300), ta - 0.2, 0.5, CH, 6, x=700),
             *icon(clock(420, 690, 50), ta + 0.4, 0.2, x=420, out=o),
             D(ball(620, 780, 34), ta + 0.8, 0.2, CH, 5, x=620, out=o, snd=None),
             D(phone(820, 600, 90, 160), ta + 1.0, 0.25, CH, 5, x=860, out=o, snd=None),
             D(rect(960, 680, 100, 130), ta + 1.2, 0.25, CH, 5, x=1010, out=o, snd=None),
             T("pusto.", 620, 660, tz + 0.6, size=70, cls="dim", cv=True)]
    return dict(items=items, poses=[[S(6), "hips"], [ts, "shrug"], [tp, "idea"], [ta, "pointLlow"], [tz, "wow"]])

def b07():
    tw = A(7, "Wyobraź"); te_ = A(7, "Energia"); tc = A(7, "ciekawość"); tz = A(7, "zero"); tj = A(7, "Jest stworzony"); twe = A(7, "węszyć"); tg = A(7, "gonić"); tza = A(7, "zaczepiać")
    items = [T("wyobraź sobie szczeniaka", 150, 40, tw - 0.05, size=88, cv=True),
             *icon(puppy(480, 620, 1.6), tw + 0.6, 0.45, x=480),
             D(wag(480, 620, 1.6), te_ + 0.1, 0.25, YL, 5, x=320, snd=None),
             T("energia", 960, 190, te_ - 0.05, size=56),
             T("ciekawość", 960, 260, tc - 0.05, size=56),
             T("zero cierpliwości", 960, 330, tz - 0.05, size=56, cls="y"),
             D(arrow_r(860, 520, 1000), twe - 0.15, 0.2, YL, 6, x=920, snd=None),
             T("WĘSZY", 1020, 485, twe - 0.05, size=60, cls="y", cv=True),
             D(arrow_r(860, 630, 1000), tg - 0.15, 0.2, YL, 6, x=920, snd=None),
             T("GONI", 1020, 595, tg - 0.05, size=60, cls="y", cv=True),
             D(arrow_r(860, 740, 1000), tza - 0.15, 0.2, YL, 6, x=920, snd=None),
             T("ZACZEPIA", 1020, 705, tza - 0.05, size=60, cls="y", cv=True)]
    return dict(items=items, poses=[[S(7), "hips"], [tw, "idea"], [te_, "wow"], [tj, "pointL"]], jumps=[te_ + 0.3])

def b08():
    tt = A(8, "Twój umysł"); tp = A(8, "Psycholog"); tu = A(8, "zaprojektowany"); tzs = A(8, "zajmować"); tn = A(8, "Nawet kiedy"); tuw = A(8, "uwaga")
    items = [T("twój umysł jest podobny", 150, 40, tt - 0.05, size=84, cv=True),
             D(person(270, 400, 1.6), tp - 0.3, 0.4, CH, 7, x=270),
             T("Timothy Wilson", 270, 530, tp + 0.4, size=46, cx=True),
             T("psycholog", 270, 590, tp + 0.8, size=38, cls="dim", cx=True),
             T("„umysł jest zaprojektowany", 520, 190, tu - 0.3, 0.9, size=58),
             T("do zajmowania się światem”", 520, 260, tzs - 0.2, 0.9, size=58, cls="y"),
             D(rect(1050, 400, 240, 240) + " M1170 400 L1170 640 M1050 520 L1290 520", tn - 0.2, 0.4, CH, 6, x=1170),
             *icon(puppy(640, 700, 0.9), tn + 0.2, 0.3, x=640),
             D("M820 620 C900 560 980 520 1040 500", tuw - 0.1, 0.35, YL, 5, x=930),
             POP("ŚWIAT", 1080, 670, tuw + 0.3, size=80, cls="y")]
    return dict(items=items, poses=[[S(8), "hips"], [tp, "pointL"], [tu, "think"], [tn, "pointLlow"], [tuw, "wave"]])

def b09():
    tt = A(9, "Teraz zamknij"); tb = A(9, "Bez piłki"); tco = A(9, "Co robi"); tk = A(9, "Kręci"); ts = A(9, "Skomli"); td = A(9, "Drapie")
    spiral = [(round(560 + r * math.cos(a)), round(510 + r * math.sin(a))) for a, r in ((k * 0.9, 30 + k * 13) for k in range(14))]
    items = [T("pusty pokój", 150, 40, tt - 0.05, size=88, cv=True),
             D(room_top(250, 260, 620, 500), tt + 0.4, 0.6, CH, 7, x=560),
             T("bez piłki · bez okna · bez nikogo", 150, 800, tb - 0.05, 1.4, size=46, cls="dim"),
             T("co robi?", 980, 200, tco - 0.05, size=70, cls="y", cv=True),
             D(paws(spiral), tk - 0.1, 1.0, CH, 5, x=560),
             BUB("skomm…", 980, 420, ts - 0.05),
             D(" ".join(f"M866 {420+i*24} l-24 8" for i in range(5)), td - 0.05, 0.4, YL, 5, x=860, snd=None),
             T("drap drap", 980, 600, td + 0.1, size=52, cls="dim")]
    return dict(items=items, poses=[[S(9), "hips"], [tt, "pointL"], [tco, "think"], [ts, "facepalm"]], shakes=[[td + 0.1, 3]])

def b10():
    tz = A(10, "Z myślami"); tp = A(10, "Puste"); tg = A(10, "skakać"); ttr = A(10, "Trudno")
    labels = [("zakupy", 220, 330), ("szkoła", 520, 220), ("pies", 820, 340), ("zakupy?", 1080, 230)]
    items = [T("z myślami tak samo", 150, 40, tz - 0.05, size=84, cv=True),
             T("puste 10 minut…", 900, 60, tp - 0.05, size=56, cls="dim")]
    for i, (lb, x, y) in enumerate(labels):
        t = tg - 0.2 + i * 0.55
        items += [D(cloud(x + 70, y + 60, 230, 120), t, 0.3, CH, 5, x=x, snd="draw" if i == 0 else None, out=t + 1.6),
                  T(lb, x + 70, y + 30, t + 0.15, size=44, cx=True, out=t + 1.6, snd=False)]
    items += [D(smooth([(290, 440), (420, 260), (590, 330), (760, 260), (890, 450), (1040, 300), (1150, 350)]), tg + 0.1, 1.8, YL, 5, x=700, snd=None),
              POP("hop · hop · hop", 300, 620, ttr - 0.05, size=96, cls="y")]
    return dict(items=items, poses=[[S(10), "hips"], [tp, "think"], [tg, "shrug"], [ttr, "facepalm"]], jumps=[tg + 0.6])

def b11():
    ta = A(11, "A telefon?"); tk = A(11, "kto rzuca"); tt = A(11, "co trzy sekundy"); tsz = A(11, "Szczeniak jest"); tn = A(11, "nigdy")
    items = [T("a telefon?", 150, 40, ta - 0.05, size=96, cv=True),
             D(phone(200, 300, 130, 230), tk - 0.3, 0.3, CH, 6, x=265),
             D("M330 400 C420 360 480 360 520 380", tk + 0.1, 0.25, CH, 6, x=420, snd=None)]
    for i in range(3):
        t = tt - 0.1 + i * 0.45
        items += [D(ball(580 + i * 170, 380 - (i % 2) * 40, 26), t, 0.2, YL, 5, x=580 + i * 170, snd=None),
                  T("3 s", 555 + i * 170, 440, t + 0.1, size=40, cls="dim", snd=False)]
    items += [*icon(puppy(560, 700, 1.0), tsz - 0.3, 0.3, x=560),
              D(wag(560, 700, 1.0), tsz + 0.6, 0.2, YL, 4, x=460, snd=None),
              T("zajęty i zadowolony", 800, 580, tsz + 0.2, size=48),
              POP("NIGDY SAM", 800, 700, tn - 0.05, size=96, cls="y")]
    return dict(items=items, poses=[[S(11), "hips"], [ta, "shrug"], [tk, "pointL"], [tsz, "wave"], [tn, "think"]])

def b12():
    ts = A(12, "Sprawdził"); tw = A(12, "Wirginii"); tl = A(12, "Ludzie siedzieli"); to = A(12, "od sześciu"); tb = A(12, "Bez telefonu"); tj = A(12, "Jedno zadanie"); tpo = A(12, "pomyśl")
    items = [POP("2014", 150, 30, ts + 0.3, size=130, cls="y"),
             T("Uniwersytet Wirginii · zespół T. Wilsona", 470, 70, tw - 0.4, size=46, cls="dim"),
             D(rect(220, 280, 560, 460), tl - 0.2, 0.5, CH, 6, x=500),
             D(chair(440, 700, 0.9), tl + 0.4, 0.3, CH, 6, x=500, snd=None),
             *icon(clock(940, 360, 60), to - 0.2, 0.2, x=940),
             T("6–15 min", 1020, 330, to + 0.1, size=60, cv=True),
             D(basket(960, 620), tb - 0.2, 0.3, CH, 5, x=960),
             D(rect(900, 540, 50, 80), tb + 0.2, 0.2, CH, 4, x=925, snd=None),
             D(rect(970, 550, 70, 60), tb + 0.4, 0.2, CH, 4, x=1005, snd=None),
             D(cross(895, 500, 1.6) + " " + cross(990, 500, 1.6), tb + 0.8, 0.25, RED, 7, x=960, snd=None),
             T("zadanie:", 220, 780, tj - 0.05, size=48, cls="dim"),
             T("„pomyśl o czymkolwiek”", 430, 770, tpo - 0.05, size=56, cls="y")]
    return dict(items=items, poses=[[S(12), "hips"], [ts, "pointL"], [tl, "pointLlow"], [tb, "think"], [tpo, "idea"]])

def b13():
    tb = A(13, "Brzmi"); tw = A(13, "większość"); tt = A(13, "trudno"); tm = A(13, "myśli")
    items = [T("łatwizna?", 150, 40, tb - 0.05, size=110, cv=True),
             T("większość przyznała:", 150, 200, tw - 0.05, size=56, cls="dim"),
             T("trudno się skupić", 150, 300, tt - 0.05, size=54),
             D(rect(160, 380, 820, 70), tt + 0.4, 0.6, CH, 6, x=570),
             D(rect(166, 386, 620, 58), tt + 0.9, 0.5, "rgba(245,197,66,.5)", 18, x=470, snd=None),
             T("myśli uciekają", 150, 490, tm - 0.05, size=54),
             D(rect(160, 570, 820, 70), tm + 0.1, 0.5, CH, 6, x=570),
             D(rect(166, 576, 760, 58), tm + 0.5, 0.4, "rgba(245,197,66,.5)", 18, x=540, snd=None),
             T("„łatwe”", 1040, 740, tm + 0.2, size=60, cls="r", cv=True)]
    return dict(items=items, poses=[[S(13), "hips"], [tb, "shrug"], [tt, "facepalm"], [tm, "think"]])

def b14():
    tp = A(14, "Potem kazali"); tb = A(14, "Bez świadków"); tm = A(14, "co trzeci"); tmu = A(14, "muzykę"); tte = A(14, "telefon"); tk = A(14, "krzesła")
    items = [T("to samo w domu", 150, 40, tp - 0.05, size=90, cv=True),
             *icon(house(470, 800, 480, 300), tp + 0.5, 0.4, x=470),
             T("bez świadków", 820, 190, tb - 0.05, size=56, cls="dim"),
             D(stick(390, 700, 0.9), tm - 0.4, 0.25, CH, 5, x=390, snd=None),
             D(stick(470, 700, 0.9), tm - 0.25, 0.25, CH, 5, x=470, snd=None),
             D(stick(550, 700, 0.9), tm - 0.1, 0.25, YL, 6, x=550),
             POP("~1/3 oszukuje", 820, 300, tm + 0.3, size=96, cls="y"),
             D(note(860, 620), tmu - 0.1, 0.3, CH, 6, x=880),
             D(phone(990, 520, 70, 120), tte - 0.1, 0.25, CH, 5, x=1025, snd=None),
             D(chair(1140, 640, 0.6), tk - 0.5, 0.25, CH, 5, x=1180, snd=None),
             T("muzyka · telefon · wstał", 820, 690, tte - 0.1, size=44, cls="dim")]
    return dict(items=items, poses=[[S(14), "hips"], [tp, "pointL"], [tm, "wow"], [tmu, "pointLlow"], [tk, "shrug"]])

def b15():
    ta = A(15, "Ale najdziwniejszy"); tn = A(15, "Najpierw"); ti = A(15, "impuls"); tw = A(15, "większość mówiła"); tz = A(15, "zapłaciłbym")
    tpo = A(16, "Potem piętnaście"); tj = A(16, "I jeden przycisk"); tnk = A(16, "Nikt nie")
    o = tpo - 0.25
    items = [T("eksperyment z prądem", 150, 40, ta - 0.05, size=90, cv=True, out=o),
             *icon(device(220, 300), tn - 0.2, 0.35, x=380, out=o),
             D(zap(640, 260, 1.0), ti - 0.1, 0.2, YL, 6, x=640, out=o),
             POP("AU!", 760, 250, ti + 0.4, size=110, cls="r", out=o),
             T("większość:", 220, 560, tw - 0.05, size=46, cls="dim", out=o),
             BUB("zapłacę, byle nie to", 520, 620, tz - 0.05, out=o),
             D(coin(1240, 650, 34), tz + 0.6, 0.25, YL, 6, x=1240, out=o, snd=None),
             # F16
             *icon(clock(330, 360, 80), tpo - 0.05, 0.25, x=330),
             T("15:00", 450, 320, tpo + 0.3, size=90, cv=True),
             T("samemu z myślami", 450, 430, tpo + 0.7, size=52, cls="dim"),
             D(table(360, 760, 520), tj - 0.3, 0.3, CH, 6, x=620),
             *icon(button(620, 760), tj - 0.05, 0.2, color=RED, x=620),
             T("DOBROWOLNIE", 940, 600, tnk - 0.05, size=70, cls="y", cv=True)]
    return dict(items=items, poses=[[S(15), "hips"], [ti, "wow"], [tz, "facepalm"], [S(16), "hips"], [tj, "pointLlow"], [tnk, "think"]],
                shakes=[[ti + 0.05, 5]])

def b16():
    td = A(17, "Dwie trzecie"); tk = A(17, "Wśród kobiet"); ta = A(17, "A jeden"); ts = A(17, "sto dziewięćdziesiąt"); tw = A(17, "Woleli")
    items = [T("ile osób nacisnęło?", 150, 40, S(17) - 0.05, size=84, cv=True),
             BAR(260, 760, 200, 400, td - 0.1, 0.6, yellow=True),
             T("mężczyźni", 250, 780, td + 0.1, size=44),
             POP("67%", 270, 250, td + 0.5, size=80, cls="y", thud=0.4),
             BAR(560, 760, 200, 150, tk - 0.1, 0.5),
             T("kobiety", 590, 780, tk + 0.1, size=44),
             POP("25%", 575, 500, tk + 0.4, size=80, thud=0.4),
             T("jedna osoba:", 900, 230, ta - 0.05, size=50, cls="dim"),
             CNT(900, 290, 190, ts - 0.1, 1.2, size=140, pre="", suf="×"),
             POP("COŚ > NIC", 880, 580, tw - 0.05, size=110, cls="y")]
    return dict(items=items, poses=[[S(17), "hips"], [td, "pointLlow"], [ts, "wow"], [tw, "shrug"]])

def b17():
    td = A(18, "Dobra wiadomość"); tsz = A(18, "szczeniaka"); tt = A(18, "trzy sposoby")
    items = [T("dobra wiadomość:", 150, 40, td - 0.05, size=80, cls="y", cv=True),
             T("szczeniak może się nauczyć", 150, 170, tsz - 0.05, size=60),
             T("zabawy w pustym pokoju", 150, 250, tsz + 1.0, size=60),
             *[D(p, tt - 0.3 + i * 0.25, 0.25, CH, 7, x=300 + i * 300) for i, p in enumerate(toys(220, 640))],
             T("I", 290, 690, tt - 0.1, size=70, cls="y", cv=True),
             T("II", 580, 690, tt + 0.15, size=70, cls="y", cv=True),
             T("III", 920, 690, tt + 0.4, size=70, cls="y", cv=True)]
    return dict(items=items, poses=[[S(18), "hips"], [td, "wave"], [tt, "pointLlow"]], cam=[[tt, 1.04, 700, 560, 1.5]])

def b18():
    ts = A(19, "Sposób pierwszy"); tn = A(19, "nie wierz"); tt = A(19, "Twoja głowa"); tc = A(19, "cisza"); ta = A(19, "A to założenie")
    items = [T("sposób 1", 150, 40, ts - 0.05, size=70, cls="dim", cv=True),
             POP("nie wierz prognozie", 150, 135, tn - 0.05, size=104, cls="y"),
             D(rect(260, 330, 640, 440), tt - 0.3, 0.45, CH, 6, x=580),
             T("PROGNOZA", 420, 350, tt + 0.2, size=56, cv=True),
             D(cloud(580, 560, 300, 140), tc - 0.3, 0.4, CH, 6, x=580),
             T("NUDA 100%", 440, 650, tc + 0.1, size=60, cls="dim", cv=True),
             D("M250 330 L910 770", ta + 0.6, 0.3, RED, 10, x=580),
             T("przesadzone", 980, 520, ta + 1.0, size=64, cls="y", cv=True)]
    return dict(items=items, poses=[[S(19), "hips"], [tn, "pointL"], [tc, "think"], [ta, "shrug"]])

def b19():
    t22 = A(20, "W 2022"); th = A(20, "Aya Hatano"); td = A(20, "dwieście"); tw = A(20, "W pierwszym"); tn = A(20, "Najpierw"); tp = A(20, "Potem mówili")
    tw2 = A(21, "Wynik?"); tz = A(21, "Za każdym"); tj = A(21, "A w jednym"); tch = A(21, "Choć obstawiano")
    o = tw2 - 0.25
    items = [POP("2022", 150, 30, t22 - 0.05, size=120, cls="y", out=o),
             D(person(300, 400, 1.3), th - 0.2, 0.35, CH, 6, x=300, out=o),
             T("Aya Hatano i zespół", 300, 500, th + 0.3, size=44, cx=True, out=o),
             T("259 osób · 6 eksperymentów", 560, 230, td - 0.05, 1.0, size=56, out=o),
             *icon(clock(640, 430, 56), tw - 0.1, 0.2, x=640, out=o),
             T("20 min samemu", 720, 400, tw + 0.3, size=56, cls="y", cv=True, out=o),
             D(rect(560, 600, 300, 140), tn - 0.2, 0.3, CH, 5, x=710, out=o),
             T("PRZED: ?", 590, 640, tn + 0.1, size=52, cv=True, out=o),
             D(rect(920, 600, 300, 140), tp - 0.2, 0.3, CH, 5, x=1070, out=o),
             T("PO: ?", 960, 640, tp + 0.1, size=52, cls="y", cv=True, out=o),
             # F21
             T("wynik:", 150, 40, tw2 - 0.05, size=80, cls="dim", cv=True),
             *icon(thermo(300, 740, 360, 0.35), tz - 0.3, 0.25, x=300),
             *icon(thermo(500, 740, 360, 0.72), tz + 0.3, 0.25, color=YL, x=500),
             T("przewidywanie", 170, 810, tz + 0.1, size=36, cls="dim"),
             T("naprawdę", 450, 810, tz + 0.7, size=36, cls="y"),
             *icon(scale_(1000, 440, 3), tj - 0.2, 0.35, x=1000),
             T("myślenie", 700, 600, tj + 0.6, size=44, cls="y", cv=True),
             T("wiadomości", 1120, 580, tj + 0.9, size=44, cv=True),
             T("„wiadomości wygrają”", 720, 190, tch - 0.05, size=52),
             D("M710 230 L1240 200", tch + 1.0, 0.25, RED, 9, x=980)]
    return dict(items=items, poses=[[S(20), "hips"], [th, "pointL"], [tn, "think"], [S(21), "hips"], [tz, "wow"], [tj, "pointL"], [tch, "shrug"]])

def b20():
    tz = A(22, "Zadanie na dziś"); to = A(22, "oceń od jednego"); tt = A(22, "trzy minuty"); tp = A(22, "Potem je"); ti = A(22, "I oceń")
    items = [BOX(140, 30, 330, 110, tz - 0.1, 0.5, yellow=True),
             T("DZIŚ", 220, 40, tz + 0.1, size=80, cls="y", cv=True),
             D("M200 420 L1150 420", to - 0.1, 0.5, CH, 6, x=670),
             *[T(str(i), 186 + (i - 1) * 105, 440, to + 0.2 + i * 0.05, size=46, cv=True, snd=False) for i in range(1, 11)],
             D(" ".join(f"M{200+(i-1)*105} 405 L{200+(i-1)*105} 435" for i in range(1, 11)), to + 0.2, 0.4, CH, 4, x=670, snd=None),
             *icon(timer(1060, 230, 70), tt - 0.2, 0.25, x=1060),
             T("3:00", 1150, 200, tt + 0.2, size=70, cv=True),
             D(rect(220, 590, 320, 130), tt + 0.6, 0.3, CH, 5, x=380, snd=None),
             T("PRZED: 2", 250, 620, tt + 0.9, size=56, cv=True),
             D(chair(700, 800, 0.8), tp - 0.1, 0.3, CH, 6, x=760),
             D(rect(900, 590, 320, 130), ti - 0.1, 0.3, CH, 5, x=1060),
             T("PO: ?", 960, 620, ti + 0.2, size=56, cls="y", cv=True)]
    return dict(items=items, poses=[[S(22), "hips"], [tz, "pointL"], [to, "pointLlow"], [tp, "think"], [ti, "idea"]])

def b21():
    ts = A(23, "Sposób drugi"); tp = A(23, "pozwól"); tn = A(23, "Nuda to nie"); tc = A(23, "Często")
    items = [T("sposób 2", 150, 40, ts - 0.05, size=70, cls="dim", cv=True),
             POP("pozwól się ponudzić", 150, 135, tp - 0.05, size=104, cls="y"),
             POP("NUDA ≠ AWARIA", 160, 300, tn - 0.05, size=90),
             *icon(puppy(520, 700, 1.4), tn + 0.4, 0.35, x=520),
             T("zzz", 770, 470, tn + 1.4, size=56, cls="dim", cv=True),
             D("M800 620 L980 570 M960 570 L985 548", tc + 0.2, 1.2, YL, 8, x=900),
             T("głowa układa coś po swojemu", 640, 800, tc + 0.4, size=50, cls="y")]
    return dict(items=items, poses=[[S(23), "hips"], [tp, "wave"], [tn, "heart"], [tc, "idea"]])

def b22():
    ts = A(24, "Sandi Mann"); tpr = A(24, "przepisywać"); tku = A(24, "kubeczków"); tzn = A(24, "Znudzeni")
    ta = A(25, "A najwięcej"); tcz = A(25, "czytali"); tj = A(25, "Jeszcze nudniej"); td = A(25, "Dla uczciwości"); tws = A(25, "wskazówkę")
    o = ta - 0.25
    items = [D(person(240, 170, 0.9), ts - 0.1, 0.3, CH, 5, x=240, out=o),
             D(person(360, 170, 0.9), ts + 0.4, 0.3, CH, 5, x=360, out=o, snd=None),
             T("S. Mann i R. Cadman", 460, 70, ts + 0.3, size=46, out=o),
             T("Uniwersytet Central Lancashire", 460, 130, ts + 1.2, size=38, cls="dim", out=o),
             *icon(bigbook(200, 300, 260, 340), tpr - 0.2, 0.3, x=330, out=o),
             T("012 345 678 …", 500, 320, tpr + 0.3, size=56, cv=True, out=o),
             D(cupfoam(560, 640, 0.9) + " " + cupfoam(700, 640, 0.9), tku - 0.2, 0.35, CH, 6, x=630, out=o),
             T("doniczka?", 820, 430, tku + 0.6, size=40, cls="dim", out=o),
             T("telefon na sznurku?", 820, 500, tku + 1.0, size=40, cls="dim", out=o),
             T("kapelusz?", 820, 570, tku + 1.4, size=40, cls="dim", out=o),
             POP("znudzeni: więcej pomysłów", 200, 720, tzn - 0.05, size=70, cls="y", out=o),
             # F25
             D(columns(240, 720, [170, 260, 400], 150, 60), ta - 0.1, 0.6, CH, 6, x=480),
             D(rect(666, 326, 138, 390), tcz - 0.05, 0.4, "rgba(245,197,66,.5)", 18, x=740, snd=None),
             T("kontrola", 240, 740, ta + 0.4, size=38, cls="dim"),
             T("pisali", 460, 740, ta + 0.6, size=38, cls="dim"),
             T("czytali", 660, 740, tcz + 0.1, size=40, cls="y"),
             D(cloud(740, 240, 170, 80), tj - 0.05, 0.35, CH, 5, x=740, snd=None),
             T("dla uczciwości:", 900, 300, td - 0.05, size=52, cls="dim"),
             T("małe badania", 900, 380, td + 0.9, size=58),
             BOX(890, 510, 420, 120, tws - 0.2, 0.4, yellow=True),
             T("WSKAZÓWKA", 930, 525, tws + 0.05, size=72, cls="y", cv=True)]
    return dict(items=items, poses=[[S(24), "hips"], [tpr, "pointL"], [tku, "think"], [tzn, "wow"], [S(25), "hips"], [tcz, "pointLlow"], [td, "shrug"]])

def b23():
    tz = A(26, "Zadanie"); tb = A(26, "bez dźwięku"); tzm = A(26, "Zmywanie"); tpr = A(26, "prysznic"); tdr = A(26, "droga"); tbp = A(26, "Bez podcastu"); tn = A(26, "Niech szczeniak")
    items = [BOX(140, 30, 360, 110, tz - 0.1, 0.5, yellow=True),
             T("ZADANIE", 180, 40, tz + 0.1, size=74, cls="y", cv=True),
             T("1 czynność dziennie bez niczego w uszach", 160, 170, tb - 0.4, 1.0, size=44),
             D(headphones(1150, 300), tb + 0.3, 0.35, CH, 6, x=1150),
             D(cross(1070, 230, 5.0), tbp - 0.05, 0.25, RED, 9, x=1150, snd=None),
             D(sink(300, 380), tzm - 0.1, 0.3, CH, 6, x=300),
             T("zmywanie", 220, 470, tzm + 0.2, size=40, cls="dim"),
             D(shower(560, 380), tpr - 0.15, 0.3, CH, 6, x=560, snd=None),
             T("prysznic", 490, 470, tpr + 0.2, size=40, cls="dim"),
             D(basket(820, 400), tdr - 0.15, 0.3, CH, 6, x=820, snd=None),
             T("sklep", 775, 470, tdr + 0.2, size=40, cls="dim"),
             *icon(puppy(480, 740, 1.0), tn - 0.3, 0.3, x=480),
             D("M640 650 L780 610", tn + 0.6, 0.3, YL, 9, x=710, snd=None),
             T("patyk!", 820, 600, tn + 0.9, size=60, cls="y", cv=True)]
    return dict(items=items, poses=[[S(26), "hips"], [tz, "pointL"], [tzm, "pointLlow"], [tbp, "shrug"], [tn, "heart"]])

def b24():
    ts = A(27, "Sposób trzeci"); tw = A(27, "wynieś"); tp = A(27, "Pamiętasz"); tnk = A(27, "Nikt nie"); tco = A(27, "co trzeci"); tzp = A(27, "Z pokusą")
    items = [T("sposób 3", 150, 40, ts - 0.05, size=70, cls="dim", cv=True),
             POP("wynieś piłkę z pokoju", 150, 135, tw - 0.05, size=100, cls="y"),
             *icon(puppy(330, 690, 1.0), tp - 0.4, 0.3, x=330),
             D(ball(600, 740, 30), tp + 0.4, 0.2, CH, 6, x=600, snd=None),
             *icon(house(1060, 780, 300, 200), tnk - 0.2, 0.3, x=1060),
             T("~1/3", 1210, 430, tco - 0.05, size=70, cls="y", cv=True),
             D("M360 830 L600 830 M360 815 L360 845 M600 815 L600 845", tzp - 0.1, 0.35, YL, 6, x=480),
             T("1 ramię", 640, 800, tzp + 0.2, size=44, cls="y"),
             T("ODLEGŁOŚĆ", 260, 320, tzp + 0.8, size=90, cv=True)]
    return dict(items=items, poses=[[S(27), "hips"], [tw, "give"], [tp, "think"], [tco, "pointLlow"], [tzp, "shrug"]])

def b25():
    tz = A(28, "Zadanie"); tk = A(28, "kawie"); tt = A(28, "telefon zostaje"); tnw = A(28, "Nie wyciszony"); tne = A(28, "Nie ekranem"); twi = A(28, "W innym pokoju"); tns = A(28, "Na start")
    items = [BOX(140, 30, 360, 110, tz - 0.1, 0.5, yellow=True),
             T("ZADANIE", 180, 40, tz + 0.1, size=74, cls="y", cv=True),
             D(rect(200, 240, 1000, 520) + " M700 240 L700 420 M700 580 L700 760", tz + 0.6, 0.6, CH, 6, x=700),
             T("kuchnia", 230, 260, tk - 0.4, size=40, cls="dim"),
             D(kubek(420, 600), tk - 0.1, 0.35, CH, 6, x=420),
             T("sypialnia", 730, 260, tt - 0.05, size=40, cls="dim"),
             D(phone(960, 450, 100, 180), tt + 0.2, 0.3, CH, 6, x=1010),
             T("wycisz", 220, 800, tnw - 0.05, size=48, cls="dim"),
             D("M210 850 L380 810", tnw + 0.5, 0.2, RED, 8, x=300, snd=None),
             T("ekranem w dół", 430, 800, tne - 0.05, size=48, cls="dim"),
             D("M420 850 L760 810", tne + 0.7, 0.2, RED, 8, x=600, snd=None),
             POP("W INNYM POKOJU", 800, 780, twi - 0.05, size=70, cls="y"),
             *icon(clock(1080, 160, 50), tns - 0.1, 0.2, x=1080),
             T("10:00", 1150, 130, tns + 0.3, size=60, cv=True)]
    return dict(items=items, poses=[[S(28), "hips"], [tk, "pointL"], [tt, "pointLlow"], [tnw, "shrug"], [twi, "wow"]])

def b26():
    o = S(30) - 0.1
    tm = A(29, "Maskotka jedzie"); tc = A(29, "Czterdzieści"); tw = A(29, "Wyjmuje"); tcz = A(29, "czarny ekran"); tb = A(29, "Bateria"); tl = A(29, "Ładowarka")
    tp = A(30, "Pierwsze pięć"); tsp = A(30, "Sprawdza"); tcn = A(30, "Czyta naklejkę"); tdr = A(30, "Dwa razy"); tls = A(30, "Liczy słupy")
    items = [FADE("vig", S(29) - 0.2, 0.8),
             T("krótka historia", 150, 20, S(29) + 0.05, size=70, cls="dim", cv=True),
             *icon(wagon(120, 200, 1180, 540), tm - 0.2, 0.4, x=700),
             T("40 min drogi", 900, 110, tc - 0.05, size=66, cls="y", cv=True),
             D(phone(240, 300, 120, 200), tw - 0.1, 0.3, CH, 6, x=300, out=o),
             D(rect(254, 322, 92, 140), tcz - 0.1, 0.3, "rgba(10,10,10,.9)", 60, x=300, snd=None, out=o),
             *icon(battery(400, 330, 140, 70), tb - 0.1, 0.25, x=470, out=o),
             T("0%", 420, 420, tb + 0.3, size=56, cls="r", cv=True, out=o),
             D(charger(900, 320), tl - 0.1, 0.35, CH, 5, x=900, out=o),
             T("w domu", 990, 300, tl + 0.5, size=44, cls="dim", out=o),
             # F30
             T("pierwsze 5 minut:", 220, 280, tp - 0.05, size=48),
             POP("katastrofa", 220, 340, tp + 0.9, size=84, cls="r"),
             D("M260 520 C280 480 320 480 340 520 M380 520 C400 480 440 480 460 520", tsp - 0.05, 0.3, CH, 5, x=360),
             D(rect(760, 290, 180, 110) + " M780 320 L920 320 M780 350 L900 350 M780 380 L880 380", tcn - 0.1, 0.3, CH, 4, x=850),
             T("×2", 970, 300, tdr - 0.05, size=70, cls="y", cv=True),
             D(poles(800, 420, 4, 110), tls - 0.1, 0.6, CH, 4, x=1000, snd=None),
             CNT(1060, 560, 19, tls + 0.3, 1.4, size=70, pre="", suf="…")]
    return dict(items=items, poses=[[S(29), "hips"], [tw, "think"], [tb, "facepalm"], [S(30), "hips"], [tsp, "shrug"], [tls, "pointL"]], shakes=[[tp + 0.95, 3]])

def b27():
    tp = A(31, "Potem coś"); tpa = A(31, "Patrzy"); tm = A(31, "Myśli płyną"); ti = A(31, "I nagle"); tw = A(31, "wpada")
    tws = A(32, "Wysiada"); tn = A(32, "I z naładowaną")
    o = tws - 0.25
    items = [FADE("vig", S(31) - 0.2, 0.8),
             T("potem coś się zmienia…", 150, 30, tp - 0.05, size=72, cls="dim", cv=True, out=o),
             D(rect(200, 200, 700, 380), tpa - 0.4, 0.4, CH, 6, x=550, out=o),
             D(smooth([(220, 500), (380, 470), (560, 510), (720, 470), (880, 500)]), tpa + 0.1, 0.5, CH, 5, x=550, snd=None, out=o),
             D(cloud(420, 300, 200, 90), tpa + 0.6, 0.35, CH, 5, x=420, snd=None, out=o),
             D(cloud(700, 330, 160, 70), tpa + 1.0, 0.35, CH, 5, x=700, snd=None, out=o),
             T("myśli płyną same", 960, 230, tm - 0.05, size=56, out=o),
             D(rect(960, 370, 240, 70), ti - 0.1, 0.25, CH, 4, x=1080, out=o, snd=None),
             T("stacja", 1010, 375, ti + 0.1, size=40, cls="dim", out=o, snd=False),
             *icon(bulb(1080, 640), tw - 0.15, 0.3, color=YL, x=1080, out=o),
             T("pomysł!", 820, 680, tw + 0.4, size=64, cls="y", cv=True, out=o),
             # F32
             D("M150 780 L1300 780", tws - 0.05, 0.4, CH, 6, x=700),
             D(phone(300, 470, 120, 200), tws + 0.3, 0.3, CH, 6, x=360),
             T("0%", 320, 540, tws + 0.8, size=56, cls="r", cv=True),
             *icon(battery(700, 380, 320, 130, 1.0), tn - 0.1, 0.3, color=YL, x=860),
             POP("100%", 760, 540, tn + 0.5, size=100, cls="y")]
    return dict(items=items, poses=[[S(31), "hips"], [tpa, "think"], [tw, "idea"], [S(32), "hips"], [tn, "wow"]], jumps=[tn + 0.6])

def b28():
    tl = A(33, "Ukryta lekcja"); tk = A(33, "kiedy przestajesz"); to = A(33, "ona w końcu"); tw = A(33, "wyjmować")
    items = [T("ukryta lekcja:", 150, 50, tl - 0.05, size=84, cls="y", cv=True),
             T("kiedy przestajesz wkładać", 150, 170, tk - 0.05, 0.8, size=110, cv=True),
             T("coś do głowy,", 150, 290, tk + 1.0, 0.6, size=110, cv=True),
             T("ona w końcu zaczyna", 150, 460, to - 0.05, 0.8, size=104, cls="y", cv=True),
             T("coś z siebie wyjmować.", 150, 580, tw - 1.0, 0.8, size=104, cls="y", cv=True),
             *icon(bulb(1200, 820), tw - 0.6, 0.25, color=YL, x=1220)]
    return dict(items=items, poses=[[S(33), "hips"], [tk, "think"], [to, "heart"], [tw, "wow"]], cam=[[S(33), 1.04, 760, 420, 5.0]])

def b29():
    tn = A(34, "Następnym razem"); tz = A(34, "zatrzymaj"); tt = A(34, "trzy minuty"); tnx = A(34, "A w następnym"); td = A(34, "dlaczego obiecujesz"); tj = A(34, "od jutra")
    items = [T("ręka do kieszeni?", 150, 40, tn + 0.3, size=70, cv=True),
             POP("stop: 3 minuty", 150, 140, tz - 0.05, size=90, cls="y"),
             *icon(puppy(380, 520, 1.1), tn - 0.05, 0.3, x=380),
             D("M560 450 L680 420", tn + 1.0, 0.3, YL, 9, x=620, snd=None),
             *icon(timer(860, 440, 60), tt - 0.2, 0.2, x=860),
             T("w następnym odcinku:", 150, 650, tnx - 0.05, size=48, cls="dim"),
             T("dlaczego obiecujesz sobie,", 150, 720, td - 0.05, size=56, cls="y"),
             T("że od jutra będzie inaczej?", 150, 790, tj - 0.6, size=56, cls="y"),
             D(calendar_page(880, 580, 220, 240), td + 0.4, 0.35, CH, 6, x=990),
             T("JUTRO", 905, 660, td + 0.9, size=48, cv=True),
             D(alien_hat(1210, 720), tj - 0.1, 0.4, CH, 6, x=1210)]
    return dict(items=items, poses=[[S(34), "hips"], [tz, "pointL"], [tnx, "pointLlow"], [tj, "think"]])

BUILD = [("b01", 1, b01), ("b02", 2, b02), ("b03", 3, b03), ("b04", 4, b04), ("b05", 5, b05), ("b06", 6, b06), ("b07", 7, b07),
         ("b08", 8, b08), ("b09", 9, b09), ("b10", 10, b10), ("b11", 11, b11), ("b12", 12, b12), ("b13", 13, b13), ("b14", 14, b14),
         ("b15", 16, b15), ("b16", 17, b16), ("b17", 18, b17), ("b18", 19, b18), ("b19", 21, b19), ("b20", 22, b20), ("b21", 23, b21),
         ("b22", 25, b22), ("b23", 26, b23), ("b24", 27, b24), ("b25", 28, b25), ("b26", 30, b26), ("b27", 32, b27), ("b28", 33, b28), ("b29", 34, b29)]

def build():
    boards, start = [], 0.0
    for name, last, fn in BUILD:
        kw = fn()
        items = [i for i in kw.pop("items") if i]
        moves_end = max([m[1] for m in kw.get("moves", [])] + [0])
        es = max(E(last) + 0.06, te(items) + 0.35, moves_end + 0.05)
        erase = [round(es, 3), round(es + 0.68, 3)]
        end = round(es + 0.72, 3)
        boards.append(Board(name, round(start, 3), end, items, erase=erase, **kw))
        start = end
    out = Board("outro", start, start + 8.0,
                [T("ukryta lekcja", 150, 140, start + 0.3, size=130, cls="y", cv=True), T("do zobaczenia w następnym odcinku.", 155, 300, start + 1.0, size=56, cls="dim"),
                 *icon(puppy(800, 700, 1.1), start + 1.4, 0.35, x=800),
                 D("M980 640 L1120 600", start + 2.8, 0.3, YL, 9, x=1050)],
                poses=[[start, "hips"], [start + 0.6, "wave"], [start + 4.5, "hips"]], fadeOut=1.2)
    boards.append(out)
    return boards

if __name__ == "__main__":
    for b in build():
        print(f"{b.name:6s} {b.start:7.2f} → {b.end:7.2f} ({b.end - b.start:5.2f}s) erase {b.erase}")
