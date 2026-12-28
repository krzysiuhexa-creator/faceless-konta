"""Plansze odcinka 8 („dlaczego obiecujesz sobie, że od jutra będzie inaczej”) – metafora: przyszły ty jak sąsiad za ścianą.
Wieczorem wystawiasz mu pod drzwi „JUTRO” pudła, formularze i brudne naczynia („on sobie poradzi”), a rano okazuje się,
że sąsiad to ty. Czasy przypięte do słów lektora. Wszystkie rysunki narysowane od nowa pod ten odcinek;
badacze tylko jako ikonki z podpisem (bez podobizn)."""
import json, random, re, math
from engine import *

TL = json.load(open("/home/claude/faceless/yt/odc8/timeline.json"))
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

random.seed(88)

# ─────────── rysunki kredą tylko pod ten odcinek ───────────
def rect(x, y, w, h):
    return f"M{x} {y} L{x+w} {y} L{x+w} {y+h} L{x} {y+h} Z"
def bed(x, y, w=520):
    """łóżko z boku: wezgłowie po lewej, materac, nogi"""
    return [f"M{x} {y-150} L{x} {y+70} M{x} {y} L{x+w} {y} L{x+w} {y+70} M{x} {y-40} L{x+w} {y-40} L{x+w} {y}",
            f"M{x+20} {y-40} C{x+20} {y-90} {x+120} {y-90} {x+130} {y-40}"]
def sleeper(x, y):
    """głowa na poduszce + kołdra"""
    return ell(x + 80, y - 80, 34, 34) + f" M{x+130} {y-60} C{x+200} {y-110} {x+420} {y-100} {x+500} {y-44}"
def phone_up(cx, cy):
    return rect(cx - 40, cy - 70, 80, 130) + f" M{cx-20} {cy+44} L{cx+20} {cy+44}"
def alarm(cx, cy, r=70):
    return [ell(cx, cy, r, r) + f" M{cx-r*0.6:.0f} {cy+r*0.8:.0f} L{cx-r*0.9:.0f} {cy+r*1.2:.0f} M{cx+r*0.6:.0f} {cy+r*0.8:.0f} L{cx+r*0.9:.0f} {cy+r*1.2:.0f}",
            f"M{cx-r*0.9:.0f} {cy-r*0.6:.0f} a{r*0.35:.0f} {r*0.35:.0f} 0 0 1 {r*0.55:.0f} -{r*0.45:.0f} M{cx+r*0.35:.0f} {cy-r*1.05:.0f} a{r*0.35:.0f} {r*0.35:.0f} 0 0 1 {r*0.55:.0f} {r*0.45:.0f} M{cx} {cy} L{cx} {cy-r*0.6:.0f} M{cx} {cy} L{cx+r*0.4:.0f} {cy+r*0.15:.0f}"]
def door(x, y, w=230, h=420):
    return rect(x, y, w, h) + f" M{x+w-36} {y+h/2:.0f} a9 9 0 1 1 0.1 0 M{x+w-36} {y+h/2+30:.0f} L{x+w-36} {y+h/2+48:.0f}"
def karton(x, y, w=170, h=120):
    return rect(x, y, w, h) + f" M{x} {y} L{x-24} {y-30} M{x+w} {y} L{x+w+24} {y-30} M{x+w/2-18:.0f} {y} L{x+w/2-18:.0f} {y+h} M{x+w/2+18:.0f} {y} L{x+w/2+18:.0f} {y+h}"
def form(x, y, w=130, h=170):
    return rect(x, y, w, h) + " " + " ".join(f"M{x+18} {y+30+i*30} L{x+w-18} {y+30+i*30}" for i in range(5)) + f" M{x+w-40} {y+30} L{x+w-40} {y+150}"
def plates(cx, by, n=4):
    return " ".join(ell(cx, by - i * 22, 80, 14) for i in range(n))
def stranger(cx, cy, s=1.0, hat=True):
    """„ja z jutra”: patyczak w płaszczu i kapeluszu"""
    q = lambda v: round(v * s)
    d = (f"M{cx-q(20)} {cy-q(70)} a{q(20)} {q(20)} 0 1 1 {q(40)} 0 a{q(20)} {q(20)} 0 1 1 {-q(40)} 0 "
         f"M{cx-q(16)} {cy-q(48)} L{cx-q(34)} {cy+q(30)} L{cx+q(34)} {cy+q(30)} L{cx+q(16)} {cy-q(48)} "
         f"M{cx-q(10)} {cy+q(30)} L{cx-q(14)} {cy+q(70)} M{cx+q(10)} {cy+q(30)} L{cx+q(14)} {cy+q(70)} "
         f"M{cx-q(22)} {cy-q(30)} L{cx-q(48)} {cy+q(10)} M{cx+q(22)} {cy-q(30)} L{cx+q(48)} {cy+q(10)}")
    if hat:
        d += f" M{cx-q(36)} {cy-q(86)} L{cx+q(36)} {cy-q(86)} M{cx-q(20)} {cy-q(86)} L{cx-q(18)} {cy-q(112)} L{cx+q(18)} {cy-q(112)} L{cx+q(20)} {cy-q(86)}"
    return d
def mini(cx, cy, s=1.0):
    """mała maskotka: okrągła głowa z dziurką od klucza + patyczkowe ciało"""
    q = lambda v: round(v * s)
    return (ell(cx, cy - q(70), q(26), q(26)) + f" M{cx} {cy-q(80)} a{q(6)} {q(6)} 0 1 1 0.1 0 M{cx-q(4)} {cy-q(74)} L{cx-q(6)} {cy-q(60)} L{cx+q(6)} {cy-q(60)} L{cx+q(4)} {cy-q(74)} "
            f"M{cx} {cy-q(44)} L{cx} {cy+q(20)} M{cx} {cy+q(20)} L{cx-q(18)} {cy+q(64)} M{cx} {cy+q(20)} L{cx+q(18)} {cy+q(64)} M{cx-q(30)} {cy-q(20)} L{cx+q(30)} {cy-q(20)}")
def envelope(x, y, w=200, h=130):
    return rect(x, y, w, h) + f" M{x} {y} L{x+w/2:.0f} {y+h*0.55:.0f} L{x+w} {y}"
def cape(cx, cy):
    return f"M{cx-16} {cy-40} C{cx-80} {cy+20} {cx-90} {cy+90} {cx-70} {cy+120} L{cx-20} {cy+60} M{cx+16} {cy-40} C{cx+70} {cy} {cx+90} {cy+70} {cx+60} {cy+110}"
def thought(cx, cy, w=520, h=300):
    return (f"M{cx-w/2:.0f} {cy} C{cx-w/2:.0f} {cy-h/2-30:.0f} {cx-w/6:.0f} {cy-h/2-40:.0f} {cx:.0f} {cy-h/2+6:.0f} "
            f"C{cx+w/6:.0f} {cy-h/2-40:.0f} {cx+w/2:.0f} {cy-h/2-30:.0f} {cx+w/2:.0f} {cy:.0f} C{cx+w/2:.0f} {cy+h/2+30:.0f} {cx+w/6:.0f} {cy+h/2+30:.0f} {cx:.0f} {cy+h/2-4:.0f} "
            f"C{cx-w/6:.0f} {cy+h/2+30:.0f} {cx-w/2:.0f} {cy+h/2+30:.0f} {cx-w/2:.0f} {cy:.0f} Z")
def dots(x, y):
    return f"M{x} {y} a10 10 0 1 1 0.1 0 M{x+30} {y+34} a7 7 0 1 1 0.1 0 M{x+52} {y+62} a5 5 0 1 1 0.1 0"
