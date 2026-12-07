"""33 plansze „Dziwne historie #4: Wojna o świnię” (Nie wiem, ale bangla).
Wszystkie rysunki własne (SVG/HTML), pisane od nowa pod ten odcinek. Strony sporu tylko jako kolory (niebieski = USA, czerwony = Brytyjczycy),
bez prawdziwych flag i herbów. Pickett, Douglas, Baynes, Scott, Buchanan i cesarz Wilhelm I to rysunkowe ikonki z podpisem, bez podobizn.
Farmera i ludzi Kompanii nie nazywamy z nazwiska. Świnia komiksowo, bez krwi."""
from engine import *

CH = {1: "<b>01</b>wojna o świnię", 2: "<b>02</b>sporna wyspa", 3: "<b>03</b>strzał", 4: "<b>04</b>eskalacja",
      5: "<b>05</b>zwrot", 6: "<b>06</b>najdziwniejsze", 7: "<b>07</b>koniec"}
SEC = {**{i: 1 for i in range(1, 5)}, **{i: 2 for i in range(5, 10)}, **{i: 3 for i in range(10, 15)}, **{i: 4 for i in range(15, 21)},
       **{i: 5 for i in range(21, 27)}, **{i: 6 for i in range(27, 32)}, **{i: 7 for i in range(32, 34)}}
OUTRO = 6.5
BLUE = "#4d8dff"
SEA = "#1d3b57"
LAND = "#2c3a2a"
PINK, PINK_D = "#f6a5bf", "#e2809f"
PAPER = "#efe6cf"


def B(fid, head, sub="", **kw):
    kw.setdefault("chip", CH[SEC[fid]])
    return Board(fid, head, sub, **kw)


def T(txt, size=44, color="#fff", extra=""):
    return f'<div class="txt" style="font-size:{size}px;color:{color};{extra}">{txt}</div>'


def lab(txt, size=40, color="#fff", extra=""):
    return f'<div class="lab" style="font-size:{size}px;color:{color};margin-top:0;{extra}">{txt}</div>'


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


def tag(txt, col=BLUE, size=30):
    """podpis ikonki postaci"""
    return (f'<div style="background:#0a0b0d;border:4px solid {col};border-radius:12px;padding:6px 18px;font-weight:900;font-style:italic;'
            f'font-size:{size}px;text-transform:uppercase;white-space:nowrap;box-shadow:0 6px 0 #000">{txt}</div>')


def cnt(b, frm, to, t, du, fmt="#", x=960):
    b.sfx("ticks", t, x, du)
    return f'<span data-count="1" data-from="{frm}" data-to="{to}" data-t="__T{t}__" data-d="{du}" data-fmt="{fmt}">{fmt.replace("#", str(frm))}</span>'


# ─────────── rysunki (wszystkie nowe) ───────────
def swinka(size=240, mood="ok", halo=False, dig=False):
    """świnka od przodu: duża głowa, ryjek, uszy; mood: ok / x / shock / happy"""
    if mood == "x":
        eyes = ('<path d="M-52 -62 L-24 -36 M-24 -62 L-52 -36 M24 -62 L52 -36 M52 -62 L24 -36" stroke="#3a1622" stroke-width="9" stroke-linecap="round"/>')
    elif mood == "shock":
        eyes = ('<g class="eyes"><circle cx="-38" cy="-50" r="20" fill="#fff" stroke="#3a1622" stroke-width="5"/><circle cx="38" cy="-50" r="20" fill="#fff" stroke="#3a1622" stroke-width="5"/>'
                '<circle cx="-38" cy="-48" r="7" fill="#111"/><circle cx="38" cy="-48" r="7" fill="#111"/></g>')
    elif mood == "happy":
        eyes = '<path d="M-54 -46 Q-38 -66 -22 -46 M22 -46 Q38 -66 54 -46" stroke="#3a1622" stroke-width="8" fill="none" stroke-linecap="round"/>'
    else:
        eyes = '<g class="eyes"><circle cx="-38" cy="-50" r="11" fill="#111"/><circle cx="38" cy="-50" r="11" fill="#111"/><circle cx="-34" cy="-54" r="4" fill="#fff"/><circle cx="42" cy="-54" r="4" fill="#fff"/></g>'
    mouth = ('<ellipse cx="0" cy="44" rx="16" ry="12" fill="#3a1622"/>' if mood == "shock" else
             '<path d="M-22 40 Q0 54 22 40" stroke="#3a1622" stroke-width="6" fill="none" stroke-linecap="round"/>')
    hl = f'<ellipse cx="0" cy="-158" rx="70" ry="16" fill="none" stroke="{Y}" stroke-width="10" filter="url(#glow)"/>' if halo else ""
    dirt = ('<g fill="#6b4a2a"><circle cx="-90" cy="120" r="14"/><circle cx="96" cy="128" r="11"/><circle cx="-60" cy="140" r="9"/><circle cx="70" cy="146" r="13"/></g>' if dig else "")
    return f"""<svg width="{size}" height="{size}" viewBox="-160 -180 320 340" style="overflow:visible;display:block"><g filter="url(#stk)">
<rect x="-86" y="88" width="34" height="54" rx="14" fill="{PINK_D}"/><rect x="52" y="88" width="34" height="54" rx="14" fill="{PINK_D}"/>
<ellipse cx="0" cy="78" rx="118" ry="64" fill="{PINK}"/>
<path d="M-78 -98 L-118 -150 L-40 -122 Z M78 -98 L118 -150 L40 -122 Z" fill="{PINK_D}"/>
<circle cx="0" cy="-30" r="100" fill="{PINK}"/></g>
<ellipse cx="-60" cy="-2" rx="18" ry="10" fill="#ff7fa6" opacity=".6"/><ellipse cx="60" cy="-2" rx="18" ry="10" fill="#ff7fa6" opacity=".6"/>
<ellipse cx="0" cy="4" rx="44" ry="30" fill="{PINK_D}"/><ellipse cx="-14" cy="4" rx="7" ry="10" fill="#7a2c45"/><ellipse cx="14" cy="4" rx="7" ry="10" fill="#7a2c45"/>
{eyes}{mouth}{hl}{dirt}</svg>"""


def okret(w=360, col=RED, flip=False):
    """żaglowiec wojenny z boku, proporczyk w kolorze strony"""
    g = f"""<g filter="url(#stk)"><path d="M10 150 H350 L318 206 H46 Z" fill="#2b2f36"/>
<path d="M120 150 V20 M232 150 V34" stroke="#6b4a2a" stroke-width="9"/>
<path d="M126 30 Q178 70 126 136 Z" fill="#e8e1cf"/><path d="M238 44 Q284 80 238 136 Z" fill="#e8e1cf"/></g>
<path d="M120 22 L170 32 L120 42 Z" fill="{col}"/><path d="M232 36 L272 44 L232 52 Z" fill="{col}"/>
<path d="M30 164 H334" stroke="#cfc6ad" stroke-width="5"/>
{''.join(f'<rect x="{60 + 46 * i}" y="172" width="20" height="14" rx="3" fill="#111"/>' for i in range(6))}"""
    if flip: g = f'<g transform="translate(360,0) scale(-1,1)">{g}</g>'
    return f'<svg width="{w}" height="{w * 0.62:.0f}" viewBox="0 0 360 224" style="overflow:visible;display:block">{g}</svg>'


def armata(w=200, col=BLUE):
    return f"""<svg width="{w}" height="{w * 0.7:.0f}" viewBox="0 0 200 140" style="overflow:visible;display:block"><g filter="url(#stk)">
<rect x="40" y="40" width="150" height="40" rx="18" fill="#3b4048" transform="rotate(-14 110 60)"/>
<circle cx="70" cy="96" r="38" fill="#7a5530"/></g><circle cx="70" cy="96" r="12" fill="#2b2f36"/>
<path d="M70 62 V130 M36 96 H104" stroke="#2b2f36" stroke-width="6"/><circle cx="182" cy="34" r="9" fill="{col}"/></svg>"""


def chatka(w=170, col=BLUE):
    return f"""<svg width="{w}" height="{w * 1.05:.0f}" viewBox="0 0 170 180" style="overflow:visible;display:block"><g filter="url(#stk)">
<rect x="20" y="80" width="120" height="90" fill="#8a6038"/><path d="M6 86 L80 26 L154 86 Z" fill="#5a3b22"/></g>
<rect x="64" y="118" width="32" height="52" fill="#3a2614"/><rect x="104" y="100" width="24" height="22" fill="#ffd98a"/>
<path d="M150 90 V0" stroke="#cfd6df" stroke-width="6"/><path d="M150 2 L190 14 L150 26 Z" fill="{col}"/></svg>"""


def owca(w=130):
    puffs = "".join(f'<circle cx="{x}" cy="{y}" r="26" fill="#f4f1ea"/>' for x, y in [(-40, -6), (-14, -22), (16, -22), (40, -6), (-28, 16), (6, 18), (34, 14)])
    return f"""<svg width="{w}" height="{w * 0.8:.0f}" viewBox="-80 -60 170 136" style="overflow:visible;display:block"><g filter="url(#stk)">
<path d="M-30 30 V64 M-6 32 V64 M18 32 V64 M40 30 V64" stroke="#2b2f36" stroke-width="10" stroke-linecap="round"/>{puffs}
<ellipse cx="64" cy="-8" rx="22" ry="28" fill="#2b2f36"/></g><circle cx="70" cy="-14" r="4" fill="#fff"/></svg>"""


