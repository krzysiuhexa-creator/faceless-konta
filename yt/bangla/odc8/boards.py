"""33 plansze „Dziwne historie #8: fałszerz, który oszukał Göringa” (Han van Meegeren) – Nie wiem, ale bangla.
Wszystkie rysunki własne (SVG/HTML), pisane od nowa pod ten odcinek: malarz w berecie jako sylwetka-naklejka (bez podobizny),
„obrazy” jako puste złote ramy z kilkoma kreskami (żadnych kopii prawdziwych płócien), piekarnik, bakelitowy telefon, wałek,
kopalnia soli, kraty, waga. Göring = sylwetka w czapce z podpisem, bez symboli nazistowskich. Bredius, krytycy i śledczy jako ikonki.
Areszt i śmierć bohatera pokazane spokojnie: bez naklejek i żartów."""
import math, random
from engine import *

CH = {1: "<b>01</b>oszust z musu", 2: "<b>02</b>kim był", 3: "<b>03</b>obraz z piekarnika", 4: "<b>04</b>wielki numer",
      5: "<b>05</b>göring", 6: "<b>06</b>przyznaję się!", 7: "<b>07</b>bohater", 8: "<b>08</b>finał"}
SEC = {**{i: 1 for i in range(1, 5)}, **{i: 2 for i in range(5, 8)}, **{i: 3 for i in range(8, 12)}, **{i: 4 for i in range(12, 16)},
       **{i: 5 for i in range(16, 20)}, **{i: 6 for i in range(20, 27)}, **{i: 7 for i in range(27, 31)}, **{i: 8 for i in range(31, 34)}}
OUTRO = 6.5
SKIN = "#e9c49f"
GOLD, GOLD_D = "#d9a93a", "#8a6416"
COAT = "#3b4d6b"
BERET = "#b0304a"
POLICE = "#24324a"
UNIF = "#6f7a86"
CANVAS = "#d9cfb4"
SRC_A = "źródło: Wikipedia, Essential Vermeer, TheCollector"
SRC_B = "źródło: Wikipedia, History Hit, Messy Nessy Chic"
SRC_C = "źródło: Essential Vermeer, FutureLearn, TIME (1947)"


def B(fid, head, sub="", **kw):
    kw.setdefault("chip", CH[SEC[fid]])
    return Board(fid, head, sub, **kw)


def T(txt, size=44, color="#fff", extra=""):
    return f'<div class="txt" style="font-size:{size}px;color:{color};{extra}">{txt}</div>'

def stamp(txt, size=80, col=RED):
    return f'<div class="stamp" style="font-size:{size}px;border-color:{col};color:{col}">{txt}</div>'

def pill(txt, size=40, extra=""):
    return f'<div class="pill" style="font-size:{size}px;{extra}">{txt}</div>'

def ypill(txt, size=46, bg=Y, fg="#111"):
    return f'<div class="ypill" style="font-size:{size}px;background:{bg};color:{fg}">{txt}</div>'

def chyba(txt="(chyba)", size=42, bg=P):
    return f'<div class="chyba" style="font-size:{size}px;background:{bg}">{txt}</div>'

def big(txt, size=140, color="#fff"):
    return f'<div class="big" style="font-size:{size}px;color:{color}">{txt}</div>'

def dymek(txt, size=38, w=None, tail="left"):
    ww = f"width:{w}px;white-space:normal;" if w else "white-space:nowrap;"
    side = "left:40px" if tail == "left" else "right:40px"
    return (f'<div style="position:relative;background:#fff;color:#111;border-radius:30px;padding:16px 30px;font-weight:800;font-size:{size}px;'
            f'{ww}box-shadow:0 8px 0 #000;text-align:center">{txt}<div style="position:absolute;{side};bottom:-26px;width:0;height:0;'
            f'border-left:18px solid transparent;border-right:18px solid transparent;border-top:30px solid #fff"></div></div>')

def svgw(w, h, vb, inner, sticker=True):
    g = f'<g filter="url(#stk)">{inner}</g>' if sticker else inner
    return f'<svg width="{w}" height="{h}" viewBox="{vb}" style="overflow:visible;display:block">{g}</svg>'

