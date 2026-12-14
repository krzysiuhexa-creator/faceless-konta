"""Plansze odcinka 6 („dlaczego zapominasz to, czego się uczyłeś”) – metafora: studnia z wiadrem.
Czytanie notatek = zaglądanie do studni (widzisz wodę, więc wydaje ci się, że ją masz),
przypominanie sobie = wyciąganie wiadra na linie (każde wyciągnięcie wzmacnia linę). Czasy przypięte do słów lektora."""
import json, random, re, math
from engine import *

TL = json.load(open("/home/claude/faceless/yt/odc6/timeline.json"))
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

random.seed(66)

# ─────────── rysunki kredą tylko pod ten odcinek ───────────
def rect(x, y, w, h):
    return f"M{x} {y} L{x+w} {y} L{x+w} {y+h} L{x} {y+h} Z"
def person(cx, cy, s=1.0):
    """sylwetka-ikonka (osoba historyczna / badacz): głowa + tułów w marynarce"""
    q = lambda v: round(v * s)
    return (ell(cx, cy - q(70), q(30), q(30)) + f" M{cx-q(60)} {cy+q(60)} C{cx-q(60)} {cy-q(10)} {cx-q(40)} {cy-q(30)} {cx} {cy-q(30)} "
            f"C{cx+q(40)} {cy-q(30)} {cx+q(60)} {cy-q(10)} {cx+q(60)} {cy+q(60)} M{cx} {cy-q(30)} L{cx-q(14)} {cy+q(20)} M{cx} {cy-q(30)} L{cx+q(14)} {cy+q(20)}")
def stick(cx, cy, s=1.0):
    q = lambda v: round(v * s)
    return (f"M{cx-q(18)} {cy-q(60)} a{q(18)} {q(18)} 0 1 1 {q(36)} 0 a{q(18)} {q(18)} 0 1 1 {-q(36)} 0 M{cx} {cy-q(42)} L{cx} {cy+q(10)} "
            f"M{cx-q(28)} {cy-q(20)} L{cx+q(28)} {cy-q(20)} M{cx} {cy+q(10)} L{cx-q(18)} {cy+q(46)} M{cx} {cy+q(10)} L{cx+q(18)} {cy+q(46)}")
def desk(x, y, w=620):
    return f"M{x} {y} L{x+w} {y} M{x+30} {y} L{x+30} {y+170} M{x+w-30} {y} L{x+w-30} {y+170} M{x+30} {y+60} L{x+180} {y+60}"
def lamp2(x, y):
    """lampka biurkowa: podstawa, ramię, klosz"""
    return [f"M{x-50} {y} L{x+50} {y} M{x} {y} L{x+30} {y-110} L{x-20} {y-190}",
            f"M{x-20} {y-190} L{x-90} {y-150} L{x+10} {y-230} Z"]
def openbook(x, y, w=420, h=260):
    m = x + w / 2
    return [f"M{x} {y+20} C{x+w*0.2:.0f} {y-10} {m-30:.0f} {y} {m:.0f} {y+24} C{m+30:.0f} {y} {x+w*0.8:.0f} {y-10} {x+w} {y+20} "
            f"L{x+w} {y+h} C{x+w*0.8:.0f} {y+h-30} {m+30:.0f} {y+h-20} {m:.0f} {y+h+4} C{m-30:.0f} {y+h-20} {x+w*0.2:.0f} {y+h-30} {x} {y+h} Z M{m:.0f} {y+24} L{m:.0f} {y+h+4}",
            " ".join(f"M{x+30} {y+60+i*38} L{m-30:.0f} {y+60+i*38} M{m+30:.0f} {y+60+i*38} L{x+w-30} {y+60+i*38}" for i in range(5))]
def hl_line(x, y, w):
    return f"M{x} {y} L{x+w} {y}"
def bench(x, y, w=500):
    return f"M{x} {y} L{x+w} {y} L{x+w-40} {y-40} L{x+40} {y-40} Z M{x+60} {y} L{x+60} {y+120} M{x+w-60} {y} L{x+w-60} {y+120}"
def paper(x, y, w=380, h=480):
    return f"M{x} {y} L{x+w-60} {y} L{x+w} {y+60} L{x+w} {y+h} L{x} {y+h} Z M{x+w-60} {y} L{x+w-60} {y+60} L{x+w} {y+60}"
def closedbook(x, y, w=300, h=200):
    return [f"M{x} {y} L{x+w} {y} L{x+w} {y+h} L{x} {y+h} Z M{x+24} {y} L{x+24} {y+h}",
            f"M{x+w-60} {y} L{x+w-60} {y+80} L{x+w-44} {y+64} L{x+w-28} {y+80} L{x+w-28} {y}"]
def well(cx, top, w=380, h=430):
    """studnia w przekroju: cembrowina z kamieni u góry, ściany w dół, woda na dnie"""
    x0, x1 = cx - w / 2, cx + w / 2
    walls = f"M{x0:.0f} {top} L{x0:.0f} {top+h} M{x1:.0f} {top} L{x1:.0f} {top+h} M{x0:.0f} {top+h} L{x1:.0f} {top+h}"
    stones = ""
    for r in range(2):
        yy = top - 46 * (r + 1)
        off = 0 if r == 0 else 40
        xx = x0 - 30 + off
        while xx < x1 + 30 - 60:
            stones += f"M{xx:.0f} {yy+46} L{xx:.0f} {yy} L{xx+78:.0f} {yy} L{xx+78:.0f} {yy+46} "
            xx += 82
    bricks = " ".join(f"M{x0+8:.0f} {top+60+i*80} L{x0+40:.0f} {top+60+i*80} M{x1-40:.0f} {top+100+i*80} L{x1-8:.0f} {top+100+i*80}" for i in range(4) if top + 100 + i * 80 < top + h - 20)
    return [walls, stones, bricks]
def water(cx, y, w=360):
    pts = [(round(cx - w / 2 + w * i / 16), round(y + (10 if i % 2 else -10))) for i in range(17)]
    return smooth(pts)
def sparkle(cx, cy, r=24):
    return f"M{cx-r} {cy} L{cx+r} {cy} M{cx} {cy-r} L{cx} {cy+r} M{cx-r*0.6:.0f} {cy-r*0.6:.0f} L{cx+r*0.6:.0f} {cy+r*0.6:.0f} M{cx+r*0.6:.0f} {cy-r*0.6:.0f} L{cx-r*0.6:.0f} {cy+r*0.6:.0f}"
def winch(cx, top, w=420):
    """kołowrót nad studnią: dwa słupki, wałek z korbą, daszek"""
    x0, x1 = cx - w / 2, cx + w / 2
    return [f"M{x0:.0f} {top} L{x0:.0f} {top-260} M{x1:.0f} {top} L{x1:.0f} {top-260} M{x0-40:.0f} {top-240} L{cx} {top-340} L{x1+40:.0f} {top-240}",
            f"M{x0:.0f} {top-170} L{x1:.0f} {top-170} " + ell(cx, top - 170, 26, 26) + f" M{x1:.0f} {top-170} L{x1+60:.0f} {top-170} L{x1+60:.0f} {top-120}"]
def bucket(cx, cy, s=1.0):
    q = lambda v: round(v * s)
    return (f"M{cx-q(50)} {cy-q(40)} L{cx+q(50)} {cy-q(40)} L{cx+q(38)} {cy+q(46)} L{cx-q(38)} {cy+q(46)} Z "
            f"M{cx-q(50)} {cy-q(40)} C{cx-q(50)} {cy-q(100)} {cx+q(50)} {cy-q(100)} {cx+q(50)} {cy-q(40)} M{cx-q(46)} {cy-q(12)} L{cx+q(46)} {cy-q(12)}")
def otter(cx, cy):
    """wydra na plecach z kamyczkiem"""
    return [f"M{cx-130} {cy} C{cx-120} {cy-50} {cx+80} {cy-60} {cx+120} {cy-20} C{cx+150} {cy+5} {cx+120} {cy+30} {cx+90} {cy+20} "
            f"C{cx+20} {cy+40} {cx-80} {cy+40} {cx-130} {cy} Z M{cx-130} {cy} C{cx-170} {cy-10} {cx-200} {cy+20} {cx-220} {cy+10}",
            ell(cx + 128, cy - 34, 34, 30) + f" M{cx+120} {cy-40} a4 4 0 1 1 0.1 0 M{cx+142} {cy-40} a4 4 0 1 1 0.1 0 M{cx+40} {cy-50} L{cx+20} {cy-80} M{cx+70} {cy-48} L{cx+60} {cy-82}"]
