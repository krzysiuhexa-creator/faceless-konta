"""31 plansz „Dziwne historie #6: kogut, który żył półtora roku bez głowy” (Nie wiem, ale bangla).
Wszystkie rysunki własne (SVG/HTML), pisane od nowa pod ten odcinek. Kogut kreskówkowy, szyja zakończona czystą,
zaokrągloną linią (bez krwi), cios nigdy nie jest pokazany wprost: siekiera w górze → cięcie → kogut już bez głowy.
Rolnika, jego rodziny i promotora nie nazywamy z nazwiska. Magazyn „Life” tylko jako rysowana kartka z własnym napisem (bez logo)."""
import math, random
from engine import *

CH = {1: "<b>01</b>kogut bez głowy", 2: "<b>02</b>farma, 1945", 3: "<b>03</b>cios", 4: "<b>04</b>jak to możliwe?",
      5: "<b>05</b>kariera", 6: "<b>06</b>naśladowcy", 7: "<b>07</b>koniec trasy", 8: "<b>08</b>finał"}
SEC = {**{i: 1 for i in range(1, 5)}, **{i: 2 for i in range(5, 7)}, **{i: 3 for i in range(7, 11)}, **{i: 4 for i in range(11, 16)},
       **{i: 5 for i in range(16, 23)}, **{i: 6 for i in range(23, 25)}, **{i: 7 for i in range(25, 29)}, **{i: 8 for i in range(29, 32)}}
OUTRO = 6.5
CREAM, CREAM_D = "#f3ecd9", "#c9bfa4"
COMB = "#e0413a"
BEAK = "#f2b23a"
TAILC = "#2c3440"
WOOD, WOOD_D = "#a8743f", "#6e4a26"
BARN = "#b8433a"
GRASS = "#4f8a3c"
SKY = "#2b3a55"
SKIN = "#e9c49f"
STEEL = "#b9c2cc"
BLUE = "#4d8dff"


def B(fid, head, sub="", **kw):
    kw.setdefault("chip", CH[SEC[fid]])
    return Board(fid, head, sub, **kw)


def T(txt, size=44, color="#fff", extra=""):
    return f'<div class="txt" style="font-size:{size}px;color:{color};{extra}">{txt}</div>'


def stamp(txt, size=86, col=RED):
    return f'<div class="stamp" style="font-size:{size}px;border-color:{col};color:{col}">{txt}</div>'


def pill(txt, size=40, extra=""):
    return f'<div class="pill" style="font-size:{size}px;{extra}">{txt}</div>'


def ypill(txt, size=46, bg=Y, fg="#111"):
    return f'<div class="ypill" style="font-size:{size}px;background:{bg};color:{fg}">{txt}</div>'


def chyba(txt="(chyba)", size=42, bg=P):
    return f'<div class="chyba" style="font-size:{size}px;background:{bg}">{txt}</div>'


def big(txt, size=140, color="#fff"):
    return f'<div class="big" style="font-size:{size}px;color:{color}">{txt}</div>'


def podpis(txt, col=Y, size=30):
    return (f'<div style="background:#0a0b0d;border:4px solid {col};border-radius:12px;padding:6px 18px;font-weight:900;font-style:italic;'
            f'font-size:{size}px;text-transform:uppercase;white-space:nowrap;box-shadow:0 6px 0 #000">{txt}</div>')


def dymek(txt, size=38, w=None, tail="left"):
    ww = f"width:{w}px;white-space:normal;" if w else "white-space:nowrap;"
    side = "left:40px" if tail == "left" else "right:40px"
    return (f'<div style="position:relative;background:#fff;color:#111;border-radius:30px;padding:16px 30px;font-weight:800;font-size:{size}px;'
            f'{ww}box-shadow:0 8px 0 #000;text-align:center">{txt}<div style="position:absolute;{side};bottom:-26px;width:0;height:0;'
            f'border-left:18px solid transparent;border-right:18px solid transparent;border-top:30px solid #fff"></div></div>')


def karta(inner, w, h, border="#fff", style=""):
    return f'<div class="card" style="width:{w}px;height:{h}px;border-color:{border};{style}">{inner}</div>'


def svgw(w, h, vb, inner, sticker=True):
    g = f'<g filter="url(#stk)">{inner}</g>' if sticker else inner
    return f'<svg width="{w}" height="{h}" viewBox="{vb}" style="overflow:visible;display:block">{g}</svg>'


def txt_svg(x, y, s, size=40, col="#fff", anchor="middle", it=True):
    st = ' font-style="italic"' if it else ""
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Poppins" font-weight="900"{st} font-size="{size}" fill="{col}">{s}</text>'


# ─────────── rysunki (wszystkie nowe, pod ten odcinek) ───────────
def kogut(w=320, head=True, mood="ok", lean=0, hat=None, medal_=False, fat=1.0):
    """kreskówkowy kogut wyandotte: duży ogon z lewej, kremowe ciało, wysoka szyja z prawej.
    head=False → szyja kończy się czystą, zaokrągloną linią (bez krwi)."""
    rx, ry = 96 * fat, 70 * fat
    tail = (f'<path d="M-60 0 C-120 -40 -150 -110 -120 -160 C-100 -100 -70 -70 -40 -50 Z" fill="{TAILC}"/>'
            f'<path d="M-70 10 C-150 -10 -175 -80 -160 -120 C-130 -60 -100 -40 -50 -30 Z" fill="#3c4757"/>'
            f'<path d="M-74 26 C-150 40 -180 -10 -170 -50 C-140 -10 -110 0 -60 0 Z" fill="{TAILC}"/>')
    legs = (f'<path d="M-22 {70 * fat:.0f} V128 M24 {70 * fat:.0f} V128" stroke="{BEAK}" stroke-width="11" stroke-linecap="round"/>'
            f'<path d="M-46 130 H2 M0 130 H50" stroke="{BEAK}" stroke-width="10" stroke-linecap="round"/>')
    body = f'<ellipse cx="0" cy="22" rx="{rx:.0f}" ry="{ry:.0f}" fill="{CREAM}"/>'
    neck = f'<path d="M14 -10 C24 -70 42 -104 56 -118 L104 -108 C100 -76 96 -40 90 14 Z" fill="{CREAM}"/>'
    wing = (f'<path d="M-46 10 C-10 -12 40 0 54 26 C40 62 -10 70 -40 50 C-56 40 -58 20 -46 10 Z" fill="{CREAM_D}"/>'
            f'<path d="M-30 30 Q0 22 30 36 M-24 46 Q4 40 28 50" stroke="#b3a88b" stroke-width="5" fill="none" stroke-linecap="round"/>')
    if head:
        eye = {"ok": '<circle cx="88" cy="-142" r="7" fill="#111"/><circle cx="90" cy="-144" r="2.5" fill="#fff"/>',
               "shock": '<circle cx="88" cy="-142" r="12" fill="#fff" stroke="#111" stroke-width="4"/><circle cx="89" cy="-141" r="5" fill="#111"/>',
               "happy": '<path d="M80 -142 Q88 -152 96 -142" stroke="#111" stroke-width="5" fill="none" stroke-linecap="round"/>'}[mood]
        top = (f'<path d="M56 -158 q4 -30 20 -10 q8 -30 22 -6 q14 -22 20 8 Z" fill="{COMB}"/>'
               f'<circle cx="82" cy="-136" r="30" fill="{CREAM}"/><path d="M108 -142 L138 -132 L108 -122 Z" fill="{BEAK}"/>'
               f'<path d="M100 -116 q6 24 -10 26 q-12 -6 -4 -26 Z" fill="{COMB}"/>')
        topx = eye
    else:
        top = (f'<ellipse cx="80" cy="-113" rx="25" ry="9" fill="#f4d6c8" transform="rotate(10 80 -113)"/>')
        topx = f'<path d="M54 -118 Q80 -128 106 -106" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round"/>'
    extra = ""
    if hat == "cylinder":
        x0, y0 = (80, -118) if not head else (82, -162)
        extra = (f'<g transform="translate({x0},{y0}) rotate(10)"><rect x="-26" y="-66" width="52" height="62" rx="4" fill="#15161a"/>'
                 f'<rect x="-26" y="-22" width="52" height="10" fill="{P}"/><rect x="-44" y="-8" width="88" height="10" rx="5" fill="#15161a"/></g>')
    if medal_:
        extra += (f'<path d="M30 -10 L46 34 L62 -10" stroke="{P}" stroke-width="10" fill="none"/>'
                  f'<circle cx="46" cy="52" r="22" fill="{Y}" stroke="#c99a12" stroke-width="4"/>{txt_svg(46, 62, "1", 28, "#111")}')
    return (f'<svg width="{w}" height="{w}" viewBox="-185 -190 340 340" style="overflow:visible;display:block">'
            f'<g transform="rotate({lean} 0 60)"><g filter="url(#stk)">{tail}{legs}{body}{neck}{top}</g>{wing}{topx}{extra}</g></svg>')


def kurczaki(n=8, w=900, seed=3):
    """rząd małych kurczaków (z głowami) na targ"""
    r = random.Random(seed); s = ""
    for i in range(n):
        x = 60 + (w - 120) * i / max(1, n - 1); y = 70 + r.uniform(-8, 8); k = r.uniform(.85, 1.05)
        s += (f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})"><ellipse cx="0" cy="0" rx="40" ry="30" fill="{CREAM}"/>'
              f'<circle cx="30" cy="-30" r="17" fill="{CREAM}"/><path d="M24 -50 q4 -12 10 -2 q6 -10 10 4 Z" fill="{COMB}"/>'
              f'<path d="M45 -32 L60 -28 L45 -23 Z" fill="{BEAK}"/><circle cx="34" cy="-34" r="4" fill="#111"/>'
              f'<path d="M-6 28 V46 M10 28 V46" stroke="{BEAK}" stroke-width="5"/></g>')
    return svgw(w, 150, f"0 0 {w} 150", s)


def siekiera(w=260, rot=0):
    return (f'<svg width="{w}" height="{w}" viewBox="-130 -130 260 260" style="overflow:visible;display:block"><g transform="rotate({rot})" filter="url(#stk)">'
            f'<rect x="-12" y="-90" width="24" height="210" rx="10" fill="{WOOD}"/><path d="M-6 -60 V100" stroke="{WOOD_D}" stroke-width="4"/>'
            f'<path d="M-14 -110 H40 Q96 -110 104 -54 Q70 -66 40 -50 H-14 Z" fill="{STEEL}"/><path d="M94 -98 Q104 -80 104 -54" stroke="#fff" stroke-width="6" fill="none"/></g></svg>')


def pienek(w=260):
    return svgw(w, w * 0.6, "0 0 260 156",
                f'<path d="M30 40 V130 Q130 160 230 130 V40 Z" fill="{WOOD_D}"/><ellipse cx="130" cy="40" rx="100" ry="30" fill="#d9a970"/>'
                f'<ellipse cx="130" cy="40" rx="60" ry="17" fill="none" stroke="{WOOD}" stroke-width="5"/><ellipse cx="130" cy="40" rx="26" ry="8" fill="none" stroke="{WOOD}" stroke-width="5"/>')