def ziemniak(w=100, legs=False):
    lg = ('<path d="M-20 34 L-34 64 M18 34 L30 62" stroke="#5a3b22" stroke-width="8" stroke-linecap="round"/>'
          '<path d="M-76 -10 H-46 M-80 10 H-50" stroke="#cfd6df" stroke-width="6" stroke-linecap="round"/>' if legs else "")
    eyes = '<circle cx="-10" cy="-8" r="5" fill="#111"/><circle cx="12" cy="-8" r="5" fill="#111"/><path d="M-6 10 Q2 2 10 10" stroke="#111" stroke-width="4" fill="none"/>' if legs else ""
    return f"""<svg width="{w}" height="{w * 0.85:.0f}" viewBox="-60 -50 120 116" style="overflow:visible;display:block">{lg}<g filter="url(#stk)">
<ellipse cx="0" cy="0" rx="50" ry="38" fill="#c08a4a" transform="rotate(-12)"/></g>
<circle cx="-24" cy="-14" r="4" fill="#8a5a2a"/><circle cx="22" cy="16" r="4" fill="#8a5a2a"/><circle cx="26" cy="-20" r="3" fill="#8a5a2a"/>{eyes}</svg>"""


def strzelba(w=420):
    return f"""<svg width="{w}" height="{w * 0.22:.0f}" viewBox="0 0 420 92" style="overflow:visible;display:block"><g filter="url(#stk)">
<path d="M8 50 L120 34 L150 34 L150 66 L118 70 L20 86 Z" fill="#7a5530"/><rect x="146" y="34" width="264" height="16" rx="6" fill="#3b4048"/>
<rect x="146" y="52" width="190" height="9" rx="4" fill="#3b4048"/></g><path d="M150 62 q10 16 22 0" stroke="#3b4048" stroke-width="5" fill="none"/></svg>"""


def postac(size=170, hat="kepi", col=BLUE, angry=False, gray=False):
    """ikonka postaci (bez podobizny): kepi, cylinder, bikorn, generał, pikielhauba, kapelusz farmera"""
    skin = "#9aa0a8" if gray else "#e8c39e"
    coat = "#6b7078" if gray else col
    hats = {
        "kepi": f'<path d="M-34 -58 L-30 -92 Q0 -104 30 -92 L34 -58 Z" fill="{coat}"/><path d="M-40 -58 H44 L52 -50 H-40 Z" fill="#15161a"/>',
        "top": '<rect x="-30" y="-120" width="60" height="62" rx="4" fill="#15161a"/><rect x="-48" y="-62" width="96" height="10" rx="5" fill="#15161a"/><rect x="-30" y="-76" width="60" height="9" fill="#6b4a2a"/>',
        "bicorne": f'<path d="M-66 -54 Q0 -128 66 -54 Q0 -74 -66 -54 Z" fill="#15161a"/><circle cx="0" cy="-86" r="9" fill="{Y}"/>',
        "general": f'<path d="M-38 -56 Q-36 -100 0 -100 Q36 -100 38 -56 Z" fill="#15161a"/><path d="M-6 -100 Q10 -130 26 -118" stroke="{Y}" stroke-width="8" fill="none"/>',
        "pickel": f'<path d="M-40 -54 Q-38 -100 0 -100 Q38 -100 40 -54 Z" fill="#15161a"/><path d="M-8 -100 L0 -138 L8 -100 Z" fill="{Y}"/><circle cx="0" cy="-76" r="10" fill="{Y}"/>',
        "farmer": '<ellipse cx="0" cy="-58" rx="64" ry="13" fill="#c49a5a"/><path d="M-34 -58 Q-32 -98 0 -98 Q32 -98 34 -58 Z" fill="#c49a5a"/><rect x="-34" y="-70" width="68" height="9" fill="#7a4a22"/>',
        "none": "",
    }
    ep = (f'<rect x="-62" y="18" width="30" height="12" rx="5" fill="{Y}"/><rect x="32" y="18" width="30" height="12" rx="5" fill="{Y}"/>'
          if hat in ("general", "bicorne", "pickel") and not gray else "")
    btn = "".join(f'<circle cx="0" cy="{40 + 20 * i}" r="5" fill="{Y if not gray else "#cfd6df"}"/>' for i in range(3))
    br = '<path d="M-30 -42 L-8 -32 M30 -42 L8 -32" stroke="#111" stroke-width="7" stroke-linecap="round"/>' if angry else ""
    eyes = '<g class="eyes"><circle cx="-14" cy="-26" r="6" fill="#111"/><circle cx="14" cy="-26" r="6" fill="#111"/></g>'
    mouth = '<path d="M-14 4 Q0 -6 14 4" stroke="#111" stroke-width="5" fill="none"/>' if angry else '<path d="M-12 0 Q0 8 12 0" stroke="#111" stroke-width="5" fill="none"/>'
    return f"""<svg width="{size}" height="{size * 1.3:.0f}" viewBox="-80 -140 160 230" style="overflow:visible;display:block"><g filter="url(#stk)">
<path d="M-66 90 Q-66 10 0 10 Q66 10 66 90 Z" fill="{coat}"/><circle cx="0" cy="-26" r="40" fill="{skin}"/></g>{ep}{btn}{hats[hat]}{eyes}{br}{mouth}</svg>"""


def namiot(w=170, col=BLUE):
    return f"""<svg width="{w}" height="{w * 0.85:.0f}" viewBox="0 0 170 150" style="overflow:visible;display:block"><g filter="url(#stk)">
<path d="M10 140 L85 30 L160 140 Z" fill="#d9cfb2"/></g><path d="M85 30 L70 140 H100 Z" fill="#3a3326"/>
<path d="M85 34 V0" stroke="#cfd6df" stroke-width="5"/><path d="M85 2 L118 12 L85 22 Z" fill="{col}"/></svg>"""


def zwoj(w, h, title, body="", rot=0):
    return (f'<div style="width:{w}px;height:{h}px;background:{PAPER};color:#1b1b1b;border-radius:10px;box-shadow:0 12px 0 #000;padding:30px 40px;'
            f'box-sizing:border-box;font-family:Poppins;transform:rotate({rot}deg);position:relative;border-top:22px solid #c9b98f;border-bottom:22px solid #c9b98f">'
            f'<div style="font-weight:900;font-style:italic;font-size:{min(64, int((w - 90) / (0.68 * max(1, len(title)))))}px;text-transform:uppercase;letter-spacing:1px;white-space:nowrap">{title}</div>'
            f'<div style="height:5px;background:#1b1b1b;margin:10px 0 16px;width:60%"></div>'
            f'<div style="font-weight:700;font-size:{min(40, int((w - 90) / (0.6 * max(1, len(body)))))}px;line-height:1.25;color:#3b3527;white-space:nowrap">{body}</div></div>')


def kartka(day, month, year="", w=250, col=RED):
    """kalendarz zdzierany z kółkami"""
    rings = "".join(f'<div style="position:absolute;top:-18px;left:{f}%;width:18px;height:38px;border-radius:9px;background:#cfd6df;border:4px solid #111"></div>' for f in (24, 70))
    return (f'<div style="position:relative;width:{w}px;background:#fbf8f0;border-radius:14px;box-shadow:0 10px 0 #000;text-align:center;color:#111;font-family:Poppins;border:5px solid #111">{rings}'
            f'<div style="background:{col};color:#fff;font-weight:900;font-size:{w * 0.14:.0f}px;padding:16px 0 6px;text-transform:uppercase;border-radius:8px 8px 0 0">{month}</div>'
            f'<div style="font-weight:900;font-size:{w * 0.4:.0f}px;line-height:1.08">{day}</div>'
            f'<div style="font-weight:800;font-size:{w * 0.13:.0f}px;color:#555;padding-bottom:8px">{year}</div></div>')


def koperta(w=300, txt="", col=BLUE):
    return f"""<svg width="{w}" height="{w * 0.66:.0f}" viewBox="0 0 300 198" style="overflow:visible;display:block"><g filter="url(#stk)">
<rect x="0" y="0" width="300" height="198" rx="12" fill="#f6efdc"/></g><path d="M6 8 L150 112 L294 8" stroke="#c8b98f" stroke-width="7" fill="none"/>
<circle cx="150" cy="112" r="22" fill="{col}"/><text x="150" y="178" text-anchor="middle" font-family="Poppins" font-weight="900" font-style="italic" font-size="{min(30, int(400 / max(1, len(txt))))}" fill="#111">{txt}</text></svg>"""


def tort(w=260):
    return f"""<svg width="{w}" height="{w * 0.9:.0f}" viewBox="0 0 260 234" style="overflow:visible;display:block"><g filter="url(#stk)">
<rect x="30" y="120" width="200" height="90" rx="12" fill="#f3d3a4"/><rect x="60" y="60" width="140" height="70" rx="10" fill="#f6b8cc"/></g>
<path d="M30 150 Q55 170 80 150 T130 150 T180 150 T230 150" stroke="#fff" stroke-width="10" fill="none"/>
<path d="M100 60 V30 M130 60 V24 M160 60 V30" stroke="#cfd6df" stroke-width="8"/>
<g filter="url(#glow)"><ellipse cx="100" cy="20" rx="7" ry="12" fill="{Y}"/><ellipse cx="130" cy="14" rx="7" ry="12" fill="{Y}"/><ellipse cx="160" cy="20" rx="7" ry="12" fill="{Y}"/></g></svg>"""