def curve(x0, y0, x1, y1, flat=0.45):
    """krzywa zapominania: stromo w dół, potem płasko"""
    pts = []
    for i in range(41):
        u = i / 40
        v = flat + (1 - flat) * math.exp(-6 * u)
        pts.append((round(x0 + (x1 - x0) * u), round(y1 - (y1 - y0) * v)))
    return smooth(pts)
def axes(x0, y0, x1, y1):
    return f"M{x0} {y0} L{x0} {y1} L{x1} {y1} M{x0-16} {y0+26} L{x0} {y0} L{x0+16} {y0+26} M{x1-26} {y1-16} L{x1} {y1} L{x1-26} {y1+16}"
def drawer(x, y, w=380, h=200, full=True):
    d = rect(x, y, w, h) + f" M{x+w/2-40:.0f} {y+h/2:.0f} L{x+w/2+40:.0f} {y+h/2:.0f}"
    return d
def rope(x, y0, y1, k=0):
    """lina: k=0 nitka, 1 sznurek, 2 gruba (skręty)"""
    if k == 0: return f"M{x} {y0} L{x} {y1}"
    d = f"M{x-k*7} {y0} L{x-k*7} {y1} M{x+k*7} {y0} L{x+k*7} {y1} "
    n = int((y1 - y0) / 30)
    for i in range(n):
        y = y0 + 15 + i * 30
        d += f"M{x-k*7} {y} L{x+k*7} {y+16} "
    return d
def fray(x, y):
    return f"M{x} {y} l-20 30 M{x} {y} l18 34 M{x} {y+10} l-6 40 M{x+4} {y+6} l30 18"
def clock(cx, cy, r=60):
    return [ell(cx, cy, r, r), f"M{cx} {cy} L{cx} {cy-r*0.7:.0f} M{cx} {cy} L{cx+r*0.5:.0f} {cy}"]
def hourglass(cx, cy):
    return [f"M{cx-50} {cy-80} L{cx+50} {cy-80} M{cx-50} {cy+80} L{cx+50} {cy+80} M{cx-40} {cy-80} C{cx-40} {cy-20} {cx} {cy-10} {cx} {cy} C{cx} {cy+10} {cx+40} {cy+20} {cx+40} {cy+80} "
            f"M{cx+40} {cy-80} C{cx+40} {cy-20} {cx} {cy-10} {cx} {cy} C{cx} {cy+10} {cx-40} {cy+20} {cx-40} {cy+80}",
            f"M{cx-24} {cy+76} C{cx-10} {cy+50} {cx+10} {cy+50} {cx+24} {cy+76} M{cx} {cy+4} L{cx} {cy+50}"]
def cards_stack(x, y):
    return " ".join(rect(x + i * 14, y - i * 14, 220, 140) for i in range(3))
def cup(cx, cy, s=1.0):
    q = lambda v: round(v * s)
    return (f"M{cx-q(46)} {cy-q(40)} L{cx+q(46)} {cy-q(40)} L{cx+q(36)} {cy+q(30)} L{cx-q(36)} {cy+q(30)} Z M{cx+q(44)} {cy-q(24)} "
            f"C{cx+q(80)} {cy-q(24)} {cx+q(80)} {cy+q(14)} {cx+q(38)} {cy+q(16)} M{cx-q(80)} {cy+q(40)} L{cx+q(80)} {cy+q(40)}")
def steam(cx, cy):
    return f"M{cx-14} {cy} C{cx-26} {cy-16} {cx-2} {cy-28} {cx-14} {cy-48} M{cx+14} {cy} C{cx+2} {cy-16} {cx+26} {cy-28} {cx+14} {cy-48}"
def waiter(cx, cy, s=1.0):
    q = lambda v: round(v * s)
    return (stick(cx, cy, s) + f" M{cx+q(28)} {cy-q(20)} L{cx+q(50)} {cy-q(40)} M{cx+q(34)} {cy-q(62)} L{cx+q(70)} {cy-q(62)} L{cx+q(70)} {cy-q(30)} L{cx+q(34)} {cy-q(30)} Z "
            f"M{cx-q(12)} {cy-q(38)} L{cx} {cy-q(30)} L{cx+q(12)} {cy-q(38)}")
def cap(cx, cy):
    return f"M{cx-22} {cy-74} C{cx-22} {cy-100} {cx+22} {cy-100} {cx+22} {cy-74} Z M{cx+18} {cy-76} L{cx+50} {cy-74}"
def chair(x, y):
    return f"M{x} {y} L{x} {y-200} M{x} {y-90} L{x+120} {y-90} L{x+120} {y} M{x+120} {y-90} L{x+120} {y-90}"
def phone2(x, y, w=110, h=200):
    r = 18
    return (f"M{x+r} {y} L{x+w-r} {y} Q{x+w} {y} {x+w} {y+r} L{x+w} {y+h-r} Q{x+w} {y+h} {x+w-r} {y+h} L{x+r} {y+h} Q{x} {y+h} {x} {y+h-r} "
            f"L{x} {y+r} Q{x} {y} {x+r} {y} Z M{x+w/2-20:.0f} {y+h-16} L{x+w/2+20:.0f} {y+h-16}")
def kalendarz5(x, y, cw=150, chh=90):
    d = ""
    for r in range(6):
        d += f"M{x} {y+r*chh} L{x+5*cw} {y+r*chh} "
    for c in range(6):
        d += f"M{x+c*cw} {y} L{x+c*cw} {y+5*chh} "
    return d
def thumb_up(cx, cy):
    return (f"M{cx-60} {cy-10} L{cx-60} {cy+70} L{cx-30} {cy+70} L{cx-30} {cy-10} Z M{cx-30} {cy-4} L{cx-6} {cy-60} C{cx+2} {cy-90} {cx+30} {cy-80} {cx+20} {cy-40} "
            f"L{cx+14} {cy-14} L{cx+60} {cy-14} C{cx+80} {cy-14} {cx+80} {cy+10} {cx+64} {cy+14} C{cx+80} {cy+22} {cx+76} {cy+44} {cx+58} {cy+46} "
            f"C{cx+70} {cy+56} {cx+64} {cy+72} {cx+44} {cy+72} L{cx-30} {cy+70}")
def ruler(x0, x1, y):
    d = rect(x0, y - 24, x1 - x0, 48) + " "
    n = int((x1 - x0) / 30)
    for i in range(1, n):
        d += f"M{x0+i*30} {y-24} L{x0+i*30} {y-(4 if i % 5 else -8)} "
    return d