def stodola(w=460):
    return svgw(w, w * 0.8, "0 0 460 368",
                f'<path d="M30 160 L230 30 L430 160 V350 H30 Z" fill="{BARN}"/><path d="M30 160 L230 30 L430 160" stroke="#fff" stroke-width="14" fill="none"/>'
                f'<rect x="160" y="210" width="140" height="140" fill="#7a2a24"/><path d="M160 210 L300 350 M300 210 L160 350" stroke="#fff" stroke-width="10"/>'
                f'<rect x="160" y="210" width="140" height="140" fill="none" stroke="#fff" stroke-width="10"/><rect x="200" y="100" width="60" height="60" fill="#fff"/>'
                f'<rect x="208" y="108" width="44" height="44" fill="#3a2a22"/>')


def znak_miasta(txt, sub="", w=420):
    s2 = f'<div style="font-weight:600;font-size:{w * 0.07:.0f}px;opacity:.9">{sub}</div>' if sub else ""
    return (f'<div style="width:{w}px;background:#1f6b45;border:7px solid #fff;outline:6px solid #1f6b45;border-radius:14px;box-shadow:0 12px 0 #000;'
            f'text-align:center;color:#fff;padding:14px 0;font-family:Poppins"><div style="font-weight:900;font-style:italic;font-size:{w * 0.15:.0f}px;line-height:1">{txt}</div>{s2}</div>')


def kartka(top, mid, bot="", w=240, col=RED):
    """kartka z kalendarza ściennego (spirala u góry)"""
    sp = "".join(f'<div style="position:absolute;top:-16px;left:{w * k / 6 - 8:.0f}px;width:16px;height:30px;border-radius:8px;background:#333;border:3px solid #ddd"></div>' for k in range(1, 6))
    b3 = f'<div style="font-weight:800;font-size:{w * 0.12:.0f}px;padding-bottom:12px;color:#555">{bot}</div>' if bot else '<div style="height:12px"></div>'
    return (f'<div style="position:relative;width:{w}px;background:#fdfaf2;border-radius:10px;box-shadow:0 10px 0 #000;text-align:center;color:#111;font-family:Poppins;border:5px solid #111">{sp}'
            f'<div style="background:{col};color:#fff;font-weight:900;font-style:italic;font-size:{w * 0.14:.0f}px;padding:16px 0 6px;text-transform:uppercase">{top}</div>'
            f'<div style="font-weight:900;font-size:{w * 0.3:.0f}px;line-height:1.05;padding-top:6px">{mid}</div>{b3}</div>')


def postac(size=200, kind="rolnik", mood="ok", hold=None):
    """ikonka postaci (bez podobizn). kind: rolnik, rolniczka, tesciowa, promotor, naukowiec, dziennikarz, widz, sasiad, krytyk"""
    coats = {"rolnik": "#3f6fa8", "rolniczka": "#b0577a", "tesciowa": "#7a5a9a", "promotor": "#2d2f36", "naukowiec": "#f3f3f0",
             "dziennikarz": "#6b5a43", "widz": "#4d8a66", "sasiad": "#8a6a3a", "krytyk": "#5a6470"}
    coat = coats.get(kind, "#5a6b88")
    hat = {
        "rolnik": f'<ellipse cx="0" cy="-58" rx="70" ry="14" fill="#e3c46a"/><path d="M-34 -58 Q-32 -98 0 -98 Q32 -98 34 -58 Z" fill="#e3c46a"/><rect x="-34" y="-70" width="68" height="9" fill="{RED}"/>',
        "rolniczka": '<path d="M-44 -40 Q-50 -86 0 -88 Q50 -86 44 -40 Q30 -70 0 -70 Q-30 -70 -44 -40 Z" fill="#c98a4a"/><path d="M-40 -60 Q0 -96 40 -60" stroke="#f0d2a0" stroke-width="10" fill="none"/>',
        "tesciowa": '<circle cx="0" cy="-74" r="22" fill="#d6d6d6"/><path d="M-40 -40 Q-44 -74 0 -74 Q44 -74 40 -40 Q24 -60 0 -60 Q-24 -60 -40 -40 Z" fill="#d6d6d6"/>',
        "promotor": '<ellipse cx="0" cy="-58" rx="60" ry="12" fill="#15161a"/><path d="M-32 -58 Q-34 -102 0 -100 Q34 -102 32 -58 Z" fill="#15161a"/><rect x="-32" y="-70" width="64" height="9" fill="#9b2c2c"/>',
        "naukowiec": '<path d="M-40 -46 Q-40 -82 0 -82 Q40 -82 40 -46 Q20 -66 0 -60 Q-20 -66 -40 -46 Z" fill="#6b6b6b"/>',
        "dziennikarz": f'<ellipse cx="0" cy="-58" rx="58" ry="11" fill="#5a4a36"/><path d="M-30 -58 Q-32 -98 0 -96 Q32 -98 30 -58 Z" fill="#5a4a36"/><rect x="14" y="-80" width="24" height="14" fill="#fff"/>{txt_svg(26, -69, "PRASA", 9, "#111", it=False)}',
        "widz": '<path d="M-38 -46 Q-38 -84 0 -84 Q38 -84 38 -46 Z" fill="#3a2a22"/>',
        "sasiad": '<path d="M-40 -58 Q0 -100 40 -58 Z" fill="#46552a"/><path d="M8 -58 H62 L56 -48 H8 Z" fill="#35421f"/>',
        "krytyk": '<path d="M-36 -48 Q-36 -84 0 -84 Q36 -84 36 -48 Z" fill="#222"/>',
    }.get(kind, "")
    extra = ""
    if kind in ("tesciowa", "naukowiec", "krytyk"):
        extra = '<circle cx="-15" cy="-26" r="13" fill="none" stroke="#111" stroke-width="5"/><circle cx="15" cy="-26" r="13" fill="none" stroke="#111" stroke-width="5"/><path d="M-2 -26 H2" stroke="#111" stroke-width="5"/>'
    if kind == "rolnik":
        extra += '<path d="M-26 20 V88 M26 20 V88" stroke="#2a4a74" stroke-width="7"/>'
    if kind == "promotor":
        extra += f'<path d="M0 16 L-10 40 L0 70 L10 40 Z" fill="{RED}"/><path d="M-24 16 L0 40 L24 16" stroke="#fff" stroke-width="6" fill="none"/>'
    if kind == "naukowiec":
        extra += '<path d="M0 16 V88" stroke="#cfcfc8" stroke-width="5"/><rect x="18" y="34" width="22" height="16" rx="3" fill="#cfd6df"/>'
    eyes = {"ok": '<g class="eyes"><circle cx="-14" cy="-26" r="6" fill="#111"/><circle cx="14" cy="-26" r="6" fill="#111"/></g>',
            "shock": '<g class="eyes"><circle cx="-15" cy="-28" r="10" fill="#fff" stroke="#111" stroke-width="4"/><circle cx="15" cy="-28" r="10" fill="#fff" stroke="#111" stroke-width="4"/><circle cx="-15" cy="-27" r="4" fill="#111"/><circle cx="15" cy="-27" r="4" fill="#111"/></g>',
            "sly": '<path d="M-22 -26 H-6 M6 -26 H22" stroke="#111" stroke-width="6" stroke-linecap="round"/>',
            "happy": '<path d="M-22 -24 Q-14 -34 -6 -24 M6 -24 Q14 -34 22 -24" stroke="#111" stroke-width="5" fill="none" stroke-linecap="round"/>',
            "sad": '<g class="eyes"><circle cx="-14" cy="-24" r="6" fill="#111"/><circle cx="14" cy="-24" r="6" fill="#111"/></g><path d="M-26 -40 L-8 -34 M26 -40 L8 -34" stroke="#111" stroke-width="5" stroke-linecap="round"/>',
            "angry": '<g class="eyes"><circle cx="-14" cy="-24" r="6" fill="#111"/><circle cx="14" cy="-24" r="6" fill="#111"/></g><path d="M-26 -42 L-6 -34 M26 -42 L6 -34" stroke="#111" stroke-width="6" stroke-linecap="round"/>'}[mood]
    mouth = {"ok": '<path d="M-12 0 Q0 8 12 0" stroke="#111" stroke-width="5" fill="none"/>', "shock": '<ellipse cx="0" cy="4" rx="9" ry="11" fill="#111"/>',
             "sly": '<path d="M-14 2 Q4 10 16 -4" stroke="#111" stroke-width="5" fill="none"/>', "happy": '<path d="M-16 -2 Q0 16 16 -2" stroke="#111" stroke-width="5" fill="none"/>',
             "sad": '<path d="M-12 6 Q0 -4 12 6" stroke="#111" stroke-width="5" fill="none"/>', "angry": '<path d="M-12 6 H12" stroke="#111" stroke-width="6"/>'}[mood]
    hd = ""
    if hold == "notes":
        hd = '<g transform="translate(68,40)"><rect x="-26" y="-34" width="52" height="66" rx="4" fill="#fbf8f0"/><path d="M-16 -18 H16 M-16 -4 H16 M-16 10 H10" stroke="#666" stroke-width="4"/></g>'
    elif hold == "lupa":
        hd = '<g transform="translate(70,26)"><circle cx="0" cy="0" r="24" fill="#cfe7ff" fill-opacity=".35" stroke="#cfd6df" stroke-width="8"/><path d="M16 18 L40 46" stroke="#5a3b22" stroke-width="12" stroke-linecap="round"/></g>'
    elif hold == "siekiera":
        hd = f'<g transform="translate(70,-10) rotate(-20)"><rect x="-7" y="-40" width="14" height="110" rx="6" fill="{WOOD}"/><path d="M-8 -50 H20 Q50 -50 54 -20 Q36 -26 20 -18 H-8 Z" fill="{STEEL}"/></g>'
    elif hold == "list":
        hd = '<g transform="translate(70,36) rotate(-10)"><rect x="-32" y="-22" width="64" height="44" rx="4" fill="#fbf8f0"/><path d="M-32 -22 L0 4 L32 -22" stroke="#999" stroke-width="4" fill="none"/></g>'
    elif hold == "aparat":
        hd = '<g transform="translate(66,30)"><rect x="-30" y="-20" width="60" height="42" rx="6" fill="#2b2f36"/><circle cx="0" cy="1" r="13" fill="#9fb6d0" stroke="#fff" stroke-width="4"/><rect x="-24" y="-30" width="16" height="10" fill="#2b2f36"/></g>'
    elif hold == "talerz":
        hd = '<g transform="translate(70,40)"><ellipse cx="0" cy="0" rx="40" ry="14" fill="#fff"/><ellipse cx="0" cy="-6" rx="22" ry="10" fill="#d89a4a"/></g>'
    return f"""<svg width="{size}" height="{size * 1.3:.0f}" viewBox="-80 -140 160 230" style="overflow:visible;display:block"><g filter="url(#stk)">
<path d="M-62 90 Q-62 12 0 12 Q62 12 62 90 Z" fill="{coat}"/><circle cx="0" cy="-26" r="40" fill="{SKIN}"/>{hd}</g>{extra}{hat}{eyes}{mouth}</svg>"""