def batt(x, y, w=150, h=70):
    return [rect(x, y, w, h) + " " + rect(x + w, y + h // 3, 12, h // 3), rect(x + 12, y + 12, w - 24, h - 24)]
def tube(cx, cy):
    """skaner jak tuba z leżanką"""
    return [ell(cx, cy, 150, 150) + " " + ell(cx, cy, 80, 80), f"M{cx-320} {cy+60} L{cx+60} {cy+60} M{cx-300} {cy+60} L{cx-300} {cy+150} M{cx-40} {cy+60} L{cx-40} {cy+150}"]
def head(cx, cy, s=1.0):
    """głowa z profilu, zwrócona w prawo"""
    q = lambda v: round(v * s)
    return (f"M{cx-q(90)} {cy+q(130)} L{cx-q(80)} {cy+q(60)} C{cx-q(140)} {cy} {cx-q(120)} {cy-q(140)} {cx} {cy-q(140)} "
            f"C{cx+q(100)} {cy-q(140)} {cx+q(120)} {cy-q(60)} {cx+q(110)} {cy-q(20)} L{cx+q(140)} {cy+q(30)} L{cx+q(110)} {cy+q(40)} "
            f"C{cx+q(120)} {cy+q(70)} {cx+q(100)} {cy+q(90)} {cx+q(60)} {cy+q(86)} L{cx+q(50)} {cy+q(130)}")
def lamp(cx, cy, r=34):
    return ell(cx, cy, r, r)
def rays(cx, cy, r=34, n=8, L=26):
    return " ".join(f"M{cx+(r+8)*math.cos(i*2*math.pi/n):.0f} {cy+(r+8)*math.sin(i*2*math.pi/n):.0f} L{cx+(r+8+L)*math.cos(i*2*math.pi/n):.0f} {cy+(r+8+L)*math.sin(i*2*math.pi/n):.0f}" for i in range(n))
def sack(cx, by, s=1.0):
    q = lambda v: round(v * s)
    return (f"M{cx-q(30)} {by-q(120)} L{cx+q(30)} {by-q(120)} M{cx-q(24)} {by-q(108)} C{cx-q(100)} {by-q(70)} {cx-q(90)} {by} {cx} {by} "
            f"C{cx+q(90)} {by} {cx+q(100)} {by-q(70)} {cx+q(24)} {by-q(108)}")
def hand(x, y):
    return f"M{x} {y} L{x+120} {y-40} M{x+120} {y-40} l20 -14 M{x+120} {y-40} l24 -2 M{x+120} {y-40} l18 10"
def glass(cx, by, h=180, lvl=0.0, w=110):
    d = f"M{cx-w/2:.0f} {by-h} L{cx-w/2+12:.0f} {by} L{cx+w/2-12:.0f} {by} L{cx+w/2:.0f} {by-h}"
    if lvl > 0:
        y = by - h * lvl; d += f" M{cx-w/2+6+12*(1-lvl):.0f} {y:.0f} L{cx+w/2-6-12*(1-lvl):.0f} {y:.0f}"
    return d
def bottle(x, by, h=230):
    return f"M{x} {by} L{x} {by-h+80} C{x} {by-h+50} {x+20} {by-h+40} {x+20} {by-h} L{x+50} {by-h} L{x+50} {by-h+40} C{x+70} {by-h+50} {x+70} {by-h+80} {x+70} {by-h+80} L{x+70} {by} Z M{x} {by-90} L{x+70} {by-90}"
def spoon(x, y, s=1.0):
    q = lambda v: round(v * s)
    return ell(x, y, q(30), q(20)) + f" M{x+q(30)} {y} L{x+q(130)} {y-q(8)}"
def vr(cx, cy):
    return rect(cx - 110, cy - 45, 220, 90) + f" M{cx-20} {cy+45} C{cx-10} {cy+20} {cx+10} {cy+20} {cx+20} {cy+45} M{cx-110} {cy} L{cx-150} {cy-10} M{cx+110} {cy} L{cx+150} {cy-10}"
def mirror(cx, cy, rx=150, ry=210):
    return [ell(cx, cy, rx, ry) + " " + ell(cx, cy, rx - 16, ry - 16), f"M{cx} {cy+ry} L{cx} {cy+ry+80} M{cx-80} {cy+ry+80} L{cx+80} {cy+ry+80}"]
def face(cx, cy, r=70, old=False):
    d = ell(cx, cy, r, r) + f" M{cx-26} {cy-10} a7 7 0 1 1 0.1 0 M{cx+26} {cy-10} a7 7 0 1 1 0.1 0 M{cx-22} {cy+28} C{cx-8} {cy+38} {cx+8} {cy+38} {cx+22} {cy+28}"
    return d
def wrinkles(cx, cy, r=70):
    return (f"M{cx-40} {cy-40} L{cx-12} {cy-42} M{cx+12} {cy-42} L{cx+40} {cy-40} M{cx-36} {cy-50} C{cx-12} {cy-58} {cx+12} {cy-58} {cx+36} {cy-50} "
            f"M{cx-48} {cy+6} l-10 8 M{cx+48} {cy+6} l10 8 M{cx-30} {cy+48} C{cx-10} {cy+54} {cx+10} {cy+54} {cx+30} {cy+48}")
def bill(x, y, w=260, h=120):
    return rect(x, y, w, h) + " " + ell(x + w // 2, y + h // 2, 34, 34) + f" M{x+20} {y+20} L{x+50} {y+20} M{x+w-50} {y+h-20} L{x+w-20} {y+h-20}"
def pen(x, y):
    return f"M{x} {y} L{x+140} {y-140} L{x+160} {y-120} L{x+20} {y+20} Z M{x} {y} L{x-10} {y+30} L{x+20} {y+20}"
def stopwatch(cx, cy, r=60):
    return [ell(cx, cy, r, r) + f" M{cx-14} {cy-r-20} L{cx+14} {cy-r-20} M{cx} {cy-r-20} L{cx} {cy-r}", f"M{cx} {cy} L{cx+r*0.5:.0f} {cy-r*0.5:.0f}"]
def runner(cx, cy, s=1.0):
    q = lambda v: round(v * s)
    return (f"M{cx-q(16)} {cy-q(70)} a{q(18)} {q(18)} 0 1 1 {q(36)} 0 a{q(18)} {q(18)} 0 1 1 {-q(36)} 0 M{cx+q(2)} {cy-q(50)} L{cx-q(10)} {cy+q(10)} "
            f"M{cx-q(10)} {cy+q(10)} L{cx+q(30)} {cy+q(40)} L{cx+q(24)} {cy+q(76)} M{cx-q(10)} {cy+q(10)} L{cx-q(40)} {cy+q(44)} L{cx-q(70)} {cy+q(40)} "
            f"M{cx} {cy-q(30)} L{cx+q(40)} {cy-q(10)} M{cx} {cy-q(30)} L{cx-q(36)} {cy-q(46)}")
def planet(cx, cy, r=110):
    return [ell(cx, cy, r, r), f"M{cx-r-60} {cy+20} C{cx-r} {cy+70} {cx+r} {cy-10} {cx+r+60} {cy-50} M{cx-40} {cy-40} a14 14 0 1 1 0.1 0 M{cx+30} {cy+30} a20 20 0 1 1 0.1 0"]
def rocket(x, y):
    return f"M{x} {y} L{x+90} {y-60} C{x+130} {y-80} {x+150} {y-110} {x+160} {y-140} C{x+130} {y-130} {x+100} {y-110} {x+70} {y-70} Z M{x+20} {y-14} L{x-10} {y+20} M{x+40} {y-30} L{x+10} {y+4}"
def calpage(x, y, w=240, h=250):
    return rect(x, y, w, h) + f" M{x} {y+60} L{x+w} {y+60} M{x+50} {y-18} L{x+50} {y+18} M{x+w-50} {y-18} L{x+w-50} {y+18}"
def sinkk(cx, cy, w=320):
    return [f"M{cx-w/2-60:.0f} {cy} L{cx+w/2+60:.0f} {cy} M{cx-w/2:.0f} {cy} C{cx-w/2:.0f} {cy+110} {cx+w/2:.0f} {cy+110} {cx+w/2:.0f} {cy} M{cx-w/2-60:.0f} {cy} L{cx-w/2-60:.0f} {cy+260} M{cx+w/2+60:.0f} {cy} L{cx+w/2+60:.0f} {cy+260}",
            f"M{cx+w/2-30:.0f} {cy} L{cx+w/2-30:.0f} {cy-120} C{cx+w/2-30:.0f} {cy-160} {cx+w/2-110:.0f} {cy-160} {cx+w/2-110:.0f} {cy-110}"]
def stack(cx, by, n=6):
    return " ".join(ell(cx + (i % 2) * 10 - 5, by - i * 24, 90 - i * 3, 15) for i in range(n))
def note_(x, y, w=230, h=150):
    return rect(x, y, w, h) + f" M{x+w-40} {y+h} L{x+w} {y+h-40}"
def mug(cx, by, s=1.0, steam=False):
    q = lambda v: round(v * s)
    d = (f"M{cx-q(44)} {by-q(100)} L{cx+q(44)} {by-q(100)} L{cx+q(38)} {by} L{cx-q(38)} {by} Z M{cx+q(42)} {by-q(80)} "
         f"C{cx+q(84)} {by-q(80)} {cx+q(84)} {by-q(28)} {cx+q(40)} {by-q(28)}")
    if steam:
        d += f" M{cx-q(14)} {by-q(116)} C{cx-q(30)} {by-q(136)} {cx} {by-q(150)} {cx-q(14)} {by-q(176)} M{cx+q(16)} {by-q(116)} C{cx} {by-q(136)} {cx+q(30)} {by-q(150)} {cx+q(16)} {by-q(176)}"
    return d
def machine(x, by):
    return rect(x, by - 260, 190, 260) + f" M{x} {by-200} L{x+190} {by-200} M{x+60} {by-200} L{x+60} {by-160} L{x+130} {by-160} L{x+130} {by-200} M{x+30} {by-40} L{x+160} {by-40}"
def tin(cx, by):
    return f"M{cx-40} {by} L{cx-40} {by-110} L{cx+40} {by-110} L{cx+40} {by} Z " + ell(cx, by - 110, 40, 10)
def moon(cx, cy):
    return f"M{cx} {cy-50} C{cx-60} {cy-40} {cx-60} {cy+40} {cx} {cy+50} C{cx-30} {cy+30} {cx-30} {cy-30} {cx} {cy-50} Z"
def window(x, y, w=200, h=200):
    return rect(x, y, w, h) + f" M{x+w/2:.0f} {y} L{x+w/2:.0f} {y+h} M{x} {y+h/2:.0f} L{x+w} {y+h/2:.0f}"
def storm(cx, cy):
    return (f"M{cx-70} {cy+20} C{cx-90} {cy-20} {cx-40} {cy-50} {cx-10} {cy-30} C{cx+10} {cy-60} {cx+70} {cy-50} {cx+70} {cy-10} C{cx+100} {cy} {cx+90} {cy+30} {cx+60} {cy+30} Z "
            f"M{cx} {cy+30} L{cx-16} {cy+60} L{cx+6} {cy+60} L{cx-10} {cy+92}")
def heart(cx, cy, s=1.0):
    q = lambda v: round(v * s)
    return f"M{cx} {cy+q(30)} C{cx-q(50)} {cy} {cx-q(40)} {cy-q(40)} {cx} {cy-q(20)} C{cx+q(40)} {cy-q(40)} {cx+q(50)} {cy} {cx} {cy+q(30)} Z"
def gift(cx, by, w=170, h=130):
    x = cx - w // 2
    return [rect(x, by - h, w, h) + " " + rect(x - 10, by - h - 36, w + 20, 36) + f" M{cx} {by-h-36} L{cx} {by}",
            f"M{cx} {by-h-36} C{cx-60} {by-h-90} {cx-70} {by-h-30} {cx} {by-h-36} C{cx+60} {by-h-90} {cx+70} {by-h-30} {cx} {by-h-36}"]
def fridge(x, y, w=200, h=380):
    return rect(x, y, w, h) + f" M{x} {y+130} L{x+w} {y+130} M{x+w-30} {y+40} L{x+w-30} {y+100} M{x+w-30} {y+170} L{x+w-30} {y+240}"
def stamp(x, y):
    return rect(x, y, 120, 40) + f" M{x+40} {y} L{x+40} {y-70} C{x+40} {y-110} {x+80} {y-110} {x+80} {y-70} L{x+80} {y}"
def handshake(cx, cy):
    return f"M{cx-160} {cy+10} L{cx-40} {cy} C{cx-10} {cy-20} {cx+10} {cy-20} {cx+40} {cy} L{cx+160} {cy+10} M{cx-40} {cy} C{cx-20} {cy+24} {cx+20} {cy+24} {cx+40} {cy}"
def peephole(cx, cy, r=90):
    return [ell(cx, cy, r, r) + " " + ell(cx, cy, r - 14, r - 14), f"M{cx-46} {cy} C{cx-20} {cy-30} {cx+20} {cy-30} {cx+46} {cy} C{cx+20} {cy+30} {cx-20} {cy+30} {cx-46} {cy} M{cx} {cy} a14 14 0 1 1 0.1 0"]

# ─────────── plansze ───────────
def b01():
    tj = A(1, "Jest jedenasta"); tl = A(1, "Leżysz"); tm = A(1, "mówisz sobie"); to = A(1, "od jutra"); tb = A(1, "Bez dyskusji")
    items = [POP("23:00", 150, 30, tj + 0.3, size=120, cls="y"),
             *icon(bed(200, 640, 600), tl - 0.3, 0.35, x=500),
             D(sleeper(200, 640), tl + 0.3, 0.4, CH, 6, x=420, snd=None),
             D(phone_up(300, 420), tl + 0.8, 0.3, CH, 6, x=300, snd=None),
             D("M300 500 L290 540", tl + 1.1, 0.15, CH, 5, x=300, snd=None),
             BUB("dobra, od jutra wstaję wcześniej!", 430, 280, tm + 0.2),
             D("M560 400 L600 360 L620 400", tm + 0.4, 0.2, CH, 5, x=600, snd=None),
             POP("OD JUTRA!", 860, 470, to - 0.05, size=120, cls="y"),
             T("bez dyskusji.", 900, 640, tb - 0.05, size=64, cv=True)]
    return dict(items=items, poses=[[S(1), "hips"], [tl, "think"], [to, "wow"], [tb, "hips"]], fadeIn=0.4, resid_static=False)

def b02():
    tr = A(2, "Rano budzik"); td = A(2, "Drzemka"); td2 = A(2, "Druga drzemka"); ti = A(2, "I ta sama"); tn = A(2, "no to od jutra")
    items = [T("rano.", 150, 40, tr - 0.05, size=96, cv=True),
             *icon(alarm(330, 380, 90), tr + 0.15, 0.3, x=330),
             T("7:00", 260, 520, tr + 0.6, size=60, cv=True, out=td),
             T("7:09", 260, 520, td + 0.05, size=60, cv=True, out=td2, snd=False),
             POP("7:18", 260, 520, td2 + 0.05, size=60, cls="r"),
             T("drzemka", 150, 620, td - 0.05, size=56, cls="dim"),
             T("druga drzemka", 150, 700, td2 - 0.05, size=56, cls="dim"),
             *icon([calpage(800, 380, 220, 240)], ti - 0.1, 0.3, x=900),
             T("pon.", 850, 330, ti + 0.4, size=40, cls="dim", snd=False),
             *icon([calpage(1060, 380, 220, 240)], ti + 0.9, 0.3, x=1160),
             T("wt.", 1120, 330, ti + 1.3, size=40, cls="dim", snd=False),
             D("M920 520 C980 450 1080 450 1140 520 M1112 506 L1140 520 L1138 490", ti + 1.6, 0.4, YL, 6, x=1030, snd=None),
             POP("od jutra", 1060, 640, tn - 0.05, size=70, cls="y")]
    return dict(items=items, poses=[[S(2), "hips"], [tr, "facepalm"], [ti, "think"], [tn, "shrug"]], shakes=[[tr + 0.3, 4], [td + 0.1, 3], [td2 + 0.1, 3]])

def b03():
    ts = A(3, "Siłownia"); tn = A(3, "Nauka"); to = A(3, "Oszczędzanie"); tj = A(3, "Jutro zawsze")
    items = [T("i nie tylko budzik:", 150, 40, S(3) - 0.05, size=80, cv=True),
             *icon([calpage(200, 260, 1020, 520)], S(3) + 1.0, 0.5, x=690)]
    cards = [(ts, "siłownia", 230), (tn, "nauka", 560), (to, "oszczędzanie", 890)]
    for i, (t, lab, x) in enumerate(cards):
        items += [D(note_(x, 400, 310, 170), t - 0.1, 0.3, CH, 5, x=x + 130, snd=None),
                  T(lab, x + 20, 430, t + 0.1, size=48, snd=i == 0),
                  T("→ jutro", x + 40, 500, t + 0.4, size=46, cls="y", snd=False)]
    items += [T("1.", 1110, 585, to + 0.5, size=56, cls="y", cv=True, snd=False),
              D(ell(1130, 622, 46, 42), to + 0.7, 0.3, YL, 5, x=1120, snd=None),
              T("jutro = świetny dzień na start", 200, 680, tj - 0.05, size=56, cls="y", cv=True)]
    return dict(items=items, poses=[[S(3), "hips"], [ts, "pointL"], [to, "pointLlow"], [tj, "idea"]])

def b04():
    td = A(4, "dlaczego"); tb = A(4, "będzie inaczej"); ti = A(4, "I jak sprawić"); tr = A(4, "rachunki")
    items = [T("dziś:", 150, 26, S(4) - 0.05, size=56, cls="dim"),
             T("dlaczego obiecujesz sobie,", 150, 110, td - 0.05, 0.8, size=96, cv=True),
             T("że od jutra będzie inaczej?", 150, 220, tb - 0.6, 0.7, size=96, cls="y", cv=True),
             D(mini(330, 640, 1.6), ti - 0.3, 0.45, CH, 6, x=330),
             T("ja dziś", 260, 770, ti + 0.2, size=44, cls="dim", snd=False),
             *icon([calpage(560, 430, 230, 250)], ti + 0.3, 0.3, x=670),
             T("JUTRO", 590, 520, ti + 0.8, size=56, cv=True, snd=False),
             D(stranger(1020, 620, 1.6), ti + 0.9, 0.5, CH, 6, x=1020),
             T("ja z jutra", 940, 770, ti + 1.4, size=44, cls="dim", snd=False),
             *icon([envelope(1080, 580, 130, 80), envelope(1100, 610, 130, 80)], tr - 0.4, 0.2, x=1110),
             POP("rachunki", 1110, 360, tr - 0.05, size=64, cls="r")]
    return dict(items=items, poses=[[S(4), "hips"], [td, "wave"], [ti, "pointL"], [tr, "facepalm"]], cam=[[S(4), 1.04, 700, 420, 2.5]])

def b05():
    tl = A(5, "jestem leniwy"); tt = A(5, "Tylko że"); ta = A(5, "A ty planujesz"); tam = A(5, "ambitnie"); tk = A(5, "kogoś innego")
    ts = A(6, "słaba wola"); tg = A(6, "jak twoja głowa"); to = A(6, "kogoś obcego")
    o = S(6) - 0.2
    items = [POP("LENIWY?", 150, 30, tl - 0.05, size=120, out=o),
             T("leniwy nic by nie planował", 150, 190, tt + 0.3, size=50, cls="dim", out=o)]
    plan = ["wstać o 6:00", "siłownia 4× w tyg.", "angielski codziennie", "zero słodyczy"]
    for i, p in enumerate(plan):
        t = ta + i * 0.35
        items += [D(rect(200, 290 + i * 90, 46, 46), t, 0.15, CH, 5, x=220, snd=None, out=o),
                  T(p, 270, 280 + i * 90, t + 0.05, size=50, snd=i == 0, out=o)]
    items += [POP("ambitnie!", 830, 380, tam - 0.05, size=80, cls="y", thud=0.4, out=o),
              T("dla: ?", 830, 520, tk - 0.05, size=80, cls="y", cv=True, out=o),
              # F06
              T("słaba wola", 170, 60, ts - 0.05, size=96, cv=True),
              D("M160 130 L600 90", ts + 0.7, 0.25, RED, 10, x=390),
              T("przyszły ty = obcy?", 170, 230, tg + 0.4, size=96, cls="y", cv=True),
              D(stranger(700, 650, 2.0), to - 0.6, 0.6, CH, 5, x=700, snd=None),
              T("?", 820, 470, to + 0.2, size=90, cls="y", cv=True)]
    return dict(items=items, poses=[[S(5), "hips"], [tl, "shrug"], [ta, "pointL"], [tk, "think"], [S(6), "hips"], [tg, "idea"], [to, "pointLlow"]])

def b06():
    tw = A(7, "Wyobraź"); tn = A(7, "Nigdy go"); tz = A(7, "nazywa się"); tj = A(7, "wprowadza się jutro")
    items = [T("za ścianą mieszka sąsiad", 150, 30, tw + 0.3, size=72, cv=True),
             D(rect(180, 180, 1120, 620), tw + 0.6, 0.6, CH, 6, x=740),
             D("M740 180 L740 800", tw + 1.3, 0.4, CH, 12, x=740, snd=None),
             D(door(330, 380, 200, 380), tw + 1.6, 0.4, CH, 5, x=430, snd=None),
             T("ty", 410, 270, tw + 2.0, size=56, cls="dim", snd=False),
             D(door(950, 380, 200, 380), tn - 0.2, 0.4, CH, 5, x=1050),
             T("???", 1000, 200, tn + 0.3, size=60, cls="dim", cv=True, snd=False),
             D(rect(960, 430, 150, 60), tz - 0.1, 0.25, CH, 4, x=1030, snd=None),
             T("ty", 1010, 432, tz + 0.2, size=44, snd=False),
             POP("JUTRO", 960, 290, tj - 0.05, size=70, cls="y")]
    return dict(items=items, poses=[[S(7), "hips"], [tw, "idea"], [tn, "shrug"], [tz, "pointL"], [tj, "think"]])

def b07():
    tw = A(8, "Wieczorem"); tn = A(8, "Nudny"); tb = A(8, "Brudne"); tc = A(8, "Co z nimi"); tws = A(8, "Wystawiasz"); tp = A(8, "Przecież")
    items = [T("wieczór.", 150, 30, tw - 0.05, size=80, cv=True),
             D(moon(470, 110), tw + 0.2, 0.3, YL, 5, x=470, snd=None),
             D(door(980, 300, 220, 480), tw + 0.3, 0.4, CH, 6, x=1090),
             T("JUTRO", 1010, 350, tw + 0.7, size=52, cls="y", cv=True, snd=False),
             D("M150 780 L1320 780", tw + 0.5, 0.5, CH, 5, x=700, snd=None),
             D(karton(220, 300, 190, 130), tw + 0.6, 0.35, CH, 6, x=300, snd=None),
             D(form(500, 280), tn - 0.05, 0.35, CH, 5, x=560),
             D(plates(760, 420, 4), tb - 0.05, 0.4, CH, 5, x=760),
             T("i co z nimi?", 620, 60, tc - 0.05, size=56, cls="dim"),
             D(karton(760, 660, 190, 120), tws - 0.05, 0.3, CH, 6, x=850),
             D(form(820, 590, 110, 70), tws + 0.3, 0.25, CH, 4, x=870, snd=None),
             D(plates(850, 760, 2), tws + 0.5, 0.25, CH, 4, x=850, snd=None),
             D("M330 470 C480 560 620 640 740 690 M708 670 L740 690 L712 712", tws, 0.5, YL, 6, x=540, snd=None),
             BUB("on sobie poradzi", 240, 640, tp - 0.05)]
    return dict(items=items, poses=[[S(8), "hips"], [tw, "think"], [tws, "give"], [tp, "shrug"]])

def b08():
    ti = A(9, "I w twojej"); tw = A(9, "wyspany"); tz = A(9, "zmotywowany"); tm = A(9, "mnóstwo czasu"); tl = A(9, "lepszy ty"); tt = A(9, "Tylko że")
    items = [T("w twojej głowie…", 150, 30, ti - 0.05, size=76, cv=True),
             D(thought(700, 450, 900, 560), ti + 0.4, 0.6, CH, 5, x=700),
             D(dots(1180, 760), ti + 1.0, 0.25, CH, 5, x=1180, snd=None),
             D(stranger(560, 480, 1.7, hat=False), ti + 1.1, 0.5, CH, 6, x=560, snd=None),
             D(cape(560, 470), tl - 0.3, 0.4, YL, 6, x=560),
             *icon(batt(800, 240, 160, 70), tw - 0.1, 0.25, color=YL, x=880),
             T("100%", 990, 236, tw + 0.3, size=56, cls="y", cv=True, snd=False),
             T("zmotywowany", 800, 360, tz - 0.05, size=54),
             *icon(stopwatch(860, 540, 56), tm - 0.2, 0.2, x=860),
             T("∞ czasu", 950, 510, tm + 0.2, size=60, cls="y", cv=True, snd=False),
             POP("LEPSZY TY", 400, 640, tl + 0.3, size=64, cls="y", thud=0.4),
             T("…tylko że go nie znasz", 300, 830, tt - 0.05, size=54, cls="r")]
    return dict(items=items, poses=[[S(9), "hips"], [ti, "think"], [tw, "wow"], [tl, "idea"], [tt, "shrug"]])

def b09():
    ta = A(10, "A rano"); tt = A(10, "to ty"); tz = A(10, "Z tymi"); ti = A(10, "I z nową")
    o = tt - 0.1
    items = [T("rano…", 150, 30, ta - 0.05, size=80, cv=True),
             D("M740 160 L740 800", ta, 0.3, CH, 12, x=740, snd=None, out=o),
             D(rect(180, 160, 1120, 640), ta + 0.1, 0.4, CH, 6, x=740, snd=None),
             POP("sąsiad = ty", 860, 30, tt - 0.05, size=80, cls="y"),
             D(mini(620, 700, 1.6), tt + 0.3, 0.45, CH, 6, x=620),
             T("w piżamie", 520, 820, tt + 0.8, size=40, cls="dim", snd=False),
             D(karton(800, 650, 200, 140), tz - 0.1, 0.3, CH, 6, x=900),
             D(karton(830, 520, 150, 120), tz + 0.25, 0.3, CH, 6, x=900, snd=None),
             D(form(860, 410, 100, 100), tz + 0.5, 0.25, CH, 4, x=910, snd=None),
             D(plates(1150, 780, 5), tz + 0.7, 0.3, CH, 5, x=1150, snd=None),
             D(note_(860, 300, 250, 90), ti - 0.05, 0.25, YL, 5, x=970),
             T("OD JUTRA", 890, 312, ti + 0.2, size=48, cls="y", cv=True, snd=False)]
    return dict(items=items, poses=[[S(10), "hips"], [ta, "think"], [tt, "facepalm"], [tz, "shrug"]], shakes=[[tt, 4]])

def b10():
    ts = A(11, "Sprawdzili"); tz = A(11, "Zespół"); t09 = A(11, "2009"); to = A(11, "Osiemnaście"); td = A(11, "dzisiaj"); tdz = A(11, "dziesięć lat"); ta = A(11, "aktora")
    items = [T("sprawdzili w skanerze", 150, 30, ts - 0.05, size=76, cv=True),
             *icon(tube(470, 400), ts + 0.6, 0.4, x=420),
             POP("2009", 900, 160, t09 - 0.05, size=110, cls="y"),
             D(stick_icon(1230, 250), tz - 0.1, 0.3, CH, 5, x=1170),
             T("zespół H. Hershfielda", 860, 300, tz + 0.2, size=44, cls="dim"),
             T("18 osób", 220, 640, to - 0.05, size=70, cls="y", cv=True),
             D(note_(520, 660, 220, 90), td - 0.05, 0.2, CH, 5, x=630, snd=None),
             T("ja dziś", 545, 670, td, size=48, snd=False),
             D(note_(780, 660, 260, 90), tdz - 0.1, 0.2, CH, 5, x=900, snd=None),
             T("ja za 10 lat", 800, 670, tdz, size=46, snd=False),
             D(note_(1080, 660, 200, 90), ta - 0.1, 0.2, CH, 5, x=1180, snd=None),
             T("aktor", 1110, 670, ta, size=48, snd=False)]
    return dict(items=items, poses=[[S(11), "hips"], [ts, "pointL"], [to, "pointLlow"], [ta, "think"]])

def stick_icon(cx, cy):
    return ell(cx, cy - 40, 24, 24) + f" M{cx-44} {cy+50} C{cx-44} {cy} {cx-24} {cy-12} {cx} {cy-12} C{cx+24} {cy-12} {cx+44} {cy} {cx+44} {cy+50}"

def b11():
    tk = A(12, "Kiedy myśleli"); tp = A(12, "pracował mocno"); tk2 = A(12, "Kiedy o sobie"); tw = A(12, "wyraźnie słabiej"); tpr = A(12, "Przyszły ja")
    items = [D(head(380, 420, 1.6), tk - 0.2, 0.7, CH, 6, x=380),
             D(lamp(420, 330, 26), tk + 0.5, 0.2, YL, 5, x=420, snd=None),
             D(lamp(740, 300, 40), tp - 0.1, 0.25, YL, 7, x=740),
             D(rays(740, 300, 40, 10, 34), tp + 0.2, 0.3, YL, 5, x=740, snd=None),
             T("ja dziś", 680, 390, tp + 0.2, size=50, snd=False),
             D(lamp(980, 300, 40), tw - 0.1, 0.25, "rgba(237,235,228,.45)", 6, x=980),
             T("ja za 10 lat", 860, 390, tk2 + 0.6, size=46, cls="dim"),
             D(lamp(1250, 300, 40), tw + 0.4, 0.25, "rgba(237,235,228,.45)", 6, x=1180, snd=None),
             T("aktor", 1200, 390, tw + 0.6, size=46, cls="dim", snd=False),
             D(rect(850, 220, 480, 230), tpr + 0.2, 0.5, YL, 4, x=1060),
             POP("BLIŻEJ OBCEGO", 700, 560, tpr + 1.0, size=96, cls="y")]
    return dict(items=items, poses=[[S(12), "hips"], [tk, "think"], [tp, "pointL"], [tw, "shrug"], [tpr, "wow"]])

def b12():
    ti = A(13, "I ciekawostka"); tu = A(13, "U kogo"); tc = A(13, "chętniej brał"); tm = A(13, "mniejsze"); tw = A(13, "większych")
    items = [T("i ciekawostka:", 150, 30, ti - 0.05, size=80, cv=True),
             D(lamp(260, 300, 40), tu - 0.1, 0.25, "rgba(237,235,228,.45)", 6, x=260),
             T("większa różnica", 330, 270, tu + 0.3, size=52),
             D("M300 360 C380 460 420 520 470 560 M440 548 L470 560 L466 530", tu + 1.0, 0.4, YL, 6, x=400, snd=None),
             D(sack(520, 740, 0.8), tm - 0.2, 0.35, CH, 6, x=520),
             T("teraz", 450, 770, tm + 0.1, size=48, cls="y", snd=False),
             D(sack(950, 760, 1.5), tw - 0.2, 0.45, CH, 6, x=950),
             T("później", 870, 790, tw + 0.2, size=48, cls="dim", snd=False),
             D(hand(260, 620), tc - 0.1, 0.35, CH, 6, x=360),
             POP("wezmę teraz", 640, 400, tc + 0.6, size=70, cls="y", thud=0.4)]
    return dict(items=items, poses=[[S(13), "hips"], [ti, "idea"], [tc, "pointLlow"], [tw, "shrug"]])

def b13():
    ta = A(14, "moje ulubione"); te_ = A(14, "Emily"); ts = A(14, "Studenci"); tk = A(14, "ketchup"); tso = A(14, "sojowym"); ti = A(14, "ile?")
    items = [T("a teraz moje ulubione", 150, 30, ta - 0.05, size=76, cv=True),
             D(stick_icon(240, 260), te_ - 0.1, 0.3, CH, 5, x=240),
             T("E. Pronin · Princeton", 320, 220, te_ + 0.2, size=48, cls="dim"),
             D(glass(380, 760, 220, 0.7, 150), ts - 0.1, 0.4, CH, 6, x=380),
             D("M318 610 L442 610", ts + 0.5, 0.3, "rgba(160,100,60,.9)", 26, x=380, snd=None),
             D(bottle(620, 760, 260), tk - 0.1, 0.35, RED, 6, x=650),
             T("ketchup", 580, 800, tk + 0.2, size=40, cls="r", snd=False),
             D(bottle(800, 760, 220), tso - 0.3, 0.35, CH, 6, x=830),
             T("sos sojowy", 760, 800, tso + 0.1, size=40, cls="dim", snd=False),
             D(mini(1080, 700, 1.3), tso + 0.2, 0.4, CH, 6, x=1080, snd=None),
             T("bleee", 1130, 480, tso + 0.6, size=56, cls="dim", cv=True, snd=False),
             POP("ILE?", 960, 250, ti - 0.05, size=150, cls="y")]
    return dict(items=items, poses=[[S(14), "hips"], [ta, "heart"], [ts, "pointLlow"], [tk, "facepalm"], [ti, "shrug"]])

def b14():
    tc = A(15, "od razu"); td = A(15, "dwie łyżki"); tn = A(15, "następnym semestrze"); tp = A(15, "pół szklanki"); ti = A(15, "innym ludziom")
    items = [T("teraz", 220, 40, tc - 0.05, size=66, cls="y", cv=True),
             D(spoon(270, 360, 1.2), td - 0.15, 0.3, CH, 6, x=300),
             D(spoon(270, 440, 1.2), td + 0.15, 0.3, CH, 6, x=300, snd=None),
             POP("×2", 320, 500, td + 0.4, size=80, thud=0.4),
             T("następny semestr", 560, 40, tn - 0.05, size=56, cv=True),
             D(glass(700, 620, 300, 0.5, 170), tn + 0.4, 0.45, CH, 6, x=700),
             D("M625 470 L775 470", tp - 0.05, 0.3, "rgba(160,100,60,.9)", 24, x=700, snd=None),
             T("½", 680, 660, tp + 0.3, size=70, cls="y", cv=True, snd=False),
             T("inni", 1060, 40, ti - 1.0, size=66, cv=True),
             D(glass(1110, 620, 300, 0.5, 170), ti - 0.7, 0.45, CH, 6, x=1110),
             D("M1035 470 L1185 470", ti - 0.3, 0.3, "rgba(160,100,60,.9)", 24, x=1110, snd=None),
             POP("=", 875, 380, ti + 0.2, size=130, cls="y")]
    return dict(items=items, poses=[[S(15), "hips"], [tc, "pointL"], [tn, "pointLlow"], [ti, "idea"]])

def b15():
    tc = A(16, "Czyli"); tn = A(16, "Nie dlatego"); tp = A(16, "Po prostu"); tz = A(16, "żołądka")
    items = [POP("JAK OBCEMU", 150, 30, tc + 1.2, size=110, cls="y"),
             D(door(820, 300, 230, 480), tc - 0.1, 0.4, CH, 6, x=930),
             T("JUTRO", 850, 350, tc + 0.4, size=50, cls="y", cv=True, snd=False),
             D(glass(700, 780, 200, 0.8, 120), tc + 0.3, 0.35, CH, 6, x=700, snd=None),
             D(bottle(380, 700, 230), tc + 0.6, 0.35, CH, 6, x=420, snd=None),
             D("M450 470 C520 470 600 520 660 600", tc + 1.0, 0.3, "rgba(160,100,60,.9)", 10, x=560, snd=None),
             D(heart(400, 260, 1.2), tn - 0.05, 0.3, CH, 5, x=400),
             D("M350 200 L450 320", tn + 0.6, 0.2, RED, 7, x=400, snd=None),
             D(stranger(1180, 640, 1.5), tp - 0.2, 0.4, "rgba(237,235,228,.55)", 6, x=1180),
             D(ell(1180, 640, 30, 24), tz - 0.1, 0.3, RED, 5, x=1180),
             T("?", 1240, 470, tz + 0.2, size=80, cls="r", cv=True, snd=False)]
    return dict(items=items, poses=[[S(16), "hips"], [tc, "give"], [tn, "shrug"], [tz, "think"]])

def b16():
    td = A(17, "Dobra wiadomość"); tz = A(17, "zaprzyjaźnić"); tt = A(17, "trzy sposoby")
    items = [T("dobra wiadomość:", 150, 30, td - 0.05, size=84, cv=True),
             T("z sąsiadem da się zaprzyjaźnić", 150, 150, tz - 0.8, 0.8, size=70, cls="y", cv=True),
             D(door(560, 360, 230, 440), tz - 0.3, 0.4, CH, 6, x=670),
             D(handshake(680, 560), tz + 0.3, 0.4, YL, 6, x=680, snd=None),
             POP("I", 280, 420, tt - 0.05, size=110, cls="y", thud=0.4),
             T("zobacz", 250, 560, tt + 0.1, size=52, snd=False),
             POP("II", 940, 360, tt + 0.35, size=110, cls="y", thud=0.4),
             T("napisz", 930, 500, tt + 0.45, size=52, snd=False),
             POP("III", 1080, 560, tt + 0.7, size=110, cls="y", thud=0.4),
             T("licz dni", 1060, 700, tt + 0.8, size=52, snd=False)]
    return dict(items=items, poses=[[S(17), "hips"], [td, "wave"], [tz, "heart"], [tt, "pointL"]])

def b17():
    ts = A(18, "zobacz go"); to = A(18, "Obcemu"); tk = A(18, "Komuś"); td = A(18, "dużo trudniej")
    items = [T("sposób 1:", 150, 30, S(18) - 0.05, size=56, cls="dim"),
             POP("ZOBACZ GO", 150, 100, ts - 0.05, size=120, cls="y"),
             D(door(300, 330, 240, 470), to - 0.2, 0.4, CH, 6, x=420),
             D(karton(620, 650, 170, 120), to + 0.4, 0.3, CH, 6, x=700),
             D("M800 700 L900 700 M880 684 L900 700 L880 716", to + 0.8, 0.25, CH, 5, x=850, snd=None),
             *icon(peephole(1010, 450, 110), tk - 0.1, 0.3, x=1010),
             D(cross(660, 560, 1.6), td - 0.05, 0.25, RED, 7, x=680),
             T("stop", 700, 520, td + 0.2, size=56, cls="r", cv=True, snd=False)]
    return dict(items=items, poses=[[S(18), "hips"], [ts, "pointL"], [to, "give"], [tk, "think"], [td, "wow"]])

def b18():
    t11 = A(19, "2011"); tw = A(19, "wirtualnej"); tl = A(19, "lustro"); tn = A(19, "własną twarz"); tp = A(19, "Połowie"); ts = A(19, "siedemdziesięciu")
    items = [POP("2011", 150, 30, t11 - 0.05, size=120, cls="y"),
             T("zespół Hershfielda", 430, 70, t11 + 0.5, size=50, cls="dim"),
             D(stick_icon(1100, 680) + " " + stick_icon(1200, 680) + " " + stick_icon(1300, 680), A(19, "ludziom") - 0.1, 0.5, CH, 5, x=1200),
             D(vr(330, 400), tw - 0.1, 0.45, CH, 6, x=330),
             T("VR", 300, 470, tw + 0.5, size=48, cls="dim", snd=False),
             *icon(mirror(820, 470, 170, 230), tl - 0.2, 0.35, x=820),
             D(face(820, 450, 80), tn - 0.1, 0.4, CH, 6, x=820),
             D(wrinkles(820, 450, 80), ts - 0.4, 0.5, CH, 4, x=820),
             D("M760 370 L800 380 M840 380 L880 370", ts - 0.2, 0.2, "rgba(237,235,228,.85)", 9, x=820, snd=None),
             T("połowie:", 1060, 300, tp - 0.05, size=50, cls="dim"),
             POP("~70 lat", 1060, 380, ts - 0.05, size=96, cls="y")]
    return dict(items=items, poses=[[S(19), "hips"], [t11, "pointL"], [tl, "pointLlow"], [ts, "wow"]])

def b19():
    tp = A(20, "Potem"); tt = A(20, "tysiąc dolarów"); tc = A(20, "Ci, którzy"); to = A(20, "sto siedemdziesiąt"); tpo = A(20, "Pozostali"); tdw = A(20, "Ponad dwa")
    base = 780
    items = [T("w wyobraźni:", 150, 30, tp - 0.05, size=70, cv=True),
             D(bill(560, 50, 260, 120), tt - 0.2, 0.35, CH, 5, x=690),
             T("1000 $", 860, 70, tt + 0.1, size=70, cls="y", cv=True),
             D("M150 780 L1100 780", tc - 0.1, 0.4, CH, 6, x=620, snd=None),
             BAR(300, base, 200, int(172 / 172 * 420), tc + 1.2, 0.8, yellow=True),
             CNT(300, 245, 172, to - 0.05, 1.0, size=96, pre="", suf=" $"),
             T("zobaczyli siebie starszych", 180, 800, tc + 0.6, size=40, cls="y"),
             BAR(760, base, 200, int(80 / 172 * 420), tpo - 0.3, 0.6),
             CNT(760, 480, 80, tpo + 0.1, 0.7, size=96, pre="", suf=" $"),
             T("zwykłe lustro", 740, 800, tpo + 0.3, size=40, cls="dim"),
             POP("×2+", 1080, 380, tdw - 0.05, size=130, cls="y")]
    return dict(items=items, poses=[[S(20), "hips"], [tt, "pointL"], [to, "wow"], [tdw, "idea"]])

def b20():
    tz = A(21, "Zadanie"); to = A(21, "„od jutra”"); tzo = A(21, "zobacz jutrzejszego"); ts = A(21, "Siódma rano"); tj = A(21, "Jak się czujesz"); tc = A(21, "Co zastajesz")
    items = [T("zadanie na dziś", 150, 30, tz - 0.05, size=70, cls="y", cv=True),
             D(rect(130, 20, 560, 110), tz + 0.4, 0.5, YL, 4, x=400, snd=None),
             T("zanim powiesz „od jutra”…", 150, 170, to - 0.6, size=56),
             T("zobacz konkretną chwilę", 150, 250, tzo + 0.4, size=56, cls="y"),
             *icon(alarm(280, 520, 80), ts - 0.1, 0.25, x=280),
             POP("7:00", 220, 650, ts + 0.4, size=70),
             D(mini(600, 700, 1.4), tj - 0.2, 0.4, CH, 6, x=600),
             T("jak się czujesz?", 470, 400, tj - 0.05, size=48, cls="dim"),
             D(door(820, 360, 210, 420), tc - 0.3, 0.35, CH, 6, x=920),
             D(karton(1060, 680, 150, 100), tc + 0.3, 0.25, CH, 5, x=1130, snd=None),
             T("?", 1110, 560, tc + 0.6, size=90, cls="y", cv=True, snd=False)]
    return dict(items=items, poses=[[S(21), "hips"], [tz, "pointL"], [ts, "think"], [tc, "pointLlow"]])

def b21():
    ts = A(22, "napisz do niego"); tz = A(22, "Zwykły list"); tb = A(22, "Brzmi naiwnie"); tk = A(22, "ktoś to sprawdził")
    items = [T("sposób 2:", 150, 30, S(22) - 0.05, size=56, cls="dim"),
             POP("NAPISZ DO NIEGO", 150, 100, ts - 0.05, size=110, cls="y"),
             D(door(820, 320, 240, 480), ts + 0.6, 0.4, CH, 6, x=940),
             *icon([envelope(400, 560, 280, 170)], tz - 0.1, 0.4, x=540),
             T("do: ja", 470, 490, tz + 0.4, size=50, cv=True, snd=False),
             D("M700 700 L800 760 M780 736 L800 760 L772 770", tz + 0.7, 0.25, YL, 6, x=750, snd=None),
             T("naiwne?", 200, 820, tb - 0.05, size=56, cls="dim"),
             D(check(1150, 450, 2.2), tk - 0.05, 0.3, YL, 8, x=1180),
             T("sprawdzone", 1100, 520, tk + 0.2, size=48, cls="y", snd=False)]
    return dict(items=items, poses=[[S(22), "hips"], [ts, "pointL"], [tb, "shrug"], [tk, "idea"]])

def b22():
    t18 = A(23, "2018"); tp = A(23, "pięciuset"); tj = A(23, "Jedni"); tdr = A(23, "drudzy"); tc = A(23, "Ci od dwudziestu"); tcz = A(23, "częściej"); td = A(23, "I dłużej")
    items = [POP("2018", 150, 30, t18 - 0.05, size=120, cls="y"),
             T("~500 studentów", 470, 60, tp - 0.05, size=66, cv=True),
             D(envelope(200, 280, 240, 150), tj - 0.1, 0.35, CH, 6, x=320),
             D(ell(400, 320, 26, 26) + " M380 310 L420 310 M380 330 L420 330", tj + 0.3, 0.25, CH, 4, x=400, snd=None),
             T("+3 mies.", 230, 580, tj + 0.6, size=54, snd=False),
             D(envelope(640, 280, 240, 150), tdr - 0.1, 0.35, CH, 6, x=760),
             T("+20 lat", 680, 580, tdr + 0.3, size=54, cls="y", snd=False),
             D(runner(1080, 380, 1.3), tc - 0.1, 0.4, YL, 6, x=1080),
             D("M960 330 L1000 330 M950 370 L990 370 M965 410 L1000 410", tc + 0.4, 0.2, YL, 5, x=980, snd=None),
             T("częściej ćwiczyli", 960, 520, tcz - 0.1, size=48, cls="y"),
             BAR(960, 800, 90, 120, td - 0.3, 0.4),
             BAR(1080, 800, 90, 170, td - 0.05, 0.4, yellow=True),
             T("i dłużej", 1180, 680, td + 0.1, size=50, cls="y", cv=True)]
    return dict(items=items, poses=[[S(23), "hips"], [t18, "pointL"], [tdr, "pointLlow"], [tc, "wow"]])

def b23():
    tz = A(24, "Zadanie"); tk = A(24, "Kim jesteś"); tn = A(24, "na czym"); tcz = A(24, "czego się boisz"); tni = A(24, "Nie musisz"); tw = A(24, "Wystarczy")
    items = [T("zadanie:", 150, 30, tz - 0.05, size=60, cls="dim"),
             T("5 zdań do siebie za 20 lat", 380, 30, tz + 0.3, size=66, cls="y", cv=True),
             D(rect(200, 170, 620, 560), tz + 1.0, 0.5, CH, 5, x=510)]
    rows = [(tz + 1.5, ""), (tk - 0.05, "kim jestem teraz"), (tn - 0.05, "na czym mi zależy"), (tcz - 0.05, "czego się boję"), (tcz + 0.6, "")]
    for i, (t, lab) in enumerate(rows):
        y = 250 + i * 95
        items += [T(f"{i+1}.", 230, y - 40, t, size=46, cls="dim", snd=False),
                  D(f"M290 {y+10} L780 {y+10}", t + 0.05, 0.25, CH, 3, x=520, snd=None)]
        if lab: items.append(T(lab, 300, y - 42, t + 0.1, size=44))
    items += [D(pen(700, 700), tk + 0.4, 0.3, CH, 5, x=760, snd=None),
              T("nie musisz wysyłać", 900, 300, tni - 0.05, size=48, cls="dim"),
              D(handshake(1080, 560), tw - 0.1, 0.4, YL, 6, x=1080),
              POP("poznaj go", 920, 640, tw + 0.5, size=80, cls="y")]
    return dict(items=items, poses=[[S(24), "hips"], [tz, "pointL"], [tk, "think"], [tw, "heart"]])

def b24():
    ts = A(25, "licz w dniach"); tk = A(25, "„Kiedyś”"); ti = A(25, "inna planeta"); to = A(25, "mieszka obcy")
    items = [T("sposób 3:", 150, 30, S(25) - 0.05, size=56, cls="dim"),
             POP("LICZ W DNIACH", 150, 100, ts - 0.05, size=110, cls="y"),
             T("„kiedyś”", 180, 300, tk - 0.05, size=56),
             T("„za rok”", 200, 380, tk + 0.6, size=56, snd=False),
             T("„za 30 lat”", 220, 460, tk + 1.3, size=56, snd=False),
             D(rocket(300, 760), ti - 0.4, 0.4, CH, 6, x=380),
             D("M460 640 C600 560 760 520 860 500", ti - 0.1, 0.4, "rgba(237,235,228,.5)", 4, x=650, snd=None),
             *icon(planet(1030, 480, 120), ti + 0.1, 0.35, x=1030),
             D(stranger(1050, 320, 0.9), to - 0.1, 0.4, CH, 5, x=1050),
             T("obcy", 1140, 230, to + 0.4, size=50, cls="y", cv=True, snd=False)]
    return dict(items=items, poses=[[S(25), "hips"], [ts, "pointL"], [ti, "shrug"], [to, "pointLlow"]])

def b25():
    tn = A(26, "Neil Lewis"); t15 = A(26, "2015"); tp = A(26, "ponad tysiąc"); tj = A(26, "Jednym"); ti = A(26, "Innym"); tc = A(26, "Ci od dni"); tw = A(26, "cztery razy")
    items = [D(stick_icon(210, 110), tn - 0.1, 0.3, CH, 5, x=210),
             D(stick_icon(320, 110), tn + 0.5, 0.3, CH, 5, x=320, snd=None),
             T("N. Lewis · D. Oyserman", 400, 60, tn + 0.3, size=48, cls="dim"),
             POP("2015", 1000, 30, t15 - 0.05, size=110, cls="y"),
             T("1000+ osób · kiedy zaczniesz oszczędzać?", 150, 210, tp - 0.05, size=48),
             D(rect(180, 330, 330, 110), tj - 0.1, 0.3, CH, 5, x=340),
             T("30 lat", 230, 340, tj + 0.4, size=70, cv=True, snd=False),
             D(rect(180, 560, 420, 110), ti - 0.1, 0.3, CH, 5, x=390),
             T("10 950 dni", 210, 570, ti + 0.6, size=70, cls="y", cv=True, snd=False),
             D("M620 615 L760 615 M736 595 L760 615 L736 635", tc - 0.1, 0.3, YL, 7, x=690),
             T("start", 780, 580, tc + 0.3, size=56, cls="y", snd=False),
             D("M530 385 L1170 385 M1146 365 L1170 385 L1146 405", tc + 0.5, 0.6, CH, 7, x=850, snd=None),
             T("start", 1190, 350, tc + 1.1, size=56, cls="dim", snd=False),
             POP("×4 wcześniej", 640, 740, tw - 0.05, size=96, cls="y")]
    return dict(items=items, poses=[[S(26), "hips"], [tn, "pointL"], [tj, "pointLlow"], [tc, "idea"], [tw, "wow"]])

def b26():
    tz = A(27, "Zadanie"); tp = A(27, "policz dni"); te_ = A(27, "Egzamin"); tj = A(27, "Jest za tyle"); tzp = A(27, "Zapisz")
    items = [T("zadanie:", 150, 30, tz - 0.05, size=60, cls="dim"),
             T("zamiast „kiedyś” → policz dni", 380, 30, tp - 0.6, size=60, cls="y", cv=True),
             T("jedna rzecz, którą odkładasz", 150, 130, A(27, "weź") - 0.05, size=52),
             T("egzamin: „w czerwcu”", 180, 230, te_ - 0.05, size=64, cv=True),
             D("M170 280 L760 270", tj - 0.1, 0.3, RED, 9, x=470),
             CNT(200, 360, 172, tj + 0.2, 1.2, size=150, pre="", suf=" dni"),
             D(mirror(1000, 420, 150, 210)[0], tzp - 0.3, 0.4, CH, 6, x=1000),
             D(note_(910, 330, 180, 110), tzp + 0.2, 0.25, YL, 5, x=1000, snd=None),
             T("172 dni", 930, 350, tzp + 0.5, size=52, cls="y", cv=True, snd=False),
             T("codziennie na oczach", 820, 700, tzp + 1.0, size=48, cls="dim")]
    return dict(items=items, poses=[[S(27), "hips"], [tz, "pointL"], [tj, "wow"], [tzp, "pointLlow"]])

def b27():
    tw = A(28, "Wieczór"); tm = A(28, "Maskotka patrzy"); tp = A(28, "Przykleja"); td = A(28, "„Dla jutrzejszej"); ti = A(28, "I idzie spać")
    items = [T("wieczór.", 150, 30, tw - 0.05, size=80, cv=True),
             D(window(820, 120, 220, 200), tw + 0.2, 0.35, CH, 5, x=930, snd=None),
             D(moon(960, 220), tw + 0.5, 0.25, YL, 5, x=960, snd=None),
             *icon(sinkk(420, 560, 360), tm - 0.2, 0.35, x=420),
             D(stack(400, 540, 7), tm + 0.4, 0.5, CH, 5, x=400, snd=None),
             D(note_(250, 650, 300, 110), tp - 0.05, 0.3, YL, 5, x=400),
             T("dla jutrzejszej mnie", 262, 678, td - 0.05, size=40, cls="y", cv=True),
             D(bed(880, 760, 380)[0], ti - 0.2, 0.4, CH, 5, x=1060),
             T("z z z", 1100, 560, ti + 0.3, size=56, cls="dim", cv=True, snd=False)]
    return dict(items=items, poses=[[S(28), "hips"], [tm, "think"], [tp, "pointLlow"], [ti, "hang"]],
                moves=[[ti - 0.1, ti + 0.9, MX, 1660], [ti + 1.0, ti + 1.7, 1660, MX]])

def b28():
    tr = A(29, "Rano wchodzi"); tz = A(29, "Zlew dalej"); tk = A(29, "Karteczka dalej"); tw = A(29, "wściekła"); tn = A(29, "Tylko na kogo")
    items = [T("rano.", 150, 30, tr - 0.05, size=80, cv=True),
             D(window(820, 120, 220, 200), tr + 0.2, 0.3, CH, 5, x=930, snd=None),
             D(lamp(930, 220, 40) + " " + rays(930, 220, 40, 8, 26), tr + 0.4, 0.4, YL, 5, x=930, snd=None),
             *icon(sinkk(420, 560, 360), tz - 0.2, 0.3, x=420),
             D(stack(400, 540, 7), tz + 0.3, 0.4, CH, 5, x=400, snd=None),
             D(note_(250, 650, 300, 110), tk - 0.05, 0.3, YL, 5, x=400),
             T("dla jutrzejszej mnie", 262, 678, tk + 0.2, size=40, cls="y", cv=True, snd=False),
             D(storm(1280, 180), tw - 0.1, 0.4, RED, 6, x=1280),
             POP("grr!", 1060, 380, tw + 0.2, size=80, cls="r", thud=0.5),
             BUB("na kogo?", 760, 820, tn - 0.05)]
    return dict(items=items, poses=[[S(29), "hips"], [tr, "think"], [tz, "facepalm"], [tw, "wow"], [tn, "shrug"]], shakes=[[tw, 5]])

def b29():
    tn = A(30, "Następnego"); tj = A(30, "Jeden umyty"); tk = A(30, "Kawę obok"); tno = A(30, "I nową"); tkg = A(30, "„Kawa gotowa")
    tr = A(31, "Rano czyta"); tp = A(31, "pierwszy raz"); tpo = A(31, "pojutrze")
    o = S(31) - 0.3
    items = [T("następny wieczór.", 150, 30, tn - 0.05, size=76, cv=True, out=o),
             D("M150 640 L1100 640", tn + 0.6, 0.4, CH, 6, x=620),
             D(mug(320, 640, 1.2), tj - 0.05, 0.35, CH, 6, x=320),
             T("umyty", 260, 680, tj + 0.4, size=44, cls="dim", snd=False, out=o),
             D(machine(520, 640), tk - 0.1, 0.4, CH, 5, x=610),
             D(tin(800, 640), tk + 0.4, 0.3, CH, 5, x=800, snd=None),
             D(note_(880, 230, 360, 170), tno - 0.05, 0.3, YL, 5, x=1060),
             T("kawa gotowa.", 905, 250, tkg - 0.05, size=46, cls="y", cv=True),
             T("od wczorajszej ciebie", 900, 320, tkg + 0.9, size=36, cls="y", cv=True),
             D(heart(1200, 360, 0.6), tkg + 1.6, 0.2, YL, 4, x=1200, snd=None),
             # F31
             D("M303 512 C287 492 317 478 303 452 M339 512 C323 492 353 478 339 452", tr - 0.1, 0.35, CH, 4, x=330, snd=None),
             T("rano.", 150, 30, tr - 0.05, size=76, cv=True, snd=False),
             D(note_(560, 300, 220, 90), tpo - 0.6, 0.25, YL, 4, x=670, snd=None),
             T("na pojutrze", 575, 315, tpo - 0.3, size=40, cls="y", cv=True)]
    return dict(items=items, poses=[[S(30), "hips"], [tj, "pointLlow"], [tno, "heart"], [S(31), "hips"], [tr, "think"], [tp, "heart"], [tpo, "wave"]])

def b30():
    tl = A(32, "Ukryta lekcja"); tj = A(32, "jutrzejszy ty"); tp = A(32, "Przyjdzie z tym"); td = A(32, "dziś zostawisz")
    items = [T("ukryta lekcja:", 150, 50, tl - 0.05, size=84, cls="y", cv=True),
             T("jutrzejszy ty", 150, 170, tj - 0.05, 0.6, size=110, cv=True),
             T("nie przyjdzie silniejszy.", 150, 290, tj + 0.8, 0.8, size=110, cv=True),
             T("przyjdzie z tym,", 150, 460, tp - 0.05, 0.6, size=104, cls="y", cv=True),
             T("co mu dziś zostawisz.", 150, 580, td - 0.8, 0.8, size=104, cls="y", cv=True),
             D(mug(1180, 860, 1.0, steam=True), td + 0.1, 0.4, YL, 5, x=1180)]
    return dict(items=items, poses=[[S(32), "hips"], [tj, "think"], [tp, "heart"]], cam=[[S(32), 1.04, 760, 420, 4.5]])

def b31():
    td = A(33, "Dziś wieczorem"); tt = A(33, "Taką, z której"); ta = A(33, "A w następnym"); tdl = A(33, "dlaczego pierwsze"); tz = A(33, "trudno zmienić")
    items = [T("dziś wieczorem:", 150, 30, td - 0.05, size=70, cv=True),
             T("zostaw sobie jedną małą rzecz", 150, 120, td + 0.8, size=60, cls="y", cv=True),
             D(door(250, 260, 200, 380), td + 1.0, 0.35, CH, 6, x=350),
             *icon(gift(560, 640, 150, 110), tt - 0.1, 0.3, color=YL, x=560),
             T("w następnym odcinku:", 150, 700, ta - 0.05, size=46, cls="dim"),
             T("dlaczego pierwsze wrażenie", 150, 760, tdl - 0.05, size=56, cls="y"),
             T("tak trudno zmienić?", 150, 830, tz - 0.6, size=56, cls="y"),
             D(handshake(1000, 520), tdl + 0.2, 0.4, CH, 6, x=1000),
             *icon(stopwatch(1000, 330, 56), tdl + 0.7, 0.2, x=1000),
             T("0,1 s", 1080, 300, tdl + 1.2, size=54, cv=True, snd=False)]
    return dict(items=items, poses=[[S(33), "hips"], [td, "pointL"], [tt, "heart"], [ta, "pointLlow"], [tz, "think"]])

BUILD = [("b01", 1, b01), ("b02", 2, b02), ("b03", 3, b03), ("b04", 4, b04), ("b05", 6, b05), ("b06", 7, b06), ("b07", 8, b07),
         ("b08", 9, b08), ("b09", 10, b09), ("b10", 11, b10), ("b11", 12, b11), ("b12", 13, b12), ("b13", 14, b13), ("b14", 15, b14),
         ("b15", 16, b15), ("b16", 17, b16), ("b17", 18, b17), ("b18", 19, b18), ("b19", 20, b19), ("b20", 21, b20), ("b21", 22, b21),
         ("b22", 23, b22), ("b23", 24, b23), ("b24", 25, b24), ("b25", 26, b25), ("b26", 27, b26), ("b27", 28, b27), ("b28", 29, b28),
         ("b29", 31, b29), ("b30", 32, b30), ("b31", 33, b31)]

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
                 *icon(gift(500, 760, 170, 130), start + 1.4, 0.35, color=YL, x=500),
                 D(door(780, 440, 200, 380), start + 2.4, 0.4, CH, 6, x=880)],
                poses=[[start, "hips"], [start + 0.6, "wave"], [start + 4.5, "hips"]], fadeOut=1.2)
    boards.append(out)
    return boards

if __name__ == "__main__":
    for b in build():
        print(f"{b.name:6s} {b.start:7.2f} → {b.end:7.2f} ({b.end - b.start:5.2f}s) erase {b.erase}")