# ─────────── plansze ───────────
def b01():
    tw = A(1, "Wieczór"); tc = A(1, "Czytasz"); t1 = A(1, "Raz"); t2 = A(1, "Drugi"); t3 = A(1, "Trzeci"); tz = A(1, "Zakreślasz")
    lp = lamp2(1180, 690)
    items = [T("wieczór przed egzaminem", 150, 50, max(0.15, tw - 0.05), size=86, cv=True),
             D(desk(150, 690, 1130), max(0.2, tw + 0.2), 0.5, CH, 7, x=700),
             *icon(lp, tw + 0.5, 0.3, x=1180),
             D("M1090 470 L1010 640 M1130 470 L1110 640 M1050 450 L900 600", tw + 1.2, 0.3, YL, 4, x=1080, snd=None),
             *icon(openbook(380, 410, 460, 250), tc - 0.1, 0.35, x=610),
             POP("×1", 230, 220, t1 - 0.05, size=96, cls="dim", thud=0.4),
             POP("×2", 400, 220, t2 - 0.05, size=96, cls="dim", thud=0.4),
             POP("×3", 570, 220, t3 - 0.05, size=96, thud=0.5),
             *[D(hl_line(410 if i % 2 == 0 else 630, 470 + (i // 2) * 38, 170), tz + 0.15 + i * 0.12, 0.12, "rgba(245,197,66,.55)", 26, x=610, snd=None) for i in range(10)],
             T("na żółto prawie wszystko", 760, 240, tz + 0.1, size=56, cls="y")]
    return dict(items=items, poses=[[0, "hips"], [tc, "think"], [t1, "pointL"], [tz, "pointLlow"]], fadeIn=0.4, resid_static=False,
                cam=[[tz + 0.2, 1.06, 610, 520, 1.5]])

def b02():
    tp = A(2, "przychodzi spokój"); tws = A(2, "Wszystko jest"); tk = A(2, "Kiwasz"); tz = A(2, "znam, znam"); tt = A(2, "to też")
    items = [T("i nagle…", 150, 60, S(2) - 0.05, size=76, cls="dim", cv=True),
             POP("spokój.", 420, 40, tp - 0.05, size=130, cls="y"),
             T("wszystko jest jasne", 150, 230, tws - 0.05, size=72),
             D(sparkle(860, 270, 30), tws + 0.6, 0.25, YL, 6, x=860, snd=None)]
    for i in range(3):
        x = 230 + i * 330
        t = (tz if i < 2 else tt) + (0.45 * i if i < 2 else 0) - 0.05
        items += [D(rect(x - 110, 420, 220, 290), tk - 0.2 + i * 0.25, 0.3, CH, 6, x=x, snd="draw" if i == 0 else None),
                  D(" ".join(f"M{x-80} {470+k*40} L{x+80} {470+k*40}" for k in range(5)), tk + 0.15 + i * 0.25, 0.3, CH, 3, x=x, snd=None),
                  D(check(x - 40, 760, 2.2), t, 0.25, YL, 9, x=x, snd=None),
                  T("znam" if i < 2 else "to też", x, 790, t + 0.05, size=48, cls="y", cx=True)]
    return dict(items=items, poses=[[S(2), "hips"], [tp, "heart"], [tk, "think"], [tz, "pointLlow"], [tt, "wow"]], jumps=[tt + 0.3])

def b03():
    tr = A(3, "Rano"); tpa = A(3, "Patrzysz"); tpu = A(3, "I pustka"); tpm = A(3, "Pamiętasz"); tl = A(3, "lewy górny"); tzz = A(3, "żółty zakreślacz"); ta = A(3, "Ale samej")
    items = [T("rano. sala egzaminacyjna.", 150, 50, tr - 0.05, size=76, cv=True),
             D(paper(170, 200, 360, 520), tpa - 0.2, 0.4, CH, 6, x=350),
             T("1.  ?", 210, 250, tpa + 0.3, size=72, cv=True),
             D(" ".join(f"M210 {390+i*50} L480 {390+i*50}" for i in range(6)), tpa + 0.6, 0.4, CH, 3, x=350, snd=None),
             POP("pustka.", 640, 200, tpu - 0.05, size=140, cls="r", thud=0.8),
             D(ell(900, 470, 160, 70), tpu + 0.3, 0.45, CH, 6, x=900, snd=None),
             T("…", 870, 420, tpu + 0.7, size=80, cls="dim", cv=True),
             T("pamiętasz, gdzie to było:", 620, 600, tpm - 0.05, size=52),
             D(rect(640, 680, 220, 150), tl - 0.1, 0.3, CH, 5, x=750, snd=None),
             D(rect(650, 690, 90, 40), tzz - 0.1, 0.3, "rgba(245,197,66,.6)", 14, x=700, snd=None),
             T("lewy górny róg", 890, 700, tl + 0.1, size=44, cls="dim"),
             T("ale odpowiedzi brak.", 890, 770, ta - 0.05, size=52, cls="y")]
    return dict(items=items, poses=[[S(3), "hips"], [tpa, "think"], [tpu, "facepalm"], [tpm, "think"], [ta, "shrug"]], shakes=[[tpu + 0.05, 4]])

def b04():
    ta = A(4, "Albo książka"); tm = A(4, "miesiąc temu"); tk = A(4, "Ktoś pyta"); tt = A(4, "A ty"); tn = A(4, "dobra była")
    items = [T("albo książka…", 150, 60, ta - 0.05, size=86, cv=True),
             *icon(closedbook(200, 260, 340, 230), ta + 0.4, 0.3, x=370),
             T("skończona miesiąc temu", 170, 530, tm - 0.05, size=46, cls="dim"),
             D(stick(860, 560, 1.7), tk - 0.3, 0.35, CH, 7, x=860),
             BUB("o czym była?", 720, 200, tk - 0.05),
             BUB("no…", 1010, 350, tt + 0.1),
             POP("dobra była.", 700, 660, tn - 0.05, size=110, cls="y")]
    return dict(items=items, poses=[[S(4), "hips"], [ta, "pointL"], [tk, "think"], [tt, "shrug"], [tn, "facepalm"]])

def b05():
    t0 = S(5); td = A(5, "dlaczego"); tj = A(5, "I jak"); tw = A(5, "wtorku")
    items = [T("dziś:", 150, 70, t0 - 0.05, size=60, cls="dim"),
             T("dlaczego zapominasz to,", 150, 140, td - 0.05, 0.6, size=118, cv=True),
             T("czego się uczyłeś?", 150, 270, A(5, "czego") - 0.05, 0.6, size=118, cls="y", cv=True),
             *icon([rect(190, 600, 230, 160) + " M305 600 L305 760"], tj - 0.3, 0.35, x=300),
             D(birds(330, 570, 3), tj + 0.1, 0.6, CH, 5, x=400, snd=None),
             T("i jak to zatrzymać", 600, 470, tj - 0.05, size=62),
             D(rect(620, 600, 280, 200) + " M620 650 L900 650", tw - 0.4, 0.3, CH, 6, x=760),
             T("WTOREK", 650, 680, tw - 0.35, size=64, cv=True),
             D("M630 790 L890 610", tw + 0.1, 0.2, RED, 9, x=760, snd=None)]
    return dict(items=items, poses=[[t0, "hips"], [td, "wave"], [tj, "idea"], [tw, "pointLlow"]], cam=[[t0, 1.04, 700, 420, 2.5]])

def birds(x, y, n=4):
    return " ".join(f"M{x+i*70} {y-i*40} q14 -16 28 0 q14 -16 28 0" for i in range(n))

def b06():
    ts = A(6, "słabą pamięć"); tz = A(6, "Zapominanie"); tpr = A(6, "Problem"); tm = A(6, "metodą"); tpo = A(6, "poczucie"); tw = A(6, "samą wiedzę")
    items = [T("słaba pamięć", 150, 60, ts - 0.1, size=96, cv=True),
             D("M140 130 L640 90", ts + 0.6, 0.25, RED, 10, x=390),
             T("zapominanie = normalna praca mózgu", 150, 200, tz - 0.05, size=56, cls="dim"),
             *icon(brain(1180, 230), tz + 0.4, 0.3, x=1180),
             T("problem:", 150, 320, tpr - 0.05, size=64, cv=True),
             POP("METODA", 380, 300, tm - 0.05, size=110, cls="y"),
             D(drawer(200, 470, 420, 220), tpo - 0.3, 0.4, CH, 7, x=410),
             T("POCZUCIE", 300, 500, tpo + 0.1, size=60, cv=True),
             D(" ".join(f"M{240+i*36} {680} L{240+i*36} {600 - (i % 3) * 20}" for i in range(10)), tpo + 0.5, 0.5, CH, 6, x=410, snd=None),
             D(drawer(760, 470, 420, 220), tw - 0.4, 0.4, CH, 7, x=970),
             T("WIEDZA", 880, 500, tw - 0.05, size=60, cls="y", cv=True),
             D("M820 670 L840 630", tw + 0.1, 0.15, YL, 6, x=830, snd=None),
             T("prawie pusto", 880, 720, tw + 0.15, size=44, cls="dim")]
    return dict(items=items, poses=[[S(6), "hips"], [ts, "shrug"], [tz, "idea"], [tm, "pointL"], [tw, "pointLlow"]])

def b07():
    tp = A(7, "Pierwszy"); th = A(7, "Hermann"); t18 = A(7, "1885"); ts = A(7, "na samym sobie"); tu = A(7, "Uczył się"); tw = A(7, "„wid”"); tz = A(7, "„zof”"); tsp = A(7, "sprawdzał")
    items = [T("pierwszy zmierzył zapominanie:", 150, 50, tp - 0.05, size=72, cv=True),
             D(person(300, 420, 1.8), th - 0.4, 0.45, CH, 7, x=300),
             T("Hermann Ebbinghaus", 300, 580, th + 0.2, size=48, cx=True),
             T("psycholog, Niemcy", 300, 640, th + 0.6, size=40, cls="dim", cx=True),
             POP("1885", 560, 170, t18 - 0.05, size=130, cls="y"),
             T("eksperyment na sobie", 560, 330, ts - 0.1, size=50),
             D(f"M480 330 C430 320 400 290 380 250 M370 280 L380 250 L404 270", ts + 0.3, 0.3, YL, 5, x=430, snd=None),
             D(rect(620, 450, 200, 110), tu - 0.1, 0.25, CH, 5, x=720),
             D(rect(860, 450, 200, 110), tw - 0.4, 0.25, CH, 5, x=960, snd=None),
             D(rect(1100, 450, 200, 110), tz - 0.4, 0.25, CH, 5, x=1200, snd=None),
             T("DAX", 660, 465, tu + 0.3, size=64, cv=True),
             T("WID", 905, 465, tw - 0.05, size=64, cls="y", cv=True),
             T("ZOF", 1145, 465, tz - 0.05, size=64, cls="y", cv=True),
             T("bez sensu – celowo", 640, 600, tu + 0.8, size=44, cls="dim"),
             *icon(hourglass(1000, 730), tsp - 0.2, 0.3, x=1000),
             T("ile zostaje?", 1080, 700, tsp + 0.1, size=56, cls="y")]
    return dict(items=items, poses=[[S(7), "hips"], [th, "pointL"], [t18, "wow"], [tu, "think"], [tsp, "pointLlow"]])

def b08():
    tw = A(8, "Wyszła"); td = A(8, "leci w dół"); tp = A(8, "powoli"); tn = A(8, "Najwięcej"); tg = A(8, "w pierwszych"); t15 = A(8, "W 2015"); tk = A(8, "Krzywa wyszła")
    x0, y0, x1, y1 = 260, 180, 1280, 700
    items = [T("krzywa zapominania", 150, 40, tw - 0.05, size=80, cv=True),
             D(axes(x0, y0, x1, y1), tw + 0.3, 0.5, CH, 6, x=700),
             T("pamięć", 160, 150, tw + 0.6, size=40, cls="dim"),
             T("20 min", 300, 720, tw + 0.9, size=36, cls="dim"),
             T("1 h", 470, 720, tw + 1.0, size=36, cls="dim"),
             T("1 dzień", 720, 720, tw + 1.1, size=36, cls="dim"),
             T("1 mies.", 1140, 720, tw + 1.2, size=36, cls="dim"),
             D(curve(x0 + 10, y0 + 30, x1 - 30, y1, 0.32), td - 0.2, 1.6, CH, 9, x=600),
             T("jak z górki", 620, 250, td + 0.2, size=52, cls="y"),
             T("…a potem płasko", 860, 460, tp - 0.05, size=52),
             D(rect(270, 200, 330, 495), tn - 0.05, 0.4, "rgba(245,197,66,.8)", 5, x=420, snd=None),
             T("najwięcej znika", 285, 610, tg - 0.1, size=38, cls="y"),
             POP("2015 · Amsterdam", 620, 110, t15 - 0.05, size=76, cls="y"),
             D(curve(x0 + 10, y0 + 46, x1 - 30, y1, 0.30), t15 + 0.9, 1.4, YL, 5, x=700, snd=None),
             T("prawie taka sama.", 800, 580, tk - 0.05, size=60, cls="y")]
    return dict(items=items, poses=[[S(8), "hips"], [tw, "pointL"], [td, "pointLlow"], [tn, "wow"], [t15, "pointL"], [tk, "think"]])

def b09():
    ta = A(9, "A teraz"); tw = A(9, "woda w studni"); tc = A(9, "Czytanie notatek"); twi = A(9, "Widzisz"); tb = A(9, "Błyszczy"); tj = A(9, "Jest blisko"); tm = A(9, "mam to")
    wl = well(560, 420, 420, 400)
    items = [T("obraz, który to tłumaczy:", 150, 40, ta - 0.05, size=72, cls="dim", cv=True),
             *icon(wl, ta + 0.9, 0.4, x=560),
             D(water(560, 780, 400), tw + 0.2, 0.5, YL, 7, x=560, snd=None),
             T("wiedza = woda w studni", 150, 150, tw - 0.05, size=66, cls="y"),
             T("czytanie notatek", 900, 300, tc - 0.05, size=56),
             T("= zaglądanie do środka", 900, 370, tc + 0.8, size=56),
             D("M880 420 C820 470 760 560 640 700 M650 664 L640 700 L676 690", tc + 1.3, 0.4, CH, 6, x=760, snd=None),
             *[D(sparkle(470 + i * 90, 740 - (i % 2) * 14, 18), tb - 0.15 + i * 0.12, 0.15, YL, 5, x=560, snd=None) for i in range(3)],
             T("błyszczy.", 900, 520, tb - 0.05, size=56, cls="y"),
             T("jest blisko.", 900, 600, tj - 0.05, size=56, cls="y"),
             BUB("mam to.", 980, 700, tm - 0.05)]
    return dict(items=items, poses=[[S(9), "hips"], [ta, "idea"], [tc, "pointL"], [twi, "pointLlow"], [tm, "heart"]],
                moves=[[tc + 0.2, tc + 1.4, MX, 1340], [tj, tj + 1.0, 1340, MX]])

def b10():
    ta = A(10, "Ale na egzaminie"); tt = A(10, "Trzeba ją"); tw = A(10, "Wiadrem"); tl = A(10, "na linie"); tr = A(10, "własnymi"); tn = A(10, "A tego")
    wl = well(560, 580, 380, 250)
    wn = winch(560, 580, 380)
    items = [T("na egzaminie nikt nie pyta,", 150, 40, ta - 0.05, size=66, cv=True),
             T("czy widziałeś wodę.", 150, 120, ta + 1.2, size=66, cv=True),
             *icon(wl, ta + 0.2, 0.25, x=560),
             D(water(560, 800, 340), ta + 0.9, 0.3, YL, 6, x=560, snd=None),
             POP("WYCIĄGNIJ", 860, 210, tt - 0.05, size=120, cls="y"),
             *icon(wn, tt + 0.4, 0.3, x=560),
             D(bucket(560, 730, 0.8), tw - 0.15, 0.35, CH, 7, x=560),
             D("M560 410 L560 670", tl - 0.15, 0.4, CH, 4, x=560, snd=None),
             T("wiadro · lina · ręce", 900, 380, tw - 0.05, size=56),
             T("przy czytaniu:", 900, 560, tn - 0.05, size=56, cls="dim"),
             POP("0 ćwiczeń", 900, 640, tn + 0.8, size=100, cls="r")]
    return dict(items=items, poses=[[S(10), "hips"], [ta, "shrug"], [tt, "pointL"], [tr, "give"], [tn, "facepalm"]])

def b11():
    ts = A(11, "sedno"); tk = A(11, "Każde wyciągnięcie"); twz = A(11, "wzmacnia linę"); tsam = A(11, "Kiedy sam"); tna = A(11, "następnym razem"); tps = A(11, "Psychologowie"); tef = A(11, "efektem testowania")
    items = [T("i tu jest sedno:", 150, 40, ts - 0.1, size=80, cv=True),
             D("M200 240 L1250 240", tk - 0.2, 0.5, CH, 6, x=700),
             D(rope(330, 240, 640, 0), tk + 0.3, 0.4, CH, 3, x=330),
             D(bucket(330, 690, 0.7), tk + 0.6, 0.25, CH, 6, x=330, snd=None),
             T("1. raz", 330, 750, tk + 0.4, size=42, cls="dim", cx=True),
             D(rope(700, 240, 640, 1), twz - 0.4, 0.4, CH, 5, x=700, snd=None),
             D(bucket(700, 690, 0.7), twz - 0.1, 0.25, CH, 6, x=700, snd=None),
             T("2. raz", 700, 750, twz - 0.3, size=42, cls="dim", cx=True),
             D(rope(1070, 240, 640, 2), twz + 0.4, 0.45, YL, 6, x=1070, snd=None),
             D(bucket(1070, 690, 0.7), twz + 0.8, 0.25, YL, 6, x=1070, snd=None),
             T("3. raz", 1070, 750, twz + 0.4, size=42, cls="y", cx=True),
             T("sam wydobywasz → potem łatwiej", 150, 120, tsam - 0.05, size=54),
             T("psychologowie:", 150, 830, tps - 0.05, size=48, cls="dim"),
             POP("EFEKT TESTOWANIA", 470, 800, tef - 0.05, size=96, cls="y")]
    return dict(items=items, poses=[[S(11), "hips"], [ts, "idea"], [tk, "pointL"], [tna, "pointLlow"], [tef, "wow"]], jumps=[tef + 0.2])

def b12():
    o = S(13) - 0.1
    t06 = A(12, "2006"); tr = A(12, "Henry"); tk = A(12, "Jeffrey"); tu = A(12, "z Uniwersytetu"); tst = A(12, "Studenci"); tw = A(12, "wydrach")
    tj = A(13, "Jedna grupa"); tdr = A(13, "Druga"); tz = A(13, "zamykała"); tza = A(13, "zapisywała"); tb = A(13, "Bez podpowiedzi")
    ob = openbook(220, 380, 360, 220)
    cb = closedbook(840, 380, 280, 180)
    items = [POP("2006", 150, 40, t06 - 0.05, size=130, cls="y", out=o),
             D(person(560, 310, 1.3), tr - 0.2, 0.35, CH, 6, x=560, out=o),
             T("Henry Roediger", 560, 430, tr + 0.3, size=44, cx=True, out=o),
             D(person(900, 310, 1.3), tk - 0.2, 0.35, CH, 6, x=900, out=o),
             T("Jeffrey Karpicke", 900, 430, tk + 0.3, size=44, cx=True, out=o),
             T("Washington University, St. Louis", 400, 500, tu - 0.05, size=44, cls="dim", out=o),
             D(paper(200, 580, 300, 250), tst - 0.1, 0.35, CH, 6, x=350, out=o),
             *icon(otter(940, 770), tw - 0.3, 0.35, x=940, out=o),
             T("„Wydry morskie”", 560, 590, tw + 0.2, size=50, cls="y", out=o),
             # F13
             D("M700 160 L700 820", tj - 0.3, 0.4, CH, 5, x=700),
             T("GRUPA A", 230, 170, tj - 0.05, size=66, cv=True),
             *icon(ob, tj + 0.4, 0.3, x=400),
             T("czyta jeszcze raz", 230, 660, tj + 0.6, size=48),
             T("GRUPA B", 800, 170, tdr - 0.05, size=66, cls="y", cv=True),
             *icon(cb, tz - 0.2, 0.25, x=980),
             D(paper(860, 600, 220, 200), tza - 0.1, 0.3, CH, 5, x=970),
             D(" ".join(f"M890 {650+i*36} L{1040 - (i % 2) * 40} {650+i*36}" for i in range(4)), tza + 0.3, 0.5, CH, 3, x=970, snd=None),
             T("zamyka i zapisuje", 820, 290, tza - 0.05, size=48, cls="y"),
             T("bez podpowiedzi", 1110, 640, tb - 0.05, size=40, cls="dim"),
             T("bez sprawdzania", 1110, 700, tb + 0.8, size=40, cls="dim")]
    return dict(items=items, poses=[[S(12), "hips"], [t06, "pointL"], [tw, "wow"], [S(13), "hips"], [tj, "pointL"], [tdr, "pointLlow"], [tb, "think"]])

def b13():
    o = S(15) - 0.1
    t5 = A(14, "Test po"); tw = A(14, "Wygrywa"); t81 = A(14, "Osiemdziesiąt"); t75 = A(14, "siedemdziesięciu"); tws = A(14, "Wszystko się")
    tty = A(15, "Ale tydzień"); tro = A(15, "role"); t42 = A(15, "czterdzieści dwa"); t56 = A(15, "pięćdziesiąt sześć"); tzg = A(15, "Zaglądanie")
    base = 730; k = 6.0
    items = [T("test po 5 minutach", 150, 40, t5 - 0.05, size=76, cv=True, out=o),
             *icon(clock(1150, 120, 56), t5 + 0.3, 0.3, x=1150, out=o),
             D("M200 730 L1250 730", t5 + 0.4, 0.4, CH, 6, x=700, out=o),
             BAR(330, base, 180, int(81 * k), t81 - 0.1, 0.6, out=o),
             CNT(330, base - int(81 * k) - 120, 81, t81 - 0.05, 0.6, size=96, pre="", out=o),
             BAR(760, base, 180, int(75 * k), t75 - 0.1, 0.6, out=o),
             CNT(760, base - int(75 * k) - 120, 75, t75 - 0.05, 0.6, size=96, pre="", out=o),
             T("czytanie", 330, 750, tw - 0.05, size=48, out=o),
             T("przypominanie", 730, 750, t75 + 0.3, size=48, cls="dim", out=o),
             POP("wygrywa!", 1000, 210, tw + 0.1, size=84, out=o),
             T("wszystko się zgadza?", 980, 350, tws - 0.05, size=48, cls="dim", out=o),
             # F15
             T("tydzień później", 150, 40, tty - 0.05, size=76, cls="y", cv=True),
             *icon(calendar(1080, 70, 180, 140), tty + 0.2, 0.25, x=1170),
             T("+7", 1130, 140, tty + 0.6, size=60, cls="y", cv=True),
             D("M200 730 L1250 730", tty + 0.3, 0.4, CH, 6, x=700, snd=None),
             POP("odwrócenie!", 500, 160, tro - 0.05, size=80, cls="r"),
             BAR(330, base, 180, int(42 * k), t42 - 0.2, 0.6),
             CNT(330, base - int(42 * k) - 120, 42, t42 - 0.05, 0.6, size=96, pre=""),
             BAR(760, base, 180, int(56 * k), t56 - 0.2, 0.6, yellow=True),
             CNT(760, base - int(56 * k) - 120, 56, t56 - 0.05, 0.6, size=96, pre=""),
             T("czytanie", 330, 750, t42 - 0.2, size=48, cls="dim"),
             T("przypominanie", 730, 750, t56 - 0.2, size=48, cls="y"),
             T("studnia wygrała", 1000, 380, tzg - 0.05, size=46, cls="dim"),
             T("tylko na krótko.", 1000, 450, tzg + 1.0, size=46, cls="y")]
    return dict(items=items, poses=[[S(14), "hips"], [tw, "pointL"], [tws, "shrug"], [S(15), "hips"], [tro, "wow"], [t56, "pointLlow"], [tzg, "think"]],
                shakes=[[tro, 4]])

def b14():
    td = A(16, "Dobra wiadomość"); tl = A(16, "linę możesz"); t3 = A(16, "trzy sposoby")
    names = ["zamknij i wyciągnij", "wróć w porę", "nie ufaj „umiem”"]
    items = [T("dobra wiadomość:", 150, 50, td - 0.05, size=80, cls="dim", cv=True),
             T("linę wzmocnisz sam.", 150, 160, tl - 0.05, size=96, cls="y", cv=True)]
    for i in range(3):
        x = 330 + i * 380
        items += [D(bucket(x, 540, 1.2), tl + 0.8 + i * 0.3, 0.3, CH, 7, x=x, snd="draw" if i == 0 else None),
                  POP(["I", "II", "III"][i], x - 22 - 12 * i, 300, t3 - 0.3 + i * 0.2, size=90, cls="y"),
                  T(names[i], x, 700, tl + 1.0 + i * 0.3, size=44, cx=True)]
    return dict(items=items, poses=[[S(16), "hips"], [td, "wave"], [tl, "idea"], [t3, "pointLlow"]])

def b15():
    oA = S(18) - 0.1; oB = S(19) - 0.1
    ts = A(17, "Sposób pierwszy"); tp = A(17, "Przeczytaj"); tz = A(17, "zamknij książkę"); tza = A(17, "zapisz"); tpo = A(17, "powiedz"); td = A(17, "Dopiero")
    tdr = A(18, "W drugim"); t14 = A(18, "czternastu"); ti = A(18, "Inna"); t3 = A(18, "trzy razy, a potem"); tpr = A(18, "trzy razy próbowała"); tpt = A(18, "Po tygodniu"); t40 = A(18, "czterdzieści"); t61 = A(18, "sześćdziesiąt")
    tm = A(19, "Mniej czytania"); tzd = A(19, "Zadanie"); tw = A(19, "weź jedną"); tdw = A(19, "przez dwie"); tl = A(19, "Luki")
    items = [T("sposób 1:", 150, 30, ts - 0.05, size=66, cls="dim", cv=True),
             T("zamknij i wyciągnij", 410, 30, ts + 0.5, size=90, cls="y", cv=True),
             # A
             *icon(openbook(200, 260, 360, 220), tp - 0.1, 0.25, x=380, out=oA),
             D("M600 380 L720 380 M690 360 L720 380 L690 400", tz - 0.3, 0.25, CH, 7, x=660, out=oA),
             *icon(closedbook(760, 290, 260, 170), tz - 0.05, 0.22, x=890, out=oA),
             POP("ZAMKNIJ", 760, 160, tz + 0.1, size=84, cls="y", out=oA),
             D(paper(240, 560, 300, 260), tza - 0.1, 0.3, CH, 5, x=390, out=oA),
             D(" ".join(f"M270 {610+i*40} L{480 - (i % 3) * 50} {610+i*40}" for i in range(5)), tza + 0.3, 0.6, CH, 3, x=390, snd=None, out=oA),
             T("zapisz", 580, 620, tza + 0.1, size=56, out=oA),
             T("albo powiedz na głos", 580, 700, tpo - 0.05, size=56, out=oA),
             T("dopiero potem sprawdź ✓", 580, 790, td - 0.05, size=52, cls="y", out=oA),
             # B
             T("drugi eksperyment", 150, 150, tdr - 0.05, size=56, cls="dim", out=oB),
             T("czytanie ~14×", 150, 260, t14 - 0.3, size=54, out=oB),
             D(" ".join(f"M{580+i*42} 250 L{586+i*42} 320" for i in range(14)), t14 - 0.1, 1.0, CH, 7, x=860, snd=None, out=oB),
             T("czytanie ~3×", 150, 420, ti - 0.05, size=54, cls="y", out=oB),
             D(" ".join(f"M{580+i*42} 410 L{586+i*42} 480" for i in range(3)), t3 - 0.2, 0.3, YL, 7, x=620, snd=None, out=oB),
             T("+ przypomnienie ×3", 740, 420, tpr - 0.05, size=54, cls="y", out=oB),
             T("po tygodniu:", 150, 580, tpt - 0.05, size=56, out=oB),
             POP("40%", 560, 560, t40 - 0.05, size=110, cls="dim", out=oB),
             T("vs", 790, 600, t40 + 0.8, size=60, cls="dim", out=oB),
             POP("61%", 890, 560, t61 - 0.05, size=130, cls="y", out=oB),
             # C
             POP("mniej czytania, więcej pamięci", 150, 150, tm - 0.05, size=76, cls="y"),
             T("zadanie na dziś:", 150, 290, tzd - 0.05, size=66, cls="y", cv=True),
             T("jedna rzecz, której się uczysz", 150, 380, tw - 0.05, size=52),
             *icon(timer(320, 620), tdw - 0.3, 0.3, x=320),
             POP("2:00", 410, 520, tdw + 0.1, size=90),
             D(paper(700, 480, 340, 320), tdw + 0.6, 0.35, CH, 5, x=870),
             D("M730 540 L960 540 M730 600 L900 600 M730 720 L940 720", tdw + 1.1, 0.5, CH, 3, x=870, snd=None),
             D(rect(730, 640, 200, 44) + " " + rect(730, 750, 200, 34), tl - 0.1, 0.3, YL, 4, x=830, snd=None),
             T("← luki", 1060, 640, tl + 0.2, size=52, cls="y"), T("do douczenia", 1060, 720, tl + 0.8, size=44, cls="dim")]
    return dict(items=items, poses=[[S(17), "hips"], [ts, "idea"], [tz, "pointL"], [tza, "pointLlow"], [S(18), "hips"], [t14, "think"], [t61, "wow"],
                                    [S(19), "hips"], [tm, "heart"], [tzd, "wave"], [tl, "pointL"]])

def timer(cx, cy, r=56):
    return [ell(cx, cy, r, r) + f" M{cx-14} {cy-r-16} L{cx+14} {cy-r-16} M{cx} {cy-r-16} L{cx} {cy-r}", f"M{cx} {cy} L{cx} {cy-r*0.7:.0f} M{cx} {cy} L{cx+r*0.5:.0f} {cy+r*0.25:.0f}"]

def b16():
    oA = S(21) - 0.1; oB = S(22) - 0.1
    ts = A(20, "Sposób drugi"); tw = A(20, "wróć"); tj = A(20, "Jedno"); tk = A(20, "krzywa"); tp = A(20, "Pytanie"); tkw = A(20, "kiedy wracać")
    t08 = A(21, "2008"); tc = A(21, "Nicholasa"); t13 = A(21, "tysiącu"); ti = A(21, "Im później"); tdl = A(21, "tym dłuższa"); tpt = A(21, "Przy teście"); tjp = A(21, "jedna piąta")
    tcz = A(22, "Czyli"); tpo = A(22, "powtórka po"); tju = A(22, "niż jutro"); tos = A(22, "ostatni wieczór"); tdu = A(22, "Dla uczciwości"); tza = A(22, "Zadanie"); tnc = A(22, "Nie czytanie"); twy = A(22, "Wyciąganie")
    x0, y0, x1, y1 = 260, 300, 1200, 760
    items = [T("sposób 2:", 150, 30, ts - 0.05, size=66, cls="dim", cv=True),
             T("wróć, zanim lina się przetrze", 410, 30, tw - 0.05, size=80, cls="y", cv=True),
             # A
             D(rope(700, 160, 520, 1), tj - 0.3, 0.4, CH, 5, x=700, snd=None, out=oA),
             D(fray(700, 420), tj + 0.3, 0.3, RED, 5, x=700, snd=None, out=oA),
             D(bucket(700, 600, 0.9), tj + 0.1, 0.3, CH, 6, x=700, out=oA),
             T("jedno wyciągnięcie to za mało", 150, 700, tj + 0.4, size=50, out=oA),
             D(axes(900, 190, 1300, 450), tk - 0.2, 0.35, CH, 4, x=1100, out=oA),
             D(curve(910, 210, 1290, 450, 0.3), tk + 0.1, 0.7, CH, 6, x=1100, snd=None, out=oA),
             POP("kiedy wracać?", 760, 790, tkw - 0.05, size=80, cls="y", out=oA),
             # B
             POP("2008", 150, 150, t08 - 0.05, size=120, cls="y", out=oB),
             T("Cepeda, Pashler i zespół", 470, 180, tc - 0.05, size=52, out=oB),
             D(" ".join(stick(220 + i * 80, 400 + (i % 2) * 20, 0.8) for i in range(12)), t13 - 0.4, 0.8, CH, 4, x=700, snd=None, out=oB),
             POP("1350+", 1120, 330, t13 + 0.3, size=90, cls="y", out=oB),
             T("później test → dłuższa przerwa", 150, 520, ti - 0.05, size=54, out=oB),
             D(ruler(200, 1200, 700), tpt - 0.3, 0.5, CH, 4, x=700, out=oB),
             D(rect(200, 676, 200, 48), tjp - 0.2, 0.4, YL, 9, x=300, snd=None, out=oB),
             T("1/5", 260, 600, tjp - 0.05, size=64, cls="y", cv=True, out=oB),
             T("TEST", 1130, 600, tpt + 0.3, size=60, cv=True, out=oB),
             # C
             T("egzamin za 5 tygodni:", 150, 140, tcz - 0.05, size=56),
             D(kalendarz5(180, 260, 130, 70), tcz + 0.4, 0.6, CH, 3, x=500),
             T("EGZAMIN", 715, 545, tcz + 1.1, size=34, cls="r"),
             D(ell(275, 365, 56, 28), tpo + 0.2, 0.3, YL, 6, x=275, snd=None),
             T("powtórka po tygodniu", 860, 280, tpo + 0.1, size=48, cls="y"),
             T("jutro", 860, 360, tju + 0.1, size=44, cls="dim"),
             D("M850 400 L980 370", tju + 0.5, 0.2, RED, 6, x=910, snd=None),
             T("ostatni wieczór", 1010, 360, tos - 0.05, size=44, cls="dim"),
             D("M1000 400 L1290 370", tos + 0.6, 0.2, RED, 6, x=1150, snd=None),
             T("dla uczciwości: kierunek, nie przepis", 150, 640, tdu - 0.05, size=48, cls="dim"),
             T("zadanie: 1 powtórka w kalendarzu", 150, 720, tza - 0.05, size=52),
             T("nie czytanie.", 150, 800, tnc - 0.05, size=56, cls="dim"),
             POP("WYCIĄGANIE.", 520, 780, twy - 0.05, size=96, cls="y")]
    return dict(items=items, poses=[[S(20), "hips"], [tw, "idea"], [tj, "pointL"], [tkw, "think"], [S(21), "hips"], [t08, "pointL"], [t13, "wow"], [tjp, "pointLlow"],
                                    [S(22), "hips"], [tpo, "pointL"], [tju, "shrug"], [tdu, "think"], [twy, "wow"]])

def b17():
    o = S(24) - 0.1
    ts = A(23, "Sposób trzeci"); tu = A(23, "„umiem”"); tt = A(23, "To najtrudniejsze"); tp = A(23, "przekonujące")
    tb = A(24, "W badaniu"); to = A(24, "oceniali"); tn = A(24, "Najbardziej pewni"); tc = A(24, "tylko czytali"); twy = A(24, "wypadli najgorzej")
    items = [T("sposób 3:", 150, 30, ts - 0.05, size=66, cls="dim", cv=True),
             T("nie ufaj uczuciu „umiem”", 410, 30, tu - 0.1, size=86, cls="y", cv=True),
             # A
             D(thumb_up(450, 450), tu + 0.4, 0.5, CH, 7, x=450, out=o),
             BUB("UMIEM!", 600, 330, tu + 0.8, out=o),
             T("najtrudniejsze", 300, 640, tt - 0.05, size=60, out=o),
             T("bo bardzo przekonujące", 300, 720, tp - 0.3, size=56, cls="dim", out=o),
             # B
             T("2006: ile zapamiętasz za tydzień?", 150, 160, tb - 0.05, size=56),
             D("M300 760 L300 280", to - 0.1, 0.4, CH, 6, x=300),
             T("pewność", 220, 230, to + 0.2, size=40, cls="dim"),
             *[T(str(7 - i), 250, 270 + i * 80, to + 0.3 + i * 0.05, size=36, cls="dim", snd=False) for i in range(7)],
             D("M320 384 L600 384", tn - 0.05, 0.4, CH, 8, x=460),
             T("tylko czytanie", 620, 360, tc - 0.1, size=48),
             D("M320 480 L520 480", tc + 0.3, 0.3, CH, 8, x=420, snd=None),
             T("przypominanie", 540, 456, tc + 0.6, size=48, cls="dim"),
             T("wynik po tygodniu:", 880, 560, twy - 0.7, size=46, cls="dim"),
             POP("NAJGORZEJ", 860, 620, twy - 0.05, size=100, cls="r")]
    return dict(items=items, poses=[[S(23), "hips"], [tu, "heart"], [tt, "think"], [S(24), "hips"], [tn, "pointL"], [twy, "facepalm"]],
                shakes=[[twy, 4]])

def b18():
    o = S(26) - 0.1
    ta = A(25, "A jak"); t09 = A(25, "2009"); tk = A(25, "Karpicke"); t177 = A(25, "sto"); tp = A(25, "Prawie"); twy = A(25, "ponowne"); tsp = A(25, "Sprawdzanie"); tn = A(25, "niecałe")
    tz = A(26, "Zadanie"); tzap = A(26, "zapisz"); tpo = A(26, "Potem porównaj"); tr = A(26, "Różnica"); tpm = A(26, "pomiar złudzenia")
    items = [T("a jak uczy się większość?", 150, 40, ta - 0.05, size=76, cv=True, out=o),
             POP("2009", 150, 150, t09 - 0.05, size=110, cls="y", out=o),
             T("Karpicke, Butler, Roediger", 450, 180, tk - 0.05, size=50, out=o),
             D(" ".join(stick(200 + i * 70, 400, 0.7) for i in range(12)), t177 - 0.3, 0.7, CH, 4, x=650, snd=None, out=o),
             T("177 studentów", 1010, 360, t177 + 0.3, size=44, cls="dim", out=o),
             T("czytam jeszcze raz", 150, 520, tp - 0.05, size=48, out=o),
             D(rect(600, 520, int(840 * 0.84), 60), twy - 0.3, 0.6, CH, 6, x=900, out=o),
             T("~84%", 1100, 600, twy + 0.2, size=64, cv=True, out=o),
             T("sprawdzam się", 150, 700, tsp - 0.05, size=48, cls="y", out=o),
             D(rect(600, 700, int(840 * 0.11), 60), tn - 0.2, 0.3, YL, 8, x=640, snd=None, out=o),
             POP("~11%", 720, 690, tn + 0.1, size=76, cls="y", out=o),
             # F26
             T("zadanie:", 150, 60, tz - 0.05, size=76, cls="y", cv=True),
             D(rect(180, 230, 420, 220), tzap - 0.2, 0.35, CH, 6, x=390),
             T("myślę:", 210, 260, tzap + 0.1, size=48, cls="dim"),
             T("9/10", 300, 330, tzap + 0.6, size=90, cv=True),
             D(rect(760, 230, 420, 220), tpo - 0.1, 0.35, CH, 6, x=970),
             T("naprawdę:", 790, 260, tpo + 0.2, size=48, cls="dim"),
             T("6/10", 880, 330, tpo + 0.7, size=90, cls="y", cv=True),
             D(ruler(390, 970, 560), tr - 0.1, 0.5, YL, 4, x=680, snd=None),
             POP("ZŁUDZENIE", 460, 640, tpm - 0.05, size=100, cls="y")]
    return dict(items=items, poses=[[S(25), "hips"], [ta, "think"], [twy, "pointL"], [tn, "wow"], [S(26), "hips"], [tz, "wave"], [tr, "pointLlow"], [tpm, "idea"]])

def b19():
    o = S(28) - 0.1
    tm = A(27, "Maskotka jedzie"); th = A(27, "Hiszpanii"); tt = A(27, "Tydzień"); tl = A(27, "listę"); tc = A(27, "czyta ją"); tk = A(27, "Kawa"); tr = A(27, "Rachunek"); tg = A(27, "Gdzie jest"); two = A(27, "Wszystko oczywiste")
    tj = A(28, "Jej kolega"); tp = A(28, "Pisze"); tza = A(28, "zakrywa"); tmy = A(28, "Myli"); tw = A(28, "Wzdycha"); tpa = A(28, "patrzy na niego")
    items = [FADE("vig", S(27) - 0.2, 0.8),
             T("krótka historia", 150, 30, S(27) + 0.05, size=76, cls="dim", cv=True, out=o),
             *icon(suitcase(260, 280), tm - 0.1, 0.35, x=260, out=o),
             *icon(plane(460, 240), th - 0.2, 0.35, x=460, out=o),
             T("Hiszpania", 560, 180, th + 0.1, size=60, cls="y", out=o),
             D(paper(200, 400, 380, 420), tl - 0.2, 0.35, CH, 6, x=390, out=o),
             T("30 słówek", 230, 420, tl + 0.2, size=50, cls="y", out=o),
             T("× codziennie", 620, 420, tc - 0.05, size=52, out=o),
             T("kawa ✓", 240, 520, tk - 0.05, size=48, out=o),
             T("rachunek ✓", 240, 600, tr - 0.05, size=48, out=o),
             T("gdzie dworzec ✓", 240, 680, tg - 0.05, size=48, out=o),
             POP("oczywiste.", 660, 620, two - 0.05, size=100, cls="y", out=o),
             # F28
             D(stick(400, 600, 2.2), tj - 0.1, 0.4, CH, 7, x=400),
             D(cap(400, 600), tj + 0.3, 0.2, CH, 6, x=400, snd=None),
             T("kolega", 400, 720, tj + 0.3, size=48, cls="dim", cx=True),
             D(cards_stack(620, 520), tp - 0.1, 0.5, CH, 5, x=760),
             D(rect(660, 400, 180, 70), tza - 0.05, 0.25, CH, 5, x=750, snd=None),
             T("??", 710, 405, tza + 0.3, size=50, cv=True),
             T("✗ ✗ ✓ ✗", 620, 220, tmy - 0.05, size=80, cls="r", cv=True),
             T("ech…", 280, 300, tw - 0.05, size=56, cls="dim"),
             BUB("phi.", 1020, 420, tpa - 0.05)]
    return dict(items=items, poses=[[S(27), "hips"], [tm, "wave"], [tc, "think"], [two, "heart"], [S(28), "hips"], [tj, "pointL"], [tmy, "pointLlow"], [tpa, "shrug"]])

def b20():
    tp = A(29, "Pierwszy poranek"); tk = A(29, "Kawiarnia"); tke = A(29, "Kelner"); tl = A(29, "tylko lista"); tz = A(29, "Żółte"); tt = A(29, "Trzecia"); tc = A(29, "I cisza")
    tko = A(30, "Kolega spokojnie"); tpr = A(30, "prosi"); ts = A(30, "Ten sam")
    items = [FADE("vig", S(29) - 0.2, 0.8),
             T("Madryt, pierwszy poranek", 150, 30, tp - 0.05, size=72, cv=True),
             D("M180 640 L700 640 M260 640 L260 800 M620 640 L620 800", tk - 0.1, 0.35, CH, 6, x=440),
             D(cup(380, 600, 0.8), tk + 0.3, 0.3, CH, 5, x=380, snd=None),
             D(waiter(880, 640, 2.0), tke - 0.1, 0.4, CH, 7, x=880),
             T("kelner", 880, 760, tke + 0.4, size=44, cls="dim", cx=True),
             BUB("¿?", 960, 330, tke + 0.9),
             D(rect(220, 180, 340, 300), tl - 0.1, 0.3, CH, 5, x=390),
             D("M250 230 L520 230 M250 290 L520 290", tl + 0.2, 0.3, CH, 3, x=390, snd=None),
             D(rect(244, 330, 296, 40), tz - 0.05, 0.25, "rgba(245,197,66,.55)", 22, x=390, snd=None),
             T("3. linijka", 580, 330, tt - 0.05, size=48, cls="y"),
             T("…cisza.", 580, 420, tc - 0.05, size=60, cls="dim", cv=True),
             # F30
             D(stick(1180, 640, 2.0), tko - 0.2, 0.35, CH, 6, x=1180),
             D(cap(1180, 640), tko + 0.1, 0.2, CH, 5, x=1180, snd=None),
             D(cup(520, 600, 0.7), tko + 0.6, 0.3, YL, 5, x=520, snd=None),
             D(steam(500, 540), tko + 0.9, 0.3, YL, 4, x=500, snd=None),
             BUB("dos cafés, por favor", 700, 120, tko + 0.3, cls="y"),
             D(rect(430, 690, 120, 80) + " M450 715 L530 715 M450 740 L510 740", tpr - 0.05, 0.3, CH, 4, x=490),
             T("ten, który ciągle się mylił.", 150, 820, ts - 0.05, size=52, cls="y")]
    return dict(items=items, poses=[[S(29), "hips"], [tke, "think"], [tc, "facepalm"], [S(30), "hips"], [tko, "wow"], [ts, "shrug"]])

def b21():
    tl = A(31, "Ukryta lekcja"); tz = A(31, "zaglądanie"); tn = A(31, "nie gasi"); tna = A(31, "Napić"); tsa = A(31, "sam wyciągniesz")
    items = [T("ukryta lekcja:", 150, 50, tl - 0.05, size=84, cls="y", cv=True),
             T("zaglądanie do studni", 150, 160, tz - 0.05, 0.7, size=110, cv=True),
             T("nie gasi pragnienia.", 150, 280, tn - 0.05, 0.7, size=110, cv=True),
             T("napić się możesz tylko tego,", 150, 460, tna - 0.05, 0.9, size=92, cls="y", cv=True),
             T("co sam wyciągniesz.", 150, 580, tsa - 0.4, 0.8, size=110, cls="y", cv=True),
             D(bucket(1180, 300, 1.1), tz + 0.6, 0.4, CH, 6, x=1180, snd=None),
             D(water(1180, 300, 90), tsa + 0.4, 0.4, YL, 5, x=1180, snd=None)]
    return dict(items=items, poses=[[S(31), "hips"], [tz, "think"], [tna, "heart"], [tsa, "wow"]], cam=[[S(31), 1.04, 760, 420, 5.0]])

def b22():
    tn = A(32, "Następnym"); tz = A(32, "zamknij ją"); ts = A(32, "sięgnij po wiadro"); tnx = A(32, "A w następnym"); td = A(32, "dlaczego nie umiesz")
    wn = winch(330, 760, 260)
    items = [T("trzecie czytanie tej samej strony?", 150, 50, tn + 0.3, size=66, cv=True),
             *icon(openbook(840, 130, 280, 220), tn + 1.4, 0.3, x=980),
             POP("×3", 1150, 170, tn + 2.4, size=90, cls="r"),
             *icon(closedbook(170, 180, 220, 150), tz - 0.1, 0.25, x=280),
             POP("zamknij", 430, 200, tz + 0.1, size=76, cls="y"),
             *icon(wn, ts - 0.3, 0.25, x=330),
             D(bucket(330, 705, 0.8), ts + 0.3, 0.3, YL, 6, x=330, snd=None),
             D(water(330, 705, 60), ts + 0.8, 0.3, YL, 4, x=330, snd=None),
             T("w następnym odcinku:", 720, 380, tnx - 0.05, size=48, cls="dim"),
             T("dlaczego nie umiesz posiedzieć", 720, 450, td - 0.05, size=54, cls="y"),
             T("10 minut bez telefonu?", 720, 520, td + 1.2, size=54, cls="y"),
             D(chair(760, 800), td + 0.6, 0.35, CH, 6, x=820, snd=None),
             *icon(clock(1050, 700, 50), td + 1.0, 0.25, x=1050),
             D(phone2(1170, 620, 80, 150), td + 1.6, 0.3, CH, 5, x=1210, snd=None)]
    return dict(items=items, poses=[[S(32), "hips"], [tz, "pointL"], [ts, "give"], [tnx, "pointLlow"], [td, "think"]])

BUILD = [("b01", 1, b01), ("b02", 2, b02), ("b03", 3, b03), ("b04", 4, b04), ("b05", 5, b05), ("b06", 6, b06), ("b07", 7, b07),
         ("b08", 8, b08), ("b09", 9, b09), ("b10", 10, b10), ("b11", 11, b11), ("b12", 13, b12), ("b13", 15, b13), ("b14", 16, b14),
         ("b15", 19, b15), ("b16", 22, b16), ("b17", 24, b17), ("b18", 26, b18), ("b19", 28, b19), ("b20", 30, b20), ("b21", 31, b21), ("b22", 32, b22)]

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
                 *icon(well(1060, 620, 260, 180), start + 1.4, 0.35, x=1060),
                 D(water(1060, 780, 240), start + 2.6, 0.4, YL, 5, x=1060, snd=None)],
                poses=[[start, "hips"], [start + 0.6, "wave"], [start + 4.5, "hips"]], fadeOut=1.2)
    boards.append(out)
    return boards

if __name__ == "__main__":
    for b in build():
        print(f"{b.name:6s} {b.start:7.2f} → {b.end:7.2f} ({b.end - b.start:5.2f}s) erase {b.erase}")