def tx(x, y, s, size=40, col="#fff", anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Poppins" font-weight="900" font-style="italic" font-size="{size}" fill="{col}">{s}</text>'


# ─────────── rysunki (wszystkie nowe, pod ten odcinek) ───────────
def czlowiek(size=220, body=COAT, hat="beret", pose=0, prop=None, face=True):
    """sylwetka-naklejka: płaszcz, głowa, nakrycie głowy; pose: 0 ręce w dół, 1 jedna ręka w górę, 2 obie w górę, 3 ręce na biodrach"""
    arms = [((-46, -20), (-62, 70), (46, -20), (62, 70)), ((-46, -20), (-64, 70), (46, -20), (100, -80)),
            ((-46, -20), (-104, -86), (46, -20), (104, -86)), ((-46, -20), (-86, 30), (46, -20), (86, 30))][pose]
    a = "".join(f'<path d="M{x0} {y0} L{x1} {y1}" stroke="{body}" stroke-width="24" stroke-linecap="round"/>'
                f'<circle cx="{x1}" cy="{y1}" r="13" fill="{SKIN}"/>' for x0, y0, x1, y1 in (arms[0] + arms[1], arms[2] + arms[3]))
    hats = {"beret": f'<ellipse cx="6" cy="-118" rx="50" ry="20" fill="{BERET}"/><circle cx="10" cy="-136" r="7" fill="{BERET}"/>',
            "czapka": f'<path d="M-46 -112 L46 -112 L40 -140 L-40 -140 Z" fill="{POLICE}"/><rect x="-54" y="-116" width="108" height="14" rx="6" fill="#111"/><circle cx="0" cy="-126" r="6" fill="{Y}"/>',
            "oficer": f'<path d="M-52 -116 C-60 -160 60 -160 52 -116 Z" fill="{UNIF}"/><rect x="-58" y="-120" width="116" height="16" rx="7" fill="#2a2f36"/>',
            "kapelusz": '<rect x="-56" y="-118" width="112" height="12" rx="6" fill="#2a2a2a"/><rect x="-34" y="-158" width="68" height="44" rx="8" fill="#2a2a2a"/>',
            "none": ""}
    eyes = '<circle cx="-14" cy="-92" r="5" fill="#111"/><circle cx="14" cy="-92" r="5" fill="#111"/>' if face else ""
    pr = prop or ""
    inner = (f'<path d="M-50 -30 Q-56 90 -60 120 L60 120 Q56 90 50 -30 Q0 -46 -50 -30 Z" fill="{body}"/>{a}'
             f'<rect x="-40" y="116" width="26" height="40" rx="10" fill="#222"/><rect x="14" y="116" width="26" height="40" rx="10" fill="#222"/>'
             f'<circle cx="0" cy="-86" r="40" fill="{SKIN}"/>{eyes}{hats[hat]}{pr}')
    return svgw(size, size * 1.35, "-130 -175 260 350", inner)

def pedzel():
    return '<g transform="translate(100,-80) rotate(-30)"><rect x="-6" y="-70" width="12" height="70" rx="5" fill="#8a5a2a"/><path d="M-9 -70 L9 -70 L4 -100 L-4 -100 Z" fill="#ff4fa0"/></g>'

def lupa():
    return '<g transform="translate(100,-80)"><circle cx="0" cy="-26" r="28" fill="rgba(160,210,255,.5)" stroke="#333" stroke-width="9"/><rect x="-5" y="0" width="10" height="40" rx="4" fill="#333"/></g>'

def notes():
    return '<g transform="translate(62,70)"><rect x="-26" y="-34" width="52" height="64" rx="6" fill="#fff"/><path d="M-16 -16 H16 M-16 0 H16 M-16 16 H8" stroke="#888" stroke-width="5"/></g>'

def monokl():
    return '<circle cx="14" cy="-92" r="15" fill="none" stroke="#d9a93a" stroke-width="5"/><path d="M28 -84 Q40 -50 30 -30" stroke="#d9a93a" stroke-width="3" fill="none"/>'

def rama(w=300, h=240, inner="kreski", lab=None, col=GOLD):
    """pusta złota rama; w środku tylko kilka kresek (bez kopiowania prawdziwych obrazów)"""
    hw, hh = w / 2, h / 2
    ins = ""
    if inner == "kreski":
        ins = (f'<path d="M{-hw+40} {hh-50} Q{-hw/2} {-hh/4} 0 {hh/6} T{hw-40} {-hh/5}" stroke="#a89470" stroke-width="7" fill="none" stroke-linecap="round"/>'
               f'<circle cx="{-hw/3:.0f}" cy="{-hh/3:.0f}" r="{min(w,h)/12:.0f}" fill="#b9a67e"/>')
    elif inner == "?":
        ins = tx(0, 28, "?", min(w, h) * 0.45, "#7a6a4a")
    elif inner == "zarys":
        ins = (f'<circle cx="0" cy="{-hh/3:.0f}" r="{min(w,h)/9:.0f}" fill="none" stroke="#8a7a5a" stroke-width="6"/>'
               f'<path d="M{-w/6:.0f} {hh-40} Q0 {-hh/8:.0f} {w/6:.0f} {hh-40}" stroke="#8a7a5a" stroke-width="6" fill="none"/>')
    labs = tx(0, hh + 62, lab, 36, "#fff") if lab else ""
    return svgw(w + 60, h + 120, f"{-hw-30} {-hh-30} {w+60} {h+120}",
                f'<rect x="{-hw-22}" y="{-hh-22}" width="{w+44}" height="{h+44}" rx="6" fill="{col}"/><rect x="{-hw-8}" y="{-hh-8}" width="{w+16}" height="{h+16}" fill="{GOLD_D}"/>'
                f'<rect x="{-hw}" y="{-hh}" width="{w}" height="{h}" fill="{CANVAS}"/>{ins}{labs}')

def kalendarz(top, bot, w=220, col=RED):
    return svgw(w, w * 1.05, "-110 -110 220 230",
                f'<rect x="-100" y="-90" width="200" height="200" rx="18" fill="#fff"/><rect x="-100" y="-90" width="200" height="58" rx="18" fill="{col}"/>'
                f'<rect x="-100" y="-50" width="200" height="18" fill="{col}"/>{tx(0, -48, bot, 34, "#fff")}{tx(0, 60, top, 86 if len(top) <= 4 else 64, "#111")}'
                '<rect x="-60" y="-104" width="14" height="34" rx="6" fill="#444"/><rect x="46" y="-104" width="14" height="34" rx="6" fill="#444"/>')

def kamienice(w=900):
    """wąskie holenderskie kamienice ze szczytami schodkowymi"""
    cols = ["#8a4a32", "#5d6a7a", "#a0683a", "#6a4a5a", "#7a5a3a"]
    s = ""
    n = 5; dw = 200
    for i in range(n):
        x = -n * dw / 2 + i * dw; c = cols[i % len(cols)]; h = 300 + (i % 2) * 60
        s += (f'<path d="M{x} 0 L{x} {-h} L{x+30} {-h} L{x+30} {-h-40} L{x+60} {-h-40} L{x+60} {-h-80} L{x+dw-60} {-h-80} L{x+dw-60} {-h-40} '
              f'L{x+dw-30} {-h-40} L{x+dw-30} {-h} L{x+dw} {-h} L{x+dw} 0 Z" fill="{c}"/>')
        for r in range(2):
            for k in range(2):
                s += f'<rect x="{x+36+k*80}" y="{-h+40+r*100}" width="48" height="66" rx="4" fill="#ffe8a0"/>'
        s += f'<rect x="{x+dw/2-26}" y="-80" width="52" height="80" rx="6" fill="#2a1a12"/>'
    return svgw(w, w * 0.5, f"{-n*dw/2-10} -440 {n*dw+20} 450", s)

def piekarnik(w=360, para=True, plotno=True):
    st = ('<path d="M-40 -170 Q-60 -200 -40 -230 Q-20 -260 -40 -290 M10 -170 Q-10 -200 10 -230 Q30 -260 10 -290 M60 -170 Q40 -200 60 -230" '
          'stroke="#fff" stroke-width="10" fill="none" stroke-linecap="round" opacity=".85"/>') if para else ""
    pl = f'<rect x="-110" y="-40" width="170" height="120" fill="{CANVAS}"/><rect x="-110" y="-40" width="170" height="120" fill="none" stroke="{GOLD}" stroke-width="6"/>' if plotno else ""
    inner = (f'<rect x="-160" y="-150" width="320" height="300" rx="20" fill="#cfd3d8"/><rect x="-160" y="-150" width="320" height="60" rx="20" fill="#9aa0a8"/>'
             f'<circle cx="-100" cy="-120" r="14" fill="#333"/><circle cx="-50" cy="-120" r="14" fill="#333"/><rect x="40" y="-132" width="90" height="24" rx="8" fill="#ff8a3a"/>'
             f'<rect x="-130" y="-70" width="260" height="190" rx="14" fill="#2b1a10"/><rect x="-118" y="-58" width="236" height="166" rx="10" fill="#ff7a2a" opacity=".55"/>{pl}{st}'
             '<rect x="-100" y="128" width="200" height="14" rx="7" fill="#666"/>')
    return svgw(w, w * 1.2, "-180 -300 360 460", inner)

def telefon(w=260):
    inner = ('<path d="M-120 60 L-90 -30 L90 -30 L120 60 Z" fill="#1a1a1a"/><circle cx="0" cy="16" r="52" fill="#333"/>'
             + "".join(f'<circle cx="{38*math.cos(a):.0f}" cy="{16+38*math.sin(a):.0f}" r="9" fill="#ddd"/>' for a in [i * 0.6 - 2.6 for i in range(8)])
             + '<path d="M-130 -60 Q-130 -100 -80 -100 L80 -100 Q130 -100 130 -60 L100 -44 Q80 -70 0 -70 Q-80 -70 -100 -44 Z" fill="#1a1a1a"/>')
    return svgw(w, w * 0.75, "-140 -120 280 200", inner)

def sloik(w=140, col=P):
    return svgw(w, w * 1.2, "-70 -90 140 170", f'<rect x="-50" y="-60" width="100" height="130" rx="18" fill="{col}"/><rect x="-56" y="-80" width="112" height="28" rx="8" fill="#ddd"/><rect x="-30" y="-20" width="60" height="40" rx="6" fill="#fff"/>{tx(0, 10, "FARBA", 16, "#111")}')

def walek(w=360):
    return svgw(w, w * 0.35, "-190 -60 380 120", '<rect x="-120" y="-40" width="240" height="80" rx="40" fill="#c8915a"/><rect x="-180" y="-12" width="70" height="24" rx="12" fill="#8a5a2a"/><rect x="110" y="-12" width="70" height="24" rx="12" fill="#8a5a2a"/><path d="M-80 -30 V30 M0 -34 V34 M80 -30 V30" stroke="#a87440" stroke-width="5"/>')

def peknieta(w=300, h=220):
    cr = "M-120 -60 L-60 -10 L-80 40 M-60 -10 L10 -30 L40 30 L110 10 M10 -30 L30 -90 M40 30 L20 90 M-80 40 L-130 80"
    return svgw(w + 40, h + 40, f"{-w/2-20} {-h/2-20} {w+40} {h+40}",
                f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" fill="{CANVAS}"/><rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" fill="none" stroke="{GOLD}" stroke-width="12"/>'
                f'<path d="{cr}" stroke="#2a2018" stroke-width="6" fill="none" stroke-linecap="round"/>')

def kamien(w=160):
    return svgw(w, w * 0.8, "-90 -70 180 140", '<path d="M-80 40 L-60 -40 L0 -60 L70 -30 L80 40 Z" fill="#8a8f96"/><path d="M-40 -20 L-10 -30 M20 10 L50 0" stroke="#5a5f66" stroke-width="6"/>')

def galaretka(w=160):
    return svgw(w, w * 0.8, "-90 -70 180 140", '<path d="M-70 50 Q-80 -50 0 -50 Q80 -50 70 50 Z" fill="#59d38a"/><ellipse cx="-24" cy="-20" rx="14" ry="22" fill="#b8f0cf"/><rect x="-86" y="44" width="172" height="16" rx="8" fill="#ddd"/>')

def okno_swiatlo(w=520):
    inner = (f'<rect x="-120" y="-200" width="200" height="260" rx="8" fill="#20304a"/><rect x="-108" y="-188" width="176" height="236" fill="#9ec7ff"/>'
             '<path d="M-20 -188 V48 M-108 -70 H68" stroke="#20304a" stroke-width="12"/>'
             f'<path d="M68 -180 L260 60 L120 200 L68 48 Z" fill="{Y}" opacity=".45"/>')
    return svgw(w, w * 0.85, "-140 -220 420 440", inner, sticker=False)

def kurtyna(w=520):
    return svgw(w, w * 0.8, "-260 -200 520 420", '<path d="M-260 -200 H260 V-150 H-260 Z" fill="#7a1a2a"/><path d="M-260 -150 Q-200 60 -250 220 L-140 220 Q-180 40 -150 -150 Z" fill="#a02236"/><path d="M260 -150 Q200 60 250 220 L140 220 Q180 40 150 -150 Z" fill="#a02236"/>')

def czasopismo(w=260, tyt="SZTUKA"):
    return svgw(w, w * 1.3, "-110 -150 220 290", f'<rect x="-100" y="-140" width="200" height="270" rx="8" fill="#f2ede0"/><rect x="-100" y="-140" width="200" height="56" fill="{P}"/>{tx(0, -100, tyt, 26, "#fff")}'
                f'<rect x="-70" y="-60" width="140" height="100" fill="{GOLD}"/><rect x="-58" y="-48" width="116" height="76" fill="{CANVAS}"/><path d="M-70 70 H70 M-70 96 H40" stroke="#888" stroke-width="8"/>')

def muzeum(w=520):
    cols = "".join(f'<rect x="{-180+i*80}" y="-90" width="34" height="170" fill="#e8e2d2"/>' for i in range(5))
    return svgw(w, w * 0.7, "-250 -220 500 340", f'<path d="M-230 -90 L0 -200 L230 -90 Z" fill="#d6cdb8"/><rect x="-220" y="-100" width="440" height="20" fill="#bfb49c"/>{cols}<rect x="-230" y="80" width="460" height="30" fill="#bfb49c"/>{tx(0, -118, "MUZEUM", 34, "#5a4a30")}')

def worek(w=160, lab="fl."):
    return svgw(w, w * 1.1, "-80 -100 160 180", f'<path d="M-20 -70 L20 -70 L14 -50 Q80 -20 70 40 Q60 74 0 74 Q-60 74 -70 40 Q-80 -20 -14 -50 Z" fill="#b8843f"/><rect x="-26" y="-60" width="52" height="12" rx="6" fill="#7a5524"/>{tx(0, 34, lab, 40, "#2a1a0a")}')

def waga(w=700, l="", r="", tilt=-10):
    a = math.radians(tilt); lx, ly = -260 * math.cos(a), -260 * math.sin(a) * -1; rx, ry = 260 * math.cos(a), -(260 * math.sin(a))
    ly, ry = 260 * math.sin(a), -260 * math.sin(a)
    inner = (f'<rect x="-12" y="-40" width="24" height="300" fill="#9aa0a8"/><rect x="-120" y="250" width="240" height="30" rx="10" fill="#9aa0a8"/>'
             f'<path d="M{lx:.0f} {ly-40:.0f} L{rx:.0f} {ry-40:.0f}" stroke="#cfd3d8" stroke-width="18" stroke-linecap="round"/><circle cx="0" cy="-40" r="20" fill="{Y}"/>'
             f'<path d="M{lx:.0f} {ly-40:.0f} L{lx-90:.0f} {ly+80:.0f} M{lx:.0f} {ly-40:.0f} L{lx+90:.0f} {ly+80:.0f} M{rx:.0f} {ry-40:.0f} L{rx-90:.0f} {ry+80:.0f} M{rx:.0f} {ry-40:.0f} L{rx+90:.0f} {ry+80:.0f}" stroke="#cfd3d8" stroke-width="5"/>'
             f'<path d="M{lx-110:.0f} {ly+80:.0f} Q{lx:.0f} {ly+140:.0f} {lx+110:.0f} {ly+80:.0f} Z" fill="#cfd3d8"/><path d="M{rx-110:.0f} {ry+80:.0f} Q{rx:.0f} {ry+140:.0f} {rx+110:.0f} {ry+80:.0f} Z" fill="#cfd3d8"/>'
             f'<g transform="translate({lx:.0f},{ly+70:.0f})">{l}</g><g transform="translate({rx:.0f},{ry+70:.0f})">{r}</g>')
    return svgw(w, w * 0.75, "-400 -260 800 560", inner)

def mini_rama(x, y, s=1.0, col=GOLD):
    return f'<g transform="translate({x},{y}) scale({s})"><rect x="-40" y="-32" width="80" height="64" fill="{col}"/><rect x="-30" y="-22" width="60" height="44" fill="{CANVAS}"/></g>'

def stos_ram(n=9):
    return "".join(mini_rama((i % 3 - 1) * 70 + (i // 3) * 12 - 12, -40 - (i // 3) * 52, 0.95, [GOLD, "#c48a3a", "#e0b44a"][i % 3]) for i in range(n))

def ciasto():
    return (f'<g transform="translate(0,-30)"><rect x="-56" y="-40" width="112" height="80" fill="{CANVAS}"/><rect x="-56" y="-40" width="112" height="80" fill="none" stroke="{GOLD}" stroke-width="8"/>'
            '<path d="M-24 -50 Q-34 -76 -24 -100 M10 -50 Q0 -76 10 -100" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"/></g>')

def kopalnia(w=620):
    inner = ('<path d="M-300 160 L-300 -40 Q-300 -200 0 -200 Q300 -200 300 -40 L300 160 Z" fill="#5a4a3a"/><path d="M-170 160 L-170 -10 Q-170 -110 0 -110 Q170 -110 170 -10 L170 160 Z" fill="#14100c"/>'
             '<rect x="-190" y="-30" width="30" height="190" fill="#8a6a40"/><rect x="160" y="-30" width="30" height="190" fill="#8a6a40"/><rect x="-200" y="-50" width="400" height="34" fill="#8a6a40"/>'
             f'{tx(0, -140, "SÓL", 44, "#fff")}<path d="M-300 160 H300" stroke="#777" stroke-width="10"/>')
    return svgw(w, w * 0.65, "-310 -210 620 400", inner)

def wagonik(w=300):
    return svgw(w, w * 0.7, "-150 -120 300 210", f'<path d="M-120 -20 L120 -20 L100 60 L-100 60 Z" fill="#6a6f76"/>{mini_rama(-50, -50, 1.0)}{mini_rama(40, -60, 1.1, "#c48a3a")}'
                '<circle cx="-70" cy="74" r="22" fill="#222"/><circle cx="70" cy="74" r="22" fill="#222"/>')

def latarka(w=200):
    return svgw(w, w * 0.6, "-100 -60 200 120", '<rect x="-90" y="-22" width="120" height="44" rx="12" fill="#444"/><path d="M30 -34 L70 -44 L70 44 L30 34 Z" fill="#666"/><path d="M70 -44 L200 -120 L200 120 L70 44 Z" fill="#FFD21F" opacity=".35"/>', sticker=False)

def klebek(w=150):
    return svgw(w, w, "-70 -70 140 140", '<circle r="56" fill="#ff4fa0"/><path d="M-50 -20 Q0 -60 50 -10 M-54 10 Q0 -30 52 22 M-40 36 Q0 0 40 46" stroke="#c02a74" stroke-width="7" fill="none"/>')

def kraty(w=520, h=420):
    bars = "".join(f'<rect x="{-w/2+30+i*(w-60)/6:.0f}" y="{-h/2}" width="18" height="{h}" rx="8" fill="#8a9098"/>' for i in range(7))
    return svgw(w, h, f"{-w/2} {-h/2} {w} {h}", f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="22" fill="#5a6068"/><rect x="{-w/2}" y="{h/2-22}" width="{w}" height="22" fill="#5a6068"/>{bars}')

def mlotek(w=260):
    return svgw(w, w * 0.8, "-130 -100 260 210", '<g transform="rotate(-30)"><rect x="-90" y="-36" width="130" height="72" rx="14" fill="#8a5a2a"/><rect x="40" y="-10" width="120" height="20" rx="10" fill="#6a4220"/></g><rect x="-110" y="70" width="180" height="30" rx="10" fill="#6a4220"/>')

def sztaluga(w=340, inner="zarys"):
    ins = {"zarys": '<circle cx="0" cy="-96" r="22" fill="none" stroke="#8a7a5a" stroke-width="6"/><path d="M-50 10 Q0 -80 50 10" stroke="#8a7a5a" stroke-width="6" fill="none"/>',
           "pusto": ""}[inner]
    return svgw(w, w * 1.3, "-160 -230 320 420", f'<path d="M-100 190 L-20 -200 M100 190 L20 -200 M0 -200 L0 190" stroke="#8a5a2a" stroke-width="16" stroke-linecap="round"/>'
                f'<rect x="-110" y="-170" width="220" height="190" fill="{CANVAS}"/><rect x="-110" y="-170" width="220" height="190" fill="none" stroke="#6a4220" stroke-width="8"/>{ins}<rect x="-130" y="20" width="260" height="20" rx="8" fill="#6a4220"/>')

def aparat(w=150):
    return svgw(w, w * 0.8, "-80 -70 160 130", f'<rect x="-70" y="-30" width="140" height="90" rx="12" fill="#333"/><circle cx="0" cy="16" r="30" fill="#666"/><circle cx="0" cy="16" r="16" fill="#9ec7ff"/><rect x="-40" y="-56" width="50" height="30" rx="6" fill="#555"/><circle cx="40" cy="-44" r="14" fill="{Y}"/>')

def dyplom(w=300, txt="TALENT"):
    return svgw(w, w * 0.75, "-150 -110 300 230", f'<rect x="-140" y="-100" width="280" height="200" rx="10" fill="#f6efd8"/><rect x="-124" y="-84" width="248" height="168" fill="none" stroke="{GOLD}" stroke-width="6"/>'
                f'{tx(0, -20, txt, 40, "#5a4a30")}{tx(0, 26, "POTWIERDZONY", 24, "#8a7a5a")}<circle cx="80" cy="70" r="30" fill="{RED}"/>')

def podium(w=560):
    return svgw(w, w * 0.75, "-280 -230 560 420", f'<rect x="-260" y="-40" width="170" height="230" fill="#cfd3d8"/><rect x="-85" y="-140" width="170" height="330" fill="{Y}"/><rect x="90" y="20" width="170" height="170" fill="#b8843f"/>'
                f'{tx(-175, 60, "2", 90, "#111")}{tx(0, -30, "1", 110, "#111")}{tx(175, 130, "3", 80, "#111")}')

def gazeta(w=280, tyt="BOHATER?"):
    return svgw(w, w * 0.8, "-140 -110 280 220", f'<rect x="-130" y="-100" width="260" height="200" rx="6" fill="#f2ede0"/>{tx(0, -48, tyt, 40, "#111")}<path d="M-110 -20 H110" stroke="#111" stroke-width="5"/>'
                '<path d="M-110 10 H-10 M-110 36 H-10 M-110 62 H-30 M10 10 H110 M10 36 H110 M10 62 H90" stroke="#999" stroke-width="7"/>')

def chmurka(w=180, burza=True):
    zap = '<path d="M-4 30 L-24 74 L0 70 L-14 110 L30 54 L4 58 L18 30 Z" fill="#FFD21F"/>' if burza else ""
    return svgw(w, w * 0.85, "-100 -70 200 190", f'<path d="M-80 30 Q-100 -20 -50 -30 Q-40 -70 10 -60 Q60 -80 70 -30 Q110 -20 90 30 Z" fill="#5a6270"/>{zap}')

def kot(w=280, szarfa=True):
    sz = f'<path d="M-70 -20 L70 90 L56 104 L-84 -6 Z" fill="{RED}"/>{tx(-6, 50, "BURMISTRZ", 20, "#fff")}' if szarfa else ""
    inner = ('<path d="M-80 -120 L-60 -190 L-20 -140 L20 -140 L60 -190 L80 -120 Q100 -40 40 -20 L-40 -20 Q-100 -40 -80 -120 Z" fill="#e8a24a"/>'
             '<ellipse cx="0" cy="60" rx="90" ry="100" fill="#e8a24a"/><path d="M80 120 Q160 100 140 20" stroke="#e8a24a" stroke-width="26" fill="none" stroke-linecap="round"/>'
             '<circle cx="-30" cy="-90" r="10" fill="#111"/><circle cx="30" cy="-90" r="10" fill="#111"/><path d="M-10 -62 L10 -62 L0 -50 Z" fill="#c0506a"/>'
             '<path d="M-60 -60 L-110 -70 M-60 -50 L-110 -44 M60 -60 L110 -70 M60 -50 L110 -44" stroke="#fff" stroke-width="4"/>' + sz)
    return svgw(w, w * 1.3, "-160 -210 320 380", inner)

def gory(w=900):
    return svgw(w, w * 0.4, "-450 -180 900 200", '<path d="M-450 20 L-250 -150 L-120 -40 L40 -180 L220 -30 L330 -120 L450 20 Z" fill="#4a5a70"/><path d="M-290 -116 L-250 -150 L-210 -116 Z M0 -146 L40 -180 L80 -146 Z M300 -96 L330 -120 L360 -96 Z" fill="#fff"/>', sticker=False)

def koszulka(w=260):
    return svgw(w, w, "-130 -120 260 250", '<path d="M-60 -100 L-120 -60 L-90 0 L-60 -20 L-60 110 L60 110 L60 -20 L90 0 L120 -60 L60 -100 Q0 -60 -60 -100 Z" fill="#4d8dff"/>'
                '<path d="M-30 10 C-10 -30 30 -10 10 20 C-10 50 30 60 40 30" stroke="#fff" stroke-width="10" fill="none" stroke-linecap="round"/>')

def strzalki(w=640):
    return svgw(w, w * 0.6, "-320 -200 640 400", f'<rect x="-14" y="-20" width="28" height="220" fill="#8a5a2a"/>'
                f'<path d="M-20 -150 L-260 -150 L-300 -110 L-260 -70 L-20 -70 Z" fill="#cfd3d8"/>{tx(-150, -96, "ZDRAJCA", 40, "#111")}'
                f'<path d="M20 -50 L260 -50 L300 -10 L260 30 L20 30 Z" fill="{Y}"/>{tx(150, 4, "OSZUST", 42, "#111")}')

def wieza(w=140):
    return svgw(w, w * 1.6, "-70 -150 140 220", '<path d="M-60 60 L-10 -140 L10 -140 L60 60 L30 60 Q0 10 -30 60 Z" fill="#9a7a5a"/><path d="M-40 -20 H40 M-26 -80 H26" stroke="#9a7a5a" stroke-width="10"/>')

def zegar(w=170):
    return svgw(w, w, "-80 -80 160 160", '<circle r="70" fill="#fff"/><circle r="70" fill="none" stroke="#333" stroke-width="10"/><path d="M0 0 V-46 M0 0 L34 14" stroke="#111" stroke-width="10" stroke-linecap="round"/>')

def polka(w=520):
    return svgw(w, w * 0.6, "-260 -160 520 320", f'<rect x="-240" y="40" width="480" height="20" rx="8" fill="#6a4220"/><g transform="translate(-120,10) rotate(80)"><rect x="-6" y="-70" width="12" height="70" rx="5" fill="#8a5a2a"/><path d="M-9 -70 L9 -70 L4 -100 L-4 -100 Z" fill="#9aa0a8"/></g>'
                '<rect x="20" y="-20" width="80" height="60" rx="8" fill="#9aa0a8"/><rect x="120" y="-10" width="60" height="50" rx="8" fill="#7a8088"/>')


def build():
    bs = []

    # ── 01 HOOK ──
    b = B(1, "Rok 1945", "wojna się kończy. kłopoty dopiero się zaczynają.", src=SRC_A)
    t0 = A(1, "Rok 1945")
    b.el(kalendarz("1945", "MAJ"), 300, 520, t0 + 0.1, a="drop", rot=-5, z=8)
    b.el(kamienice(1100), 1160, 640, A(1, "Wojna") - 0.1, a="su", z=2)
    th = A(1, "Holenderska policja")
    b.el(czlowiek(200, POLICE, "czapka"), 880, 800, th, a="sl", z=6)
    b.el(czlowiek(210, COAT, "beret", 0), 1100, 800, th + 0.4, a="pop", z=7, snd=False)
    b.el(czlowiek(200, POLICE, "czapka"), 1320, 800, th + 0.6, a="sr", z=6)
    tz = A(1, "Zarzut")
    b.el(stamp("ZARZUT: ZDRADA", 64), 1100, 400, tz, a="stamp", rot=-4, z=9)
    b.shake(tz + 0.15, 6)
    tk = A(1, "kara śmierci")
    b.el(pill("GROZI KARA ŚMIERCI", 36), 400, 800, tk - 0.2, z=8)
    bs.append(b)

    # ── 02 ──
    b = B(2, "Jedno wyjście", "udowodnić, że jest oszustem", color=P)
    tz = A(2, "Żeby się")
    b.el(strzalki(700), 760, 640, tz + 0.2, a="su", z=4)
    tm = A(2, "Musi udowodnić")
    b.el(czlowiek(200, COAT, "beret", 1), 1360, 760, tm - 0.4, a="pop", z=6)
    b.draw("M1250 700 C1150 640 1080 640 1010 650", tm + 0.2, 0.4, color=Y, w=10, x=1150)
    b.el(big("!", 260, Y), 1600, 560, E(2, "oszustem") - 0.2, a="stamp", z=8)
    b.shake(E(2, "oszustem") - 0.1, 7)
    bs.append(b)

    # ── 03 ──
    b = B(3, "Nie byle jakim", "nabierał najlepszych znawców", src=SRC_B)
    tt = A(3, "Takim")
    for i in range(3):
        x = 330 + i * 330
        b.el(czlowiek(170, ["#4a4a5a", "#5a4a3a", "#3a5a4a"][i], "none", 3, prop=monokl() if i != 1 else lupa()), x, 800, tt + 0.25 * i, a="su", z=5, snd=i == 0)
        b.el(dymek("ARCYDZIEŁO!", 30), x + 30, 520, A(3, "nabierał") + 0.2 + 0.3 * i, a="pop", z=8, snd=i == 0)
    tg = A(3, "Hermanna")
    b.el(czlowiek(220, UNIF, "oficer", 3), 1330, 760, tg - 0.3, a="pop", z=6)
    b.el(pill("GÖRING", 36), 1330, 900, tg + 0.2, z=8, snd=False)
    b.el(dymek("ARCYDZIEŁO!", 32, tail="right"), 1420, 500, tg + 0.6, a="pop", z=8)
    bs.append(b)

    # ── 04 ──
    b = B(4, "Han van Meegeren", "przyznał się do fałszerstwa, żeby uniknąć zarzutu zdrady", color=Y)
    th = A(4, "Han van")
    b.el(big("HAN VAN MEEGEREN", 120, Y), 960, 380, th, a="stamp", rot=-2, z=8)
    b.shake(th + 0.1, 5)
    tf = A(4, "przyznał")
    b.el(waga(760, l=f'<g transform="translate(0,-50) scale(.5)">{mlotek_g()}</g>', r=f'<g transform="translate(0,-50)">{paleta_g()}</g>', tilt=8), 900, 760, tf - 0.1, a="su", z=5)
    tc = A(4, "Chyba jedyny")
    b.el(chyba("(chyba)", 40), 1500, 640, tc + 0.1, rot=6, z=9)
    b.el(pill("SPOSÓB NA OBRONĘ", 34), 1500, 760, tc + 0.6, z=8, snd=False)
    bs.append(b)

    # ── 05 ──
    b = B(5, "Holenderski malarz", "umie malować jak dawni mistrzowie", src=SRC_A)
    th = A(5, "Han van")
    b.el(sztaluga(300, "zarys"), 520, 700, th, a="su", z=4)
    b.el(czlowiek(220, COAT, "beret", 1, prop=pedzel()), 820, 760, th + 0.3, a="pop", z=6)
    b.el(pill("VAN MEEGEREN", 34), 820, 990 - 50, th + 0.6, z=8, snd=False)
    tn = A(5, "Naprawdę")
    b.el(ypill("NAPRAWDĘ UMIE", 40), 640, 380, tn - 0.1, rot=-3, z=8)
    tk = A(5, "krytycy")
    for i in range(3):
        b.el(czlowiek(150, "#444", "none", 0, prop=monokl()), 1250 + i * 190, 800, tk + 0.2 * i, a="pop", z=5, snd=i == 0)
        b.el(emo("👎", 70, flat=True), 1250 + i * 190, 560, E(5, "nie przepadają") - 0.6 + 0.12 * i, a="pop", z=8, snd=i == 0)
    bs.append(b)

    # ── 06 ──
    b = B(6, "Recenzja", "technika świetna, ale…", color=P)
    tm = A(6, "Mówią")
    b.el(gazeta(560, "RECENZJA"), 620, 640, tm, a="drop", rot=-3, z=5)
    tt = A(6, "technika")
    b.el(ypill("TECHNIKA ŚWIETNA", 38), 620, 460, tt, rot=-2, z=8)
    ta = A(6, "już było")
    b.el(stamp("JUŻ BYŁO", 70), 1300, 420, ta - 0.2, a="stamp", rot=5, z=9)
    tk = A(6, "Kopiowanie")
    b.el(rama(220, 170, "kreski"), 1180, 720, tk - 0.1, a="pop", z=5)
    b.el(T("=", 110, Y), 1380, 720, tk + 0.2, a="pop", z=6, snd=False)
    b.el(rama(220, 170, "kreski"), 1580, 720, tk + 0.4, a="pop", z=5, snd=False)
    b.el(pill("ZERO POMYSŁU", 34), 1380, 900, A(6, "zero") - 0.1, z=8)
    bs.append(b)

    # ── 07 ──
    b = B(7, "Plan zemsty", "według relacji", src=SRC_B)
    th = A(7, "Han się")
    b.el(czlowiek(230, COAT, "beret", 3), 420, 770, th, a="pop", z=6, sk=[(A(7, "porządnie"), 1.12)])
    b.draw("M372 660 Q342 620 372 580 M468 660 Q498 620 468 580", A(7, "porządnie"), 0.3, color="#fff", w=10, x=420)
    tp = A(7, "plan zemsty")
    b.el(pill("1. NAMALUJ", 38), 980, 420, tp - 0.3, rot=-2, z=7)
    b.el(pill("2. OSZUKAJ", 38), 1090, 560, tp + 0.1, rot=2, z=7, snd=False)
    b.el(ypill("3. ŚMIEJ SIĘ", 40), 1200, 700, tp + 0.5, rot=-2, z=8)
    b.el(chyba("według relacji", 34, "#3a4450"), 1500, 400, A(7, "Według relacji"), rot=4, z=9)
    ts = A(7, "pokażę wam")
    b.el(dymek("POKAŻĘ WAM!", 40), 760, 880 - 30, ts - 0.1, a="pop", z=9)
    bs.append(b)

    # ── 08 ──
    b = B(8, "Cel: Vermeer", "Holandia, XVII wiek", src=SRC_A)
    tc = A(8, "Cel")
    b.el(okno_swiatlo(560), 470, 660, tc + 0.1, a="fade", z=3)
    b.el(pill("VERMEER · XVII W.", 36), 470, 920, A(8, "Holenderski") + 0.2, z=8)
    tm = A(8, "mistrz światła")
    b.el(ypill("MISTRZ ŚWIATŁA", 38), 520, 360, tm, rot=-2, z=8)
    tz = A(8, "zachowało")
    for i, (x, y) in enumerate(((1050, 500), (1250, 470), (1450, 520))):
        b.el(rama(150, 120, "kreski"), x, y, tz + 0.2 * i, a="pop", z=5, snd=i == 0)
    b.el(T("bardzo mało", 44, "#e9e9e9"), 1250, 640, tz + 0.7, a="fade", z=6)
    tw = A(8, "Więc każdy")
    b.el(rama(190, 150, "?"), 1250, 800, tw, a="drop", z=6)
    b.el(stamp("SENSACJA", 60, Y), 1600, 820, A(8, "sensacja") - 0.1, a="stamp", rot=6, z=9)
    bs.append(b)

    # ── 09 ──
    b = B(9, "Problem nr 1", "stara farba jest twarda jak kamień", color=P)
    th = A(9, "Han zamyka")
    b.el(kalendarz("ROK", "LATA", 200, "#3a4450"), 300, 520, th, a="drop", rot=-4, z=7)
    b.el(big("KILKA LAT", 60, "#fff"), 300, 780, th + 0.5, a="pop", z=7)
    tp = A(9, "Problem")
    b.el(pill("FARBA OLEJNA TWARDNIEJE LATAMI", 36), 1000, 380, tp + 0.2, z=8)
    ts = A(9, "Stary obraz")
    b.el(kamien(220), 820, 660, ts, a="drop", z=5)
    b.el(pill("STARY", 34), 820, 820, ts + 0.3, z=7, snd=False)
    tsw = A(9, "Świeży")
    b.el(galaretka(220), 1260, 660, tsw - 0.1, a="pop", idle="wig", z=5)
    b.el(pill("ŚWIEŻY", 34), 1260, 820, tsw + 0.2, z=7, snd=False)
    bs.append(b)

    # ── 10 ──
    b = B(10, "Rozwiązanie: bakelit", "wczesny plastik", src=SRC_A)
    tb = A(10, "Bakelit")
    b.el(telefon(300), 360, 560, tb, a="drop", z=5)
    b.el(ypill("BAKELIT", 40), 360, 730, tb + 0.3, rot=-3, z=8, snd=False)
    tt = A(10, "telefony")
    b.el(T("z tego robiło się telefony", 36, "#e9e9e9"), 420, 840, tt - 0.4, a="fade", z=6)
    td = A(10, "Han dodaje")
    b.el(sloik(150), 830, 640, td, a="pop", z=6)
    b.draw("M520 560 C620 520 700 560 760 600", td - 0.2, 0.4, color=Y, w=9, x=640)
    tp = A(10, "do piekarnika")
    b.el(piekarnik(400), 1350, 660, tp - 0.6, a="su", z=5)
    b.el(stamp("PIEKARNIK?!", 60), 1350, 360, tp + 0.2, a="stamp", rot=4, z=9)
    b.shake(tp + 0.3, 5)
    bs.append(b)

    # ── 11 ──
    b = B(11, "Przepis na „stary” obraz", "wałek, pęknięcia, tusz", color=Y)
    tp = A(11, "Potem przetacza")
    b.el(peknieta(380, 280), 520, 660, tp - 0.1, a="pop", z=4)
    b.el(walek(380), 520, 470, tp + 0.2, a="sl", z=6)
    tw = A(11, "A w pęknięcia")
    b.el(sloik(120, "#111"), 860, 760, tw, a="pop", z=6)
    b.el(pill("BRUD Z 300 LAT", 34), 900, 400, A(11, "brud") - 0.2, rot=2, z=8)
    tc = A(11, "Chyba najdziwniejszy")
    b.el(card(f'<div class="lab" style="font-size:38px">OBRAZ PIECZONY</div><div class="txt mute" style="font-size:30px;margin-top:10px">100–120 °C</div>', 420, 240), 1380, 640, tc - 0.1, a="drop", rot=3, z=7)
    b.el(chyba("(chyba)", 40), 1560, 820, tc + 0.6, rot=-5, z=9)
    bs.append(b)

    # ── 12 ──
    b = B(12, "Rok 1937", "nowy Vermeer?!", src=SRC_A)
    tr = A(12, "Rok 1937")
    b.el(kalendarz("1937", "ROK"), 300, 560, tr + 0.1, a="drop", rot=-4, z=8)
    tn = A(12, "Na rynku")
    b.el(kurtyna(640), 1060, 640, tn - 0.1, a="fade", z=3)
    b.el(rama(360, 280, "kreski"), 1060, 660, tn + 0.3, a="zoom", z=5)
    tw = A(12, "Wieczerza")
    b.el(ypill("„WIECZERZA W EMAUS”", 40), 1060, 920, tw - 0.1, rot=-2, z=8)
    b.el(stamp("NOWY VERMEER?!", 54, Y), 1580, 420, A(12, "nieznany") + 0.2, a="stamp", rot=6, z=9)
    bs.append(b)

    # ── 13 ──
    b = B(13, "Abraham Bredius", "największy wtedy autorytet od Vermeera", src=SRC_A)
    to = A(13, "Obraz ogląda")
    b.el(rama(300, 230, "kreski"), 560, 640, to, a="pop", z=4)
    b.el(czlowiek(220, "#4a3a5a", "none", 1, prop=lupa()), 960, 770, to + 0.4, a="sr", z=6)
    b.el(pill("BREDIUS", 34), 960, 940, to + 0.8, z=8, snd=False)
    ta = A(13, "to arcydzieło")
    b.el(dymek("ARCYDZIEŁO!", 44, tail="right"), 1000, 420, ta - 0.1, a="pop", z=9)
    tp = A(13, "Pisze")
    b.el(czasopismo(280, "SZTUKA"), 1450, 660, tp - 0.1, a="drop", rot=4, z=6)
    bs.append(b)

    # ── 14 ──
    b = B(14, "Muzeum w Rotterdamie", "ponad pół miliona guldenów", src=SRC_C)
    to = A(14, "Obraz trafia")
    b.el(muzeum(560), 460, 620, to, a="su", z=3)
    tk = A(14, "Kosztuje")
    b.el(worek(170, "fl."), 860, 760, tk, a="drop", z=6)
    b.el(worek(150, "fl."), 990, 790, tk + 0.25, a="drop", z=5, snd=False)
    b.el(ypill("500 000+ fl.", 44), 920, 560, tk + 0.4, rot=-3, z=8, snd=False)
    te_ = A(14, "eksperci")
    for i in range(3):
        b.el(czlowiek(140, ["#444", "#3a4a5a", "#5a3a4a"][i], "none", 2, prop=monokl() if i == 1 else None), 1280 + i * 150, 800, te_ + 0.15 * i, a="pop", z=5, snd=i == 0)
    b.el(dymek("BRAWO!", 36, tail="right"), 1480, 520, A(14, "zachwycają") - 0.1, a="pop", z=8)
    bs.append(b)

    # ── 15 ──
    b = B(15, "Nie przestaje", "kolejne „Vermeery”", color=P)
    ti = A(15, "I tu Han")
    b.el(pill("TU POWINIEN PRZESTAĆ", 38), 560, 380, ti, rot=-2, z=8)
    ta = A(15, "Ale nie")
    b.el(stamp("ALE NIE", 70), 1400, 380, ta, a="stamp", rot=5, z=9)
    b.shake(ta + 0.1, 5)
    tm = A(15, "Maluje kolejne")
    for i in range(4):
        b.el(rama(160, 120, "kreski", "VERMEER?"), 360 + i * 260, 700, tm + 0.25 * i, a="sr", z=5, snd=i == 0)
    tz = A(15, "milionerem")
    b.count(1520, 700, 0, 1, tz - 0.6, 0.5, fmt="MILIONER", size=90, color=Y)
    bs.append(b)

    # ── 16 ──
    b = B(16, "Wybucha wojna", "Niemcy zajmują Holandię", src=SRC_B)
    tw = A(16, "Wybucha")
    b.el(kamienice(900), 560, 700, tw, a="fade", z=2)
    b.dim.append([tw + 0.4, tw + 1.2, 0, 0.35])
    tg = A(16, "Hermann Göring")
    b.el(czlowiek(230, UNIF, "oficer", 3), 1450, 730, tg - 0.2, a="pop", z=6)
    b.el(pill("GÖRING", 36), 1450, 890, tg + 0.3, z=8, snd=False)
    tz = A(16, "zbiera")
    b.el(svgw(460, 260, "-230 -130 460 260", stos_ram(9)), 1180, 560, tz, a="su", z=7)
    tl = A(16, "łupy")
    b.el(stamp("ŁUPY WOJENNE", 64), 900, 420, tl - 0.2, a="stamp", rot=-4, z=9)
    bs.append(b)

    # ── 17 ──
    b = B(17, "„Chrystus i jawnogrzesznica”", "oczywiście od Hana", src=SRC_B)
    tw = A(17, "W czasie")
    b.el(rama(300, 230, "kreski"), 860, 640, tw + 0.2, a="pop", z=5)
    b.el(czlowiek(190, "#2a2a2a", "kapelusz"), 420, 780, tw, a="sl", z=6)
    b.el(pill("POŚREDNIK", 32), 420, 950, tw + 0.4, z=8, snd=False)
    b.el(czlowiek(220, UNIF, "oficer", 1), 1340, 780, A(17, "trafia") + 0.2, a="sr", z=6)
    to = A(17, "Oczywiście „Vermeer”")
    b.el(ypill("„VERMEER”", 42), 860, 380, to - 0.1, rot=-3, z=8)
    th = A(17, "od Hana")
    b.el(chyba("od Hana ;)", 36), 1060, 470, th, rot=8, z=9)
    bs.append(b)

    # ── 18 ──
    b = B(18, "Ile zapłacił Göring?", "dla uczciwości: źródła się różnią", src=SRC_C)
    tc = A(18, "Cena")
    b.el(big("1 650 000 fl.", 110, Y), 620, 410, tc + 0.1, a="stamp", rot=-2, z=8)
    tg = A(18, "Göring płaci")
    b.el(svgw(560, 320, "-210 -120 420 240", stos_ram(9)), 560, 800, tg, a="su", z=5)
    b.el(pill("OBRAZY Z HOLANDII", 34), 1000, 900, tg + 0.5, z=8, snd=False)
    td = A(18, "Dla uczciwości")
    b.el(pill("127?", 40), 1180, 650, td + 0.2, rot=-3, z=7)
    b.el(pill("200?", 40), 1580, 650, td + 0.5, rot=3, z=7, snd=False)
    tn = A(18, "najczęściej")
    b.el(ypill("137", 64), 1380, 780, tn, rot=-2, z=8)
    b.draw("M1280 780 a100 60 0 1 0 200 0 a100 60 0 1 0 -200 0", tn + 0.6, 0.5, color=P, w=8, x=1380)
    b.el(chyba("źródła się różnią", 34, "#3a4450"), 1380, 420, td + 0.8, rot=3, z=9)
    bs.append(b)

    # ── 19 ──
    b = B(19, "Najgorszy interes", "ponad 100 obrazów za jeden pieczony", color=Y)
    tc = A(19, "Czyli")
    b.el(waga(900, l=stos_ram(9), r=ciasto(), tilt=12), 860, 700, tc, a="su", z=5)
    to = A(19, "ponad sto")
    b.el(pill("100+ PRAWDZIWYCH", 34), 560, 400, to, rot=-3, z=8)
    tj = A(19, "jeden pieczony")
    b.el(pill("1 Z PIEKARNIKA", 34), 1180, 400, tj, rot=3, z=8)
    tch = A(19, "Chyba.")
    b.el(chyba("(chyba)", 46), 1620, 760, tch - 0.1, rot=-6, z=9)
    bs.append(b)

    # ── 20 ──
    b = B(20, "Maj 1945", "kopalnia soli w Austrii", src=SRC_B)
    tm = A(20, "Maj 1945")
    b.el(kalendarz("1945", "MAJ"), 260, 520, tm, a="drop", rot=-4, z=8)
    ta = A(20, "Alianci")
    b.el(kopalnia(640), 720, 680, ta, a="su", z=3)
    b.el(wagonik(300), 720, 830, ta + 0.6, a="sl", z=5)
    tw = A(20, "A wśród nich")
    b.el(latarka(260), 1060, 560, tw - 0.1, a="fade", z=6)
    b.el(ypill("„VERMEER”", 38), 1240, 480, tw + 0.3, rot=-3, z=8)
    ts = A(20, "Śledczy")
    b.el(klebek(140), 1260, 800, ts, a="pop", z=6)
    b.draw("M1320 800 C1420 760 1460 860 1560 820 C1620 800 1640 760 1680 760", ts + 0.3, 0.8, color=P, w=8, x=1480)
    tt = A(20, "I trafiają")
    b.el(pill("HAN", 40), 1700, 700, tt, rot=4, z=8)
    bs.append(b)

    # ── 21 (spokojnie) ──
    b = B(21, "Areszt", "zarzut: współpraca z wrogiem", src=SRC_A, push=0.015)
    th = A(21, "Han trafia")
    b.el(kraty(560, 440), 620, 650, th, a="fade", z=6)
    b.el(czlowiek(200, COAT, "beret", 0), 620, 690, th, a="fade", z=4, snd=False)
    tz = A(21, "Zarzut")
    b.el(pill("WSPÓŁPRACA Z WROGIEM", 38), 1300, 520, tz, z=8)
    b.el(pill("SPRZEDAŻ SKARBU NARODOWEGO", 34), 1300, 640, A(21, "sprzedaż") - 0.1, z=8, snd=False)
    tk = A(21, "kara śmierci")
    b.el(T("grozi nawet kara śmierci", 44, "#e9e9e9"), 1300, 790, tk - 0.3, a="fade", z=6)
    b.dim.append([th + 0.2, th + 1.2, 0, 0.25])
    bs.append(b)

    # ── 22 ──
    b = B(22, "Han milczy…", "…ale nie długo", src=SRC_B)
    th = A(22, "Han milczy")
    b.el(czlowiek(220, COAT, "beret", 0), 420, 780, th, a="pop", z=6)
    b.el(T("…", 120, "#fff"), 420, 470, th + 0.3, a="pop", z=7, snd=False)
    tw = A(22, "Według relacji")
    b.el(chyba("według relacji", 34, "#3a4450"), 1500, 380, tw, rot=4, z=9)
    tj = A(22, "Ja go")
    b.el(big("JA GO NAMALOWAŁEM!", 104, Y), 1000, 560, tj - 0.1, a="stamp", rot=-3, z=9)
    b.shake(tj + 0.1, 9)
    for i in range(2):
        b.el(czlowiek(170, POLICE, "czapka", 2), 1150 + i * 260, 830, tj + 0.4 + 0.15 * i, a="pop", z=5, snd=i == 0)
    bs.append(b)

    # ── 23 ──
    b = B(23, "Jasne…", "najgorsza wymówka świata", color=P)
    tt = A(23, "Tylko że")
    b.el(czlowiek(230, POLICE, "czapka", 3), 520, 780, tt, a="pop", z=6)
    b.el(stamp("WYMÓWKA", 70), 1000, 420, A(23, "najgorsza") - 0.1, a="stamp", rot=-4, z=9)
    tj = A(23, "Jasne")
    b.el(dymek("JASNE.", 44), 620, 450, tj - 0.1, a="pop", z=8)
    tw = A(23, "A Wieżę")
    b.el(wieza(170), 1300, 700, tw - 0.1, a="drop", z=6)
    b.el(pill("NA SPRZEDAŻ", 32), 1300, 880, tw + 0.3, rot=-3, z=8, snd=False)
    b.el(chyba("(chyba)", 40), 1600, 620, tw + 0.8, rot=6, z=9)
    bs.append(b)

    # ── 24 ──
    b = B(24, "Dajcie mi farby", "namaluję wam Vermeera", color=Y)
    tw = A(24, "Więc Han")
    b.el(czlowiek(230, COAT, "beret", 2), 420, 770, tw, a="pop", z=6)
    td = A(24, "dajcie mi")
    b.el(sloik(130, P), 860, 800, td, a="pop", z=6)
    b.el(sloik(130, "#4d8dff"), 1020, 800, td + 0.2, a="pop", z=6, snd=False)
    b.el(sztaluga(300, "pusto"), 1300, 700, A(24, "płótno") - 0.1, a="su", z=5)
    tn = A(24, "Na waszych")
    b.el(zegar(160), 1620, 460, tn - 0.2, a="pop", idle="jit", z=7)
    b.el(ypill("NA WASZYCH OCZACH", 40), 860, 420, tn, rot=-2, z=8)
    bs.append(b)

    # ── 25 ──
    b = B(25, "„Jezus wśród uczonych”", "pod okiem świadków i fotografów", src=SRC_A)
    ti = A(25, "I maluje")
    b.el(sztaluga(340, "zarys"), 900, 660, ti, a="su", z=5)
    b.el(czlowiek(210, COAT, "beret", 1, prop=pedzel()), 1180, 760, ti + 0.3, a="pop", z=6)
    tp = A(25, "Pod okiem")
    for i, x in enumerate((300, 520, 1460, 1680)):
        b.el(czlowiek(150, ["#3a3a3a", "#4a4a5a", "#3a4a3a", "#5a4a3a"][i], "kapelusz" if i % 2 else "none", 0, prop=notes()), x, 820, tp + 0.15 * i, a="pop", z=4, snd=i == 0)
    tf = A(25, "fotografów")
    b.el(aparat(150), 520, 520, tf - 0.1, a="pop", z=7)
    b.el(aparat(150), 1460, 520, tf + 0.2, a="pop", z=7, snd=False)
    b.flash += [tf + 0.3, tf + 0.9]
    b.el(ypill("POD NADZOREM", 40), 900, 360, tf + 0.4, rot=-2, z=8)
    bs.append(b)

    # ── 26 ──
    b = B(26, "Ironia", "talent = alibi", color=P)
    ti = A(26, "Ironia")
    b.el(big("IRONIA", 130, "#fff"), 960, 380, ti, a="stamp", rot=-2, z=7)
    tc = A(26, "Całe życie")
    b.el(czlowiek(220, COAT, "beret", 0), 520, 780, tc, a="pop", z=6)
    tk = A(26, "Śledczy")
    b.el(czlowiek(210, POLICE, "czapka", 1), 1420, 780, tk - 0.3, a="sr", z=6)
    b.el(dyplom(320, "TALENT"), 960, 700, tk + 0.1, a="drop", rot=-3, z=8)
    ta = A(26, "alibi")
    b.el(ypill("TALENT = ALIBI", 48), 960, 920, ta - 0.4, rot=2, z=9)
    bs.append(b)

    # ── 27 ──
    b = B(27, "Bohater narodowy", "sondaż z 1947 roku", src=SRC_B)
    th = A(27, "Holandia")
    b.el(gazeta(300, "BOHATER?"), 380, 560, th, a="drop", rot=-6, z=6)
    b.el(gazeta(260, "OSZUKAŁ GÖRINGA"), 420, 820, th + 0.4, a="drop", rot=5, z=5, snd=False)
    tw = A(27, "W sondażu")
    b.el(podium(600), 1120, 700, tw, a="su", z=4)
    b.el(pill("PREMIER", 34), 1120, 420, A(27, "premierze") - 0.2, z=8)
    b.el(ypill("VAN MEEGEREN", 34), 880, 520, A(27, "drugim") - 0.1, rot=-3, z=8)
    for i, (x, y) in enumerate(((760, 380), (1440, 420), (1600, 560))):
        b.el(emo("🎉", 70, flat=True), x, y, A(27, "bohaterem") + 0.15 * i, a="pop", idle="float", z=7, snd=i == 0)
    bs.append(b)

    # ── 28 ──
    b = B(28, "A Göring?", "podobno…", color=Y)
    ta = A(28, "A Göring")
    b.el(czlowiek(240, UNIF, "oficer", 0), 760, 780, ta, a="pop", z=6)
    b.el(pill("GÖRING", 36), 760, 980 - 40, ta + 0.4, z=8, snd=False)
    tp = A(28, "Podobno")
    b.el(chyba("podobno", 36, "#3a4450"), 1300, 400, tp, rot=4, z=9)
    tw = A(28, "wyglądał")
    b.el(chmurka(220), 760, 400, tw, a="drop", idle="bob", z=7)
    b.el(chyba("(chyba)", 36), 980, 360, tw + 0.5, rot=-6, z=9)
    tz = A(28, "istnieje zło")
    b.el(dymek("NA ŚWIECIE JEST ZŁO?!", 38, tail="left"), 1340, 620, tz - 0.8, a="pop", z=8)
    bs.append(b)

    # ── 29 ──
    b = B(29, "Listopad 1947", "wyrok: rok więzienia", src=SRC_A, push=0.02)
    tl = A(29, "Listopad")
    b.el(kalendarz("1947", "XI"), 280, 560, tl, a="drop", rot=-4, z=8)
    tw = A(29, "Wyrok")
    b.el(mlotek(280), 640, 640, tw, a="drop", z=6)
    b.shake(tw + 0.2, 6)
    tz = A(29, "Zarzut")
    b.el(pill("WSPÓŁPRACA Z WROGIEM", 36), 1240, 440, tz, z=7)
    b.draw("M1000 440 L1480 440", A(29, "upadł") - 0.2, 0.3, color=RED, w=12, x=1240)
    tzo = A(29, "Zostaje")
    b.el(ypill("FAŁSZERSTWO I OSZUSTWO", 38), 1240, 600, tzo, rot=-2, z=8)
    tr = A(29, "Rok więzienia")
    b.el(stamp("1 ROK", 80), 1240, 790, tr - 0.1, a="stamp", rot=3, z=9)
    bs.append(b)

    # ── 30 (spokojnie) ──
    b = B(30, "Grudzień 1947", "", src=SRC_A, push=0.01)
    tt = A(30, "Tego wyroku")
    b.el(sztaluga(320, "pusto"), 640, 680, tt, a="fade", z=4)
    b.el(okno_swiatlo(420), 1300, 640, tt + 0.4, a="fade", z=3, snd=False)
    tb = A(30, "Był wtedy")
    b.el(polka(520), 640, 960 - 50, tb, a="fade", z=5, snd=False)
    tp = A(30, "Pod koniec")
    b.el(T("zmarł w grudniu 1947 roku", 46, "#e9e9e9"), 1300, 860, tp + 0.3, a="fade", z=6)
    b.gray.append([tt, tt + 1.5, 0, 0.6])
    bs.append(b)

    # ── 31 ──
    b = B(31, "Pomyśl tylko", "uratowało go to, że był oszustem", color=P)
    tp = A(31, "Pomyśl")
    b.el(piekarnik(300), 360, 640, tp, a="pop", z=5)
    to = A(31, "Oszust, którego")
    b.el(waga(520, l=stos_ram(6), r=ciasto(), tilt=12), 880, 660, to, a="pop", z=5)
    ti = A(31, "najlepszą recenzję")
    b.el(sztaluga(260, "zarys"), 1380, 640, ti - 0.2, a="pop", z=5)
    b.el(ypill("NAJLEPSZA RECENZJA: W ŚLEDZTWIE", 36), 880, 380, ti + 0.2, rot=-2, z=8)
    td = A(31, "Dziwna historia")
    b.el(big("NIE WIEM. ALE BANGLA.", 96, Y), 880, 900, A(31, "Nie wiem") - 0.05, a="stamp", rot=-2, z=9)
    b.el(chyba("(chyba)", 40), 1640, 780, A(31, "Ale bangla") + 0.3, rot=6, z=10)
    bs.append(b)

    # ── 32 ──
    b = B(32, "Wyślij to komuś", "kto zawsze mówi…", color=Y)
    tw = A(32, "Wyślij")
    b.el(koszulka(300), 640, 680, tw, a="pop", idle="sway", z=6)
    tt = A(32, "to nie podróbka")
    b.el(dymek("TO NIE PODRÓBKA!", 40), 1180, 480, tt - 0.1, a="pop", z=8)
    ti = A(32, "inspirowana")
    b.el(ypill("WERSJA INSPIROWANA", 46), 1180, 700, ti - 0.5, rot=-3, z=9)
    b.el(chyba("(chyba)", 40), 1520, 840, ti + 0.2, rot=6, z=9)
    bs.append(b)

    # ── 33 OUTRO ──
    b = B(33, "Następny odcinek", "kot, który rządził miasteczkiem", color=P)
    ta = A(33, "A w następnym")
    b.el(ypill("NASTĘPNY ODCINEK", 46, P, "#fff"), 960, 340, ta, rot=-2, z=9)
    tk = A(33, "kot")
    b.el(gory(1100), 960, 720, tk - 0.2, a="fade", z=2, snd=False)
    b.el(kot(300), 820, 700, tk, a="pop", idle="sway", z=6)
    tal = A(33, "Alasce")
    b.el(pill("ALASKA", 40), 1280, 560, tal - 0.1, rot=4, z=8)
    tpo = A(33, "I podobno")
    b.el(dymek("NIKT NIE NARZEKAŁ", 38, tail="right"), 1340, 760, tpo, a="pop", z=8)
    b.el(chyba("podobno", 36, "#3a4450"), 1620, 900, tpo + 0.4, rot=5, z=9)
    b.end = round(TL["total"] + OUTRO, 3)
    bs.append(b)

    import re as _re
    for b in bs:
        late = [float(v) for v in _re.findall(r"__T(-?[\d.]+)__", "".join(b.items)) if float(v) > b.end - 0.35]
        if late: print("UWAGA późno:", b.name, b.end, late)
        early = [float(v) for v in _re.findall(r"__T(-?[\d.]+)__", "".join(b.items)) if float(v) < b.start - 0.01]
        if early: print("UWAGA wcześnie:", b.name, b.start, early)
    for b1, b2 in zip(bs, bs[1:]):
        assert abs(b1.end - b2.start) < 1e-6, (b1.name, b1.end, b2.start)
    return bs


def mlotek_g():
    return '<g transform="rotate(-30)"><rect x="-90" y="-36" width="130" height="72" rx="14" fill="#8a5a2a"/><rect x="40" y="-10" width="120" height="20" rx="10" fill="#6a4220"/></g>'

def paleta_g():
    return ('<path d="M-60 -20 Q-70 -70 0 -70 Q70 -70 66 -10 Q60 40 10 30 Q-10 26 -10 44 Q-12 60 -40 50 Q-66 36 -60 -20 Z" fill="#c8915a"/>'
            '<circle cx="-30" cy="-36" r="10" fill="#ff4fa0"/><circle cx="4" cy="-46" r="10" fill="#FFD21F"/><circle cx="36" cy="-30" r="10" fill="#4d8dff"/><circle cx="-26" cy="20" r="10" fill="#fff"/>')


if __name__ == "__main__":
    for b in build():
        print(b.name, round(b.start, 2), round(b.end, 2), round(b.end - b.start, 2), len(b.items), len(b.events()))
