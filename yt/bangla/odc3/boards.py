"""33 plansze „Dziwne historie #3: Wielka Wojna z Emu” (Nie wiem, ale bangla).
Wszystkie rysunki własne (SVG/HTML). Major Meredith i minister Pearce to rysunkowe ikonki z podpisem, bez podobieństwa do zdjęć.
Ptaki pokazujemy z humorem, bez scen zabijania. Herb Australii tylko jako uproszczony rysunek (tarcza + kangur + emu), bez kopiowania wzoru."""
from engine import *

CH = {1: "<b>01</b>wojna z ptakami", 2: "<b>02</b>przeciwnik", 3: "<b>03</b>skąd ta wojna", 4: "<b>04</b>runda 1",
      5: "<b>05</b>runda 2", 6: "<b>06</b>zwrot", 7: "<b>07</b>koniec"}
SEC = {**{i: 1 for i in range(1, 5)}, **{i: 2 for i in range(5, 7)}, **{i: 3 for i in range(7, 12)}, **{i: 4 for i in range(12, 22)},
       **{i: 5 for i in range(22, 27)}, **{i: 6 for i in range(27, 32)}, **{i: 7 for i in range(32, 34)}}
OUTRO = 6.5
PAPER = "#f3ecd9"
WHEAT = "#e8b64a"
OLIVE, OLIVE_D = "#55652f", "#46552a"


def B(fid, head, sub="", **kw):
    kw.setdefault("chip", CH[SEC[fid]])
    return Board(fid, head, sub, **kw)


def T(txt, size=44, color="#fff", cls="txt", extra=""):
    return f'<div class="{cls}" style="font-size:{size}px;color:{color};{extra}">{txt}</div>'


def lab(txt, size=44, color="#fff", extra=""):
    return f'<div class="lab" style="font-size:{size}px;color:{color};{extra}">{txt}</div>'


def cnt(b, frm, to, t, du, fmt="#", x=960):
    b.sfx("ticks", t, x, du)
    return f'<span data-count="1" data-from="{frm}" data-to="{to}" data-t="__T{t}__" data-d="{du}" data-fmt="{fmt}">{fmt.replace("#", str(frm))}</span>'


def stamp(txt, size=86, col=RED):
    return f'<div class="stamp" style="font-size:{size}px;border-color:{col};color:{col}">{txt}</div>'


def paper(inner, w, h, rot=0, col=PAPER, pad=34):
    return (f'<div style="width:{w}px;height:{h}px;background:{col};color:#1b1b1b;border-radius:8px;box-shadow:0 12px 0 #000;padding:{pad}px;'
            f'box-sizing:border-box;font-family:Poppins;transform:rotate({rot}deg)">{inner}</div>')


def pill(txt, size=40, extra=""):
    return f'<div class="pill" style="font-size:{size}px;{extra}">{txt}</div>'


def ypill(txt, size=46, bg=Y, fg="#111"):
    return f'<div class="ypill" style="font-size:{size}px;background:{bg};color:{fg}">{txt}</div>'


def chyba(txt="(chyba)", size=44, bg=P):
    return f'<div class="chyba" style="font-size:{size}px;background:{bg}">{txt}</div>'


def big(txt, size=140, color="#fff"):
    return f'<div class="big" style="font-size:{size}px;color:{color}">{txt}</div>'