def mlotek(w=240):
    return f"""<svg width="{w}" height="{w * 0.8:.0f}" viewBox="0 0 240 192" style="overflow:visible;display:block"><g filter="url(#stk)">
<rect x="30" y="160" width="180" height="26" rx="8" fill="#6b4a2a"/>
<g transform="rotate(-28 120 90)"><rect x="110" y="50" width="20" height="120" rx="8" fill="#8a6038"/><rect x="60" y="20" width="120" height="56" rx="14" fill="#7a5530"/></g></g></svg>"""


def bomba(w=220):
    return f"""<svg width="{w}" height="{w}" viewBox="0 0 220 220" style="overflow:visible;display:block"><g filter="url(#stk)">
<circle cx="100" cy="124" r="84" fill="#23262c"/><rect x="118" y="30" width="44" height="40" rx="8" fill="#4b5058" transform="rotate(30 140 50)"/></g>
<ellipse cx="66" cy="94" rx="20" ry="12" fill="#fff" opacity=".35" transform="rotate(-30 66 94)"/></svg>"""


def banknot(txt, w=300, col="#6fbf73"):
    return (f'<div style="width:{w}px;height:{w * 0.48:.0f}px;background:{col};border:6px solid #fff;border-radius:14px;box-shadow:0 10px 0 #000;'
            f'display:flex;align-items:center;justify-content:center;font-family:Poppins;font-weight:900;font-style:italic;font-size:{w * 0.26:.0f}px;color:#0d2a12">{txt}</div>')


def kajdanki(w=200):
    return f"""<svg width="{w}" height="{w * 0.6:.0f}" viewBox="0 0 200 120" style="overflow:visible;display:block"><g fill="none" stroke="#cfd6df" stroke-width="16" filter="url(#stk)">
<circle cx="50" cy="66" r="38"/><circle cx="150" cy="66" r="38"/></g><path d="M86 56 H114" stroke="#cfd6df" stroke-width="10" stroke-dasharray="8 6"/></svg>"""


def lodka(w=320, col=BLUE):
    return f"""<svg width="{w}" height="{w * 0.5:.0f}" viewBox="0 0 320 160" style="overflow:visible;display:block"><g filter="url(#stk)">
<path d="M10 90 H310 L270 150 H50 Z" fill="#7a5530"/></g>
{''.join(f'<circle cx="{70 + 46 * i}" cy="70" r="18" fill="#e8c39e"/><path d="M{52 + 46 * i} 64 L{56 + 46 * i} 44 H{84 + 46 * i} L{88 + 46 * i} 64 Z" fill="{col}"/>' for i in range(5))}
<path d="M290 92 L330 130" stroke="#6b4a2a" stroke-width="8"/></svg>"""


def wal(w=640):
    return (f'<svg width="{w}" height="{w * 0.18:.0f}" viewBox="0 0 640 115" style="overflow:visible;display:block"><g filter="url(#stk)">'
            f'<path d="M0 115 Q40 20 160 26 Q320 4 480 26 Q600 20 640 115 Z" fill="#6b4a2a"/></g>'
            f'<path d="M60 70 Q200 40 320 54 T580 70" stroke="#8a6038" stroke-width="8" fill="none"/></svg>')


def zegar(w=200, col="#fff"):
    return f"""<svg width="{w}" height="{w}" viewBox="-100 -100 200 200" style="overflow:visible;display:block"><g filter="url(#stk)">
<circle r="86" fill="#1c1f25" stroke="{col}" stroke-width="10"/></g>{''.join(f'<path d="M0 -72 V-60" stroke="{col}" stroke-width="7" transform="rotate({30 * i})"/>' for i in range(12))}
<path d="M0 0 V-52" stroke="{Y}" stroke-width="9" stroke-linecap="round"/><path d="M0 0 L34 14" stroke="#fff" stroke-width="7" stroke-linecap="round"/><circle r="8" fill="{Y}"/></svg>"""


def rama(w=360, h=440):
    hooks = "".join(f'<circle cx="{x}" cy="{y}" r="10" fill="{Y}"/>' for x, y in [(30, 30), (w - 30, 30), (30, h - 30), (w - 30, h - 30)])
    return f"""<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="overflow:visible;display:block"><g filter="url(#stk)">
<rect x="0" y="0" width="{w}" height="{h}" rx="6" fill="#b98a3a"/></g><rect x="40" y="40" width="{w - 80}" height="{h - 80}" fill="#15161a"/>{hooks}
<text x="{w / 2}" y="{h / 2 + 24}" text-anchor="middle" font-family="Poppins" font-weight="900" font-style="italic" font-size="72" fill="#3b4048">PUSTO</text></svg>"""


def latarka(w=260):
    return f"""<svg width="{w}" height="{w * 0.6:.0f}" viewBox="0 0 260 156" style="overflow:visible;display:block">
<path d="M150 48 L260 -10 L260 166 L150 108 Z" fill="{Y}" opacity=".35"/><g filter="url(#stk)">
<rect x="10" y="56" width="110" height="44" rx="10" fill="#3b4048"/><path d="M118 46 H156 V110 H118 Z" fill="#5c6470"/></g></svg>"""


# ─────────── mapa cieśnin (uproszczona, własna) ───────────
MW, MH = 900, 560
VANC = "M0 0 H236 Q270 120 254 226 Q238 330 300 420 Q262 516 190 560 H0 Z"
MAIN = "M900 0 V560 H700 Q648 470 706 380 Q770 300 698 200 Q656 110 724 0 Z"
ISL = [(456, 300, 64, 46, -20), (548, 214, 30, 22, 10), (570, 330, 36, 24, -8), (510, 410, 28, 20, 20), (470, 186, 22, 16, 0), (600, 250, 18, 14, 0)]
HARO = "M336 0 Q372 200 360 300 Q348 420 330 560"      # kanał bliżej wyspy Vancouver
ROSA = "M628 0 Q606 200 620 320 Q634 440 650 560"      # kanał bliżej lądu


def mapa(sj=None, labels=True, others=True):
    isl = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" transform="rotate({r} {x} {y})" fill="{(sj if (i == 0 and sj) else LAND)}" stroke="#cfd6df" stroke-width="4"/>'
                  for i, (x, y, rx, ry, r) in enumerate(ISL) if others or i == 0)
    lb = ('<text x="110" y="290" text-anchor="middle" font-family="Poppins" font-weight="900" font-style="italic" font-size="34" fill="#cfd6df" transform="rotate(-80 110 290)">WYSPA VANCOUVER</text>'
          '<text x="800" y="290" text-anchor="middle" font-family="Poppins" font-weight="900" font-style="italic" font-size="34" fill="#cfd6df" transform="rotate(90 800 290)">LĄD</text>' if labels else "")
    return (f'<svg width="{MW}" height="{MH}" viewBox="0 0 {MW} {MH}" style="display:block;overflow:visible">'
            f'<rect x="0" y="0" width="{MW}" height="{MH}" rx="26" fill="{SEA}" stroke="#fff" stroke-width="6"/>'
            f'<path d="{VANC}" fill="{LAND}" stroke="#cfd6df" stroke-width="5"/><path d="{MAIN}" fill="{LAND}" stroke="#cfd6df" stroke-width="5"/>{isl}{lb}</svg>')


def kanal(path, col="#fff", w=10, dash="22 16"):
    return (f'<svg width="{MW}" height="{MH}" viewBox="0 0 {MW} {MH}" style="display:block;overflow:visible">'
            f'<path d="{path}" stroke="{col}" stroke-width="{w}" fill="none" stroke-dasharray="{dash}" stroke-linecap="round"/></svg>')