def skrzynka(w=360, lid=False, rooster=False, night=False):
    k = ""
    if rooster:
        k = (f'<g transform="translate(180,40) scale(.55)"><ellipse cx="0" cy="20" rx="92" ry="72" fill="{CREAM}"/>'
             f'<path d="M30 -20 Q42 -54 54 -72 L92 -62 Q84 -36 74 0 Z" fill="{CREAM}"/><ellipse cx="73" cy="-68" rx="20" ry="8" fill="#f7d9cc" transform="rotate(14 73 -68)"/>'
             f'<path d="M-78 -6 Q-150 -70 -118 -128 Q-104 -70 -70 -40 Z" fill="{TAILC}"/></g>')
    lid_s = (f'<g transform="rotate(-24 40 60)"><rect x="30" y="30" width="300" height="24" rx="4" fill="#c79352"/></g>' if lid else "")
    return (f'<svg width="{w}" height="{w * 0.75:.0f}" viewBox="0 -60 360 270" style="overflow:visible;display:block">{k}<g filter="url(#stk)">'
            f'<rect x="30" y="60" width="300" height="140" rx="6" fill="#c79352"/></g>'
            f'<path d="M30 105 H330 M30 150 H330" stroke="{WOOD_D}" stroke-width="7"/><rect x="30" y="60" width="300" height="140" rx="6" fill="none" stroke="{WOOD_D}" stroke-width="8"/>'
            f'<circle cx="180" cy="130" r="30" fill="{RED}"/><path d="M180 100 q4 -14 16 -16" stroke="#3a7a3a" stroke-width="6" fill="none"/>'
            f'{txt_svg(180, 188, "JABŁKA", 26, "#2a1a0a")}{lid_s}</svg>')


def ksiezyc(w=150):
    return svgw(w, w, "-75 -75 150 150", f'<path d="M20 -60 A62 62 0 1 0 50 40 A50 50 0 1 1 20 -60 Z" fill="#f4e6a8"/>')


def slonce(w=200):
    rays = "".join(f'<path d="M{70 * math.cos(a):.0f} {70 * math.sin(a):.0f} L{96 * math.cos(a):.0f} {96 * math.sin(a):.0f}" stroke="{Y}" stroke-width="12" stroke-linecap="round"/>'
                   for a in [i * math.pi / 6 for i in range(12)])
    return svgw(w, w, "-100 -100 200 200", f'{rays}<circle r="54" fill="{Y}"/>', sticker=False)


def czaszka(w=560, glow=False):
    """profil kurzej głowy; mózg przechylony o ok. 45° (tył w dół); dolna tylna część (pień mózgu) podświetlona"""
    hl = (f'<clipPath id="cl{int(glow)}"><ellipse cx="230" cy="230" rx="110" ry="62"/></clipPath>'
          f'<g clip-path="url(#cl{int(glow)})"><ellipse cx="150" cy="230" rx="62" ry="70" fill="{Y}"/></g>') if glow else ""
    return (f'<svg width="{w}" height="{w * 0.75:.0f}" viewBox="0 0 560 420" style="overflow:visible;display:block"><g filter="url(#stk)">'
            f'<path d="M110 300 Q60 200 140 120 Q230 50 330 90 Q400 120 430 190 L520 220 L430 250 Q400 330 300 350 Q190 370 110 300 Z" fill="#e9e2cf"/></g>'
            f'<circle cx="370" cy="170" r="34" fill="#15161a"/><circle cx="380" cy="160" r="9" fill="#fff"/>'
            f'<g transform="rotate(-45 230 230)"><ellipse cx="230" cy="230" rx="110" ry="62" fill="#e7a3b4" stroke="#b06a7c" stroke-width="6"/>'
            f'<path d="M180 220 q20 -26 40 0 q20 26 40 0 q20 -26 40 0" stroke="#b06a7c" stroke-width="5" fill="none"/>{hl}</g></svg>')


def katomierz(w=260):
    return svgw(w, w * 0.6, "-130 -140 260 156",
                f'<path d="M-120 0 A120 120 0 0 1 120 0 Z" fill="#cfe7ff" fill-opacity=".85"/><path d="M0 0 L-85 -85" stroke="{RED}" stroke-width="8"/>'
                f'<path d="M0 0 L120 0" stroke="#111" stroke-width="5"/>{txt_svg(-14, -30, "45°", 38, "#111")}', sticker=True)


def bateria(pct=80, w=460):
    fill_w = 360 * pct / 100
    return svgw(w, w * 0.4, "0 0 460 184",
                f'<rect x="10" y="20" width="390" height="144" rx="22" fill="#1c1f25" stroke="#fff" stroke-width="10"/><rect x="408" y="62" width="34" height="60" rx="8" fill="#fff"/>'
                f'<rect x="26" y="36" width="{fill_w:.0f}" height="112" rx="12" fill="{GREEN}"/>{txt_svg(205, 118, f"{pct}%", 64, "#111")}')