# ─────────── rysunki ───────────
def emu(size=300, helmet=False, run=False, mood="ok", cap=False, medal=False, bino=False, salute=False, peck=False, flip=False, body="#5b4a38"):
    """emu rysowane od zera: tułów z piór, długa szyja, mała niebieskawa głowa"""
    leg = "#9a8460"
    if run:
        legs = (f'<path d="M-30 70 L-120 170 L-160 160 M-120 170 L-150 190" stroke="{leg}" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                f'<path d="M30 70 L80 150 L60 232 M60 232 L30 240 M60 232 L92 238" stroke="{leg}" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    else:
        legs = (f'<path d="M-30 80 L-40 215 M-40 215 L-72 232 M-40 215 L-34 240 M-40 215 L-8 230" stroke="{leg}" stroke-width="15" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                f'<path d="M30 80 L40 215 M40 215 L8 232 M40 215 L46 240 M40 215 L72 230" stroke="{leg}" stroke-width="15" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    if peck:
        hx, hy = 168, 96
        neck = f'<path d="M60 -20 Q150 -10 {hx - 8} {hy - 22}" stroke="#7d8f9c" stroke-width="38" fill="none" stroke-linecap="round"/>'
        beak = f'<path d="M{hx + 14} {hy + 18} L{hx + 34} {hy + 56} L{hx - 6} {hy + 30} Z" fill="#2b2622"/>'
        ex, ey = hx + 8, hy - 6
    else:
        hx, hy = 88, -192
        neck = '<path d="M55 -30 Q72 -110 84 -170" stroke="#7d8f9c" stroke-width="40" fill="none" stroke-linecap="round"/>'
        beak = f'<path d="M{hx + 26} {hy - 10} L{hx + 72} {hy} L{hx + 26} {hy + 12} Z" fill="#2b2622"/>'
        ex, ey = hx + 10, hy - 8
    wing = ('<ellipse cx="40" cy="-70" rx="52" ry="22" fill="#6e5a44" transform="rotate(-62 40 -70)"/>' if salute
            else '<ellipse cx="-12" cy="2" rx="50" ry="26" fill="#6e5a44" transform="rotate(-14 -12 2)"/>')
    tail = '<path d="M-110 -6 Q-182 14 -164 96 Q-134 62 -98 44 Z" fill="#4a3b2c"/>'
    feathers = "".join(f'<path d="M{x} {y} q14 18 30 0" stroke="#43362a" stroke-width="5" fill="none" opacity=".75"/>'
                       for x, y in [(-80, -30), (-40, -52), (0, -58), (-96, 20), (-56, 34), (20, 40), (50, 0), (-20, 60)])
    eye = (f'<g class="eyes"><circle cx="{ex}" cy="{ey}" r="9" fill="#111"/><circle cx="{ex + 3}" cy="{ey - 3}" r="3" fill="#fff"/></g>')
    if mood == "smug":
        eye += f'<path d="M{ex - 12} {ey} A12 12 0 0 1 {ex + 12} {ey} Z" fill="#6c7f8d"/><path d="M{ex - 13} {ey} H{ex + 13}" stroke="#111" stroke-width="4" stroke-linecap="round"/>'
    hel = (f'<path d="M{hx - 40} {hy - 12} Q{hx} {hy - 74} {hx + 40} {hy - 12} Z" fill="{OLIVE}"/><rect x="{hx - 48}" y="{hy - 18}" width="96" height="13" rx="6" fill="{OLIVE_D}"/>'
           if helmet else "")
    cp = (f'<path d="M{hx - 50} {hy - 34} L{hx} {hy - 58} L{hx + 50} {hy - 34} L{hx} {hy - 12} Z" fill="#15161a"/><rect x="{hx - 22}" y="{hy - 34}" width="44" height="22" fill="#15161a"/>'
          f'<path d="M{hx + 40} {hy - 36} L{hx + 46} {hy + 6}" stroke="{Y}" stroke-width="5"/><circle cx="{hx + 46}" cy="{hy + 10}" r="7" fill="{Y}"/>' if cap else "")
    med = (f'<path d="M48 -78 L74 -6 M100 -86 L78 -6" stroke="{P}" stroke-width="12"/><circle cx="76" cy="10" r="24" fill="{Y}" stroke="#fff" stroke-width="5"/>'
           f'<path d="M76 -2 l4 9 10 1 -8 6 3 10 -9 -6 -9 6 3 -10 -8 -6 10 -1 Z" fill="#a87b00"/>' if medal else "")
    bn = (f'<g transform="translate({hx + 40},{hy - 2})"><rect x="-6" y="-16" width="30" height="16" rx="6" fill="#222"/><rect x="-6" y="2" width="30" height="16" rx="6" fill="#222"/>'
          f'<circle cx="26" cy="-8" r="7" fill="#8fd3ff"/><circle cx="26" cy="10" r="7" fill="#8fd3ff"/></g>' if bino else "")
    g = f'<g filter="url(#stk)">{legs}{tail}<ellipse cx="0" cy="8" rx="126" ry="88" fill="{body}"/>{neck}<circle cx="{hx}" cy="{hy}" r="34" fill="#6c7f8d"/>{beak}</g>{feathers}{wing}{eye}{hel}{cp}{med}{bn}'
    if flip: g = f'<g transform="scale(-1,1)">{g}</g>'
    return f'<svg width="{size}" height="{size * 1.35:.0f}" viewBox="-200 -290 400 540" style="overflow:visible;display:block">{g}</svg>'


def kangaroo(size=260, flip=False):
    g = f"""<g filter="url(#stk)"><path d="M-40 90 Q-170 140 -210 210" stroke="#a8683a" stroke-width="30" fill="none" stroke-linecap="round"/>
<ellipse cx="-10" cy="40" rx="78" ry="110" fill="#b8763f" transform="rotate(18 -10 40)"/>
<path d="M-30 130 L-90 210 L-10 214" stroke="#a8683a" stroke-width="30" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
<ellipse cx="40" cy="-110" rx="44" ry="38" fill="#b8763f"/><path d="M76 -114 L118 -100 L78 -90 Z" fill="#b8763f"/>
<ellipse cx="22" cy="-166" rx="12" ry="34" fill="#a8683a" transform="rotate(-12 22 -166)"/><ellipse cx="50" cy="-164" rx="12" ry="32" fill="#a8683a" transform="rotate(14 50 -164)"/>
<path d="M30 -20 L80 10 M20 10 L74 40" stroke="#a8683a" stroke-width="16" stroke-linecap="round"/></g>
<ellipse cx="10" cy="60" rx="38" ry="60" fill="#e0b88a" transform="rotate(18 10 60)"/>
<g class="eyes"><circle cx="52" cy="-118" r="8" fill="#111"/></g><circle cx="116" cy="-100" r="6" fill="#111"/>"""
    if flip: g = f'<g transform="scale(-1,1)">{g}</g>'
    return f'<svg width="{size}" height="{size * 1.4:.0f}" viewBox="-230 -210 380 440" style="overflow:visible;display:block">{g}</svg>'


def pig(size=240):
    return f"""<svg width="{size}" height="{size * 0.8:.0f}" viewBox="-170 -120 340 270" style="overflow:visible;display:block"><g filter="url(#stk)">
<path d="M-60 60 L-64 130 M-20 70 L-20 130 M40 70 L44 130 M80 60 L84 130" stroke="#f08fae" stroke-width="22" stroke-linecap="round"/>
<path d="M-130 0 q-30 -10 -20 -30 q14 -14 10 6" stroke="#f08fae" stroke-width="8" fill="none"/>
<ellipse cx="0" cy="10" rx="130" ry="84" fill="#f7a8c2"/><circle cx="110" cy="-20" r="62" fill="#f7a8c2"/>
<path d="M78 -76 L92 -120 L118 -82 Z M118 -78 L146 -112 L152 -66 Z" fill="#f08fae"/></g>
<ellipse cx="160" cy="-10" rx="26" ry="20" fill="#f08fae"/><circle cx="152" cy="-10" r="5" fill="#8a3a55"/><circle cx="168" cy="-10" r="5" fill="#8a3a55"/>
<g class="eyes"><circle cx="102" cy="-40" r="8" fill="#111"/><circle cx="132" cy="-46" r="8" fill="#111"/></g>
<path d="M112 22 Q130 34 148 22" stroke="#8a3a55" stroke-width="6" fill="none" stroke-linecap="round"/></svg>"""


def gun(w=420, smoke=False):
    """ogólny karabin maszynowy na dwójnogu (rysunek, nie wierna kopia)"""
    sm = ('<g opacity=".95"><circle cx="372" cy="40" r="34" fill="#cfd6df"/><circle cx="410" cy="16" r="28" fill="#e6e9ee"/><circle cx="420" cy="58" r="24" fill="#b9c0c9"/></g>' if smoke else "")
    return f"""<svg width="{w}" height="{w * 0.5:.0f}" viewBox="0 -40 440 220" style="overflow:visible;display:block"><g filter="url(#stk)">
<path d="M130 100 L90 176 M150 100 L190 176" stroke="#3a4450" stroke-width="12" stroke-linecap="round"/>
<path d="M10 84 L110 64 L110 112 L20 120 Z" fill="#7a4a22"/>
<rect x="100" y="56" width="200" height="54" rx="14" fill="#5c6470"/><rect x="290" y="70" width="70" height="24" rx="6" fill="#3a4450"/>
<ellipse cx="190" cy="44" rx="86" ry="18" fill="#3a4450"/></g>
<path d="M120 70 H290 M120 84 H290 M120 98 H290" stroke="#3a4450" stroke-width="4"/>{sm}</svg>"""


def truck(w=520, with_gun=True, flip=False):
    g = f"""<g filter="url(#stk)"><rect x="20" y="90" width="270" height="70" rx="8" fill="#7a5a34"/>
<path d="M290 160 L290 50 Q290 30 310 30 L380 30 Q400 30 410 60 L420 100 L470 108 Q490 112 490 132 L490 160 Z" fill="#6f8240"/>
<circle cx="100" cy="170" r="40" fill="#1c1f25"/><circle cx="410" cy="170" r="40" fill="#1c1f25"/></g>
<rect x="310" y="46" width="76" height="48" rx="8" fill="#cfe7ff"/><circle cx="100" cy="170" r="16" fill="#9aa0a8"/><circle cx="410" cy="170" r="16" fill="#9aa0a8"/>
<path d="M20 110 H290" stroke="#5a3f20" stroke-width="5"/>"""
    if with_gun:
        g += ('<g transform="translate(70,-4) scale(.5)"><path d="M130 100 L100 176 M150 100 L180 176" stroke="#3a4450" stroke-width="14"/>'
              '<rect x="100" y="56" width="200" height="54" rx="14" fill="#5c6470" stroke="#fff" stroke-width="8"/><rect x="290" y="70" width="70" height="24" rx="6" fill="#3a4450"/>'
              '<ellipse cx="190" cy="44" rx="86" ry="18" fill="#3a4450"/></g>'
              f'<circle cx="150" cy="40" r="26" fill="#e8c39e"/><path d="M122 36 Q150 -4 178 36 Z" fill="{OLIVE}"/>')
    if flip: g = f'<g transform="translate(510,0) scale(-1,1)">{g}</g>'
    return f'<svg width="{w}" height="{w * 0.43:.0f}" viewBox="0 -10 510 230" style="overflow:visible;display:block">{g}</svg>'


def camera(w=300):
    return f"""<svg width="{w}" height="{w * 1.25:.0f}" viewBox="-150 -170 300 380" style="overflow:visible;display:block"><g filter="url(#stk)">
<path d="M0 60 L-90 200 M0 60 L0 205 M0 60 L90 200" stroke="#7a4a22" stroke-width="14" stroke-linecap="round"/>
<circle cx="-46" cy="-104" r="52" fill="#2a2f37"/><circle cx="54" cy="-104" r="52" fill="#2a2f37"/>
<rect x="-100" y="-60" width="190" height="130" rx="14" fill="#3a3d46"/><rect x="88" y="-20" width="50" height="56" rx="8" fill="#5c6470"/></g>
<circle cx="-46" cy="-104" r="16" fill="#9aa0a8"/><circle cx="54" cy="-104" r="16" fill="#9aa0a8"/>
<circle cx="138" cy="8" r="16" fill="#8fd3ff" stroke="#fff" stroke-width="4"/>
<path d="M-100 10 L-136 10 L-136 40" stroke="#cfd6df" stroke-width="8" fill="none" stroke-linecap="round"/></svg>"""


def clapper(w=280, txt="UJĘCIE 1"):
    stripes = "".join(f'<path d="M{-130 + 52 * i} -70 L{-104 + 52 * i} -110" stroke="#fff" stroke-width="18"/>' for i in range(5))
    return f"""<svg width="{w}" height="{w * 0.8:.0f}" viewBox="-140 -120 280 230" style="overflow:visible;display:block"><g filter="url(#stk)">
<rect x="-130" y="-70" width="260" height="170" rx="8" fill="#1c1f25"/><rect x="-130" y="-112" width="260" height="40" rx="6" fill="#1c1f25" transform="rotate(-8 -130 -72)"/></g>
<g transform="rotate(-8 -130 -72)">{stripes}</g>
<text x="0" y="30" text-anchor="middle" font-family="Poppins" font-weight="900" font-style="italic" font-size="40" fill="#fff">{txt}</text></svg>"""


def soldier(size=150, cap="helmet", col="#4d5a33"):
    """sylwetka-ikonka: hełm, czapka oficerska, kapelusz farmera albo garnitur"""
    hat = ""
    if cap == "helmet":
        hat = f'<path d="M-40 -40 Q0 -96 40 -40 Z" fill="{OLIVE}"/><rect x="-48" y="-46" width="96" height="12" rx="6" fill="{OLIVE_D}"/>'
    elif cap == "officer":
        hat = f'<path d="M-36 -52 Q0 -86 40 -56 L36 -44 L-34 -44 Z" fill="#3d4a2a"/><rect x="-38" y="-48" width="76" height="12" rx="4" fill="#2a331d"/><path d="M-6 -40 L40 -36" stroke="#15161a" stroke-width="8"/><circle cx="0" cy="-62" r="6" fill="{Y}"/>'
    elif cap == "farmer":
        hat = '<ellipse cx="0" cy="-48" rx="60" ry="12" fill="#c49a5a"/><path d="M-32 -48 Q-30 -86 0 -86 Q30 -86 32 -48 Z" fill="#c49a5a"/><rect x="-32" y="-60" width="64" height="9" fill="#7a4a22"/>'
    tie = '<path d="M-6 8 L6 8 L4 50 L0 58 L-4 50 Z" fill="#ff3b3b"/>' if cap == "suit" else ""
    return f"""<svg width="{size}" height="{size * 1.25:.0f}" viewBox="-60 -90 120 170" style="overflow:visible;display:block"><g filter="url(#stk)">
<circle cx="0" cy="-30" r="30" fill="#e8c39e"/><path d="M-52 78 Q-52 6 0 6 Q52 6 52 78 Z" fill="{col}"/></g>{tie}{hat}
<g class="eyes"><circle cx="-10" cy="-26" r="4" fill="#111"/><circle cx="10" cy="-26" r="4" fill="#111"/></g></svg>"""


def crate(w=200, txt="10 000"):
    return f"""<svg width="{w}" height="{w * 0.66:.0f}" viewBox="0 0 200 132" style="overflow:visible;display:block"><g filter="url(#stk)">
<rect x="0" y="0" width="200" height="132" rx="10" fill="#6f8240"/></g><path d="M0 40 H200" stroke="#46552a" stroke-width="7"/>
<text x="100" y="100" text-anchor="middle" font-family="Poppins" font-weight="900" font-size="40" fill="#fff">{txt}</text></svg>"""


def wheat(h=180):
    grains = "".join(f'<ellipse cx="{(-9 if i % 2 else 9)}" cy="{-40 - 15 * (i // 2)}" rx="8" ry="14" fill="{WHEAT}" transform="rotate({(-30 if i % 2 else 30)} {(-9 if i % 2 else 9)} {-40 - 15 * (i // 2)})"/>' for i in range(8))
    return f'<svg width="{h * 0.4:.0f}" height="{h}" viewBox="-30 -110 60 165" style="overflow:visible;display:block"><path d="M0 55 V-40" stroke="#c99a30" stroke-width="6"/>{grains}<ellipse cx="0" cy="-106" rx="7" ry="13" fill="{WHEAT}"/></svg>'


def newspaper(w=420, h=300, year="", rot=0, face="😂"):
    lines = "".join(f'<div style="height:12px;background:#bdb39a;border-radius:6px;margin-top:14px;width:{(92, 76, 88, 60)[i % 4]}%"></div>' for i in range(4))
    yr = f'<div style="position:absolute;right:4px;top:10px;font-weight:800;font-size:26px;color:#6a6252">{year}</div>' if year else ""
    return paper(f'<div style="position:relative;height:100%"><div style="font-weight:900;font-style:italic;font-size:44px;letter-spacing:1px;border-bottom:5px double #222;padding-bottom:6px">GAZETA</div>{yr}'
                 f'<div style="display:flex;gap:18px;align-items:center;margin-top:12px"><div style="font-family:\'Noto Color Emoji\';font-size:{h * 0.3:.0f}px;line-height:1">{face}</div><div style="flex:1">{lines}</div></div></div>', w, h, rot=rot, pad=24)


def medal(w=150):
    return f"""<svg width="{w}" height="{w * 1.5:.0f}" viewBox="-60 -110 120 180" style="overflow:visible;display:block">
<path d="M-40 -110 L-6 0 M40 -110 L6 0" stroke="{P}" stroke-width="26"/><g filter="url(#stk)"><circle cx="0" cy="22" r="44" fill="{Y}"/></g>
<path d="M0 -4 l8 17 19 2 -14 13 4 19 -17 -9 -17 9 4 -19 -14 -13 19 -2 Z" fill="#a87b00"/></svg>"""


def crosshair(w=220, col=RED):
    return (f'<svg width="{w}" height="{w}" viewBox="-110 -110 220 220" style="overflow:visible;display:block"><circle r="80" fill="none" stroke="{col}" stroke-width="12"/>'
            f'<circle r="30" fill="none" stroke="{col}" stroke-width="8"/><path d="M0 -106 V-50 M0 50 V106 M-106 0 H-50 M50 0 H106" stroke="{col}" stroke-width="12" stroke-linecap="round"/></svg>')


def shield(w=300):
    """uproszczona tarcza z własnymi symbolami (nie kopia herbu)"""
    inner = (f'<path d="M-120 -40 H120 M0 -150 V150" stroke="#111317" stroke-width="10"/>'
             f'<circle cx="-60" cy="-96" r="22" fill="{Y}"/><path d="M60 -128 l12 24 26 4 -19 18 5 26 -24 -12 -24 12 5 -26 -19 -18 26 -4 Z" fill="{P}"/>'
             f'<path d="M-110 40 Q-80 14 -50 40 T10 40" stroke="#8fd3ff" stroke-width="10" fill="none"/><rect x="34" y="10" width="64" height="64" rx="10" fill="{WHEAT}"/>')
    return f"""<svg width="{w}" height="{w * 1.15:.0f}" viewBox="-150 -170 300 345" style="overflow:visible;display:block"><g filter="url(#stk)">
<path d="M-130 -150 H130 V20 Q130 130 0 170 Q-130 130 -130 20 Z" fill="#2a2f37"/></g>{inner}</svg>"""


def bulb(w=150):
    return f"""<svg width="{w}" height="{w * 1.3:.0f}" viewBox="-60 -70 120 156" style="overflow:visible;display:block"><g filter="url(#glow)">
<circle cx="0" cy="-12" r="50" fill="#FFD21F"/></g><rect x="-24" y="34" width="48" height="36" rx="6" fill="#cfd6df"/>
<path d="M-14 -10 L0 10 L14 -10" stroke="#a87b00" stroke-width="6" fill="none"/></svg>"""


def calendar(day, month, year="", w=300, col=RED):
    return (f'<div style="width:{w}px;background:#fff;border-radius:22px;box-shadow:0 10px 0 #000;overflow:hidden;text-align:center;color:#111;font-family:Poppins">'
            f'<div style="background:{col};color:#fff;font-weight:900;font-style:italic;font-size:{w * 0.15:.0f}px;padding:8px 0;text-transform:uppercase">{month}</div>'
            f'<div style="font-weight:900;font-size:{w * 0.42:.0f}px;line-height:1.05">{day}</div>'
            f'<div style="font-weight:800;font-size:{w * 0.12:.0f}px;color:#6a6252;padding-bottom:10px">{year}</div></div>')


def dot(color=Y, r=16):
    return f'<svg width="{2 * r + 12}" height="{2 * r + 12}"><circle cx="{r + 6}" cy="{r + 6}" r="{r}" fill="{color}" stroke="#111" stroke-width="6"/></svg>'


# ─────────── Australia (uproszczony kontur) ───────────
AUS = [(113.6, -22.0), (113.4, -24.5), (114.9, -29.5), (115.0, -33.5), (115.2, -34.3), (117.9, -35.1), (121.9, -33.9), (124.0, -33.0),
       (126.0, -32.3), (129.0, -31.6), (131.2, -31.5), (134.2, -32.6), (135.6, -34.8), (137.6, -33.1), (138.0, -35.0), (139.6, -36.5),
       (140.9, -38.0), (143.5, -38.8), (146.3, -39.1), (149.9, -37.5), (150.2, -35.7), (151.2, -33.9), (152.9, -31.4), (153.6, -28.2),
       (153.1, -25.0), (150.7, -22.5), (149.1, -20.7), (146.3, -18.9), (145.4, -16.4), (145.3, -14.9), (143.6, -14.0), (142.5, -10.7),
       (141.6, -12.9), (141.5, -15.9), (140.8, -17.4), (139.2, -17.3), (137.5, -16.0), (135.9, -15.0), (136.8, -12.2), (135.8, -11.9),
       (132.6, -11.5), (131.0, -12.2), (130.1, -13.0), (129.4, -14.9), (128.1, -15.0), (126.9, -13.8), (125.0, -15.0), (123.6, -16.5),
       (122.2, -17.9), (121.0, -19.6), (118.8, -20.3), (116.7, -20.6), (114.6, -21.8)]
WA = [p for p in AUS if p[0] <= 129.0]
CAMPION = (118.2, -31.1)


class AusMap:
    def __init__(self, cx, cy, s):
        self.s = s; self.w, self.h = (155 - 111) * s, (44.5 - 9.5) * s
        self.x0, self.y0 = cx - self.w / 2, cy - self.h / 2; self.cx, self.cy = cx, cy

    def loc(self, lon, lat):
        return (round(self.x0 + (lon - 111) * self.s), round(self.y0 + (-9.5 - lat) * self.s))

    def _d(self, pts):
        return "M" + " L".join(f"{(lo - 111) * self.s:.1f} {(-9.5 - la) * self.s:.1f}" for lo, la in pts) + " Z"

    def svg(self, wa=False, fill="#1c1f25"):
        sw = max(3, round(self.s / 2.2))
        tas = f'<path d="{self._d([(144.6, -40.7), (148.3, -40.9), (148.0, -43.2), (146.8, -43.6), (145.2, -42.2)])}" fill="{fill}" stroke="#cfd6df" stroke-width="{sw}" stroke-linejoin="round"/>'
        w = (f'<path d="{self._d(WA)}" fill="{Y}" opacity=".9" stroke="#cfd6df" stroke-width="{sw}" stroke-linejoin="round"/>' if wa else "")
        return (f'<svg width="{self.w:.0f}" height="{self.h:.0f}" style="overflow:visible;display:block">'
                f'<path d="{self._d(AUS)}" fill="{fill}" stroke="#cfd6df" stroke-width="{sw}" stroke-linejoin="round"/>{w}{tas}</svg>')


def build():
    bs = []

    # ── 01 HOOK ──
    b = B(1, "Rok 1932", "Australia idzie na wojnę")
    m = AusMap(700, 640, 15)
    b.el(m.svg(), m.cx, m.cy, 0.15, a="zoom", snd=False)
    b.el(f'<div class="big" style="font-size:110px;color:{P}">1932</div>', 640, 470, A(1, "1932"), a="stamp", rot=-6, z=7)
    tw = A(1, "wysłała wojsko")
    b.el(soldier(120), 640, 690, tw, a="drop", z=6)
    b.draw("M760 700 C980 640 1100 600 1290 640", tw + 0.2, 0.7, color=RED, w=14, x=1000)
    b.el('<svg width="70" height="70" viewBox="-35 -35 70 70"><path d="M-26 -26 L30 0 L-26 26 Z" fill="#ff3b3b"/></svg>', 1300, 642, tw + 0.85, a="pop", rot=6, z=6, snd=False)
    tp = A(1, "Z ptakami")
    b.el(emu(260, mood="smug"), 1560, 640, tp - 0.15, a="sr", idle="bob", z=7)
    b.el(stamp("Z PTAKAMI?!", 74), 1380, 860, tp + 0.15, a="stamp", rot=-7, z=9)
    b.shake(tp + 0.35, 12); b.punch.append([tp + 0.35, 0.03])
    bs.append(b)

    # ── 02 ──
    b = B(2, "Siły", "kto przeciw komu")
    b.el(card("", 700, 600, border=OLIVE), 520, 640, b.start + 0.15, a="sl", snd=False)
    b.el(lab("ARMIA", 46, "#cfd6df"), 520, 400, b.start + 0.25, a="fade", z=6, snd=False)
    b.el(soldier(120), 520, 520, A(2, "Żołnierze"), a="drop", z=6)
    tk = A(2, "Dwa karabiny")
    b.el(gun(300), 370, 690, tk, a="sl", z=6); b.el(gun(300), 670, 690, tk + 0.25, a="sl", z=6, snd=False)
    tn = A(2, "Dziesięć tysięcy")
    b.el(crate(170, "10 000"), 520, 850, tn, a="drop", z=7)
    b.el(f'<div class="big" style="font-size:150px;color:{Y}">VS</div>', 960, 640, b.start + 0.5, a="stamp", rot=-8, z=8)
    b.el(card("", 600, 600, border=P), 1430, 640, b.start + 0.2, a="sr", snd=False)
    b.el(lab("PRZECIWNIK", 46, "#cfd6df"), 1430, 400, b.start + 0.3, a="fade", z=6, snd=False)
    b.el(f'<div class="big" style="font-size:200px;color:{G}">?</div>', 1430, 650, b.start + 0.6, out=A(2, "emu.") - 0.15, oa="pop", z=6)
    te = A(2, "emu.")
    b.el(emu(250, mood="smug"), 1430, 660, te - 0.1, a="pop", idle="bob", z=7)
    b.shake(te + 0.1, 8)
    bs.append(b)

    # ── 03 ──
    b = B(3, "Wynik?", "spoiler")
    tw = A(3, "Ptaki wygrały")
    b.el(f'<div class="big" style="font-size:220px;color:{G}">?</div>', 960, 560, b.start + 0.2, out=tw - 0.1, oa="pop", idle="wig")
    sb = (f'<div style="display:flex;align-items:center;gap:40px;background:#0a0b0d;border:8px solid #fff;border-radius:26px;box-shadow:0 12px 0 #000;padding:26px 56px">'
          f'<div style="text-align:center">{lab("ARMIA", 40, G)}<div class="big" style="font-size:170px;color:#fff">0</div></div>'
          f'<div class="big" style="font-size:150px;color:{G}">:</div>'
          f'<div style="text-align:center">{lab("EMU", 40, Y)}<div class="big" style="font-size:170px;color:{Y}">1</div></div></div>')
    b.el(sb, 900, 540, tw - 0.05, a="drop", z=6)
    b.shake(tw + 0.3, 12); b.flash.append(tw + 0.3); b.sfx("ding", tw + 0.35, 960)
    for i, (ph, txt, x) in enumerate([("Bez broni", "BEZ BRONI", 470), ("bez planu", "BEZ PLANU", 960), ("bez latania", "BEZ LATANIA", 1450)]):
        b.el(pill(txt, 40), x, 850, A(3, ph), a="su", rot=(-3, 2, -2)[i], z=6)
    b.el(soldier(150), 380, 560, b.start + 0.3, a="su", z=6, out=tw - 0.1, oa="down", od=0.3)
    b.el(emu(190, mood="smug"), 1540, 540, b.start + 0.5, a="pop", idle="bob", z=7)
    b.el(emo("🏆", 90), 1690, 420, tw + 0.5, idle="wig", z=8)
    b.el(chyba(size=36), 1660, 700, A(3, "bez latania") + 0.3, rot=-8, z=9)
    bs.append(b)

    # ── 04 ──
    b = B(4, "Wielka Wojna z Emu", "tak się to dziś nazywa")
    b.el(emu(330, helmet=True), 1000, 640, b.start + 0.25, a="drop", idle="bob", z=6)
    ta = A(4, "armia przegrała")
    b.el(emo("🪖", 110), 440, 470, ta, a="drop", rot=-14, z=6)
    b.el(stamp("PRZEGRAŁA", 70), 470, 650, A(4, "przegrała") + 0.15, a="stamp", rot=-8, z=8)
    b.shake(A(4, "przegrała") + 0.35, 9)
    tl = A(4, "nie umieją latać")
    b.el(card(lab("ZASIĘG LOTU", 32, G) + f'<div class="big" style="font-size:120px;color:{Y};text-transform:none">0 m</div>', 420, 260, border=Y), 1500, 520, tl - 0.2, a="sr", rot=3, z=7)
    b.el(emo("🪶", 80), 1500, 760, tl + 0.2, idle="float", z=7)
    b.el(chyba("(serio)", 38, "#3a4450"), 1530, 860, tl + 0.45, rot=-5, z=8)
    bs.append(b)

    # ── 05 PRZECIWNIK ──
    b = B(5, "Przeciwnik", "karta zawodnika", src="źródło: Britannica, NSW National Parks")
    b.el(card("", 470, 640, border=Y), 400, 640, b.start + 0.15, a="sl", snd=False)
    tk = A(5, "kim jest")
    b.el(lab("EMU", 54, Y), 400, 370, tk, a="fade", z=6)
    b.el(emu(230), 400, 630, tk + 0.1, a="pop", idle="bob", z=6)
    b.el(T("nie lata · biega · je", 26, G, extra="font-weight:700"), 400, 910, tk + 0.4, a="fade", z=6, snd=False)
    td = A(5, "drugi największy")
    pod = (f'<div style="display:flex;align-items:flex-end;gap:0">'
           f'<div style="width:190px;height:200px;background:#2a2f37;border:6px solid #fff;border-right:0;display:flex;align-items:center;justify-content:center"><span class="big" style="font-size:110px;color:{Y}">2</span></div>'
           f'<div style="width:190px;height:290px;background:#2a2f37;border:6px solid #fff;display:flex;align-items:center;justify-content:center"><span class="big" style="font-size:130px">1</span></div></div>')
    b.el(pod, 960, 800, td, a="su", z=5)
    b.el(emu(120), 860, 610, td + 0.3, a="drop", z=6)
    b.el(pill("STRUŚ", 32), 1055, 560, A(5, "po strusiu"), a="drop", z=6)
    b.el(T("największy ptak świata", 26, G, extra="font-weight:700"), 1055, 480, A(5, "po strusiu") + 0.3, a="fade", z=6, snd=False)
    t2 = A(5, "dwa metry")
    rul = ('<svg width="60" height="440" viewBox="0 0 60 440"><rect x="10" y="0" width="40" height="440" rx="8" fill="#FFD21F"/>'
           + "".join(f'<path d="M10 {i * 44} H{34 if i % 2 else 44}" stroke="#111" stroke-width="5"/>' for i in range(11)) + '</svg>')
    b.el(rul, 1400, 700, t2 - 0.1, a="growy", og="50% 100%", z=5)
    b.el(emu(250), 1580, 690, t2 + 0.1, a="su", z=6, snd=False)
    b.el(f'<div class="big" style="font-size:90px;color:{Y};text-transform:none">~1,9 m</div>', 1560, 360, t2 + 0.2, a="stamp", rot=-5, z=8)
    b.shake(t2 + 0.4, 6)
    bs.append(b)

    # ── 06 ──
    b = B(6, "Latać? Nie.", "biegać? jak najbardziej", src="źródło: Britannica, NSW National Parks")
    b.el(pill("LOT", 44), 380, 420, A(6, "Latać"), a="pop", z=6)
    b.el(f'<svg width="110" height="110" viewBox="0 0 100 100"><circle cx="50" cy="50" r="46" fill="{RED}" stroke="#fff" stroke-width="7"/><path d="M32 32 L68 68 M68 32 L32 68" stroke="#fff" stroke-width="12" stroke-linecap="round"/></svg>',
         530, 420, A(6, "nie umie"), a="stamp", z=7, snd="buzz")
    tb = A(6, "Ale biega")
    b.el(emu(280, run=True), 780, 680, tb, a="sl", idle="drive", z=6)
    for i, y in enumerate([600, 680, 760]):
        b.draw(f"M{540 - 40 * i} {y} H{320 - 40 * i}", tb + 0.2 + 0.08 * i, 0.3, color="#cfd6df", w=10, x=420, snd=False if i else "marker")
    t5 = A(6, "pięćdziesiąt")
    gauge = (f'<svg width="420" height="250" viewBox="-210 -210 420 250" style="overflow:visible;display:block"><path d="M-180 0 A180 180 0 0 1 180 0" stroke="#2a2f37" stroke-width="34" fill="none"/>'
             f'<path d="M-180 0 A180 180 0 0 1 150 -100" stroke="{Y}" stroke-width="34" fill="none"/></svg>')
    b.el(gauge, 1450, 600, t5 - 0.3, a="pop", z=5)
    b.el(f'<div class="big" style="font-size:130px">{cnt(b, 0, 50, t5, 0.8, "#")}</div>', 1450, 640, t5, a="pop", z=6, snd=False)
    b.el(lab("KM/H", 44, Y), 1450, 770, t5 + 0.2, a="fade", z=6, snd=False)
    bs.append(b)

    # ── 07 SKĄD TA WOJNA ──
    b = B(7, "Po I wojnie światowej", "ziemia dla byłych żołnierzy", src="źródło: Wikipedia, History Hit")
    m = AusMap(560, 620, 13)
    b.el(m.svg(), m.cx, m.cy, b.start + 0.15, a="fade", snd=False, z=2)
    tz = A(7, "Australii Zachodniej")
    b.el(m.svg(wa=True), m.cx, m.cy, tz, a="fade", z=3)
    b.el(ypill("AUSTRALIA ZACHODNIA", 34), 520, 900, tz + 0.1, rot=-2, z=7)
    b.el(soldier(110), 400, 590, A(7, "byłym żołnierzom"), a="drop", z=6)
    ts = A(7, "Często słabą")
    b.el(pill("SŁABA ZIEMIA", 38), 1300, 380, ts, a="sr", rot=-2, z=6)
    b.el(pill("DALEKO OD WSZYSTKIEGO", 38), 1350, 490, A(7, "daleko od"), a="sr", rot=2, z=6)
    tw = A(7, "siać pszenicę")
    fence = '<svg width="620" height="140" viewBox="0 0 620 140"><path d="M0 50 H620 M0 100 H620" stroke="#a8743a" stroke-width="10"/>' + "".join(f'<rect x="{20 + 120 * i}" y="20" width="18" height="120" fill="#7a4a22"/>' for i in range(6)) + '</svg>'
    b.el(fence, 1350, 760, tw - 0.2, a="wipe", z=5)
    for i in range(6):
        b.el(wheat(150), 1110 + 95 * i, 700, tw + 0.08 * i, a="growy", og="50% 100%", z=6, snd=i == 0)
    b.el(emo("🪖", 80), 1640, 660, tw + 0.6, rot=12, idle="sway", z=7)
    b.el(ypill("NOWE ŻYCIE?", 44), 1200, 880, A(7, "nowe życie"), rot=-3, z=8)
    bs.append(b)

    # ── 08 ──
    b = B(8, "Wielki Kryzys", "pszenica tanieje", src="źródło: Wikipedia, History Hit")
    b.draw("M240 380 V860 H1060", b.start + 0.2, 0.6, color="#cfd6df", w=8, x=600)
    b.el(lab("CENA PSZENICY", 32, G), 470, 340, b.start + 0.4, a="fade", z=6, snd=False)
    tc = A(8, "lecą w dół")
    b.draw("M260 440 L420 480 L520 450 L640 600 L760 640 L860 760 L1020 820", tc - 0.2, 1.0, color=RED, w=14, x=640)
    b.el('<svg width="80" height="80" viewBox="-40 -40 80 80"><path d="M-30 -20 L30 0 L-30 20 Z" fill="#ff3b3b" transform="rotate(30)"/></svg>', 1030, 830, tc + 0.8, a="pop", z=6, snd=False)
    b.shake(tc + 0.8, 6)
    to = A(8, "obiecuje dopłaty")
    env = (f'<svg width="380" height="250" viewBox="0 0 200 132" style="overflow:visible;display:block"><g filter="url(#stk)"><rect x="0" y="0" width="200" height="132" rx="10" fill="{PAPER}"/></g>'
           '<path d="M4 6 L100 78 L196 6" stroke="#b9ad8f" stroke-width="6" fill="none"/><text x="100" y="118" text-anchor="middle" font-family="Poppins" font-weight="900" font-size="24" fill="#111">DOPŁATY</text></svg>')
    b.el(env, 1450, 500, to, a="drop", rot=4, idle="float", z=6)
    b.el(pill("OBIECANE", 36), 1450, 330, to + 0.3, a="pop", rot=-3, z=7)
    tn = A(8, "nie wypłaca")
    b.el(T("WYPŁACONO:", 30, G, extra="font-weight:800"), 1450, 708, tn, a="fade", z=9, snd=False)
    b.el(stamp("0", 110), 1450, 800, tn + 0.1, a="stamp", rot=-8, z=9)
    b.shake(tn + 0.2, 10)
    bs.append(b)

    # ── 09 ──
    b = B(9, "I wtedy przychodzą one", "", src="źródło: Britannica, Wikipedia")
    b.draw("M120 760 Q960 720 1800 760", b.start + 0.1, 0.6, color="#cfd6df", w=7, x=960)
    tp = A(9, "przychodzą one")
    pos = [(200, 700), (330, 685), (470, 710), (600, 678), (740, 700), (880, 682), (1010, 706), (1150, 680), (1290, 700), (1420, 684), (1560, 708), (1700, 690)]
    for i, (x, y) in enumerate(pos):
        b.el(emu(120, flip=i % 3 == 0), x, y, tp + 0.07 * i, a="su", idle="bob", z=4 + i % 3, snd=i % 4 == 0)
    t2 = A(9, "dwudziestu tysięcy")
    b.el(card(lab("OK.", 30, G) + f'<div class="big" style="font-size:140px;color:{Y}">{cnt(b, 0, 20, t2, 0.9, "# 000")}</div>' + lab("EMU", 40), 520, 300, border=Y),
         540, 430, t2, a="drop", rot=-2, z=8)
    m = AusMap(1450, 430, 6)
    tc = A(9, "Campion")
    b.el(card("", 380, 280), 1450, 430, tc - 0.2, a="sr", z=7, snd=False)
    b.el(m.svg(wa=True), 1450, 430, tc - 0.15, a="fade", z=8, snd=False)
    cx, cy = m.loc(*CAMPION)
    b.el(dot(P, 12), cx, cy, tc, a="drop", z=9)
    b.el(pill("CAMPION", 30), 1450, 600, tc + 0.1, a="pop", z=9, snd=False)
    b.el(ypill("PAS PSZENICY", 38), 1000, 920, A(9, "pszenicznym pasie"), rot=-2, z=9)
    bs.append(b)

    # ── 10 ──
    b = B(10, "Bufet otwarty", "dla emu")
    tl = A(10, "po sezonie lęgowym")
    b.el(emo("🥚", 110), 380, 470, tl, a="pop", idle="wig", z=6)
    tr = A(10, "ruszają w drogę")
    b.el(emu(170, run=True), 720, 430, tr, a="sl", idle="drive", z=6)
    b.el(pill("W DROGĘ →", 34), 1000, 380, tr + 0.3, a="pop", z=7, snd=False)
    tb = A(10, "Bufet otwarty")
    items = [("wykarczowany busz", "🪵", "BEZ BUSZU"), ("woda dla bydła", "💧", "WODA"), ("całe pola pszenicy", "🌾", "PSZENICA")]
    for i, (ph, e, l) in enumerate(items):
        b.el(card(emo(e, 100, flat=True) + lab(l, 34), 330, 250), 520 + 440 * i, 790, A(10, ph), a="su", rot=(-2, 1, 2)[i], z=6, out=tb - 0.1, oa="down", od=0.3)
    sign = (f'<div style="background:{Y};color:#111;border:8px solid #fff;border-radius:22px;box-shadow:0 14px 0 #000;padding:16px 70px;'
            f'font-weight:900;font-style:italic;font-size:150px;line-height:1;white-space:nowrap">BUFET</div>')
    b.el(sign, 860, 700, tb, a="drop", rot=-3, z=8)
    b.el(stamp("OTWARTE", 70, GREEN), 960, 870, tb + 0.4, a="stamp", rot=-8, z=9)
    b.shake(tb + 0.6, 10); b.punch.append([tb + 0.6, 0.025])
    tu = A(10, "Dla uczciwości")
    b.el(chyba("dla uczciwości", 38, "#3a4450"), 1520, 340, tu, rot=4, z=9)
    scale = ('<svg width="380" height="220" viewBox="-190 -40 380 220" style="overflow:visible;display:block"><path d="M0 -30 V160 M-90 160 H90" stroke="#cfd6df" stroke-width="12" stroke-linecap="round"/>'
             '<path d="M-150 10 L150 -10" stroke="#cfd6df" stroke-width="10" stroke-linecap="round"/><path d="M-200 40 Q-150 90 -100 40 Z M100 20 Q150 70 200 20 Z" fill="#9aa0a8"/></svg>')
    b.el(scale, 1520, 640, tu + 0.2, a="pop", z=8, snd=False)
    b.el(pill("SEZON", 28), 1370, 560, tu + 0.4, a="drop", z=9, snd=False)
    b.el(pill("SUSZA", 28, f"color:{Y}"), 1670, 540, A(10, "susza"), a="drop", z=9)
    bs.append(b)

    # ── 11 ──
    b = B(11, "Prośba o pomoc", "i zaskakująca odpowiedź", src="źródło: Britannica, Scientific American")
    tf = A(11, "Farmerzy")
    for i, x in enumerate([250, 410]):
        b.el(soldier(140, cap="farmer", col="#4d6a8a"), x, 640, tf + 0.15 * i, a="su", z=6, snd=i == 0)
    b.el(pill("POMOCY!", 40, f"border-color:{Y};color:{Y}"), 330, 430, A(11, "proszą o pomoc"), a="pop", rot=-4, z=7)
    b.el(T("wielu to dawni żołnierze", 26, G, extra="font-weight:700"), 330, 830, A(11, "dawni żołnierze"), a="fade", z=6, snd=False)
    td = A(11, "od dziesięciu lat")
    doc = paper(f'<div style="font-weight:900;font-size:34px;letter-spacing:2px;border-bottom:4px solid #222;padding-bottom:8px">STATUS: EMU</div>'
                f'<div style="display:flex;justify-content:space-between;margin-top:22px;font-weight:800;font-size:32px"><span>OD ROKU</span><span>1922</span></div>'
                f'<div style="margin-top:18px;font-weight:700;font-size:28px;color:#6a6252;text-decoration:line-through">gatunek chroniony</div>', 440, 300, rot=-2)
    b.el(doc, 860, 520, td, a="su", z=5)
    tsz = A(11, "szkodniki")
    b.el(stamp("SZKODNIK", 64), 880, 740, tsz, a="stamp", rot=-8, z=8)
    b.shake(tsz + 0.2, 7)
    tm = A(11, "Minister obrony")
    b.el(soldier(150, cap="suit", col="#2b2f3a"), 1460, 540, tm, a="drop", z=6)
    b.el('<div style="width:380px;height:110px;background:#7a4a22;border:6px solid #fff;border-radius:12px;box-shadow:0 8px 0 #000"></div>', 1460, 690, tm + 0.05, a="su", z=7, snd=False)
    b.el(pill("MINISTER OBRONY", 30), 1460, 820, tm + 0.25, a="pop", z=8, snd=False)
    b.el(T("rysunek, nie portret", 24, G, extra="font-weight:600"), 1460, 360, tm + 0.6, a="fade", z=6, snd=False)
    tz = A(11, "się zgadza")
    b.el(stamp("ZATWIERDZONO", 48, GREEN), 1460, 690, tz, a="stamp", rot=-6, z=9)
    tw = A(11, "pójdzie wojsko")
    b.el(ypill("NA PTAKI: WOJSKO", 54), 960, 900, tw, rot=-2, z=10)
    b.shake(tw + 0.3, 12); b.flash.append(tw + 0.3)
    bs.append(b)

    # ── 12 RUNDA 1 ──
    b = B(12, "Major Meredith", "i jego oddział", src="źródło: Britannica, Wikipedia")
    b.el(card("", 440, 560, border=Y), 380, 640, b.start + 0.15, a="sl", snd=False)
    b.el(soldier(230, cap="officer"), 380, 610, A(12, "major Meredith"), a="drop", z=6)
    b.el(lab("MAJOR · ARTYLERIA", 30, Y), 380, 860, A(12, "z artylerii"), a="fade", z=6)
    b.el(T("rysunek, nie portret", 22, G, extra="font-weight:600"), 380, 400, A(12, "major Meredith") + 0.5, a="fade", z=6, snd=False)
    ts = A(12, "dwóch żołnierzy")
    for i, x in enumerate([750, 900]):
        b.el(soldier(130), x, 650, ts + 0.15 * i, a="su", z=6, snd=i == 0)
    b.el(pill("+2 ŻOŁNIERZY", 30), 825, 450, ts + 0.3, a="pop", z=7, snd=False)
    tk = A(12, "karabiny maszynowe")
    b.el(gun(380), 1430, 450, tk, a="sr", z=6); b.el(gun(380), 1460, 630, tk + 0.25, a="sr", z=6, snd=False)
    b.el(pill("×2", 40, f"color:{Y}"), 1720, 360, tk + 0.4, a="pop", z=7, snd=False)
    tn = A(12, "dziesięć tysięcy naboi")
    for i in range(3):
        b.el(crate(170, "" if i != 1 else "10 000"), 1280 + 170 * i, 860 - (30 if i == 1 else 0), tn + 0.12 * i, a="drop", rot=(-3, 2, -2)[i], z=(6, 8, 6)[i], snd=i == 0)
    bs.append(b)

    # ── 13 ──
    b = B(13, "I operator kamery", "bo to miał być pokaz siły")
    b.el(camera(300), 640, 640, b.start + 0.2, a="drop", idle="breathe", z=6)
    b.el(emo("🎞️", 90), 880, 430, A(13, "operatora kamery") + 0.1, idle="spin", z=7)
    tp = A(13, "pokaz siły")
    b.el(clapper(300), 1300, 520, tp - 0.35, a="pop", rot=-4, z=7, snd="snap")
    b.el(ypill("POKAZ SIŁY", 60), 1300, 800, tp, rot=-3, z=8)
    b.el(chyba(size=36), 1600, 680, tp + 0.4, rot=-8, z=9)
    bs.append(b)

    # ── 14 ──
    b = B(14, "2 listopada 1932", "pierwsze starcie", src="źródło: Wikipedia, Scientific American")
    b.el(calendar("2", "listopad", "1932", 240), 290, 500, b.start + 0.2, a="drop", rot=-4, z=6)
    tw = A(14, "widzą około")
    b.el(emo("👀", 90), 960, 380, tw, a="pop", idle="wig", z=6)
    flock = [(1380, 600), (1480, 650), (1580, 600), (1680, 660), (1430, 750), (1540, 760), (1650, 780), (1760, 720)]
    for i, (x, y) in enumerate(flock):
        b.el(emu(100, flip=True), x, y, tw + 0.06 * i, a="pop", idle="bob", z=5, snd=i == 0)
    b.el(pill("~50", 44, f"color:{Y}"), 1570, 430, A(14, "pięćdziesięciu"), a="pop", z=7)
    b.el(gun(300), 560, 780, b.start + 0.5, a="sl", z=6)
    tst = A(14, "Strzelają")
    b.draw("M720 760 L1150 720", tst, 0.5, color="#fff", w=8, dash="20 16", x=900, snd=False)
    b.el(emo("💨", 80), 1180, 710, tst + 0.5, a="pop", z=7)
    tz = A(14, "Za daleko")
    b.el(stamp("ZA DALEKO", 82), 960, 560, tz, a="stamp", rot=-6, z=9)
    b.shake(tz + 0.2, 10)
    bs.append(b)

    # ── 15 ──
    b = B(15, "Taktyka emu", "rozbiec się, naraz")
    tr = A(15, "Rozbiegają się")
    dirs = [(-1, 0, "left"), (1, 0, "right"), (0, -1, "up"), (0, 1, "down"), (-1, -1, "left"), (1, 1, "right"), (1, -1, "right"), (-1, 1, "left")]
    cl = [(880, 620), (1040, 610), (960, 500), (960, 740), (840, 520), (1080, 720), (1080, 520), (840, 720)]
    for i, ((x, y), (_, _, oa)) in enumerate(zip(cl, dirs)):
        b.el(emu(100, flip=oa == "left"), x, y, b.start + 0.2 + 0.05 * i, a="pop", idle="bob", z=5, out=tr + 0.05 * i, oa=oa, od=0.45, snd=i == 0)
    for i, (dx, dy, _) in enumerate(dirs):
        L = 330 if dx and dy else 400
        k = (dx * dx + dy * dy) ** 0.5
        x2, y2 = 960 + dx / k * L, 620 + dy / k * L * 0.75
        b.draw(f"M{960 + dx / k * 90:.0f} {620 + dy / k * 70:.0f} L{x2:.0f} {y2:.0f}", tr + 0.1, 0.4, color=(Y, P)[i % 2], w=12, x=x2, snd="marker" if i == 0 else False)
    tn = A(15, "Naraz")
    b.el(stamp("NARAZ!", 90), 960, 620, tn, a="stamp", rot=-6, z=9)
    b.shake(tn + 0.2, 10)
    tc = A(15, "Nie ma w co")
    b.el(crosshair(200), 360, 500, tc, a="pop", idle="spin", z=8)
    b.el(pill("CEL: ???", 36), 360, 680, tc + 0.3, a="pop", z=8, snd=False)
    tt = A(15, "rozpisał taktykę")
    b.el(paper("", 400, 300, rot=3, col="#2d5a3d"), 1560, 560, tt - 0.2, a="sr", z=7)
    b.draw("M1440 500 l30 30 m0 -30 l-30 30 M1620 640 l30 30 m0 -30 l-30 30", tt, 0.4, color="#fff", w=7, x=1500, z=8, snd=False)
    b.draw("M1470 540 Q1540 640 1620 560 M1560 470 a26 26 0 1 0 1 0", tt + 0.2, 0.6, color=Y, w=7, x=1500, z=8, snd=False)
    b.el(chyba(size=34), 1620, 770, tt + 0.5, rot=-6, z=9)
    bs.append(b)

    # ── 16 ──
    b = B(16, "Zasadzka przy tamie", "4 listopada", src="źródło: Wikipedia, History Hit")
    dam = ('<svg width="420" height="340" viewBox="0 0 420 340" style="overflow:visible;display:block"><path d="M0 120 H260 V340 H0 Z" fill="#2e6d9e"/>'
           '<path d="M0 140 Q60 128 120 140 T240 140" stroke="#8fd3ff" stroke-width="6" fill="none"/><g filter="url(#stk)"><path d="M250 60 L320 60 L400 340 L250 340 Z" fill="#8a7d68"/></g></svg>')
    b.el(dam, 300, 700, b.start + 0.2, a="sl", z=4)
    b.el(pill("TAMA", 32), 300, 480, b.start + 0.5, a="pop", z=6, snd=False)
    tz = A(16, "zasadzka")
    for i, x in enumerate([620, 760]):
        b.el('<div style="width:170px;height:110px;border-radius:60px 60px 20px 20px;background:#3f7a3a;border:6px solid #fff;box-shadow:0 8px 0 #000"></div>', x, 830, tz + 0.1 * i, a="su", z=6, snd=i == 0)
        b.el(emo("🪖", 60), x, 768, tz + 0.25 + 0.1 * i, a="pop", z=7, idle="wig", snd=False)
    tt = A(16, "ponad tysiąc")
    for i in range(14):
        x = 1100 + (i % 7) * 110 + (40 if i // 7 else 0); y = 640 + (i // 7) * 130
        b.el(emu(95, flip=True), x, y, tt + 0.05 * i, a="sr", idle="bob", z=5 + i // 7, snd=i % 5 == 0)
    b.el(card(f'<div class="big" style="font-size:110px;color:{Y}">{cnt(b, 0, 1000, tt + 0.2, 0.9, "#+")}</div>', 420, 170, border=Y), 1450, 400, tt + 0.1, a="drop", rot=2, z=8)
    tc = A(16, "Idealny cel")
    b.el(crosshair(240), 1440, 700, tc, a="zoom", z=9, idle="pulse")
    to = A(16, "otwierają ogień")
    b.flash.append(to + 0.3); b.shake(to + 0.3, 12)
    b.el(pill("OGNIA!", 40, f"border-color:{RED};color:{RED}"), 700, 620, to + 0.1, a="pop", rot=-5, z=8)
    bs.append(b)

    # ── 17 ──
    b = B(17, "Zacięty", "", src="źródło: Wikipedia, Scientific American")
    b.el(gun(520), 600, 650, b.start + 0.15, a="sl", z=6, out=A(17, "zacina") + 0.1, oa="fade", od=0.1)
    t12 = A(17, "dwunastu ptakach")
    b.el(card(lab("PO OK.", 28, G) + f'<div class="big" style="font-size:100px">{cnt(b, 0, 12, t12, 0.6, "#")}</div>' + lab("PTAKACH", 28, G), 260, 260), 300, 420, t12, a="drop", rot=-3, z=7)
    tz = A(17, "zacina")
    b.el(gun(520, smoke=True), 600, 650, tz - 0.05, a="fade", d=0.15, z=7, snd=False)
    b.el(stamp("ZACIĘTY", 90), 640, 880, tz, a="stamp", rot=-8, z=9)
    b.shake(tz + 0.2, 12); b.sfx("buzz", tz + 0.1, 600)
    tr = A(17, "Reszta spokojnie")
    for i, (x, y) in enumerate([(1260, 640), (1420, 700), (1580, 640)]):
        b.el(emu(150), x, y, b.start + 0.4 + 0.1 * i, a="pop", idle="bob", z=5, out=tr + 0.2 + 0.15 * i, oa="right", od=0.6, snd=i == 0)
    b.el(emu(170, flip=True, mood="smug"), 1600, 650, tr + 0.8, a="pop", idle="bob", z=6)
    b.el(chyba("pa, pa!", 40), 1560, 400, tr + 1.1, rot=6, z=9)
    bs.append(b)

    # ── 18 ──
    b = B(18, "Nowy pomysł", "karabin na ciężarówkę")
    b.el(soldier(170, cap="officer"), 300, 700, b.start + 0.2, a="su", z=6)
    b.el(bulb(140), 300, 430, A(18, "nowy pomysł"), a="pop", idle="pulse", z=7, snd="ding")
    tk = A(18, "Karabin na ciężarówkę")
    b.el(truck(620), 1050, 680, tk, a="sl", idle="drive", z=6)
    for i, y in enumerate([620, 700, 780]):
        b.draw(f"M{700 - 30 * i} {y} H{520 - 30 * i}", tk + 0.3 + 0.07 * i, 0.25, color="#cfd6df", w=10, x=600, snd=False)
    tp = A(18, "Pościg")
    b.el(stamp("POŚCIG!", 100, Y), 1100, 420, tp, a="stamp", rot=-6, z=9)
    b.shake(tp + 0.2, 10); b.punch.append([tp + 0.2, 0.03])
    tq = A(18, "Co może pójść")
    b.el(pill("CO MOŻE PÓJŚĆ NIE TAK?", 36), 1100, 860, tq, a="su", rot=-2, z=9)
    b.el(chyba("(wszystko)", 36), 1560, 760, tq + 0.9, rot=8, z=10)
    bs.append(b)

    # ── 19 ──
    b = B(19, "Wyboje", "pościg w praktyce", src="źródło: Wikipedia, History Hit")
    b.draw("M80 880 Q180 820 280 880 T480 880 T680 880 T880 880 T1080 880 T1280 880 T1480 880 T1680 880 T1880 880", b.start + 0.1, 0.8, color="#a8743a", w=14, x=960, snd=False)
    twb = A(19, "po wybojach"); ttr = A(19, "trzęsie tak")
    b.el(truck(500), 520, 740, b.start + 0.25, a="sl", idle="jit", z=6, sk=[(twb, 1.04), (twb + 0.4, 1.0), (ttr, 1.06), (ttr + 0.35, 1.0)])
    td = A(19, "nie może dogonić")
    for i, (x, y) in enumerate([(1350, 700), (1520, 740), (1680, 690)]):
        b.el(emu(140, run=True), x, y, b.start + 0.4 + 0.1 * i, a="sr", idle="drive", z=5, snd=i == 0, out=td + 0.4 + 0.12 * i, oa="right", od=1.2)
    b.el(pill("ZA WOLNO", 40, f"border-color:{RED};color:{RED}"), 1300, 420, td, a="pop", rot=-3, z=8)
    b.shake(ttr + 0.05, 9); b.shake(ttr + 0.45, 7)
    tc = A(19, "nie jest w stanie celować")
    b.el(crosshair(180), 1450, 560, tc - 0.2, a="pop", idle="jit", z=9)
    b.el(ypill("CELNOŚĆ: 0%", 46), 1450, 770, tc + 0.2, rot=-3, z=9)
    bs.append(b)

    # ── 20 ──
    b = B(20, "Parlament", "pytanie o medale", src="źródło: Australian Geographic, Scientific American")
    parl = ('<svg width="460" height="360" viewBox="0 0 460 360" style="overflow:visible;display:block"><g filter="url(#stk)"><path d="M30 120 L230 20 L430 120 Z" fill="#cfd6df"/>'
            '<rect x="40" y="120" width="380" height="200" fill="#9aa0a8"/><rect x="20" y="320" width="420" height="30" fill="#cfd6df"/></g>'
            + "".join(f'<rect x="{70 + 70 * i}" y="140" width="30" height="170" fill="#e6e9ee"/>' for i in range(5)) + '</svg>')
    b.el(parl, 380, 680, b.start + 0.2, a="su", z=5)
    tz = A(20, "żarty")
    for i, (x, y) in enumerate([(240, 420), (500, 400)]):
        b.el(pill("HA HA", 34), x, y, tz + 0.2 * i, a="pop", rot=(-6, 5)[i], z=7, idle="wig")
    tm = A(20, "o medale")
    b.el(medal(150), 940, 620, tm, a="drop", idle="sway", z=7)
    b.el(f'<div class="big" style="font-size:120px;color:{P}">?</div>', 1060, 480, tm + 0.3, a="pop", idle="wig", z=8)
    te = A(20, "dla emu")
    b.el(emu(300, medal=True, mood="smug"), 1460, 640, te - 0.1, a="sr", idle="bob", z=6)
    b.shake(te + 0.3, 8); b.sfx("ding", te + 0.3, 1450)
    tr = A(20, "każdą rundę")
    b.el(ypill("WYGRAŁY KAŻDĄ RUNDĘ", 44), 1100, 880, tr - 0.2, rot=-3, z=9)
    bs.append(b)

    # ── 21 ──
    b = B(21, "Gazety", "nie zostawiają suchej nitki", src="źródło: Wikipedia, History Hit")
    for i, (x, y, r) in enumerate([(380, 500, -6), (720, 600, 4), (460, 780, 3)]):
        b.el(newspaper(400, 260, face=("😂", "🤣", "😆")[i]), x, y, b.start + 0.2 + 0.3 * i, a="drop", rot=r, z=5 + i, snd=i != 1)
    t8 = A(21, "Ósmego listopada")
    b.el(calendar("8", "listopad", "1932", 230), 1200, 470, t8, a="drop", rot=3, z=7)
    tw = A(21, "wycofuje")
    b.el(emo("🏳️", 120), 1560, 440, tw, a="pop", idle="sway", z=7)
    b.el(truck(440, flip=True), 1450, 730, tw + 0.2, a="pop", z=6, out=A(21, "Po niecałym") + 0.6, oa="right", od=0.7)
    tt = A(21, "niecałym tygodniu")
    b.el(ypill("WOJNA: &lt; 1 TYDZIEŃ", 48), 1100, 880, tt, rot=-2, z=9)
    b.shake(tt + 0.2, 7)
    bs.append(b)

    # ── 22 RUNDA 2 ──
    b = B(22, "Koniec?", "")
    tn = A(22, "Nie.")
    b.el(big("KONIEC?", 180, "#fff"), 960, 620, b.start + 0.2, a="stamp", out=tn + 0.1, oa="pop", od=0.25, z=8)
    b.el(stamp("NIE.", 160), 960, 620, tn + 0.05, a="stamp", rot=-8, z=9, out=tn + 0.9, oa="pop", od=0.25)
    b.shake(tn + 0.25, 12)
    ring = ('<svg width="1100" height="520" viewBox="0 0 1100 520" style="overflow:visible;display:block"><path d="M60 480 L1040 480" stroke="#5c6470" stroke-width="30"/>'
            + "".join(f'<path d="M60 {160 + 100 * i} H1040" stroke="{(RED, "#fff", RED)[i]}" stroke-width="12"/>' for i in range(3))
            + '<rect x="40" y="100" width="40" height="400" rx="8" fill="#cfd6df"/><rect x="1020" y="100" width="40" height="400" rx="8" fill="#cfd6df"/></svg>')
    tr = tn + 0.9
    b.el(ring, 960, 680, tr, a="zoom", z=4)
    b.el(big("RUNDA 2", 130, Y), 960, 380, tr + 0.1, a="stamp", rot=-3, z=8)
    b.sfx("ding", tr + 0.15, 960)
    tj = A(22, "dalej jedzą")
    b.el(emu(220, peck=True), 1280, 650, max(tj, tr + 0.3), a="pop", z=6)
    b.el(wheat(130), 1400, 790, max(tj, tr + 0.3) + 0.2, a="growy", og="50% 100%", z=7, snd=False)
    b.el(pill("POMOCY! (ZNOWU)", 32, f"border-color:{Y};color:{Y}"), 600, 900, A(22, "farmerzy dalej"), a="su", rot=-2, z=8)
    tw = A(22, "żołnierze wracają")
    b.el(soldier(150), 560, 660, tw, a="sl", z=6)
    b.el(gun(240), 760, 720, tw + 0.15, a="sl", z=6, snd=False)
    bs.append(b)

    # ── 23 ──
    b = B(23, "Emu się uczą", "runda 2 trwa", src="źródło: History Hit, Scientific American")
    tl = A(23, "trochę lepiej")
    tu = A(23, "Według relacji")
    b.el(card(lab("SKUTECZNOŚĆ", 30, G) + '<svg width="300" height="170" viewBox="0 0 300 170"><rect x="30" y="110" width="60" height="50" fill="#5c6470"/><rect x="120" y="70" width="60" height="90" fill="#9aa0a8"/><rect x="210" y="40" width="60" height="120" fill="#2BE38B"/></svg>', 420, 330),
         420, 580, tl, a="sl", z=6, out=tu - 0.2, oa="left", od=0.35)
    tc = A(23, "emu się uczą")
    b.el(emu(240, cap=True, mood="smug"), 1000, 600, tc, a="drop", idle="bob", z=6, out=tu - 0.2, oa="pop", od=0.3)
    b.el(ypill("NOWA TAKTYKA", 40), 1000, 920, tc + 0.4, rot=-3, z=7, out=tu - 0.2, oa="pop", od=0.3)
    b.el(chyba("(według relacji)", 40, "#3a4450"), 1560, 360, tu, rot=4, z=9)
    tp = A(23, "przywódcę")
    rock = '<div style="width:420px;height:150px;border-radius:120px 140px 20px 20px;background:#6b5e4e;border:6px solid #fff;box-shadow:0 10px 0 #000"></div>'
    b.el(rock, 560, 870, tp - 0.2, a="su", z=5)
    b.el(emu(280, bino=True), 560, 610, tp, a="drop", idle="sway", z=6)
    b.el(pill("PRZYWÓDCA STADA", 32, f"color:{Y}"), 560, 330, tp + 0.4, a="pop", z=8, snd=False)
    tr = A(23, "kiedy reszta je")
    for i, x in enumerate([1000, 1180, 1360]):
        b.el(emu(150, peck=True), x, 760, tr + 0.12 * i, a="pop", z=6, snd=i == 0)
        b.el(wheat(100), x + 75, 860, tr + 0.12 * i + 0.1, a="growy", og="50% 100%", z=7, snd=False)
    ts = A(23, "sto ptaków")
    b.el(card(lab("RAPORT MAJORA", 26, G) + f'<div class="big" style="font-size:90px;color:{Y}">~100</div>' + lab("NA TYDZIEŃ", 30), 380, 270, border=Y), 1520, 560, ts - 0.2, a="sr", rot=2, z=9)
    bs.append(b)

    # ── 24 ── (poważniej: liczby ofiar, bez żartów)
    b = B(24, "10 grudnia", "koniec akcji i raport", src="źródło: Britannica, Wikipedia")
    b.gray.append([b.start, b.start + 0.8, 0, 0.5])
    b.el(calendar("10", "grudzień", "1932", 240), 330, 540, b.start + 0.2, a="drop", rot=-3, z=6)
    tr = A(24, "ogłasza wynik")
    rep = paper(f'<div style="font-weight:900;font-size:36px;letter-spacing:3px;text-align:center;border-bottom:4px solid #222;padding-bottom:10px">RAPORT</div>'
                f'<div style="margin-top:26px;font-weight:800;font-size:30px;color:#6a6252;text-align:center">ZABITE PTAKI (wg majora)</div>'
                f'<div class="big" style="font-size:150px;color:#1b1b1b;text-shadow:none;margin-top:10px;text-align:center">{cnt(b, 0, 986, A(24, "Prawie tysiąc"), 1.1, "#")}</div>', 560, 440)
    b.el(rep, 960, 620, tr, a="su", z=6)
    tn = A(24, "dziesięć naboi")
    b.el(ypill("10 NABOI = 1 PTAK", 46), 1450, 850, tn, rot=-3, z=8)
    b.el(crate(170, "×10"), 1560, 470, tn - 0.3, a="drop", rot=4, z=7)
    bs.append(b)

    # ── 25 ──
    b = B(25, "Dla uczciwości", "liczby majora", src="źródło: Britannica, Wikipedia")
    tnk = A(25, "Tego nikt")
    b.gray.append([b.start, b.start + 0.1, 0.5, 0.5]); b.gray.append([tnk, tnk + 0.8, 0.5, 0.0])
    b.el(card(lab("ZABITE", 30, G) + big("986", 130), 420, 260), 450, 520, b.start + 0.2, a="sl", z=6)
    tz = A(25, "zawyżone")
    b.el(stamp("ZAWYŻONE?", 64), 470, 720, tz, a="stamp", rot=-7, z=8)
    b.el(T("tak uważają historycy", 28, G, extra="font-weight:700"), 450, 850, tz + 0.3, a="fade", z=8, snd=False)
    b.shake(tz + 0.2, 6)
    t2 = A(25, "dwa i pół tysiąca")
    b.el(card(lab("RANNE (WG MAJORA)", 26, G) + big("2500", 130, Y), 520, 260, border=Y), 1350, 540, t2, a="sr", z=6)
    tn = A(25, "nikt nie sprawdził")
    b.draw("M1130 610 L1570 520", tn, 0.4, color=RED, w=16, x=1350, z=8)
    b.el(stamp("NIESPRAWDZONE", 58), 1350, 780, tn + 0.3, a="stamp", rot=-5, z=9)
    b.el(chyba("dane majora", 36, "#3a4450"), 1550, 360, A(25, "Major twierdził"), rot=6, z=9)
    bs.append(b)

    # ── 26 ──
    b = B(26, "Bilans", "986 na około 20 000", src="źródło: Britannica, Wikipedia")
    b.el(big("~1000", 120, "#fff"), 560, 400, A(26, "Prawie tysiąc"), a="stamp", rot=-3, z=6)
    t20 = A(26, "Na dwadzieścia")
    b.el(big("/ 20 000", 120, Y), 1220, 400, t20, a="stamp", rot=-3, z=6)
    bar = (f'<div style="width:1300px;height:70px;border-radius:35px;background:#2a2f37;border:6px solid #fff;box-shadow:0 8px 0 #000;overflow:hidden">'
           f'<div style="width:5%;height:100%;background:{RED}"></div></div>')
    b.el(bar, 960, 560, t20 + 0.3, a="growx", z=6, snd="swipe")
    b.el(lab("5%", 44, RED), 380, 650, t20 + 0.7, a="pop", z=7)
    tw = A(26, "prawie wszystkie")
    for i in range(10):
        b.el(emu(100, flip=i % 2 == 0), 330 + 140 * i, 830 + (20 if i % 2 else 0), tw - 0.3 + 0.05 * i, a="su", idle="bob", z=6, snd=i == 0)
    tm = A(26, "Wynik meczu")
    sb = (f'<div style="display:flex;align-items:center;gap:26px;background:#0a0b0d;border:6px solid #fff;border-radius:20px;box-shadow:0 10px 0 #000;padding:14px 36px">'
          f'<span class="big" style="font-size:56px">ARMIA 0</span><span class="big" style="font-size:56px;color:{G}">:</span><span class="big" style="font-size:56px;color:{Y}">1 EMU</span></div>')
    b.el(sb, 1360, 680, tm, a="drop", rot=2, z=9)
    b.el(chyba(size=34), 1700, 780, tm + 0.5, rot=-8, z=10)
    bs.append(b)

    # ── 27 ZWROT ──
    b = B(27, "I teraz najlepsze", "major po latach", src="źródło: Wikipedia, Australian Geographic")
    tl = A(27, "Po latach")
    b.el(newspaper(380, 250, year="1953", face="📰"), 360, 470, tl, a="drop", rot=-5, z=6)
    tq = A(27, "Gdybyśmy mieli")
    q1 = paper(f'<div style="font-family:monospace;font-weight:700;font-size:34px;line-height:1.35">„Gdybyśmy mieli dywizję,<br>która przyjmuje tyle kul<br>co te ptaki…</div>', 720, 230, rot=1)
    b.el(q1, 1120, 460, tq, a="wipe", d=1.2, z=7, snd="marker")
    ts = A(27, "stawiłaby czoła")
    q2 = paper(f'<div style="font-family:monospace;font-weight:700;font-size:34px;line-height:1.35">…stawiłaby czoła<br>każdej armii świata”</div>', 620, 170, rot=-1)
    b.el(q2, 1200, 730, ts, a="wipe", d=1.0, z=7, snd=False)
    b.el(T("tłumaczenie w skrócie", 24, G, extra="font-weight:600"), 1200, 860, ts + 0.4, a="fade", z=7, snd=False)
    b.el(emu(200, helmet=True, medal=True, mood="smug"), 380, 780, A(27, "dywizję"), a="pop", idle="bob", z=6)
    b.el(chyba("— major", 36, "#3a4450"), 1600, 330, A(27, "słowa majora"), rot=6, z=9)
    bs.append(b)

    # ── 28 ──
    b = B(28, "Jak czołgi", "")
    tank = f"""<svg width="620" height="560" viewBox="-310 -360 620 560" style="overflow:visible;display:block"><g filter="url(#stk)">
<path d="M40 -60 Q70 -170 84 -260" stroke="#7d8f9c" stroke-width="40" fill="none" stroke-linecap="round"/><circle cx="88" cy="-282" r="36" fill="#6c7f8d"/>
<path d="M114 -292 L162 -282 L114 -270 Z" fill="#2b2622"/>
<rect x="-280" y="40" width="560" height="110" rx="55" fill="#2a2f37"/><rect x="-240" y="-60" width="480" height="110" rx="20" fill="{OLIVE}"/>
<rect x="-110" y="-120" width="220" height="80" rx="30" fill="{OLIVE_D}"/></g>
<rect x="100" y="-100" width="200" height="26" rx="10" fill="#3a4450"/>
{"".join(f'<circle cx="{-220 + 88 * i}" cy="95" r="34" fill="#5c6470" stroke="#cfd6df" stroke-width="6"/>' for i in range(6))}
<g class="eyes"><circle cx="98" cy="-290" r="9" fill="#111"/></g><path d="M86 -300 L112 -290" stroke="#111" stroke-width="6" stroke-linecap="round"/></svg>"""
    b.el(tank, 860, 600, b.start + 0.2, a="sl", idle="drive", z=6)
    tk = A(28, "karabiny maszynowe")
    b.el(gun(260), 1600, 500, tk, a="sr", z=5)
    tn = A(28, "niezniszczalne")
    b.el(stamp("NIEZNISZCZALNE", 70, Y), 960, 870, tn, a="stamp", rot=-5, z=9)
    b.shake(tn + 0.2, 12); b.flash.append(tn + 0.2); b.punch.append([tn + 0.2, 0.03])
    b.el(chyba("(prawie)", 38), 1600, 760, tn + 0.6, rot=6, z=10)
    bs.append(b)

    # ── 29 ──
    b = B(29, "Szacunek", "dla przeciwnika")
    b.el(soldier(240, cap="officer"), 520, 640, b.start + 0.2, a="sl", z=6)
    b.el(T("major (rysunek)", 26, G, extra="font-weight:700"), 520, 340, b.start + 0.4, a="fade", z=6, snd=False)
    tc = A(29, "je chwalił")
    b.el(emu(280, salute=True, medal=True), 1400, 640, A(29, "pokonać ptaki"), a="sr", idle="bob", z=6)
    b.el(emo("👏", 100), 780, 430, tc, a="pop", idle="wig", z=7)
    b.el(emo("🫡", 100), 1130, 420, tc + 0.3, a="pop", idle="wig", z=7)
    tsz = A(29, "Szacunek dla")
    tp = A(29, "Albo po prostu")
    b.el(ypill("SZACUNEK", 64), 960, 900, tsz, rot=-3, z=8, out=tp, oa="pop", od=0.25)
    b.el(ypill("ALBO SZCZEROŚĆ", 64, P, "#fff"), 960, 900, tp + 0.05, rot=2, z=9)
    bs.append(b)

    # ── 30 ──
    b = B(30, "Co dalej?", "nagrody zamiast armii", src="źródło: Britannica, History Hit")
    tz = A(30, "Zamiast armii")
    b.el(emo("🪖", 120), 340, 480, tz, a="pop", z=6)
    b.el('<svg width="200" height="200" viewBox="0 0 100 100"><circle cx="50" cy="50" r="44" fill="none" stroke="#ff3b3b" stroke-width="9"/><path d="M20 80 L80 20" stroke="#ff3b3b" stroke-width="9"/></svg>',
         340, 480, tz + 0.3, a="stamp", z=7, snd="buzz")
    tn = A(30, "nagrody dla farmerów")
    for i in range(5):
        slip = paper(f'<div style="font-weight:900;font-style:italic;font-size:30px">NAGRODA</div><div style="font-weight:700;font-size:20px;color:#6a6252">za 1 ptaka</div>', 240, 130, pad=18)
        b.el(slip, 720 + 40 * i, 450 + 30 * i, tn + 0.12 * i, a="drop", rot=(-8, 5, -3, 7, -5)[i], z=5 + i, snd=i % 2 == 0)
    t34 = A(30, "1934")
    b.el(calendar("6", "miesięcy", "1934", 230), 1520, 460, t34, a="drop", rot=3, z=7)
    t57 = A(30, "pięćdziesiąt siedem")
    b.el(card(lab("WYPŁACONO PONAD", 28, G) + f'<div class="big" style="font-size:120px;color:{Y}">{cnt(b, 0, 57, t57, 1.0, "# 000")}</div>' + lab("NAGRÓD", 30), 600, 300, border=Y),
         1180, 790, t57 - 0.1, a="su", rot=-2, z=10)
    b.shake(t57 + 1.0, 8)
    bs.append(b)

    # ── 31 ──
    b = B(31, "Herb Australii", "emu i kangur", src="źródło: Parlament Australii")
    tE = A(31, "A emu?")
    b.el(shield(320), 960, 640, b.start + 0.2, a="zoom", z=5)
    b.el(emu(280, flip=True), 1290, 650, tE + 0.2, a="sr", idle="breathe", z=6)
    b.el(kangaroo(260), 640, 660, A(31, "z kangurem"), a="sl", idle="breathe", z=6)
    tt = A(31, "trzyma herb")
    b.el(ypill("W HERBIE", 52), 960, 930, tt, rot=-2, z=8)
    b.el(T("rysunek uproszczony", 24, G, extra="font-weight:600"), 960, 330, tt + 0.3, a="fade", z=8, snd=False)
    b.shake(tt + 0.2, 8); b.sfx("ding", tt + 0.25, 960)
    bs.append(b)

    # ── 32 KONIEC ──
    b = B(32, "Armia kontra ptaki", "i kto trafił do herbu?")
    tn = A(32, "Nie wiem.")
    b.el(gun(380), 460, 600, b.start + 0.25, a="sl", out=tn - 0.2, oa="left", od=0.3)
    b.el(f'<div class="big" style="font-size:130px;color:{Y}">VS</div>', 900, 600, b.start + 0.5, a="stamp", rot=-6, z=7, out=tn - 0.2, oa="pop", od=0.25)
    b.el(emu(220, mood="smug"), 1300, 620, A(32, "przeciwko ptakom"), a="sr", out=tn - 0.2, oa="right", od=0.3, idle="bob")
    th = A(32, "trafiły do herbu")
    b.el(shield(170), 1620, 540, th, a="drop", out=tn - 0.2, oa="pop", od=0.25, z=8)
    tq = A(32, "Dziwna historia?")
    b.el(f'<div class="big" style="font-size:180px;color:{P}">?</div>', 960, 830, tq, out=tn, oa="pop", od=0.2, idle="wig", z=8)
    tb = A(32, "Ale bangla")
    b.el('<div class="big" style="font-size:150px">NIE WIEM,</div>', 960, 525, tn + 0.05, a="stamp", z=9)
    b.shake(tn + 0.25, 6)
    b.el(f'<div class="big" style="font-size:150px;color:{Y}">ALE BANGLA</div>', 960, 680, tb, a="stamp", z=9)
    b.shake(tb + 0.2, 12); b.flash.append(tb + 0.2); b.punch.append([tb + 0.2, 0.03])
    b.el(chyba(size=52), 1480, 800, tb + 0.45, rot=-8, z=10)
    b.el(emu(170, helmet=True), 380, 820, tb + 0.3, rot=-6, idle="bob", z=9)
    bs.append(b)

    # ── 33 ──
    b = B(33, "Następny odcinek", "wojna, w której zginęła tylko świnia")
    tw = A(33, "Wyślij to")
    tn = A(33, "A w następnym")
    b.el(ypill("WYŚLIJ TO KOMUŚ", 52), 600, 440, tw, rot=-3, out=tn, oa="up", od=0.3)
    b.el(card(T("„DAM RADĘ", 54, cls="big") + T("ZE WSZYSTKIM”", 54, Y, cls="big"), 640, 250), 600, 690, A(33, "da radę"), rot=2, out=tn, oa="up", od=0.3)
    b.el(emu(200, mood="smug"), 1350, 660, A(33, "da radę") + 0.3, a="pop", idle="bob", out=tn, oa="right", od=0.3)
    b.el(chyba("emu: sprawdzam", 34, "#3a4450"), 1380, 380, A(33, "ze wszystkim"), rot=5, out=tn, oa="up", od=0.3, z=9)
    ti = tn + 0.15
    island = ('<svg width="760" height="280" viewBox="0 0 760 280" style="overflow:visible;display:block"><path d="M0 230 Q380 200 760 230 L760 280 L0 280 Z" fill="#2e6d9e"/>'
              '<g filter="url(#stk)"><path d="M90 230 Q140 110 380 100 Q620 110 670 230 Z" fill="#4f8a3f"/></g>'
              f'<path d="M210 120 V-40" stroke="#cfd6df" stroke-width="10"/><rect x="214" y="-40" width="120" height="76" fill="{Y}"/>'
              f'<path d="M560 120 V-40" stroke="#cfd6df" stroke-width="10"/><rect x="420" y="-40" width="136" height="76" fill="{P}"/></svg>')
    b.el(island, 960, 700, ti, a="su", z=5)
    tp = A(33, "tylko świnia")
    b.el(pig(220), 960, 660, tp - 0.3, a="drop", idle="bob", z=7)
    b.el(stamp("TYLKO ŚWINIA?!", 64), 960, 880, tp + 0.2, a="stamp", rot=-5, z=9)
    b.shake(tp + 0.4, 8)
    b.el(chyba("(serio)", 40), 1500, 420, tp + 0.7, rot=8, z=10)
    b.end = round(TL["total"] + OUTRO, 3)
    bs.append(b)

    import re as _re
    for b in bs:
        late = [float(v) for v in _re.findall(r"__T(-?[\d.]+)__", "".join(b.items)) if float(v) > b.end - 0.35]
        if late: print("UWAGA późno:", b.name, b.end, late)
    for b1, b2 in zip(bs, bs[1:]):
        assert abs(b1.end - b2.start) < 1e-6, (b1.name, b1.end, b2.start)
    return bs


if __name__ == "__main__":
    for b in build():
        print(b.name, round(b.start, 2), round(b.end, 2), round(b.end - b.start, 2), len(b.items), len(b.events()))