def build():
    bs = []

    # ── 01 HOOK ──
    b = B(1, "Rok 1859", "jeden strzał")
    t0 = A(1, "Rok 1859")
    b.el(kartka("1859", "rok", "", 300, BLUE), 470, 600, t0 + 0.05, a="drop", rot=-5, z=5)
    ts = A(1, "Jeden strzał")
    b.el('<svg width="440" height="440" viewBox="-220 -220 440 440"><path d="M0 -200 L40 -70 L170 -120 L80 -20 L210 40 L70 60 L110 190 L0 90 L-110 190 L-70 60 L-210 40 L-80 -20 L-170 -120 L-40 -70 Z" fill="#ff3b3b" stroke="#fff" stroke-width="10"/></svg>',
         1200, 560, ts, a="stamp", z=4)
    b.el(big("BANG!", 130, "#fff"), 1200, 560, ts + 0.05, a="stamp", rot=-8, z=6, snd=False)
    b.shake(ts + 0.15, 14); b.flash.append(ts + 0.1); b.punch.append([ts + 0.15, 0.03])
    tp = A(1, "Jedna martwa")
    b.el(swinka(260, mood="x"), 1250, 790, tp - 0.1, a="drop", rot=8, z=8)
    b.el(chyba("(bez obaw: rysunkowo)", 30, "#3a4450"), 640, 900, tp + 0.4, rot=-3, z=9)
    bs.append(b)

    # ── 02 ──
    b = B(2, "Dwa mocarstwa", "naprzeciw siebie")
    tu = A(2, "Stany Zjednoczone")
    b.el(f'<div style="width:760px;height:620px;background:{BLUE};opacity:.22;border-radius:30px"></div>', 470, 640, tu - 0.2, a="sl", z=1, snd=False)
    b.el(big("USA", 110, BLUE), 470, 380, tu, a="pop", z=6)
    tw = A(2, "Wielka Brytania")
    b.el(f'<div style="width:760px;height:620px;background:{RED};opacity:.22;border-radius:30px"></div>', 1450, 640, tw - 0.2, a="sr", z=1, snd=False)
    b.el(big("WIELKA BRYTANIA", 76, RED), 1450, 380, tw, a="pop", z=6)
    tn = A(2, "stoją naprzeciw")
    b.el(swinka(150), 960, 600, b.start + 0.3, a="pop", idle="bob", z=8)
    to = A(2, "Okręty wojenne")
    b.el(okret(300, BLUE), 360, 560, to, a="sl", idle="float", z=5)
    b.el(okret(300, RED, flip=True), 1560, 560, to + 0.2, a="sr", idle="float", z=5, snd=False)
    ta = A(2, "Armaty")
    b.el(armata(170, BLUE), 600, 720, ta, a="pop", z=6)
    b.el(f'<div style="transform:scaleX(-1)">{armata(170, RED)}</div>', 1320, 720, ta + 0.15, a="pop", z=6, snd=False)
    th = A(2, "Setki żołnierzy")
    for i in range(5):
        b.el(postac(70, "kepi", BLUE), 180 + 80 * i, 870, th + 0.06 * i, a="su", z=7, snd=i == 0)
    tz = A(2, "jeszcze więcej")
    for i in range(3):
        b.el(okret(170, RED, flip=True), 1290 + 190 * i, 860 - 30 * (i % 2), tz + 0.12 * i, a="sr", idle="float", z=7, snd=i == 0)
    b.el(stamp("?!", 70), 960, 830, tz + 0.5, a="stamp", z=9)
    bs.append(b)

    # ── 03 ──
    b = B(3, "O świnię.", "serio")
    t1 = A(3, "O świnię")
    b.el(swinka(400, mood="shock"), 960, 640, t1, a="zoom", idle="wig", z=5)
    tsr = A(3, "Serio")
    b.el(stamp("SERIO?", 90, Y), 480, 520, tsr, a="stamp", rot=-8, z=8)
    b.shake(tsr + 0.15, 9)
    t2 = A(3, "O świnię", occ=1)
    b.el(chyba(size=52), 1460, 800, t2 + 0.1, rot=7, z=9)
    bs.append(b)

    # ── 04 ──
    b = B(4, "Wojna o świnię", "tak to się dziś nazywa", color=P)
    b.el(card(lab("OFIARY", 46, G) + f'<div class="big" style="font-size:200px;color:{Y}">1</div>', 460, 420, border=Y), 520, 620, A(4, "Wojna, w której") - 0.1, a="sl", rot=-3, z=5)
    tz = A(4, "zginęła tylko")
    b.el(swinka(300, mood="happy", halo=True), 1300, 640, tz, a="su", idle="float", z=6)
    b.el(pill("TYLKO ŚWINIA", 40), 1300, 900, tz + 0.5, rot=2, z=8)
    b.sfx("ding", tz + 0.4, 1300)
    bs.append(b)

    # ── 05 SPORNA WYSPA ──
    MX, MY = 960, 640
    b = B(5, "Najpierw mapa", "wyspy między dwoma brzegami", src="źródło: NPS San Juan Island, Library of Congress")
    tm = A(5, "Najpierw mapa")
    b.el(mapa(labels=False, others=False), MX, MY, tm, a="zoom", z=3)
    b.el(f'<div style="width:{MW}px;height:{MH}px">{mapa()}</div>', MX, MY, A(5, "brytyjską wtedy"), a="fade", z=4, snd=False)
    b.el(tag("USA", BLUE, 34), 1560, 320, A(5, "amerykańskim wybrzeżem"), a="sr", z=7)
    b.el(tag("WYSPA VANCOUVER: BRYTYJSKA", RED, 30), 560, 320, A(5, "brytyjską wtedy"), a="sl", z=7)
    tg = A(5, "grupka wysp")
    b.el(f'<div style="width:220px;height:300px;border:6px dashed {Y};border-radius:40px"></div>', 1000, 640, tg, a="pop", z=6)
    tj = A(5, "San Juan")
    b.el(ypill("SAN JUAN", 40), 920, 830, tj, rot=-3, z=8)
    b.draw("M920 790 L920 660", tj + 0.1, 0.3, color=Y, w=8, x=920)
    bs.append(b)

    # ── 06 ──
    b = B(6, "Traktat z 1846 roku", "granica środkiem kanału", src="źródło: NPS, Library of Congress")
    tt = A(6, "traktat o granicy")
    b.el(zwoj(760, 470, "TRAKTAT 1846", "granica biegnie…"), 960, 620, A(6, "W 1846") + 0.2, a="drop", rot=-2, z=5)
    b.el(postac(210, "top", BLUE), 330, 640, A(6, "Amerykanie"), a="sl", z=6)
    b.el(postac(210, "bicorne", RED), 1600, 640, A(6, "Brytyjczycy"), a="sr", z=6)
    b.el(ypill("PODPISUJĄ", 36), 960, 930, tt, rot=-2, z=9)
    tk = A(6, "środkiem kanału")
    b.el(f'<div class="big" style="font-size:54px;color:{Y};text-transform:none;text-shadow:0 6px 0 #000">„…środkiem kanału…”</div>', 960, 680, tk, a="stamp", rot=-2, z=8)
    b.draw("M680 730 Q960 760 1240 730", tk + 0.4, 0.6, color=Y, w=10, x=960)
    b.el(T("między kontynentem a wyspą Vancouver", 30, "#3b3527", "font-weight:700"), 960, 780, A(6, "który oddziela"), a="fade", z=8, snd=False)
    bs.append(b)

    # ── 07 ──
    b = B(7, "Brzmi prosto", "tylko że kanały są dwa", src="źródło: NPS, Library of Congress")
    b.el(mapa(), MX, MY, b.start + 0.15, a="fade", z=3, snd=False)
    td = A(7, "kanały są dwa")
    b.el(big("2", 160, Y), 1680, 460, td, a="stamp", rot=-8, z=8)
    th = A(7, "Jeden bliżej wyspy")
    b.el(kanal(HARO, "#fff"), MX, MY, th, a="wipeu", z=5)
    b.el(pill("KANAŁ 1", 32), 650, 360, th + 0.2, rot=-4, z=7)
    tr = A(7, "drugi bliżej lądu")
    b.el(kanal(ROSA, "#fff"), MX, MY, tr, a="wipeu", z=5)
    b.el(pill("KANAŁ 2", 32), 1270, 360, tr + 0.2, rot=4, z=7)
    tp = A(7, "pomiędzy nimi")
    b.el(big("?", 200, P), 920, 620, tp, a="pop", idle="wig", z=8)
    b.shake(tp + 0.2, 7)
    bs.append(b)

    # ── 08 ──
    b = B(8, "Czyja wyspa?", "każdy liczy po swojemu", src="źródło: NPS, Library of Congress")
    b.el(mapa(), MX, MY, b.start + 0.1, a="fade", z=3, snd=False)
    tb = A(8, "Brytyjczycy mówią")
    b.el(kanal(ROSA, RED, 14, "1 0"), MX, MY, A(8, "bliżej lądu"), a="wipeu", z=5)
    b.el(f'<div style="width:90px;height:60px;background:{RED};border-radius:14px;border:5px solid #fff"></div>', 920, 640, A(8, "nasza"), a="pop", z=6)
    b.el(card(big("NASZA!", 70, RED), 340, 140, border=RED), 1660, 420, A(8, "nasza"), a="sr", rot=4, z=8, out=A(8, "Amerykanie") - 0.1, oa="right")
    ta = A(8, "Amerykanie")
    b.el(kanal(HARO, BLUE, 14, "1 0"), MX, MY, A(8, "bliżej wyspy"), a="wipeu", z=5)
    b.el(f'<div style="width:90px;height:60px;background:{BLUE};border-radius:14px;border:5px solid #fff"></div>', 920, 640, A(8, "nasza", occ=1), a="pop", z=7)
    b.el(card(big("NASZA!", 70, BLUE), 340, 140, border=BLUE), 260, 420, A(8, "nasza", occ=1), a="sl", rot=-4, z=8)
    tk = A(8, "Klasyka")
    b.el(ypill("KLASYKA", 50), 960, 900, tk, rot=-3, z=9)
    b.el(chyba(size=36), 1260, 920, tk + 0.3, rot=6, z=10)
    bs.append(b)

    # ── 09 ──
    b = B(9, "Wszyscy naraz", "jedna wyspa, dwóch gospodarzy", src="źródło: NPS, The Canadian Encyclopedia")
    isl = ('<svg width="1500" height="520" viewBox="0 0 1500 520" style="overflow:visible;display:block"><path d="M0 470 Q750 430 1500 470 V520 H0 Z" fill="#1d3b57"/>'
           f'<g filter="url(#stk)"><path d="M60 470 Q160 150 750 120 Q1340 150 1440 470 Z" fill="#3e6b37"/></g></svg>')
    b.el(isl, 960, 700, b.start + 0.15, a="su", z=2)
    tk = A(9, "Kompania Zatoki")
    fence = '<svg width="500" height="90" viewBox="0 0 500 90"><path d="M0 34 H500 M0 70 H500" stroke="#a8743a" stroke-width="8"/>' + "".join(f'<rect x="{10 + 96 * i}" y="10" width="14" height="80" fill="#7a4a22"/>' for i in range(6)) + '</svg>'
    b.el(fence, 620, 760, tk, a="wipe", z=4)
    for i, (x, y) in enumerate([(480, 690), (640, 660), (780, 700), (560, 600)]):
        b.el(owca(120), x, y, A(9, "farmę owiec") + 0.1 * i, a="drop", idle="bob", z=5, snd=i == 0)
    b.el(tag("FARMA KOMPANII", RED, 30), 380, 540, A(9, "farmę owiec"), a="pop", rot=-3, z=7)
    tg = A(9, "garstka Amerykanów")
    for i, x in enumerate([1180, 1340, 1500]):
        b.el(chatka(140, BLUE), x, 650 + 20 * (i % 2), tg + 0.12 * i, a="drop", z=5, snd=i == 0)
    b.el(tag("OSADNICY", BLUE, 30), 1560, 540, tg + 0.2, a="pop", rot=3, z=7)
    tu = A(9, "Dla uczciwości")
    b.el(card(lab("OSADNIKÓW", 28, G) + big("14–30", 96, Y) + T("różne źródła", 24, G), 380, 250, border=Y), 960, 420, tu, a="su", rot=-2, z=9)
    bs.append(b)

    # ── 10 STRZAŁ ──
    b = B(10, "15 czerwca 1859", "ogródek amerykańskiego farmera", src="źródło: NPS, HistoryLink, Smithsonian")
    b.el(kartka("15", "czerwiec", "1859", 240, RED), 300, 560, A(10, "Piętnasty"), a="drop", rot=-4, z=6)
    tf = A(10, "Amerykański farmer")
    b.el(postac(170, "farmer", BLUE), 640, 640, tf, a="sl", z=6)
    tg = A(10, "do ogródka")
    soil = '<svg width="900" height="200" viewBox="0 0 900 200"><rect x="0" y="40" width="900" height="160" rx="30" fill="#4a3220"/>' + "".join(f'<path d="M{40 + 140 * i} 60 Q{110 + 140 * i} 30 {180 + 140 * i} 60" stroke="#6b4a2a" stroke-width="10" fill="none"/>' for i in range(6)) + '</svg>'
    b.el(soil, 1230, 860, tg, a="wipe", z=3)
    for i in range(5):
        b.el(ziemniak(80), 880 + 150 * i, 860 + (14 if i % 2 else -6), tg + 0.3 + 0.08 * i, a="pop", z=4, snd=i == 0)
    ts = A(10, "A tam świnia")
    b.el(swinka(260, dig=True), 1300, 690, ts, a="drop", idle="wig", z=6)
    b.el(tag("WŁASNOŚĆ KOMPANII", RED, 28), 1300, 470, A(10, "Należy do"), a="pop", rot=4, z=8)
    b.el(stamp("ZIEMNIAKI!", 56), 1620, 560, A(10, "ryje mu"), a="stamp", rot=-6, z=9)
    bs.append(b)

    # ── 11 ──
    b = B(11, "Nie pierwszy raz", "cierpliwość: zero", src="źródło: NPS, Smithsonian")
    tp = A(11, "podobno")
    b.el(card(lab("WIZYTA", 36, G) + big("KOLEJNA", 74, Y), 400, 240, border=Y), 420, 520, tp, a="sl", rot=-3, z=6)
    b.el(chyba("(podobno)", 34, "#3a4450"), 420, 720, tp + 0.4, rot=-4, z=7)
    tm = A(11, "Farmer ma dość")
    b.el(postac(160, "farmer", BLUE, angry=True), 960, 640, tm, a="pop", z=6)
    b.el(strzelba(380), 1050, 840, A(11, "Bierze strzelbę"), a="sl", rot=-8, z=7)
    ts = A(11, "Strzał.")
    b.el(big("BUM!", 140, RED), 1520, 470, ts, a="stamp", rot=8, z=9)
    b.shake(ts + 0.1, 13); b.flash.append(ts + 0.05)
    b.el(swinka(220, dig=True), 1500, 720, b.start + 0.4, a="pop", z=5, out=ts + 0.1, oa="right", od=0.45)
    b.el(swinka(170, mood="x", halo=True), 1520, 760, A(11, "Świnia nie żyje") - 0.1, a="su", idle="float", z=6)
    bs.append(b)

    # ── 12 ──
    b = B(12, "Ile za świnię?", "negocjacje", src="źródło: The Canadian Encyclopedia, NPS, Smithsonian")
    b.el(postac(160, "farmer", BLUE), 300, 640, b.start + 0.2, a="sl", z=6)
    b.el(card(big("ZAPŁACĘ", 56, "#fff"), 330, 120), 300, 400, A(12, "zapłacę"), a="pop", rot=-3, z=7)
    t10 = A(12, "dziesięć dolarów")
    b.el(banknot("10 $", 300), 780, 600, t10, a="drop", rot=-6, z=6)
    b.el(T("według części źródeł", 28, G, "font-weight:700"), 780, 760, A(12, "Według części"), a="fade", z=6, snd=False)
    t100 = A(12, "chce stu")
    b.el(banknot("100 $", 360, "#e3c75a"), 1360, 590, t100, a="stamp", rot=5, z=7)
    b.el(tag("KOMPANIA", RED, 30), 1360, 400, t100 - 0.3, a="pop", z=7)
    b.draw("M930 640 Q1050 560 1160 600", t100 + 0.2, 0.4, color=RED, w=10, x=1050)
    b.el(stamp("×10", 56), 1360, 830, t100 + 0.5, a="stamp", rot=-6, z=9)
    b.shake(t100 + 0.6, 7)
    bs.append(b)

    # ── 13 ──
    b = B(13, "Odpowiedź Kompanii", "według relacji", src="źródło: Library of Congress, Modern Farmer")
    tr = A(13, "Według relacji")
    b.el(chyba("(według relacji)", 32, "#3a4450"), 1550, 330, tr, rot=4, z=9)
    tq = A(13, "to był pana")
    bubble = (f'<div style="width:1120px;background:#fbf8f0;color:#111;border-radius:40px;padding:34px 46px;box-sizing:border-box;box-shadow:0 12px 0 #000;'
              f'font-weight:800;font-size:46px;line-height:1.2;font-style:italic;position:relative">„To był pana problem, żeby trzymać <span style="background:{Y}">ziemniaki</span> z dala od mojej <span style="background:#f6b8cc">świni</span>.”'
              f'<div style="position:absolute;left:120px;bottom:-40px;width:0;height:0;border-left:30px solid transparent;border-right:30px solid transparent;border-top:44px solid #fbf8f0"></div></div>')
    b.el(bubble, 900, 500, tq, a="pop", z=6)
    tz = A(13, "Ziemniaki z dala")
    b.el(ziemniak(150, legs=True), 1000, 820, tz, a="sr", idle="drive", z=7)
    b.el(swinka(170), 1360, 810, tz + 0.2, a="sr", idle="bob", z=6)
    b.el(T("?", 90, P, "font-weight:900"), 1360, 640, tz + 0.5, a="pop", z=8)
    tl = A(13, "Logika poziom")
    b.el(ypill("LOGIKA: POZIOM MISTRZ", 44), 520, 830, tl, rot=-3, z=9)
    b.el(chyba(size=34), 520, 940, tl + 0.4, rot=4, z=10)
    bs.append(b)

    # ── 14 ──
    b = B(14, "Robi się gorąco", "areszt? broń?", src="źródło: NPS, HistoryLink, The Canadian Encyclopedia")
    to = A(14, "Farmer odmawia")
    b.el(stamp("NIE PŁACĘ", 70), 400, 450, to, a="stamp", rot=-6, z=8)
    ta = A(14, "grożą mu aresztem")
    b.el(kajdanki(240), 400, 700, ta, a="drop", rot=-10, idle="sway", z=6)
    b.el(tag("BRYTYJCZYCY: AREŠZT?".replace("Š", "S"), RED, 28), 400, 880, ta + 0.2, a="pop", z=7)
    tb = A(14, "chwytają za broń")
    for i, x in enumerate([900, 1080, 1260]):
        b.el(postac(130, "farmer", BLUE, angry=True), x, 640, tb + 0.1 * i, a="su", z=6, snd=i == 0)
        b.el(f'<div style="transform:rotate(-60deg)">{strzelba(200)}</div>', x + 50, 600, tb + 0.15 + 0.1 * i, a="pop", z=7, snd=False)
    tw = A(14, "ochronę wojska")
    b.el(koperta(280, "POMOCY!", BLUE), 1580, 560, tw, a="sr", rot=8, idle="float", z=8)
    b.draw("M1300 760 Q1500 820 1640 700", tw + 0.2, 0.5, color=Y, w=8, dash="14 12", x=1500)
    bs.append(b)

    # ── 15 ESKALACJA ──
    b = B(15, "Wojsko przychodzi", "27 lipca 1859", src="źródło: NPS, HistoryLink")
    b.el(kartka("27", "lipiec", "1859", 220, BLUE), 260, 520, A(15, "Dwudziestego"), a="drop", rot=-5, z=6)
    shore = '<svg width="1920" height="300" viewBox="0 0 1920 300"><rect x="0" y="80" width="1920" height="220" fill="#1d3b57"/><path d="M0 120 Q300 60 700 110 L700 300 L0 300 Z" fill="#3e6b37"/></svg>'
    b.el(shore, 960, 930, b.start + 0.1, a="su", z=2, snd=False)
    tl = A(15, "ląduje kapitan")
    b.el(lodka(380, BLUE), 1300, 820, tl - 0.3, a="sr", idle="float", z=5)
    b.el(postac(240, "kepi", BLUE), 780, 630, A(15, "George Pickett") - 0.2, a="drop", z=7)
    b.el(tag("KPT. GEORGE PICKETT (RYSUNEK)", BLUE, 28), 780, 380, A(15, "George Pickett"), a="pop", z=8)
    tc = A(15, "Około sześćdziesięciu")
    b.el(card(lab("ŻOŁNIERZY", 30, G) + f'<div class="big" style="font-size:120px;color:{Y}">~{cnt(b, 0, 60, tc, 0.9)}</div>', 340, 240, border=BLUE), 1500, 470, tc - 0.1, a="pop", rot=3, z=8)
    bs.append(b)

    # ── 16 ──
    b = B(16, "Zostajemy", "obóz przy przystani", src="źródło: NPS, HistoryLink")
    pier = '<svg width="700" height="160" viewBox="0 0 700 160"><rect x="0" y="40" width="700" height="34" fill="#8a6038"/>' + "".join(f'<rect x="{30 + 110 * i}" y="74" width="18" height="86" fill="#5a3b22"/>' for i in range(7)) + '</svg>'
    b.el('<div style="width:900px;height:150px;background:#1d3b57;border-radius:20px"></div>', 1150, 880, b.start + 0.1, a="fade", z=2, snd=False)
    b.el(pier, 1150, 840, A(16, "przy przystani"), a="wipe", z=3)
    tr = A(16, "rozbija obóz")
    for i, x in enumerate([380, 600, 820]):
        b.el(namiot(190, BLUE), x, 720 - 20 * (i % 2), tr + 0.12 * i, a="drop", z=5, snd=i == 0)
    b.el(stamp("NIE RUSZAMY SIĘ", 60, BLUE), 600, 440, A(16, "nie zamierza"), a="stamp", rot=-4, z=8)
    tw = A(16, "Wszystko przez")
    b.el(swinka(180, halo=True, mood="happy"), 1640, 420, tw, a="pop", idle="float", z=7)
    tp = A(16, "Przypominam")
    b.el(ypill("PRZYPOMINAM: PRZEZ ŚWINIĘ", 42), 1260, 600, tp, rot=-2, z=9)
    bs.append(b)

    # ── 17 ──
    b = B(17, "Gubernator jest wściekły", "odpowiedź Brytyjczyków", src="źródło: NPS, HistoryLink")
    tg = A(17, "Gubernator")
    b.el(postac(200, "top", RED, angry=True), 360, 620, tg, a="sl", idle="jit", z=6)
    b.el(tag("GUB. JAMES DOUGLAS (RYSUNEK)", RED, 26), 360, 380, A(17, "James Douglas"), a="pop", z=8)
    for i, (x, y) in enumerate([(300, 430), (420, 420)]):
        b.el('<svg width="70" height="90" viewBox="0 0 70 90"><path d="M35 90 Q10 60 35 40 Q60 20 35 0" stroke="#cfd6df" stroke-width="12" fill="none" stroke-linecap="round"/></svg>',
             x, y, A(17, "jest wściekły") + 0.1 * i, a="su", idle="float", z=7, snd=False)
    tw = A(17, "Wysyła okręty")
    for i in range(3):
        b.el(okret(240, RED, flip=True), 920 + 260 * i, 520 + 50 * (i % 2), tw + 0.15 * i, a="sr", idle="float", z=5, snd=i == 0)
    tr = A(17, "Rozkaz")
    b.el(zwoj(620, 280, "ROZKAZ", "usunąć Amerykanów"), 1060, 790, tr, a="su", rot=2, z=8)
    tb = A(17, "bez walki")
    b.el(ypill("…ALE BEZ WALKI (JEŚLI SIĘ DA)", 36), 940, 950, tb, rot=-2, z=9)
    bs.append(b)

    # ── 18 ──
    b = B(18, "Pod koniec sierpnia", "obie strony dosyłają", src="źródło: NPS, HistoryLink")
    ta = A(18, "Amerykanie dosyłają")
    for i in range(4):
        b.el(postac(80, "kepi", BLUE), 160 + 90 * i, 450, ta + 0.08 * i, a="sl", z=6, snd=i == 0)
    b.el(T("→", 70, BLUE, "font-weight:900"), 560, 450, ta + 0.4, a="pop", z=6, snd=False)
    tb = A(18, "Brytyjczycy dosyłają")
    b.el(okret(200, RED, flip=True), 1500, 440, tb, a="sr", idle="float", z=6)
    b.el(okret(200, RED, flip=True), 1720, 470, tb + 0.15, a="sr", idle="float", z=6, snd=False)
    b.el(T("←", 70, RED, "font-weight:900"), 1300, 450, tb + 0.4, a="pop", z=6, snd=False)
    tc = A(18, "czterystu")
    b.el(card(lab("AMERYKANÓW", 30, G) + f'<div class="big" style="font-size:130px;color:{Y}">{cnt(b, 0, 461, tc, 1.2)}</div>', 420, 250, border=BLUE), 960, 470, tc - 0.1, a="pop", z=8)
    ta2 = A(18, "czternaście armat")
    b.el(wal(900), 860, 880, A(18, "ziemnym wałem"), a="su", z=6)
    for i in range(14):
        b.el(armata(80, BLUE), 455 + 62 * i, 780, ta2 + 0.05 * i, a="pop", z=5, snd=i % 5 == 0)
    b.el(ypill("14 ARMAT", 40), 1500, 700, ta2 + 0.8, rot=4, z=9)
    bs.append(b)

    # ── 19 ──
    b = B(19, "A na wodzie", "pięć brytyjskich okrętów", src="źródło: NPS, HistoryLink, Smithsonian, The Canadian Encyclopedia")
    sea = '<div style="width:1920px;height:520px;background:linear-gradient(#1d3b57,#132a40)"></div>'
    b.el(sea, 960, 820, b.start + 0.1, a="su", z=1, snd=False)
    tp = A(19, "pięć brytyjskich")
    for i in range(5):
        b.el(okret(270, RED, flip=True), 250 + 355 * i, 690 + (40 if i % 2 else 0), tp + 0.12 * i, a="su", idle="float", z=4 + i % 2, snd=i % 2 == 0)
    tt = A(19, "tłumy ludzi")
    b.el(ypill("TŁUMY LUDZI", 46), 520, 420, tt, rot=-2, z=8)
    tu = A(19, "Dla uczciwości")
    scale = (f'<div style="display:flex;gap:30px;align-items:center">{card(big("1000+", 80, "#fff"), 300, 150)}'
             f'<div class="big" style="font-size:70px;color:{G}">…</div>{card(big("2000+", 80, Y), 300, 150, border=Y)}</div>')
    b.el(scale, 1300, 400, tu, a="su", z=9)
    b.el(T("różne źródła, różne liczby", 30, G, "font-weight:700"), 1300, 510, A(19, "od ponad"), a="fade", z=9, snd=False)
    bs.append(b)

    # ── 20 ──
    b = B(20, "Wystarczy iskra", "jeden strzał = wojna")
    b.el(bomba(300), 700, 650, b.start + 0.2, a="drop", z=5)
    tn = A(20, "jeden nerwowy")
    b.draw("M840 520 Q980 420 1120 520 T1400 520", tn, 1.6, color=Y, w=12, dash="18 12", x=1100)
    b.el('<svg width="90" height="90" viewBox="-45 -45 90 90"><circle r="30" fill="#ff9a3b" filter="url(#glow)"/><circle r="14" fill="#fff6c8"/></svg>', 1400, 520, tn, a="pop", idle="pulse", z=7, snd=False)
    b.el(zegar(200, RED), 1560, 760, A(20, "Jeden strzał"), a="pop", idle="jit", z=6)
    tw = A(20, "I masz wojnę")
    b.el(stamp("WOJNA", 100), 760, 880, tw, a="stamp", rot=-5, z=9)
    b.shake(tw + 0.2, 10)
    to = A(20, "O świnię")
    b.el(swinka(170, mood="shock"), 1170, 760, to - 0.1, a="pop", z=8)
    b.el(chyba("„to nie ja”", 34), 1170, 910, to + 0.2, rot=4, z=10)
    bs.append(b)

    # ── 21 ZWROT ──
    b = B(21, "Przypływa admirał", "kontradmirał Robert Baynes", src="źródło: NPS, The Canadian Encyclopedia")
    tw = A(21, "przypływa")
    b.el(okret(560, RED), 1300, 640, tw - 0.1, a="sr", idle="float", z=4)
    b.el(postac(150, "bicorne", RED), 1110, 600, A(21, "kontradmirał"), a="drop", z=6)
    b.el(tag("ADM. ROBERT BAYNES (RYSUNEK)", RED, 26), 1300, 330, A(21, "Robert Baynes"), a="pop", z=8)
    tg = A(21, "Gubernator chce")
    b.el(postac(160, "top", RED, angry=True), 380, 640, tg, a="sl", z=6)
    b.el(card(T("WSZYSCY<br>NA LĄD!", 50, "#fff", "font-weight:900;font-style:italic;text-align:center"), 340, 180), 420, 420, A(21, "zeszli na ląd") - 0.3, a="pop", rot=-3, z=8)
    b.draw("M520 700 Q760 740 1000 640", A(21, "zeszli na ląd"), 0.5, color=Y, w=9, x=760)
    bs.append(b)

    # ── 22 ──
    b = B(22, "Odpowiedź admirała", "mniej więcej tak", src="źródło: NPS, The Canadian Encyclopedia")
    b.el(postac(220, "bicorne", RED), 300, 660, b.start + 0.2, a="sl", z=6)
    tq = A(22, "nie wciągnę")
    quote = (f'<div style="width:1180px;background:#fbf8f0;color:#111;border-radius:40px;padding:40px 54px;box-sizing:border-box;box-shadow:0 12px 0 #000;'
             f'font-weight:800;font-style:italic;font-size:58px;line-height:1.18">„Nie wciągnę dwóch wielkich narodów w wojnę przez <span style="background:{Y}">kłótnię o świnię</span>.”</div>')
    b.el(quote, 1090, 600, tq, a="pop", z=7)
    b.el(T("(tłumaczenie)", 28, G, "font-weight:700"), 1500, 850, tq + 0.5, a="fade", z=7, snd=False)
    tk = A(22, "kłótnię o świnię")
    b.el(swinka(150, mood="happy"), 640, 880, tk, a="pop", idle="bob", z=8)
    b.shake(tk + 0.2, 6)
    bs.append(b)

    # ── 23 ──
    b = B(23, "Zdrowy rozsądek", "ma swojego bohatera")
    b.el(postac(240, "bicorne", RED), 760, 640, b.start + 0.2, a="pop", z=6)
    tn = A(23, "Najrozsądniejszy")
    medal = (f'<svg width="200" height="280" viewBox="-70 -130 140 200" style="overflow:visible;display:block"><path d="M-40 -130 L-8 0 M40 -130 L8 0" stroke="{BLUE}" stroke-width="26"/>'
             f'<g filter="url(#stk)"><circle cx="0" cy="22" r="50" fill="{Y}"/></g><text x="0" y="36" text-anchor="middle" font-family="Poppins" font-weight="900" font-size="40" fill="#7a5a00">1.</text></svg>')
    b.el(medal, 1240, 560, tn, a="drop", idle="sway", z=7)
    b.el(ypill("ZDROWY ROZSĄDEK", 44), 1240, 830, tn + 0.4, rot=-3, z=8)
    ts = A(23, "Szacunek")
    b.el(emo("🫡", 110), 400, 460, ts, a="pop", idle="wig", z=8)
    b.el(swinka(150, mood="happy"), 1580, 560, ts + 0.2, a="su", idle="bob", z=8)
    bs.append(b)

    # ── 24 ──
    b = B(24, "Tymczasem w Waszyngtonie", "prezydent wysyła generała", src="źródło: NPS, HistoryLink, The Canadian Encyclopedia")
    tp = A(24, "prezydent James")
    b.el(postac(170, "top", BLUE), 330, 620, tp, a="sl", z=6)
    b.el(tag("PREZ. JAMES BUCHANAN (RYSUNEK)", BLUE, 24), 330, 400, tp + 0.3, a="pop", z=8)
    tg = A(24, "generała Winfielda")
    b.el(postac(200, "general", BLUE), 960, 620, tg - 0.3, a="pop", z=6)
    b.el(tag("GEN. WINFIELD SCOTT (RYSUNEK)", BLUE, 26), 960, 380, tg + 0.2, a="pop", z=8)
    b.el(T("dowódca całej armii", 30, G, "font-weight:700"), 960, 860, A(24, "dowódcę armii"), a="fade", z=7, snd=False)
    b.draw("M460 760 Q700 840 860 760", A(24, "wysyła na wyspę"), 0.5, color=Y, w=8, dash="14 12", x=660)
    tpz = A(24, "W październiku")
    b.el(kartka("X", "październik", "1859", 230, BLUE), 1520, 580, tpz, a="drop", rot=4, z=7)
    b.el(ypill("NA MIEJSCU", 40), 1520, 850, A(24, "jest na miejscu"), rot=-3, z=8)
    bs.append(b)

    # ── 25 ──
    b = B(25, "Rozmowy", "generał i gubernator", src="źródło: NPS, HistoryLink, Smithsonian")
    table = '<div style="width:900px;height:40px;background:#8a6038;border-radius:12px;box-shadow:0 10px 0 #000"></div>'
    b.el(table, 960, 760, b.start + 0.2, a="growx", z=4)
    b.el(postac(170, "general", BLUE), 640, 600, A(25, "Generał siada"), a="sl", z=5)
    b.el(postac(170, "top", RED), 1280, 600, A(25, "z gubernatorem"), a="sr", z=5)
    tw = A(25, "coś prostego")
    b.el(emo("🤝", 120), 960, 560, tw, a="pop", idle="wig", z=7)
    tm = A(25, "mały oddział")
    b.el(pill("MAŁY ODDZIAŁ", 32, f"border-color:{BLUE}"), 640, 880, tm, rot=-3, z=8)
    b.el(pill("MAŁY ODDZIAŁ", 32, f"border-color:{RED}"), 1280, 880, tm + 0.2, rot=3, z=8)
    tws = A(25, "Wyspa jest wspólna")
    b.el(ypill("WYSPA WSPÓLNA", 52), 960, 400, tws, rot=-2, z=9)
    b.el(T("…dopóki ktoś nie rozstrzygnie sporu", 32, G, "font-weight:700"), 960, 490, A(25, "dopóki"), a="fade", z=9, snd=False)
    bs.append(b)

    # ── 26 ──
    b = B(26, "Dwa obozy", "jedna wyspa, 12 lat", src="źródło: NPS, HistoryLink")
    isl = ('<svg width="560" height="640" viewBox="0 0 560 640" style="overflow:visible;display:block"><g filter="url(#stk)">'
           '<path d="M200 20 Q420 0 470 160 Q540 330 440 470 Q360 620 180 610 Q40 560 60 380 Q70 220 120 120 Q150 40 200 20 Z" fill="#3e6b37"/></g>'
           '<path d="M70 320 H500" stroke="#fff" stroke-width="5" stroke-dasharray="14 12" opacity=".6"/></svg>')
    b.el(isl, 560, 640, b.start + 0.15, a="zoom", s=0.8, z=3)
    ta = A(26, "na południu")
    b.el(namiot(120, BLUE), 520, 780, ta, a="drop", z=5)
    b.el(tag("AMERICAN CAMP · POŁUDNIE", BLUE, 24), 560, 935, ta + 0.2, a="pop", z=7)
    tb = A(26, "Brytyjczycy na północy")
    b.el(namiot(120, RED), 600, 480, tb, a="drop", z=5)
    b.el(tag("ENGLISH CAMP · PÓŁNOC", RED, 24), 560, 335, tb + 0.2, a="pop", z=7)
    tr = A(26, "Rok.")
    b.el(card(lab("LAT", 34, G) + f'<div class="big" style="font-size:200px;color:{Y}">{cnt(b, 1, 12, tr, A(26, "Razem") - tr + 0.3)}</div>', 420, 380, border=Y), 1250, 620, tr - 0.2, a="sr", z=6)
    b.el(zegar(150), 1640, 520, tr + 0.4, a="pop", idle="spin", z=6)
    tz = A(26, "dwanaście lat")
    b.el(stamp("12 LAT", 64, Y), 1600, 820, tz, a="stamp", rot=6, z=9)
    b.shake(tz + 0.15, 7)
    bs.append(b)

    # ── 27 NAJDZIWNIEJSZE ──
    b = B(27, "Najlepsze", "zamiast pilnowania: wizyty", src="źródło: Island Histories (San Juan Island), TheCollector")
    tr = A(27, "Według relacji")
    b.el(chyba("(według relacji)", 32, "#3a4450"), 1500, 330, tr, rot=4, z=9)
    to = A(27, "zaczęły się odwiedzać")
    b.el(postac(150, "kepi", BLUE), 300, 680, b.start + 0.3, a="sl", idle="bob", z=6)
    b.el(postac(150, "bicorne", RED), 1620, 680, b.start + 0.5, a="sr", idle="bob", z=6)
    ti = A(27, "na Czwarty Lipca")
    b.el(koperta(330, "4 LIPCA", BLUE), 820, 520, ti, a="sl", rot=-8, idle="float", z=7)
    b.draw("M420 600 Q620 420 700 500", ti - 0.1, 0.4, color=BLUE, w=8, dash="12 10", x=600)
    tk = A(27, "urodziny królowej")
    b.el(koperta(330, "URODZINY KRÓLOWEJ", RED), 1120, 760, tk, a="sr", rot=6, idle="float", z=8)
    b.draw("M1500 620 Q1350 820 1290 780", tk - 0.1, 0.4, color=RED, w=8, dash="12 10", x=1350)
    b.el(ypill("ŚWIĘTA RAZEM", 44), 1300, 910, tk + 0.6, rot=-2, z=9)
    bs.append(b)

    # ── 28 ──
    b = B(28, "Wojna na imprezy", "polecamy taką")
    tw = A(28, "Wojna, w której")
    b.el(tort(300), 960, 640, tw, a="drop", idle="breathe", z=6)
    b.el(postac(150, "kepi", BLUE, ), 580, 660, tw + 0.2, a="sl", idle="bob", z=5)
    b.el(postac(150, "bicorne", RED), 1340, 660, tw + 0.3, a="sr", idle="bob", z=5, snd=False)
    ti = A(28, "na imprezy")
    for i, (x, y, c) in enumerate([(420, 420, Y), (720, 360, P), (1220, 360, BLUE), (1520, 420, RED), (960, 330, "#fff")]):
        b.el(f'<div style="width:26px;height:46px;background:{c};border-radius:6px"></div>', x, y, ti + 0.05 * i, a="drop", rot=(i * 37) % 60 - 30, idle="spin", z=7, snd=i == 0)
    tp = A(28, "Polecam")
    b.el(ypill("POLECAM", 56), 760, 900, tp, rot=-3, z=9)
    b.el(chyba(size=38), 1100, 910, tp + 0.25, rot=5, z=10)
    bs.append(b)

    # ── 29 ──
    b = B(29, "Ktoś z zewnątrz", "rozjemca", src="źródło: NPS, HistoryLink, The Canadian Encyclopedia")
    tt = A(29, "Na mocy traktatu")
    b.el(zwoj(640, 300, "TRAKTAT 1871", "kto rozstrzygnie spór?"), 470, 560, tt, a="drop", rot=-3, z=5)
    tc = A(29, "niemiecki cesarz")
    b.el(postac(220, "pickel", "#2b2f36"), 1260, 600, tc - 0.2, a="pop", z=6)
    b.el(tag("CESARZ WILHELM I (RYSUNEK)", Y, 28), 1260, 360, tc + 0.3, a="pop", z=8)
    b.el(mlotek(200), 1640, 640, A(29, "rozjemcą"), a="drop", rot=-6, z=7)
    b.el(f'<div style="display:flex;gap:16px"><div style="width:90px;height:56px;background:{BLUE};border-radius:12px;border:5px solid #fff"></div><div style="width:90px;height:56px;background:{RED};border-radius:12px;border:5px solid #fff"></div></div>',
         470, 820, A(29, "dostaje ktoś"), a="pop", z=6)
    bs.append(b)

    # ── 30 ──
    b = B(30, "Wyrok z Genewy", "21 października 1872", src="źródło: NPS, HistoryLink, Library of Congress")
    te = A(30, "trzem ekspertom")
    for i in range(3):
        b.el(postac(110, "none", "#5c6470"), 260 + 150 * i, 520, te + 0.12 * i, a="drop", z=6, snd=i == 0)
    b.el(tag("GENEWA · PRAWIE ROK", Y, 28), 410, 360, A(30, "w Genewie"), a="pop", z=7)
    b.el(kartka("21", "październik", "1872", 230, RED), 410, 820, A(30, "Dwudziestego"), a="drop", rot=-4, z=7)
    td = A(30, "zapada decyzja")
    b.el(mapa(), 1280, 660, td - 0.2, a="zoom", z=3)
    tg = A(30, "Granica idzie")
    b.el(kanal(HARO, Y, 16, "1 0"), 1280, 660, tg, a="wipeu", z=5)
    ts = A(30, "San Juan jest")
    b.el(f'<div style="width:{MW}px;height:{MH}px">{mapa(sj=BLUE)}</div>', 1280, 660, ts - 0.1, a="fade", z=4, snd=False)
    b.el(stamp("USA", 80, BLUE), 1300, 640, ts + 0.3, a="stamp", rot=-6, z=9)
    b.shake(ts + 0.45, 9); b.sfx("ding", ts + 0.5, 1300)
    bs.append(b)

    # ── 31 ──
    b = B(31, "Koniec okupacji", "i jeszcze jedno", src="źródło: NPS, HistoryLink, Smithsonian")
    tl = A(31, "W listopadzie")
    b.el(kartka("XI", "listopad", "1872", 220, RED), 300, 540, tl, a="drop", rot=-4, z=6)
    b.el(okret(330, RED), 900, 600, tl + 0.3, a="pop", z=5, out=A(31, "A kapitan") - 0.4, oa="right", od=0.9)
    b.el(ypill("PA PA", 44), 960, 420, A(31, "odpływają"), rot=-3, z=7, out=A(31, "A kapitan") - 0.2, oa="up")
    tk = A(31, "A kapitan")
    b.el(postac(220, "kepi", BLUE, gray=True), 1240, 640, tk, a="fade", z=6)
    b.el(tag("PICKETT · PÓŹNIEJ GENERAŁ KONFEDERACJI", "#9aa0a8", 26), 1240, 380, A(31, "został generałem"), a="fade", z=8)
    tg = A(31, "Ale to już")
    b.gray.append([tk - 0.2, tk + 0.8, 0, 0.85])
    b.dim.append([tg - 0.2, tg + 0.8, 0, 0.35])
    b.el(T("inna, dużo smutniejsza historia", 40, "#cfd6df", "font-weight:700;font-style:italic"), 1240, 900, tg + 0.3, a="fade", z=40, snd=False)
    bs.append(b)

    # ── 32 KONIEC ──
    b = B(32, "Bilans", "dwanaście lat sporu")
    td = A(32, "Dwa mocarstwa")
    tn = A(32, "Nie wiem.")
    b.el(f'<div style="display:flex;gap:20px">{okret(180, BLUE)}{okret(180, RED, flip=True)}</div>', 600, 470, td, a="sl", z=5, out=tn - 0.2, oa="left")
    tally = (f'<div style="background:#fbf8f0;color:#111;border-radius:20px;box-shadow:0 12px 0 #000;padding:26px 46px;font-family:Poppins;width:620px;box-sizing:border-box">'
             f'<div style="font-weight:900;font-style:italic;font-size:54px;border-bottom:6px solid #111;margin-bottom:12px">BILANS</div>'
             f'<div style="font-weight:800;font-size:46px;display:flex;justify-content:space-between"><span>LUDZIE</span><span style="color:{GREEN}">0</span></div>'
             f'<div style="font-weight:800;font-size:46px;display:flex;justify-content:space-between"><span>ŚWINIE</span><span style="color:{RED}">1</span></div>'
             f'<div style="font-weight:800;font-size:46px;display:flex;justify-content:space-between"><span>ZIEMNIAKI</span><span style="color:#999">?</span></div></div>')
    b.el(tally, 1340, 620, A(32, "ani jednej"), a="sr", rot=2, z=6, out=tn - 0.2, oa="right")
    b.el(swinka(160, halo=True, mood="happy"), 1640, 400, A(32, "Jedna świnia"), a="pop", idle="float", z=8, out=tn - 0.2, oa="pop")
    b.el(ziemniak(110), 1080, 400, A(32, "trochę ziemniaków"), a="pop", z=8, out=tn - 0.2, oa="pop")
    tq = A(32, "Dziwna historia?")
    b.el(big("?", 200, P), 560, 780, tq, out=tn, oa="pop", od=0.2, idle="wig", z=8)
    tb = A(32, "Ale bangla")
    b.el(big("NIE WIEM,", 150), 960, 540, tn + 0.05, a="stamp", z=9)
    b.shake(tn + 0.25, 6)
    b.el(big("ALE BANGLA", 150, Y), 960, 700, tb, a="stamp", z=9)
    b.shake(tb + 0.2, 12); b.flash.append(tb + 0.2); b.punch.append([tb + 0.2, 0.03])
    b.el(chyba(size=52), 1480, 830, tb + 0.45, rot=-8, z=10)
    b.el(swinka(150, mood="happy"), 420, 840, tb + 0.3, rot=-6, idle="bob", z=9)
    bs.append(b)

    # ── 33 ──
    b = B(33, "Następny odcinek", "kradzież Mona Lisy")
    tw = A(33, "Wyślij to")
    tn = A(33, "A w następnym")
    b.el(ypill("WYŚLIJ TO KOMUŚ", 52), 960, 380, tw, rot=-2, out=tn, oa="up", od=0.3)
    b.el(postac(150, "none", BLUE, angry=True), 600, 680, A(33, "pokłócić"), a="sl", out=tn, oa="left", od=0.3)
    b.el(postac(150, "none", RED, angry=True), 1320, 680, A(33, "pokłócić") + 0.1, a="sr", out=tn, oa="right", od=0.3, snd=False)
    b.el(card(T("KTO POTRAFI SIĘ POKŁÓCIĆ<br>O DROBIAZG", 44, "#fff", "font-weight:900;font-style:italic;text-align:center"), 680, 190), 960, 900, A(33, "kto potrafi"), rot=1, out=tn, oa="down", od=0.3)
    b.el(ziemniak(90), 960, 640, A(33, "drobiazg"), a="pop", idle="wig", out=tn, oa="pop", od=0.25)
    ti = tn + 0.15
    b.el(rama(340, 420), 960, 590, ti, a="drop", z=5)
    b.el(latarka(240), 600, 560, A(33, "ukradziono"), a="sl", rot=8, idle="sway", z=7)
    b.el(ypill("JAK UKRADZIONO MONA LISĘ?", 46), 960, 880, A(33, "ukradziono"), rot=-2, z=9)
    b.el(T("…i dlaczego dzięki temu stała się sławna", 32, G, "font-weight:700"), 960, 965, A(33, "stała się sławna") - 0.6, a="fade", z=9, snd=False)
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