def korek(w=150):
    return svgw(w, w, "-75 -75 150 150", f'<path d="M-40 -46 H40 L30 46 H-30 Z" fill="#c9955a"/><path d="M-40 -46 H40" stroke="#8a6034" stroke-width="8"/>'
                + "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="#8a6034"/>' for x, y in [(-14, -14), (12, 4), (-6, 22), (18, -24)]))


def zakraplacz(w=140, rot=0):
    return (f'<svg width="{w}" height="{w * 2.2:.0f}" viewBox="-50 -110 100 220" style="overflow:visible;display:block"><g transform="rotate({rot})" filter="url(#stk)">'
            f'<rect x="-30" y="-104" width="60" height="62" rx="26" fill="{RED}"/><rect x="-16" y="-46" width="32" height="110" rx="6" fill="#d8ecff"/>'
            f'<path d="M-10 62 L0 100 L10 62 Z" fill="#d8ecff"/><rect x="-12" y="0" width="24" height="60" fill="#7fb7f0"/></g></svg>')


def miska(label, col, w=220):
    inner = '<path d="M20 30 H200 Q190 100 110 100 Q30 100 20 30 Z" fill="#e9e2cf"/>' + f'<ellipse cx="110" cy="32" rx="88" ry="14" fill="{col}"/>'
    return (f'<div style="text-align:center">{svgw(w, w * 0.5, "0 0 220 110", inner)}'
            f'<div style="font-weight:900;font-style:italic;font-size:32px;margin-top:14px">{label}</div></div>')


def strzykawka(w=380, rot=0, ghost=False):
    if ghost:
        return (f'<svg width="{w}" height="{w * 0.32:.0f}" viewBox="0 0 380 120" style="overflow:visible;display:block"><g transform="rotate({rot} 190 60)">'
                f'<path d="M40 30 H260 V90 H40 Z M260 50 H300 V70 H260 M300 58 H370 M40 20 V100 M10 60 H40" stroke="{G}" stroke-width="8" fill="none" stroke-dasharray="16 12"/></g></svg>')
    return (f'<svg width="{w}" height="{w * 0.32:.0f}" viewBox="0 0 380 120" style="overflow:visible;display:block"><g transform="rotate({rot} 190 60)" filter="url(#stk)">'
            f'<rect x="40" y="30" width="220" height="60" rx="8" fill="#e8f4ff"/><rect x="120" y="38" width="132" height="44" fill="#9fd0ff"/>'
            f'<rect x="260" y="50" width="40" height="20" fill="#cfd6df"/><rect x="298" y="56" width="74" height="8" fill="#9aa0a8"/>'
            f'<rect x="28" y="18" width="14" height="84" rx="4" fill="#9aa0a8"/><rect x="0" y="52" width="40" height="16" rx="4" fill="#9aa0a8"/></g>'
            f'<path d="M70 30 V48 M100 30 V48 M130 30 V48 M160 30 V48 M190 30 V48 M220 30 V48" stroke="#556" stroke-width="4"/></svg>')


def auto40(w=420):
    return svgw(w, w * 0.5, "0 0 420 210",
                f'<path d="M30 140 Q30 96 80 92 L130 50 Q160 30 230 30 Q290 30 320 80 L370 92 Q400 100 400 140 Z" fill="#6b8f6b"/>'
                f'<path d="M150 56 Q170 44 220 44 V88 H120 Z" fill="#cfe7ff"/><path d="M236 44 Q280 46 300 88 H236 Z" fill="#cfe7ff"/>'
                f'<circle cx="110" cy="150" r="34" fill="#15161a"/><circle cx="110" cy="150" r="14" fill="#9aa0a8"/><circle cx="320" cy="150" r="34" fill="#15161a"/><circle cx="320" cy="150" r="14" fill="#9aa0a8"/>'
                f'<rect x="384" y="112" width="20" height="14" rx="4" fill="{Y}"/>')


# mapka USA: bardzo uproszczony kontur + stany jako punkty
USA = ("M40 150 L120 90 L300 70 L520 72 L700 60 L860 90 L940 70 L960 120 L900 170 L880 250 L800 300 L760 380 L700 330 L600 350 "
       "L520 420 L470 360 L380 340 L260 330 L160 290 L80 250 Z")
STANY = {"Kalifornia": (150, 215, 0, -40, "middle"), "Arizona": (260, 300, 26, 12, "start"), "Utah": (270, 180, 28, 10, "start"),
         "Kolorado": (390, 215, 28, 12, "start"), "południe": (650, 330, 0, -30, "middle")}


def mapa_usa(w=820, pins=(), lines=(), nolab=()):
    sx = w / 1000
    pts = "".join(f'<circle cx="{STANY[p][0]}" cy="{STANY[p][1]}" r="16" fill="{Y if p != "Kolorado" else P}" stroke="#111" stroke-width="5"/>'
                  + (txt_svg(STANY[p][0] + STANY[p][2], STANY[p][1] + STANY[p][3], p.upper(), 32, "#fff", STANY[p][4]) if p not in nolab else "") for p in pins)
    return (f'<svg width="{w}" height="{w * 0.48:.0f}" viewBox="0 0 1000 480" style="overflow:visible;display:block"><g filter="url(#stk)">'
            f'<path d="{USA}" fill="#3a4a6b"/></g>{pts}</svg>')


def afisz(w=420):
    return (f'<div style="width:{w}px;background:#f6e7c1;border:8px solid #111;outline:6px dashed {RED};outline-offset:-22px;box-shadow:0 12px 0 #000;'
            f'text-align:center;color:#111;font-family:Poppins;padding:26px 10px;transform:rotate(-2deg)">'
            f'<div style="font-weight:800;font-size:{w * 0.07:.0f}px;letter-spacing:3px">★ NA ŻYWO ★</div>'
            f'<div style="font-weight:900;font-style:italic;font-size:{w * 0.16:.0f}px;line-height:1;color:{RED}">CUDOWNY<br>MIKE</div>'
            f'<div style="font-weight:800;font-size:{w * 0.075:.0f}px;margin-top:8px">KURCZAK BEZ GŁOWY</div></div>')


def bilet(w=260):
    return (f'<div style="width:{w}px;background:{Y};color:#111;border-radius:12px;box-shadow:0 8px 0 #000;font-family:Poppins;text-align:center;'
            f'padding:14px 0;border:5px dashed #111"><div style="font-weight:800;font-size:{w * 0.1:.0f}px">BILET</div>'
            f'<div style="font-weight:900;font-style:italic;font-size:{w * 0.3:.0f}px;line-height:1">25¢</div></div>')


def kolejka(n=10, w=900, seed=4):
    r = random.Random(seed); s = ""
    for i in range(n):
        x = 50 + (w - 100) * i / max(1, n - 1); y = 60 + r.uniform(-10, 10)
        c = r.choice(["#cfd6df", "#aab3bf", "#e8e1cf", "#8f98a6", "#c9b48a"])
        s += f'<path d="M{x - 38:.0f} {y + 90:.0f} Q{x - 38:.0f} {y + 40:.0f} {x:.0f} {y + 40:.0f} Q{x + 38:.0f} {y + 40:.0f} {x + 38:.0f} {y + 90:.0f} Z" fill="{c}"/><circle cx="{x:.0f}" cy="{y:.0f}" r="26" fill="{c}"/>'
        if r.random() < .4: s += f'<ellipse cx="{x:.0f}" cy="{y - 18:.0f}" rx="34" ry="8" fill="#3b3024"/><rect x="{x - 20:.0f}" y="{y - 40:.0f}" width="40" height="22" rx="6" fill="#3b3024"/>'
    return svgw(w, 160, f"0 -20 {w} 170", s)


def magazyn(w=330, rot=0):
    return (f'<div style="width:{w}px;height:{w * 1.3:.0f}px;background:#fdfaf2;border:5px solid #111;box-shadow:0 10px 0 #000;transform:rotate({rot}deg);'
            f'font-family:Poppins;color:#111;position:relative;overflow:hidden">'
            f'<div style="font-weight:900;font-style:italic;font-size:{w * 0.13:.0f}px;padding:14px 18px 0;letter-spacing:1px">MAGAZYN</div>'
            f'<div style="font-weight:900;font-size:{w * 0.2:.0f}px;padding:0 18px;line-height:1">„LIFE”</div>'
            f'<div style="position:absolute;left:30px;right:30px;top:{w * 0.5:.0f}px;height:{w * 0.5:.0f}px;background:#2b3a55;border:4px solid #111;display:flex;align-items:center;justify-content:center">'
            f'{kogut(int(w * 0.48), head=False)}</div>'
            f'<div style="position:absolute;left:30px;right:30px;bottom:24px;height:10px;background:#bbb;box-shadow:0 -22px 0 #bbb"></div></div>')


def medal(txt, w=260):
    inner = (f'<path d="M-50 -110 L-10 -10 M50 -110 L10 -10" stroke="{P}" stroke-width="26"/><circle cx="0" cy="40" r="74" fill="{Y}"/>'
             f'<circle cx="0" cy="40" r="54" fill="none" stroke="#c99a12" stroke-width="8"/>' + txt_svg(0, 66, "18", 64, "#111"))
    return (f'<div style="text-align:center;font-family:Poppins">{svgw(w, w * 0.9, "-130 -110 260 234", inner)}'
            f'<div style="font-weight:900;font-style:italic;font-size:{w * 0.12:.0f}px;margin-top:6px;text-transform:uppercase;line-height:1.05">{txt}</div></div>')


def worek(txt, w=280, col=GREEN):
    return svgw(w, w, "-140 -150 280 300",
                f'<path d="M-30 -110 Q0 -90 30 -110 L20 -76 Q100 -40 110 60 Q110 130 0 130 Q-110 130 -110 60 Q-100 -40 -20 -76 Z" fill="#c9a66b"/>'
                f'<path d="M-24 -78 H24" stroke="#8a6a3a" stroke-width="10"/>{txt_svg(0, 50, txt, 46 if len(txt) < 8 else 36, col)}')


def waga_szalkowa(l="", r="", tilt=0, w=520):
    return (f'<svg width="{w}" height="{w * 0.7:.0f}" viewBox="-260 -200 520 364" style="overflow:visible;display:block"><g filter="url(#stk)">'
            f'<rect x="-14" y="-140" width="28" height="270" fill="#9aa0a8"/><rect x="-90" y="122" width="180" height="30" rx="10" fill="#7a8088"/></g>'
            f'<g transform="rotate({tilt} 0 -140)"><path d="M-200 -140 H200" stroke="#cfd6df" stroke-width="12" stroke-linecap="round"/>'
            f'<path d="M-200 -140 L-250 -40 M-200 -140 L-150 -40 M200 -140 L150 -40 M200 -140 L250 -40" stroke="#cfd6df" stroke-width="5"/>'
            f'<path d="M-260 -40 H-140 Q-150 0 -200 0 Q-250 0 -260 -40 Z" fill="{Y}"/><path d="M140 -40 H260 Q250 0 200 0 Q150 0 140 -40 Z" fill="{Y}"/>'
            f'{txt_svg(-200, -56, l, 36)}{txt_svg(200, -56, r, 36)}</g><circle cx="0" cy="-140" r="16" fill="#fff"/></svg>')


def koperta(txt, w=300, col=RED):
    return (f'<div style="position:relative;width:{w}px;height:{w * 0.62:.0f}px;background:#fbf8f0;border-radius:8px;box-shadow:0 10px 0 #000;border:4px solid #111;overflow:hidden">'
            f'<svg width="{w}" height="{w * 0.62:.0f}" viewBox="0 0 300 186" style="position:absolute;left:0;top:0"><path d="M0 0 L150 100 L300 0" stroke="#bbb" stroke-width="6" fill="none"/></svg>'
            f'<div style="position:absolute;left:0;right:0;bottom:18px;text-align:center;font-weight:900;font-style:italic;font-size:{min(w * 0.12, w * 1.45 / len(txt)):.0f}px;color:{col}">{txt}</div></div>')


def kot(w=230, zaw=True):
    z = (f'<g transform="translate(118,-10)"><circle r="26" fill="#e9e2cf"/><path d="M-20 -14 Q0 -34 20 -14" stroke="#c9bfa4" stroke-width="5" fill="none"/>'
         f'{txt_svg(0, 10, "?", 30, P)}</g>') if zaw else ""
    return svgw(w, w * 0.8, "-120 -100 260 200",
                f'<path d="M-90 70 Q-110 0 -60 -10 L40 -10 Q90 0 90 70 Z" fill="#e08a3a"/><path d="M80 40 Q140 20 120 -40" stroke="#e08a3a" stroke-width="18" fill="none" stroke-linecap="round"/>'
                f'<circle cx="-66" cy="-30" r="40" fill="#e08a3a"/><path d="M-100 -50 L-96 -88 L-74 -64 Z M-34 -50 L-38 -88 L-58 -64 Z" fill="#e08a3a"/>'
                f'<path d="M-82 -34 H-72 M-60 -34 H-50" stroke="#111" stroke-width="6" stroke-linecap="round"/><path d="M-72 -18 Q-66 -12 -60 -18" stroke="#111" stroke-width="4" fill="none"/>'
                f'<path d="M-40 70 V96 M30 70 V96" stroke="#e08a3a" stroke-width="16" stroke-linecap="round"/>{z}')


def sloik(w=200):
    return svgw(w, w * 1.3, "-100 -130 200 260",
                f'<rect x="-70" y="-110" width="140" height="30" rx="8" fill="#9aa0a8"/><path d="M-80 -80 H80 V100 Q80 120 60 120 H-60 Q-80 120 -80 100 Z" fill="#d8ecff" fill-opacity=".8"/>'
                f'<rect x="-60" y="-10" width="120" height="50" rx="6" fill="#fbf8f0"/>{txt_svg(0, 26, "GŁOWA?", 28, "#111")}'
                f'{txt_svg(0, -30, "?", 60, P)}')


def motel(w=380):
    return (f'<div style="width:{w}px;text-align:center;font-family:Poppins">'
            f'<div style="display:inline-block;background:#15161a;border:6px solid {P};border-radius:16px;padding:12px 30px;box-shadow:0 0 30px {P}, 0 10px 0 #000">'
            f'<div style="font-weight:900;font-style:italic;font-size:{w * 0.17:.0f}px;color:{P};text-shadow:0 0 18px {P}">MOTEL</div>'
            f'<div style="font-weight:800;font-size:{w * 0.08:.0f}px;color:#fff;letter-spacing:4px">PHOENIX · AZ</div></div>'
            f'<div style="width:10px;height:120px;background:#555;margin:0 auto"></div></div>')


def budynek(w=520, lit=1):
    win = "".join(f'<rect x="{40 + i * 110}" y="80" width="70" height="80" fill="{Y if i == lit else "#1d2230"}" stroke="#3a4050" stroke-width="6"/>' for i in range(4))
    return svgw(w, w * 0.45, "0 0 480 220", f'<rect x="10" y="40" width="460" height="170" fill="#2a2f3c"/><rect x="0" y="30" width="480" height="20" fill="#3a4050"/>{win}')


def walizka(w=320):
    return svgw(w, w * 0.75, "0 0 320 240",
                f'<rect x="110" y="10" width="100" height="40" rx="14" fill="none" stroke="#5a3b22" stroke-width="14"/><rect x="10" y="40" width="300" height="190" rx="22" fill="#8a5a32"/>'
                f'<path d="M10 120 H310" stroke="#5a3b22" stroke-width="8"/><rect x="40" y="110" width="30" height="22" rx="4" fill="{Y}"/><rect x="250" y="110" width="30" height="22" rx="4" fill="{Y}"/>')


def namiot(w=300):
    return svgw(w, w * 0.8, "0 0 300 240",
                f'<path d="M150 10 L290 220 H10 Z" fill="{RED}"/><path d="M150 10 L200 220 M150 10 L100 220" stroke="#fff" stroke-width="14"/>'
                f'<path d="M130 220 L150 150 L170 220 Z" fill="#15161a"/><path d="M150 10 V-20 L190 -8 L150 2" fill="{Y}" stroke="{Y}" stroke-width="4"/>')


def piorko(w=140):
    return svgw(w, w * 1.4, "-50 -70 100 140",
                f'<path d="M0 -64 Q40 -20 10 60 Q-30 10 0 -64 Z" fill="{CREAM}"/><path d="M0 -50 Q8 0 6 66" stroke="{CREAM_D}" stroke-width="4" fill="none"/>')


def girlanda(w=1500, seed=2):
    r = random.Random(seed); n = 16; s = f'<path d="M0 20 Q{w / 2} 90 {w} 20" stroke="#ddd" stroke-width="5" fill="none"/>'
    for i in range(n):
        u = (i + .5) / n; x = u * w; y = 20 + 4 * 70 * u * (1 - u)
        c = [Y, P, "#4d8dff", GREEN][i % 4]
        s += f'<path d="M{x - 26:.0f} {y:.0f} L{x + 26:.0f} {y:.0f} L{x:.0f} {y + 58:.0f} Z" fill="{c}"/>'
    return f'<svg width="{w}" height="160" viewBox="0 0 {w} 160" style="overflow:visible;display:block">{s}</svg>'


def meta(w=380):
    return svgw(w, w * 0.7, "0 0 380 266",
                f'<rect x="20" y="40" width="22" height="226" fill="#cfd6df"/><rect x="338" y="40" width="22" height="226" fill="#cfd6df"/>'
                f'<rect x="10" y="20" width="360" height="80" rx="10" fill="{RED}"/>{txt_svg(190, 78, "META · 5 KM", 46)}'
                + "".join(f'<rect x="{42 + i * 37}" y="232" width="37" height="34" fill="{"#111" if i % 2 else "#fff"}"/>' for i in range(8)))


def biegacz(size=150, col="#4d8dff", seed=0):
    """ikonka biegacza w czapce z grzebieniem (przebranie)"""
    return (f'<svg width="{size}" height="{size * 1.3:.0f}" viewBox="-80 -140 160 230" style="overflow:visible;display:block"><g filter="url(#stk)">'
            f'<path d="M-50 90 Q-50 12 0 12 Q50 12 50 90 Z" fill="{col}"/><circle cx="0" cy="-26" r="38" fill="{SKIN}"/></g>'
            f'<path d="M-30 -58 q8 -34 22 -12 q10 -32 24 -6 q14 -26 22 8 Z" fill="{COMB}"/>'
            f'<path d="M-20 -26 H-8 M8 -26 H20" stroke="#111" stroke-width="6" stroke-linecap="round"/><path d="M-14 -4 Q0 8 14 -4" stroke="#111" stroke-width="5" fill="none"/>'
            f'<rect x="-28" y="30" width="56" height="34" rx="6" fill="#fff"/>{txt_svg(0, 58, str(10 + seed * 7), 26, "#111")}</svg>')


def podium(w=520):
    return svgw(w, w * 0.5, "0 0 520 260",
                f'<rect x="180" y="40" width="160" height="220" fill="{Y}"/><rect x="20" y="110" width="160" height="150" fill="#cfd6df"/><rect x="340" y="150" width="160" height="110" fill="#c9955a"/>'
                f'{txt_svg(260, 170, "1", 110, "#111")}{txt_svg(100, 220, "2", 80, "#111")}{txt_svg(420, 240, "3", 70, "#111")}')


def kubek(w=200):
    return svgw(w, w, "-100 -100 200 200",
                f'<path d="M-60 -50 H50 L40 80 Q40 92 28 92 H-48 Q-60 92 -60 80 Z" fill="#fbf8f0"/><path d="M50 -20 Q100 -20 92 30 Q86 60 46 56" stroke="#fbf8f0" stroke-width="16" fill="none"/>'
                f'<ellipse cx="-5" cy="-50" rx="55" ry="12" fill="#5a3418"/><path d="M-30 -70 q10 -20 0 -40 M0 -70 q10 -20 0 -40 M30 -70 q10 -20 0 -40" stroke="#ddd" stroke-width="6" fill="none" stroke-linecap="round"/>')


def tancerz(size=170, col="#7a5a9a", flip=1, seed=0):
    """średniowieczna sylwetka w kapturze, w tańcu"""
    a1, a2 = (-50, 40) if seed % 2 else (40, -60)
    return (f'<svg width="{size}" height="{size * 1.4:.0f}" viewBox="-90 -150 180 260" style="overflow:visible;display:block"><g transform="scale({flip},1)" filter="url(#stk)">'
            f'<path d="M-46 90 L-30 0 Q0 -20 30 0 L46 90 Z" fill="{col}"/><path d="M-36 -40 Q-40 -110 0 -112 Q40 -110 36 -40 Q20 -20 0 -20 Q-20 -20 -36 -40 Z" fill="{col}"/>'
            f'<circle cx="0" cy="-52" r="26" fill="{SKIN}"/>'
            f'<path d="M-28 10 L{-70 + a1 * .2:.0f} {a1}" stroke="{col}" stroke-width="18" stroke-linecap="round"/><path d="M28 10 L{70:.0f} {a2}" stroke="{col}" stroke-width="18" stroke-linecap="round"/>'
            f'<path d="M-20 90 L-40 108 M20 90 L48 100" stroke="#3a2a22" stroke-width="14" stroke-linecap="round"/></g>'
            f'<path d="M-12 -56 H-4 M4 -56 H12" stroke="#111" stroke-width="5" stroke-linecap="round"/><ellipse cx="0" cy="-40" rx="7" ry="8" fill="#111"/></svg>')


def bruk(w=1200):
    s = "".join(f'<rect x="{(i % 12) * 100 + (50 if (i // 12) % 2 else 0) - 50}" y="{(i // 12) * 40}" width="94" height="34" rx="10" fill="#4a4f5a"/>' for i in range(36))
    return f'<svg width="{w}" height="120" viewBox="0 0 1200 120" style="overflow:hidden;display:block">{s}</svg>'


def gazety(w=360, head="KOGUT BEZ GŁOWY!", rot=0):
    return (f'<div style="width:{w}px;background:#fdfaf2;border:4px solid #111;box-shadow:0 10px 0 #000;transform:rotate({rot}deg);font-family:Poppins;color:#111;padding:14px 16px">'
            f'<div style="font-weight:900;font-size:{w * 0.06:.0f}px;letter-spacing:3px;border-bottom:4px solid #111;padding-bottom:4px">GAZETA · 1945</div>'
            f'<div style="font-weight:900;font-style:italic;font-size:{w * 0.1:.0f}px;line-height:1.05;margin:8px 0">{head}</div>'
            f'<div style="height:8px;background:#bbb;margin:6px 0"></div><div style="height:8px;background:#bbb;margin:6px 0;width:80%"></div><div style="height:8px;background:#bbb;margin:6px 0;width:90%"></div></div>')


def cnt(b, frm, to, t, du, fmt="#", x=960):
    b.sfx("ticks", t, x, du)
    return f'<span data-count="1" data-from="{frm}" data-to="{to}" data-t="__T{t}__" data-d="{du}" data-fmt="{fmt}">{fmt.replace("#", str(frm))}</span>'


def dolar_licznik_box(inner, w=520):
    return f'<div style="width:{w}px;background:#0f2a1c;border:6px solid {GREEN};border-radius:20px;box-shadow:0 10px 0 #000;text-align:center;padding:14px 0">{inner}</div>'


def build():
    bs = []
    SRC1 = "źródło: Scientific American, Guinness World Records, BBC"

    # ── 01 HOOK ──
    b = B(1, "Kolorado, rok 1945", "farma, siekiera i kogut", src=SRC1)
    t0 = A(1, "Kolorado")
    b.el(kartka("rok", "1945", "Kolorado", 240, BLUE), 300, 600, t0 + 0.05, a="drop", rot=-5, z=6)
    b.el(stodola(320), 1660, 500, t0 + 0.6, a="sr", z=3)
    tr = A(1, "Rolnik bierze")
    b.el(postac(190, "rolnik", "ok", hold="siekiera"), 720, 650, tr - 0.1, a="su", idle="bob", z=6)
    b.el(pienek(240), 1080, 860, tr + 0.3, a="pop", z=4, snd=False)
    tk = A(1, "Kogut traci")
    b.el(kogut(280), 1080, 640, tk - 0.6, a="drop", idle="wig", z=5, out=tk + 0.05, oa="fade", od=0.05)
    b.flash.append(tk + 0.05)
    b.el(kogut(280, head=False), 1080, 640, tk + 0.06, a="none", z=5, snd=False, out=A(1, "I idzie") , oa="right", od=0.6)
    b.el(stamp("BEZ GŁOWY", 70), 1080, 380, tk + 0.25, a="stamp", rot=-5, z=9)
    b.shake(tk + 0.3, 8)
    ti = A(1, "I idzie")
    b.el(kogut(240, head=False, lean=4), 1400, 740, ti + 0.25, a="sl", idle="drive", z=7)
    b.el(ypill("…I IDZIE DALEJ", 44), 1240, 890, ti + 0.4, rot=-3, z=9)
    bs.append(b)

    # ── 02 ──
    b = B(2, "Nie minutę", "ile żył Mike bez głowy?", color=P)
    tm = A(2, "Nie przez minutę")
    b.el(karta(T("1 MINUTA", 54, "#fff", "font-weight:900;font-style:italic"), 380, 170), 420, 480, tm, rot=-3, z=6)
    b.el(stamp("✗", 80), 690, 470, A(2, "minutę") + 0.25, a="stamp", z=8)
    tg = A(2, "Nie przez godzinę")
    b.el(karta(T("1 GODZINA", 54, "#fff", "font-weight:900;font-style:italic"), 380, 170), 420, 720, tg, rot=2, z=6)
    b.el(stamp("✗", 80), 690, 710, A(2, "godzinę") + 0.25, a="stamp", z=8)
    tp = A(2, "Przez półtora")
    b.el(karta(f'<div class="big" style="font-size:150px;color:{Y}">18</div>' + T("MIESIĘCY", 54, "#fff", "font-weight:900;font-style:italic"), 560, 440, border=Y), 1240, 600, tp - 0.1, a="zoom", idle="pulse", z=7)
    b.el(kogut(220, head=False), 1640, 820, tp + 0.4, a="pop", idle="wig", z=8)
    b.sfx("ding", tp + 0.2, 1240)
    bs.append(b)

    # ── 03 ──
    b = B(3, "Gwiazda trasy", "gazety, pokazy, pieniądze")
    tt = A(3, "jeździł w trasę")
    b.el(mapa_usa(760, pins=("Kalifornia", "Arizona", "Utah", "Kolorado"), nolab=("Kalifornia", "Arizona")), 560, 620, tt - 0.4, a="zoom", z=4)
    b.draw("M294 601 C320 660 350 680 378 666 C400 640 370 600 385 574 C420 560 450 580 476 601", tt + 0.2, 1.0, color=Y, w=8, dash="18 14", x=560)
    tg = A(3, "trafił do gazet")
    b.el(gazety(330, "KOGUT BEZ GŁOWY!", -4), 1300, 500, tg - 0.1, a="drop", z=6)
    tz = A(3, "zarabiał")
    b.el(worek("$$$", 230, "#1f5a37"), 1600, 760, tz, a="pop", idle="bob", z=7)
    b.el(kogut(240, head=False, hat="cylinder"), 1240, 800, tz + 0.5, a="su", idle="wig", z=8)
    b.el(chyba("(chyba)", 34), 1400, 640, A(3, "tylko pomarzyć") - 0.2, rot=6, z=9)
    bs.append(b)

    # ── 04 ──
    b = B(4, "Mike", "kogut, który nie potrzebował głowy", color=Y)
    tm = A(4, "Mike")
    b.el(big("MIKE", 230, Y), 620, 560, tm - 0.05, a="stamp", rot=-4, z=6)
    b.shake(tm + 0.15, 6)
    b.el(kogut(360, head=False, medal_=True), 1300, 620, tm + 0.3, a="drop", idle="wig", z=7)
    tg = A(4, "głowa jest")
    b.el(pill("GŁOWA:", 44), 330, 840, tg - 0.2, z=8)
    b.el(stamp("PRZEREKLAMOWANA", 56, P), 820, 850, A(4, "przereklamowana") - 0.1, a="stamp", rot=-3, z=9)
    b.el(chyba("(chyba)", 36), 1560, 360, A(4, "przereklamowana") + 0.5, rot=7, z=9)
    bs.append(b)

    # ── 05 FARMA ──
    b = B(5, "Fruita, Kolorado", "10 września 1945", src="źródło: Guinness World Records, BBC, Snopes")
    tf = A(5, "Miasteczko Fruita")
    b.el(znak_miasta("FRUITA", "KOLORADO", 400), 340, 470, tf, a="drop", rot=-3, z=6)
    td = A(5, "Dziesiąty")
    b.el(kartka("wrzesień", "10", "1945", 210, RED), 340, 780, td, a="pop", rot=4, z=7)
    tn = A(5, "Na farmie")
    b.el(stodola(320), 900, 560, tn - 0.2, a="su", z=3)
    b.el(postac(150, "rolnik", "ok"), 1200, 620, tn + 0.3, a="sr", z=5)
    b.el(postac(150, "rolniczka", "happy"), 1380, 620, tn + 0.5, a="sr", z=5, snd=False)
    ts = A(5, "na sprzedaż")
    b.el(ypill("NA SPRZEDAŻ", 40), 1180, 390, ts, rot=-3, z=8)
    tc = A(5, "Czterdzieści")
    b.el(kurczaki(9, 1100, 5), 1060, 880, tc - 0.2, a="wipe", z=6)
    b.el(big("40–50", 110, Y), 1620, 400, tc, a="stamp", rot=4, z=9)
    b.el(pill("SZTUK JEDNEGO DNIA", 30), 1620, 520, A(5, "jednego dnia") - 0.2, z=9)
    bs.append(b)

    # ── 06 ──
    b = B(6, "Dla uczciwości", "dwie wersje powodu", src="źródło: Scientific American, Snopes, BBC")
    td = A(6, "Dla uczciwości")
    b.el(ypill("DLA UCZCIWOŚCI", 44), 960, 330, td, rot=-2, z=9)
    b.el(karta(T("WERSJA 1:", 34, G, "font-weight:900") + T("TARG", 70, "#fff", "font-weight:900;font-style:italic") + kurczaki(4, 380, 9), 460, 420), 420, 640, td + 0.5, a="sl", rot=-3, z=5)
    tw = A(6, "według innej")
    b.el(karta(T("WERSJA 2:", 34, G, "font-weight:900") + T("TEŚCIOWA", 66, P, "font-weight:900;font-style:italic") + postac(140, "tesciowa", "happy", hold="talerz"), 460, 460, border=P), 1500, 640, tw, a="sr", rot=3, z=5)
    tk = A(6, "kurzą szyję")
    b.el(chyba("♥ kurza szyja", 36), 1560, 900, tk - 0.1, rot=-5, z=9)
    b.el(waga_szalkowa("1", "2", 0, 380), 960, 680, A(6, "Tak czy inaczej") - 0.3, a="pop", z=6)
    tr = A(6, "rolnik bierze")
    b.el(siekiera(170, -80), 960, 900, tr, a="drop", z=8)
    b.shake(tr + 0.3, 5)
    bs.append(b)

    # ── 07 CIOS ──
    b = B(7, "Cios", "kogut wstaje", src="źródło: Scientific American, Snopes, Mental Floss")
    tj = A(7, "Jeden z kogutów")
    b.el(kogut(300), 640, 620, tj, a="pop", idle="bob", z=5, out=A(7, "Głowa spada") - 0.05, oa="fade", od=0.05)
    b.el(podpis("WYANDOTTE", Y, 34), 640, 360, A(7, "wyandotte") - 0.1, a="pop", z=8)
    tc = A(7, "dostaje cios")
    b.el('<div style="width:150px;height:440px;background:linear-gradient(90deg,transparent,rgba(0,0,0,.6),transparent);transform:skewX(-14deg)"></div>', 1280, 600, tc - 0.4, a="fade", z=3, snd=False, out=tc + 0.4)
    b.el(siekiera(220, -40), 1280, 560, tc - 0.4, a="sd", z=4, out=tc + 0.05, oa="fade", od=0.05)
    tg = A(7, "Głowa spada")
    b.flash.append(tg - 0.05)
    b.el(kogut(300, head=False, lean=-12), 640, 620, tg - 0.04, a="none", z=5, snd=False, out=A(7, "zaczyna chodzić") - 0.1, oa="fade", od=0.1)
    b.el(stamp("CIĘCIE", 60, "#fff"), 1280, 400, tg + 0.1, a="stamp", rot=6, z=9)
    tch = A(7, "chwieje się")
    b.el(pill("CHWIEJ… CHWIEJ…", 38), 640, 360 + 540, tch, rot=-2, z=8, out=A(7, "zaczyna chodzić") - 0.1)
    tz = A(7, "zaczyna chodzić")
    b.el(kogut(300, head=False), 900, 640, tz - 0.1, a="sl", idle="drive", z=6)
    b.draw("M560 900 l40 -10 M640 920 l40 -10 M720 900 l40 -10", tz + 0.1, 0.8, color=Y, w=8, x=700)
    b.el(chyba("jakby nic", 40), 1300, 820, A(7, "Jakby nic") - 0.1, rot=-6, z=9)
    bs.append(b)

    # ── 08 ──
    b = B(8, "Próbuje…", "dziobać, czyścić pióra, piać", src="źródło: Scientific American, Snopes")
    tp = A(8, "dziobać ziemię")
    b.el(karta(kogut(220, head=False, lean=18) + T("DZIOBANIE?", 38, Y, "font-weight:900;font-style:italic"), 470, 420), 380, 600, tp - 0.3, rot=-3, z=5)
    tc = A(8, "czyścić pióra")
    b.el(karta(kogut(220, head=False, lean=-8) + T("CZESANIE PIÓR", 38, Y, "font-weight:900;font-style:italic"), 470, 420), 960, 600, tc - 0.3, rot=2, z=5)
    tpi = A(8, "nawet piać")
    b.el(karta(kogut(220, head=False) + T("KUKURYKU?", 38, Y, "font-weight:900;font-style:italic"), 470, 420), 1540, 600, tpi - 0.3, rot=-2, z=5)
    tb = A(8, "bulgotanie")
    for i, (x, y) in enumerate([(1620, 420), (1680, 360), (1600, 320)]):
        b.el(f'<div style="width:{60 - i * 12}px;height:{60 - i * 12}px;border-radius:50%;border:6px solid #cfe7ff;background:rgba(207,231,255,.2)"></div>', x, y, tb + 0.15 * i, a="pop", idle="float", z=8, snd=i == 0)
    b.el(ypill("BLUB BLUB", 44), 960, 900, tb + 0.1, rot=-3, z=9)
    b.el(chyba("(chyba)", 34), 1300, 900, tb + 0.5, rot=5, z=9)
    bs.append(b)

    # ── 09 ──
    b = B(9, "Noc na werandzie", "skrzynka po jabłkach")
    b.dim.append([A(9) - 0.2, A(9) + 0.8, 0, .25])
    tr = A(9, "Rolnik wkłada")
    b.el(ksiezyc(150), 1640, 380, tr - 0.2, a="drop", idle="float", z=4)
    b.el(postac(180, "rolnik", "ok"), 420, 640, tr, a="sl", z=6)
    ts = A(9, "pustej skrzynki")
    b.el(skrzynka(380, rooster=True), 1000, 680, ts - 0.2, a="su", z=5)
    b.draw("M780 480 H1220 M780 520 H1220 M800 440 V900 M1200 440 V900", A(9, "na werandzie") - 0.2, 0.8, color="#5a6470", w=5, x=1000, z=3)
    tm = A(9, "Pewnie myśli")
    b.el(dymek("rano będzie po sprawie…", 38), 560, 380, tm, a="pop", z=8)
    b.el(pill("ZZZ", 40), 1300, 460, tm + 0.6, a="pop", idle="float", z=8)
    bs.append(b)

    # ── 10 ──
    b = B(10, "Rano", "skrzynka się otwiera", color=P)
    tr = A(10, "Rano zagląda")
    b.el(slonce(220), 1620, 400, tr - 0.2, a="su", idle="pulse", z=3)
    b.el(postac(180, "rolnik", "ok"), 420, 650, tr, a="sl", z=6, out=A(10, "dalej żyje") + 0.05, oa="fade", od=0.1)
    b.el(postac(180, "rolnik", "shock"), 420, 650, A(10, "dalej żyje") + 0.05, a="none", z=6, snd=False)
    b.el(skrzynka(400, lid=True), 1000, 760, tr + 0.2, a="pop", z=4)
    tz = A(10, "dalej żyje")
    b.el(kogut(280, head=False), 1000, 560, tz - 0.2, a="su", idle="wig", z=5)
    b.el(stamp("ŻYJE!", 80, GREEN), 1450, 620, tz + 0.2, a="stamp", rot=6, z=9)
    b.shake(tz + 0.3, 6)
    ti = A(10, "dostaje imię")
    b.el(f'<div style="background:#c79352;border:6px solid {WOOD_D};padding:6px 34px;box-shadow:0 8px 0 #000;font-weight:900;font-style:italic;font-size:70px;color:#2a1a0a">MIKE</div>', 1000, 940 - 30, ti + 0.2, a="drop", rot=-3, z=8)
    bs.append(b)

    # ── 11 JAK TO MOŻLIWE ──
    b = B(11, "Jak to możliwe?", "siekiera poszła za wysoko", src="źródło: Scientific American, Snopes")
    tj = A(11, "Jak to")
    b.el(big("?!", 200, P), 300, 560, tj, a="stamp", rot=-8, z=6)
    ts = A(11, "Siekiera poszła")
    b.el(kogut(360, head=False), 900, 640, ts - 0.3, a="pop", z=4)
    b.draw("M780 440 H1080", ts + 0.2, 0.5, color=RED, w=8, dash="22 14", x=900, z=6)
    b.el(pill("LINIA CIĘCIA: WYSOKO", 32), 940, 360, ts + 0.5, z=8)
    tz = A(11, "ominęła żyłę")
    b.el(ypill("ŻYŁA SZYJNA ✓", 38), 1480, 460, tz + 0.2, rot=-2, z=8)
    b.el(ypill("JEDNO UCHO ✓", 38), 1480, 600, A(11, "jedno ucho"), rot=2, z=8)
    b.el(ypill("PIEŃ MÓZGU ✓", 38, GREEN), 1480, 740, A(11, "pnia mózgu") - 0.3, rot=-2, z=8)
    b.el(pill("WEDŁUG PÓŹNIEJSZYCH WYJAŚNIEŃ", 28), 1440, 880, A(11, "Według"), z=8)
    bs.append(b)

    # ── 12 ──
    b = B(12, "Mózg pod kątem", "ok. 45° w czaszce", src="źródło: Scientific American (prof. Wayne Kuenzel), Snopes")
    tm = A(12, "mózg siedzi")
    b.el(czaszka(620), 760, 620, tm - 0.3, a="zoom", z=4)
    tk = A(12, "pod kątem")
    b.el(katomierz(240), 1420, 440, tk, a="pop", rot=-6, z=7)
    b.el(big("45°", 120, Y), 1420, 640, A(12, "czterdziestu") , a="stamp", z=8)
    to = A(12, "oddychanie")
    b.el(czaszka(620, glow=True), 760, 620, to - 0.2, a="fade", z=5, snd=False)
    b.el(ypill("ODDYCHANIE + RUCH", 40), 760, 920, to, rot=-2, z=8)
    tz = A(12, "ta część została")
    b.el(stamp("ZOSTAŁA", 66, GREEN), 1420, 860, tz - 0.1, a="stamp", rot=5, z=9)
    bs.append(b)

    # ── 13 ──
    b = B(13, "80% mózgu", "i jeden skrzep", src="źródło: Guinness World Records (dr Tom Smulders), BBC, Scientific American")
    tj = A(13, "Jeden z naukowców")
    b.el(postac(170, "naukowiec", "ok", hold="notes"), 330, 640, tj, a="sl", z=6)
    b.el(podpis("NAUKOWIEC (PO LATACH)", "#fff", 26), 330, 380, tj + 0.4, a="pop", z=8)
    to = A(13, "osiemdziesiąt procent")
    b.el(bateria(80, 520), 920, 560, to - 0.3, a="wipe", z=5)
    b.el(pill("LICZĄC MASĘ", 34), 920, 760, A(13, "licząc masę") - 0.1, z=8)
    tk = A(13, "najwyraźniej wystarczy")
    b.el(dymek("kurze wystarczy", 36), 1500, 420, tk - 0.3, a="pop", z=8)
    b.el(chyba("(chyba)", 34), 1640, 520, tk + 0.4, rot=6, z=9)
    ts = A(13, "zatkał skrzep")
    b.el(korek(170), 1450, 760, ts - 0.1, a="drop", z=7)
    b.el(ypill("SKRZEP = KOREK", 38), 1450, 920 - 10, ts + 0.3, rot=-2, z=9)
    bs.append(b)

    # ── 14 ──
    b = B(14, "Karmienie", "bez dzioba? zakraplaczem", src="źródło: Scientific American, Guinness World Records, Snopes")
    tt = A(14, "Tylko jak")
    b.el(kogut(300, head=False), 500, 660, tt, a="pop", idle="breathe", z=5)
    b.el(dymek("bez dzioba?", 40), 300, 390, tt + 0.4, a="pop", z=8)
    tz = A(14, "Zakraplaczem")
    b.el(zakraplacz(110, 20), 620, 430, tz - 0.1, a="sd", idle="bob", z=7)
    b.draw("M610 520 v20 M626 560 v18", tz + 0.6, 0.4, color="#7fb7f0", w=10, x=620)
    tp = A(14, "do przełyku")
    b.el(pill("PROSTO DO PRZEŁYKU", 34), 500, 920 - 10, tp - 0.2, z=8)
    tw = A(14, "Woda")
    b.el(miska("WODA", "#7fb7f0", 200), 1080, 640, tw, a="pop", z=6)
    b.el(miska("PAPKA", "#e8d7a0", 200), 1340, 640, A(14, "płynne jedzenie"), a="pop", z=6)
    b.el(miska("KUKURYDZA", Y, 200), 1600, 640, A(14, "ziarenka kukurydzy") - 0.2, a="pop", z=6)
    bs.append(b)

    # ── 15 ──
    b = B(15, "Strzykawka", "do śluzu w gardle", color=P)
    ts = A(15, "strzykawka")
    b.el(strzykawka(560), 760, 600, ts - 0.4, a="sl", idle="float", z=6)
    b.el(pill("CZYSZCZENIE GARDŁA ZE ŚLUZU", 32), 760, 820, A(15, "A do czyszczenia"), z=8)
    tz = A(15, "Zapamiętaj")
    b.el(f'<div style="background:{Y};color:#111;width:440px;padding:24px;font-weight:900;font-style:italic;font-size:54px;box-shadow:0 10px 0 #000;transform:rotate(4deg);text-align:center">ZAPAMIĘTAJ!</div>', 1450, 520, tz, a="drop", z=8)
    b.el(f'<div style="width:36px;height:36px;border-radius:50%;background:{RED};box-shadow:0 4px 0 #000"></div>', 1450, 440, tz + 0.3, a="pop", z=9)
    tj = A(15, "Jeszcze wróci")
    b.el(stamp("JESZCZE WRÓCI", 50, P), 1450, 760, tj, a="stamp", rot=-4, z=9)
    bs.append(b)

    # ── 16 KARIERA ──
    b = B(16, "Wieść się niesie", "promotor z Salt Lake City", src="źródło: BBC, Mental Floss")
    tw = A(16, "Wieść szybko")
    b.el(gazety(300, "KOGUT ŻYJE BEZ GŁOWY", -6), 340, 560, tw, a="drop", z=5)
    tp = A(16, "promotor")
    b.el(mapa_usa(720, pins=("Utah", "Kolorado")), 1100, 520, tp - 0.4, a="zoom", z=3)
    b.el(auto40(240), 1230, 610, A(16, "Kilkaset") - 0.4, a="sl", idle="drive", z=6)
    b.el(postac(170, "promotor", "sly"), 1600, 780, tp, a="sr", z=6)
    b.el(podpis("PROMOTOR Z UTAH", Y, 28), 1600, 630, tp + 0.4, a="pop", z=8)
    tk = A(16, "Kilkaset kilometrów")
    b.el(ypill("KILKASET KM", 40), 1100, 820, tk + 0.1, rot=-2, z=8)
    tg = A(16, "będzie gwiazda")
    b.el(dymek("★ GWIAZDA ★", 42, tail="right"), 1640, 440, tg - 0.4, a="pop", z=9)
    b.sfx("ding", tg, 1450)
    bs.append(b)

    # ── 17 ──
    b = B(17, "Salt Lake City", "test: przekręt czy prawda?", src="źródło: Scientific American, Mental Floss, Snopes")
    tn = A(17, "Najpierw Mike")
    b.el(znak_miasta("SALT LAKE CITY", "UTAH", 420), 380, 420, tn, a="drop", rot=-3, z=6)
    b.el(kogut(280, head=False), 960, 660, tn + 0.5, a="pop", idle="wig", z=5)
    td = A(17, "dziennikarzom")
    b.el(postac(140, "dziennikarz", "shock", hold="aparat"), 380, 740, td - 0.1, a="sl", z=6)
    b.flash.append(td + 0.4)
    tu = A(17, "naukowcy z Uniwersytetu")
    b.el(postac(150, "naukowiec", "ok", hold="lupa"), 1400, 700, tu - 0.1, a="sr", z=6)
    b.el(postac(150, "naukowiec", "shock", hold="notes"), 1640, 720, tu + 0.2, a="sr", z=6, snd=False)
    b.el(podpis("UNIWERSYTET UTAH", "#fff", 26), 1520, 460, tu + 0.5, a="pop", z=8)
    tp = A(17, "przekręt")
    b.el(dymek("PRZEKRĘT?", 44), 960, 390, tp - 0.3, a="pop", z=9)
    bs.append(b)

    # ── 18 ──
    b = B(18, "Nie jest", "prawdziwy kogut bez głowy", color=GREEN)
    tn = A(18, "Nie jest")
    b.el(stamp("PRAWDZIWY", 90, GREEN), 960, 400, tn, a="stamp", rot=-4, z=9)
    b.shake(tn + 0.15, 7)
    tk = A(18, "Kogut naprawdę")
    b.el(f'<div style="width:1100px;height:90px;background:linear-gradient(90deg,#9b1c2c,#c0392b);transform:perspective(600px) rotateX(55deg);box-shadow:0 10px 0 #000"></div>', 960, 900, tk - 0.2, a="growx", z=3)
    b.el(kogut(340, head=False), 960, 680, tk, a="drop", idle="wig", z=6)
    tz = A(18, "zaczyna się kariera")
    b.el(ypill("START KARIERY", 46), 1480, 560, tz - 0.1, rot=4, z=8)
    b.flash.append(tz + 0.2)
    bs.append(b)

    # ── 19 ──
    b = B(19, "„Cudowny Mike”", "objazdowy pokaz", src="źródło: Guinness World Records, Mental Floss, BBC")
    tc = A(19, "Cudowny")
    b.el(afisz(420), 380, 620, tc - 0.1, a="drop", z=6)
    tp = A(19, "Pokazy")
    b.el(mapa_usa(640, pins=("Kalifornia", "Arizona", "południe")), 1150, 520, tp - 0.2, a="zoom", z=3)
    tb = A(19, "Bilet")
    b.el(bilet(240), 1640, 760, tb, a="pop", rot=8, z=8)
    tl = A(19, "Ludzie stoją")
    b.el(kolejka(9, 900, 6), 1050, 860, tl - 0.1, a="wipe", z=5)
    tn = A(19, "nie ma czym")
    b.el(dymek("kto tu kogo ogląda?", 34), 1150, 360 + 20, tn - 0.2, a="pop", z=9)
    b.el(chyba("(chyba)", 34), 1480, 440, tn + 0.4, rot=7, z=9)
    bs.append(b)

    # ── 20 ──
    b = B(20, "Sława", "gazety i księga rekordów", src="źródło: Scientific American, Guinness World Records")
    tl = A(20, "magazyn")
    b.el(magazyn(330, -5), 520, 640, tl - 0.2, a="drop", z=6)
    b.flash.append(tl + 0.2)
    tr = A(20, "księgi rekordów")
    b.el(medal("najdłużej bez głowy", 300), 1200, 580, tr - 0.2, a="pop", idle="pulse", z=7)
    b.sfx("ding", tr + 0.2, 1300)
    b.el(ypill("18 MIESIĘCY", 40), 1200, 860, A(20, "najdłużej żyjący"), rot=-2, z=8)
    b.el(kogut(240, head=False, hat="cylinder"), 1640, 660, A(20, "Trafia nawet"), a="sr", idle="wig", z=6)
    bs.append(b)

    # ── 21 ──
    b = B(21, "A pieniądze?", "według różnych źródeł", src="źródło: Scientific American, Today I Found Out, Guinness World Records")
    tw = A(21, "Według różnych")
    b.el(chyba("(według źródeł)", 36, "#3a4450"), 520, 340 + 20, tw, rot=-3, z=9)
    tz = A(21, "zarabiał")
    b.el(dolar_licznik_box(f'<div class="big" style="font-size:120px;color:{GREEN}">' + cnt(b, 0, 4500, tz, 1.6, "$#") + '</div>'
                            + T("MIESIĘCZNIE", 40, "#fff", "font-weight:900"), 560), 520, 600, tz - 0.1, a="zoom", z=6)
    tf = A(21, "fortuna")
    b.el(stamp("FORTUNA", 70, Y), 520, 880 - 20, tf - 0.2, a="stamp", rot=-4, z=9)
    twy = A(21, "Wyceniano")
    b.el(worek("$10 000", 300, "#1f5a37"), 1360, 620, twy, a="drop", idle="bob", z=6)
    b.el(podpis("WYCENA", Y, 32), 1360, 880, twy + 0.4, a="pop", z=8)
    b.el(kogut(200, head=False, hat="cylinder"), 1680, 760, A(21, "lata czterdzieste"), a="sr", z=7)
    bs.append(b)

    # ── 22 ──
    b = B(22, "Mike rośnie", "z ok. 1 kg do ok. 3,5 kg", src="źródło: Mental Floss, Scientific American")
    tr = A(22, "A Mike rośnie")
    b.el(T("PRZED", 40, G, "font-weight:900"), 520, 380, tr, a="fade", z=6, snd=False)
    tk = A(22, "ważył nieco")
    b.el(kogut(200, head=False, fat=.8), 520, 600, tr + 0.2, a="drop", z=6)
    b.el(ypill("~1,1 KG", 44), 520, 830, tk + 0.3, rot=-3, z=8)
    tp = A(22, "Pod koniec")
    b.draw("M720 620 H960", tp - 0.3, 0.4, color=Y, w=12, x=840)
    b.draw("M930 590 L966 620 L930 650", tp + 0.05, 0.2, color=Y, w=12, x=950, snd=None)
    b.el(T("PO 18 MIESIĄCACH", 40, G, "font-weight:900"), 1250, 380, tp, a="fade", z=6, snd=False)
    b.el(kogut(330, head=False, fat=1.35), 1250, 600, tp + 0.1, a="drop", idle="breathe", z=6)
    b.el(ypill("~3,5 KG", 56), 1250, 860, A(22, "trzy i pół") - 0.1, rot=2, z=8)
    b.shake(tp + 0.4, 6)
    tb = A(22, "Bez głowy przybrał")
    b.el(stamp("≈ +2,4 KG", 60, Y), 1650, 480, tb - 0.1, a="stamp", rot=6, z=9)
    b.el(chyba("(chyba)", 34), 1650, 620, A(22, "niejeden z głową") - 0.1, rot=-6, z=9)
    bs.append(b)

    # ── 23 NAŚLADOWCY ──
    b = B(23, "Naśladowcy", "nikt nie powtórzył numeru", src="źródło: Scientific American, BBC, Snopes")
    tn = A(23, "naśladowcy")
    for i in range(3):
        b.el(postac(130, "sasiad", "sly", hold="siekiera"), 300 + 210 * i, 620, tn + 0.15 * i, a="su", z=5, snd=i == 0)
    tw = A(23, "Według relacji")
    b.el(chyba("(według relacji)", 34, "#3a4450"), 520, 380, tw, rot=-3, z=9)
    b.el(karta(T("DRUGI MIKE:", 36, G, "font-weight:900") + f'<div class="big" style="font-size:110px;color:{RED}">0</div>', 340, 220, border=RED), 510, 860, A(23, "żaden z tych") , a="pop", rot=-2, z=7)
    tb = A(23, "Byli też")
    for i in range(3):
        b.el(koperta(["SKANDAL!", "OKRUTNE!", "TAK NIE WOLNO"][i], 260, RED), [1110, 1390, 1670][i], [470, 560, 470][i], tb + 0.35 * i, a="drop", rot=[-6, 4, -3][i], z=6 + i)
    b.el(postac(150, "krytyk", "angry", hold="list"), 1390, 820, tb + 0.2, a="su", z=9)
    bs.append(b)

    # ── 24 ──
    b = B(24, "A co z głową?", "dwie wersje", src="źródło: Scientific American, Snopes")
    ta = A(24, "A co z głową")
    b.el(big("GŁOWA?", 120, P), 960, 380 + 20, ta, a="stamp", rot=-3, z=8)
    tr = A(24, "rozjeżdżają")
    b.draw("M960 470 V620 M960 620 L560 720 M960 620 L1360 720", tr - 0.1, 0.6, color="#fff", w=10, x=960)
    tk = A(24, "Podobno")
    b.el(kot(260), 520, 780, tk, a="sl", idle="bob", z=6)
    b.el(chyba("(podobno)", 34), 520, 560, tk + 0.3, rot=-5, z=9)
    ts = A(24, "w słoiku")
    b.el(sloik(180), 1400, 760, ts - 0.3, a="drop", z=6)
    b.el(pill("WERSJA 2: SŁOIK NA POKAZACH", 28), 1400, 560, A(24, "Według innej"), z=8)
    bs.append(b)

    # ── 25 KONIEC TRASY ──
    b = B(25, "Wiosna 1947", "motel w Phoenix", src="źródło: Snopes, BBC, History.co.uk")
    b.dim.append([A(25) - 0.2, A(25, "W nocy"), 0, .35])
    tw = A(25, "Wiosna")
    b.el(kartka("wiosna", "1947", "", 230, BLUE), 320, 600, tw, a="drop", rot=-4, z=6)
    tm = A(25, "Motel")
    b.el(motel(360), 1000, 520, tm - 0.2, a="drop", z=5)
    b.el(budynek(560, 2), 1000, 850, tm + 0.2, a="su", z=4, snd=False)
    b.el(ksiezyc(120), 1620, 380, A(25, "Trasa"), a="fade", idle="float", z=4)
    tn = A(25, "zaczyna się dusić")
    b.el(ypill("W NOCY: PROBLEM", 40, RED, "#fff"), 1550, 700, tn - 0.3, rot=-3, z=8)
    bs.append(b)

    # ── 26 ──
    b = B(26, "Strzykawka", "której nie ma", src="źródło: Snopes, BBC, History.co.uk")
    tw = A(26, "Właściciel sięga")
    b.el(walizka(360), 640, 660, tw, a="pop", z=5)
    b.el(postac(160, "rolnik", "shock"), 280, 700, tw + 0.2, a="sl", z=6, snd=False)
    tn = A(26, "strzykawki nie ma")
    b.el(strzykawka(420, ghost=True), 1080, 560, tn - 0.3, a="fade", z=6)
    b.el(stamp("BRAK", 70), 1080, 720, tn + 0.1, a="stamp", rot=-4, z=9)
    tz = A(26, "Została dzień")
    b.el(namiot(260), 1600, 640, tz, a="sr", z=4)
    b.draw("M1270 560 C1380 480 1460 500 1530 560", tz + 0.3, 0.6, color=Y, w=8, dash="16 12", x=1400)
    b.el(pill("ZOSTAŁA NA POKAZIE", 30), 1580, 880 - 20, tz + 0.5, z=8)
    bs.append(b)

    # ── 27 (spokojna, bez żartów) ──
    b = B(27, "Koniec", "półtora roku bez głowy", color="#cfd6df", push=0.015)
    tn = A(27, "Nie da się")
    b.gray.append([tn, tn + 1.2, 0, .85])
    b.dim.append([tn, tn + 1.2, 0, .3])
    b.el(piorko(150), 1320, 620, tn + 0.2, a="sd", d=2.2, idle="sway", z=5, snd=False)
    tp = A(27, "Półtora roku")
    b.el(karta(f'<div class="big" style="font-size:120px;color:#fff">18</div>' + T("MIESIĘCY", 44, "#cfd6df", "font-weight:900"), 420, 300, border="#cfd6df"), 780, 680, tp - 0.2, a="fade", z=6, snd=False)
    tz = A(27, "zapomniany drobiazg")
    b.el(T("pokonał go zapomniany drobiazg", 44, "#cfd6df", "font-weight:800;font-style:italic"), 960, 920, tz - 0.4, a="fade", z=7, snd=False)
    bs.append(b)

    # ── 28 ──
    b = B(28, "Zwrot", "„sprzedałem go”", src="źródło: Snopes, BBC, Mental Floss")
    tz = A(28, "I teraz zwrot")
    b.el(stamp("ZWROT", 80, Y), 1250, 400, tz, a="stamp", rot=-5, z=9)
    b.shake(tz + 0.15, 6)
    tp = A(28, "Przez lata")
    b.el(postac(220, "rolnik", "sly"), 520, 680, tp, a="sl", z=6)
    to = A(28, "sprzedał go")
    b.el(dymek("SPRZEDAŁEM GO!", 46), 680, 450, to - 0.3, a="pop", z=8)
    b.el(namiot(220), 1220, 700, A(28, "objazdowego pokazu") - 0.2, a="pop", z=5)
    tpr = A(28, "Prawdę podobno")
    b.el(kartka("lata", "→", "później", 200, P), 1600, 600, tpr - 0.3, a="drop", rot=4, z=6)
    b.el(chyba("(podobno)", 34), 1600, 860, tpr + 0.2, rot=-5, z=9)
    bs.append(b)

    # ── 29 FESTIWAL ──
    b = B(29, "Mike nie zniknął", "festiwal we Fruita", src="źródło: Scientific American, Guinness World Records, Mental Floss")
    ta = A(29, "A Mike")
    b.el(girlanda(1600, 4), 960, 330, ta, a="wipe", z=3)
    tf = A(29, "festiwal")
    b.el(znak_miasta("FRUITA", "FESTIWAL MIKE'A", 380), 400, 560, tf - 0.2, a="drop", rot=-3, z=6)
    tb = A(29, "bieg na pięć")
    b.el(meta(380), 1000, 640, tb - 0.2, a="su", z=4)
    for i in range(3):
        b.el(biegacz(130, ["#4d8dff", P, GREEN][i], i), 1360 + 150 * i, 700 + (i % 2) * 30, tb + 0.4 + 0.2 * i, a="sl", idle="drive", z=6, snd=i == 0)
    tk = A(29, "mnóstwo kurczaków")
    b.el(kurczaki(6, 760, 11), 600, 880 - 20, tk - 0.1, a="wipe", z=7)
    b.el(chyba("z głowami (uff)", 36), 1400, 900 - 30, A(29, "Na szczęście"), rot=-4, z=9)
    bs.append(b)

    # ── 30 ──
    b = B(30, "Dziwna historia?", "nie wiem. ale bangla.", color=Y)
    tk = A(30, "Kogut, który")
    b.el(podium(480), 960, 860, tk, a="su", z=3)
    b.el(kogut(300, head=False, medal_=True), 960, 630, tk + 0.3, a="drop", idle="wig", z=6)
    tt = A(30, "trasę")
    b.el(gazety(240, "TRASA!", -8), 380, 540, tt - 0.1, a="pop", z=5)
    b.el(ypill("FANI", 38), 400, 760, A(30, "fanów"), rot=-3, z=8)
    b.el(ypill("REKORD", 38, P, "#fff"), 1520, 480, A(30, "rekord"), rot=3, z=8)
    b.el(ypill("ŚWIĘTO", 38, GREEN), 1520, 640, A(30, "własne święto"), rot=-2, z=8)
    tn = A(30, "Nie wiem")
    b.el(big("NIE WIEM. ALE BANGLA.", 72, "#fff"), 960, 340, tn - 0.1, a="stamp", rot=-2, z=9)
    b.el(chyba("(chyba)", 38), 1480, 820, A(30, "Ale bangla") + 0.3, rot=6, z=10)
    bs.append(b)

    # ── 31 OUTRO ──
    b = B(31, "Wyślij to komuś", "kto rano bez kawy nie myśli")
    tw = A(31, "Wyślij to")
    tn = A(31, "A w następnym")
    b.el(kubek(240), 560, 620, tw + 0.1, a="pop", idle="bob", z=6, out=tn, oa="left", od=0.3)
    b.el(ypill("WYŚLIJ TO KOMUŚ", 52), 1180, 480, tw, rot=-2, out=tn, oa="up", od=0.3)
    b.el(karta(T("KTO MÓWI, ŻE RANO<br>BEZ KAWY NIE MYŚLI", 42, "#fff", "font-weight:900;font-style:italic;text-align:center"), 640, 200), 1180, 700, A(31, "kto mówi"), rot=1, out=tn, oa="down", od=0.3)
    ts = A(31, "Spokojnie")
    b.el(kogut(200, head=False), 1640, 820, ts, a="sr", idle="wig", z=7, out=tn, oa="right", od=0.3)
    b.el(chyba("(chyba)", 32), 1640, 600, ts + 0.6, rot=6, z=9, out=tn)
    tz = A(31, "tańcząca plaga")
    b.el(ypill("NASTĘPNY ODCINEK", 44, P, "#fff"), 960, 340 + 30, tn + 0.15, rot=-2, z=9)
    b.el(bruk(1300), 960, 900, tz - 0.2, a="wipe", z=3)
    for i in range(4):
        b.el(tancerz(150, ["#7a5a9a", "#3f6b4a", "#8a4a2a", "#3a4a6b"][i], 1 if i % 2 else -1, i), 520 + 290 * i, 700 + (i % 2) * 20, tz + 0.2 * i, a="drop", idle="sway", z=5, snd=i == 0)
    b.el(kartka("Strasburg", "1518", "", 220, RED), 1620, 560, A(31, "Strasburg"), a="pop", rot=5, z=8)
    b.el(big("TAŃCZĄCA PLAGA", 84, Y), 960, 520, A(31, "Według kronik") - 0.2, a="stamp", rot=-3, z=9)
    b.el(chyba("(według kronik)", 32, "#3a4450"), 1500, 960 - 70, A(31, "Według kronik") + 0.4, rot=-4, z=10)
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


if __name__ == "__main__":
    for b in build():
        print(b.name, round(b.start, 2), round(b.end, 2), round(b.end - b.start, 2), len(b.items), len(b.events()))
