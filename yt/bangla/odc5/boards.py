"""33 plansze „Dziwne historie #5: kradzież Mona Lisy” (Nie wiem, ale bangla).
Wszystkie rysunki własne (SVG/HTML), pisane od nowa pod ten odcinek. Samego obrazu nigdy nie pokazujemy: zawsze pusta rama,
deska-prostokąt albo znak zapytania. Peruggia, Leonardo, Apollinaire, Picasso, Kafka, Brod i Napoleon to rysunkowe ikonki z podpisem,
bez podobizn. Hydraulika, antykwariusza i dyrektora Uffizi nie nazywamy z nazwiska."""
from engine import *

CH = {1: "<b>01</b>kradzież stulecia", 2: "<b>02</b>kto i co", 3: "<b>03</b>kradzież", 4: "<b>04</b>odkrycie",
      5: "<b>05</b>afera", 6: "<b>06</b>pusta ściana", 7: "<b>07</b>gdzie jest obraz?", 8: "<b>08</b>wpadka", 9: "<b>09</b>finał"}
SEC = {**{i: 1 for i in range(1, 5)}, **{i: 2 for i in range(5, 8)}, **{i: 3 for i in range(8, 14)}, **{i: 4 for i in range(14, 17)},
       **{i: 5 for i in range(17, 21)}, **{i: 6 for i in range(21, 24)}, **{i: 7 for i in range(24, 27)}, **{i: 8 for i in range(27, 31)},
       **{i: 9 for i in range(31, 34)}}
OUTRO = 6.5
GOLD, GOLD_D = "#d4a440", "#9b7425"
WALL = "#2a2d35"
WOOD, WOOD_D = "#8a6038", "#5a3b22"
SKIN = "#e8c39e"
BLUE = "#4d8dff"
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


def tag(txt, col=Y, size=30):
    """podpis ikonki postaci"""
    return (f'<div style="background:#0a0b0d;border:4px solid {col};border-radius:12px;padding:6px 18px;font-weight:900;font-style:italic;'
            f'font-size:{size}px;text-transform:uppercase;white-space:nowrap;box-shadow:0 6px 0 #000">{txt}</div>')


def bubble(txt, size=38, w=None):
    ww = f"width:{w}px;white-space:normal;" if w else "white-space:nowrap;"
    return (f'<div style="position:relative;background:#fff;color:#111;border-radius:30px;padding:16px 30px;font-weight:800;font-size:{size}px;'
            f'{ww}box-shadow:0 8px 0 #000;text-align:center">{txt}<div style="position:absolute;left:40px;bottom:-26px;width:0;height:0;'
            f'border-left:18px solid transparent;border-right:18px solid transparent;border-top:30px solid #fff"></div></div>')


def cnt(b, frm, to, t, du, fmt="#", x=960):
    b.sfx("ticks", t, x, du)
    return f'<span data-count="1" data-from="{frm}" data-to="{to}" data-t="__T{t}__" data-d="{du}" data-fmt="{fmt}">{fmt.replace("#", str(frm))}</span>'


def svgw(w, h, vb, inner, sticker=True):
    g = f'<g filter="url(#stk)">{inner}</g>' if sticker else inner
    return f'<svg width="{w}" height="{h}" viewBox="{vb}" style="overflow:visible;display:block">{g}</svg>'


# ─────────── rysunki (wszystkie nowe, pod ten odcinek) ───────────
def zlota_rama(w=320, h=420, inner="?", glow=False):
    """złota rama; inner: '?' (znak zapytania), 'pusto' (ciemne wnętrze), 'deska' (sylwetka deski)"""
    m = 34
    body = f'<rect x="{m}" y="{m}" width="{w - 2 * m}" height="{h - 2 * m}" fill="#15161a"/>'
    if inner == "?":
        body += f'<text x="{w / 2}" y="{h / 2 + 62}" text-anchor="middle" font-family="Poppins" font-weight="900" font-style="italic" font-size="{min(w, h) * 0.55:.0f}" fill="{P}">?</text>'
    elif inner == "deska":
        body += f'<rect x="{m + 18}" y="{m + 18}" width="{w - 2 * m - 36}" height="{h - 2 * m - 36}" rx="6" fill="{WOOD}"/>' + "".join(
            f'<path d="M{m + 30} {m + 50 + i * 60} Q{w / 2} {m + 30 + i * 60} {w - m - 30} {m + 54 + i * 60}" stroke="{WOOD_D}" stroke-width="5" fill="none"/>' for i in range(int((h - 2 * m - 60) / 60)))
    gl = f'<rect x="-14" y="-14" width="{w + 28}" height="{h + 28}" rx="12" fill="none" stroke="{Y}" stroke-width="8" filter="url(#glow)"/>' if glow else ""
    orn = "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="{GOLD_D}"/>' for x, y in [(m / 2, m / 2), (w - m / 2, m / 2), (m / 2, h - m / 2), (w - m / 2, h - m / 2)])
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="overflow:visible;display:block">{gl}<g filter="url(#stk)">'
            f'<rect x="0" y="0" width="{w}" height="{h}" rx="8" fill="{GOLD}"/></g><rect x="10" y="10" width="{w - 20}" height="{h - 20}" rx="4" fill="none" stroke="{GOLD_D}" stroke-width="5"/>{orn}{body}</svg>')


def sciana(w=420, h=500, glow=False, label=True):
    """pusta ściana z czterema haczykami"""
    hk = [(w * 0.3, h * 0.18), (w * 0.7, h * 0.18), (w * 0.3, h * 0.82), (w * 0.7, h * 0.82)]
    g = f'filter="url(#glow)"' if glow else ""
    hooks = "".join(f'<g {g}><path d="M{x:.0f} {y - 16:.0f} V{y + 6:.0f} Q{x:.0f} {y + 22:.0f} {x + 16:.0f} {y + 16:.0f}" stroke="{Y}" stroke-width="9" fill="none" stroke-linecap="round"/>'
                    f'<circle cx="{x:.0f}" cy="{y - 18:.0f}" r="7" fill="{Y}"/></g>' for x, y in hk)
    ghost = f'<rect x="{w * 0.2:.0f}" y="{h * 0.1:.0f}" width="{w * 0.6:.0f}" height="{h * 0.8:.0f}" fill="none" stroke="#4a4f5a" stroke-width="6" stroke-dasharray="18 14"/>'
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="overflow:visible;display:block"><g filter="url(#stk)">'
            f'<rect x="0" y="0" width="{w}" height="{h}" rx="10" fill="{WALL}"/></g>{ghost}{hooks}</svg>')


def glowy(n=12, w=900, col="#cfd6df", seed=1, wave=True):
    """kolejka głów-ikonek (od tyłu)"""
    import random
    r = random.Random(seed)
    s = ""
    for i in range(n):
        x = 40 + (w - 80) * i / max(1, n - 1); y = 60 + (r.uniform(-12, 12) if wave else 0)
        c = r.choice(["#cfd6df", "#aab3bf", "#e8e1cf", "#8f98a6"]) if col == "mix" else col
        s += f'<path d="M{x - 40:.0f} {y + 90:.0f} Q{x - 40:.0f} {y + 40:.0f} {x:.0f} {y + 40:.0f} Q{x + 40:.0f} {y + 40:.0f} {x + 40:.0f} {y + 90:.0f} Z" fill="{c}"/><circle cx="{x:.0f}" cy="{y:.0f}" r="28" fill="{c}"/>'
    return svgw(w, 160, f"0 -10 {w} 160", s)


def muzeum(w=560):
    cols = "".join(f'<rect x="{70 + i * 84}" y="150" width="34" height="190" fill="#e8e1cf"/>' for i in range(6))
    return svgw(w, w * 0.72, "0 0 560 400",
                f'<path d="M20 150 L280 30 L540 150 Z" fill="#cfc6ad"/><rect x="30" y="140" width="500" height="22" fill="#b9b09a"/>'
                f'{cols}<rect x="20" y="338" width="520" height="40" fill="#b9b09a"/>'
                f'<rect x="236" y="230" width="88" height="110" fill="#2b2f36"/>'
                f'<text x="280" y="122" text-anchor="middle" font-family="Poppins" font-weight="900" font-style="italic" font-size="38" fill="#2b2f36">LUWR</text>')


def ludzik(size=200, kind="fartuch", mood="ok", hold=None, gray=False):
    """postać-ikonka (bez podobizny). kind: fartuch, robotnik, leonardo, turysta, straznik, hydraulik, malarz, policjant,
    kapelusz, okulary, napoleon, krol, poeta, cylinder"""
    skin = "#9aa0a8" if gray else SKIN
    coats = {"fartuch": "#f4f1ea", "robotnik": "#5a6b88", "leonardo": "#7a3b3b", "turysta": "#3f8f6b", "straznik": "#2c3e63",
             "hydraulik": "#3a6fb0", "malarz": "#6b4a8a", "policjant": "#25324d", "kapelusz": "#2b2f36", "okulary": "#4a4f5a",
             "napoleon": "#2c3e63", "krol": "#8a2c3b", "poeta": "#3b4a3b", "cylinder": "#1f2228"}
    coat = "#6b7078" if gray else coats.get(kind, "#5a6b88")
    hat = {
        "fartuch": '<path d="M-42 -60 Q0 -96 42 -60 L50 -54 H-36 Z" fill="#3b4048"/>',
        "robotnik": '<path d="M-42 -60 Q0 -96 42 -60 L50 -54 H-36 Z" fill="#3b4048"/>',
        "leonardo": '<path d="M-46 -52 Q-50 -100 0 -100 Q50 -100 46 -52 Z" fill="#4a2a2a"/>',
        "turysta": '<ellipse cx="0" cy="-60" rx="62" ry="12" fill="#e8d7a0"/><path d="M-32 -60 Q-30 -96 0 -96 Q30 -96 32 -60 Z" fill="#e8d7a0"/><rect x="-32" y="-70" width="64" height="8" fill="#3f8f6b"/>',
        "straznik": f'<path d="M-34 -58 L-30 -94 Q0 -104 30 -94 L34 -58 Z" fill="#2c3e63"/><path d="M-40 -58 H44 L52 -50 H-40 Z" fill="#15161a"/><circle cx="0" cy="-78" r="7" fill="{Y}"/>',
        "hydraulik": '<path d="M-40 -58 Q0 -100 40 -58 Z" fill="#c0392b"/><path d="M10 -58 H66 L60 -48 H10 Z" fill="#a03024"/>',
        "malarz": '<ellipse cx="-6" cy="-66" rx="52" ry="20" fill="#2b2f36"/><circle cx="-6" cy="-86" r="7" fill="#2b2f36"/>',
        "policjant": f'<path d="M-34 -58 L-30 -94 Q0 -104 30 -94 L34 -58 Z" fill="#1d2840"/><path d="M-40 -58 H44 L52 -50 H-40 Z" fill="#15161a"/><circle cx="0" cy="-78" r="7" fill="{Y}"/>',
        "kapelusz": '<ellipse cx="0" cy="-60" rx="58" ry="12" fill="#15161a"/><path d="M-32 -60 Q-34 -104 0 -104 Q34 -104 32 -60 Z" fill="#15161a"/>',
        "okulary": '<ellipse cx="0" cy="-60" rx="58" ry="12" fill="#3b2f25"/><path d="M-32 -60 Q-34 -100 0 -100 Q34 -100 32 -60 Z" fill="#3b2f25"/>',
        "napoleon": f'<path d="M-70 -50 Q0 -130 70 -50 Q0 -72 -70 -50 Z" fill="#15161a"/><circle cx="26" cy="-76" r="9" fill="{RED}"/>',
        "krol": f'<path d="M-36 -56 L-42 -100 L-18 -78 L0 -108 L18 -78 L42 -100 L36 -56 Z" fill="{Y}"/>',
        "poeta": '<ellipse cx="0" cy="-60" rx="54" ry="11" fill="#15161a"/><path d="M-30 -60 Q-30 -94 0 -94 Q30 -94 30 -60 Z" fill="#15161a"/>',
        "cylinder": '<rect x="-30" y="-122" width="60" height="64" rx="4" fill="#15161a"/><rect x="-48" y="-64" width="96" height="10" rx="5" fill="#15161a"/>',
    }.get(kind, "")
    extra = ""
    if kind == "leonardo":
        extra = '<path d="M-36 -14 Q-40 50 0 70 Q40 50 36 -14 Q20 6 0 6 Q-20 6 -36 -14 Z" fill="#e9e6df"/>'
    if kind in ("okulary", "antykwariusz"):
        extra = '<circle cx="-15" cy="-26" r="13" fill="none" stroke="#111" stroke-width="5"/><circle cx="15" cy="-26" r="13" fill="none" stroke="#111" stroke-width="5"/><path d="M-2 -26 H2" stroke="#111" stroke-width="5"/>'
    if kind == "fartuch":
        extra += '<path d="M-20 20 V86 M20 20 V86" stroke="#cfc6ad" stroke-width="5"/><rect x="-46" y="52" width="26" height="18" rx="4" fill="#e2dccb"/>'
    eyes = {"ok": '<g class="eyes"><circle cx="-14" cy="-26" r="6" fill="#111"/><circle cx="14" cy="-26" r="6" fill="#111"/></g>',
            "shock": '<g class="eyes"><circle cx="-15" cy="-28" r="10" fill="#fff" stroke="#111" stroke-width="4"/><circle cx="15" cy="-28" r="10" fill="#fff" stroke="#111" stroke-width="4"/><circle cx="-15" cy="-27" r="4" fill="#111"/><circle cx="15" cy="-27" r="4" fill="#111"/></g>',
            "sly": '<path d="M-22 -26 H-6 M6 -26 H22" stroke="#111" stroke-width="6" stroke-linecap="round"/>',
            "happy": '<path d="M-22 -24 Q-14 -34 -6 -24 M6 -24 Q14 -34 22 -24" stroke="#111" stroke-width="5" fill="none" stroke-linecap="round"/>',
            "sad": '<g class="eyes"><circle cx="-14" cy="-24" r="6" fill="#111"/><circle cx="14" cy="-24" r="6" fill="#111"/></g><path d="M-26 -40 L-8 -34 M26 -40 L8 -34" stroke="#111" stroke-width="5" stroke-linecap="round"/>'}[mood]
    mouth = {"ok": '<path d="M-12 0 Q0 8 12 0" stroke="#111" stroke-width="5" fill="none"/>', "shock": '<ellipse cx="0" cy="4" rx="9" ry="11" fill="#111"/>',
             "sly": '<path d="M-14 2 Q4 10 16 -4" stroke="#111" stroke-width="5" fill="none"/>', "happy": '<path d="M-16 -2 Q0 16 16 -2" stroke="#111" stroke-width="5" fill="none"/>',
             "sad": '<path d="M-12 6 Q0 -4 12 6" stroke="#111" stroke-width="5" fill="none"/>'}[mood]
    if kind == "leonardo": mouth = ""
    hd = ""
    if hold == "klucz":
        hd = '<g transform="translate(70,30) rotate(-30)"><rect x="-8" y="-10" width="16" height="80" rx="6" fill="#9aa0a8"/><path d="M-26 -10 Q-26 -44 0 -44 Q26 -44 26 -10 L12 -10 L12 -28 L-12 -28 L-12 -10 Z" fill="#9aa0a8"/></g>'
    elif hold == "srubokret":
        hd = '<g transform="translate(70,30) rotate(-40)"><rect x="-10" y="0" width="20" height="44" rx="8" fill="#e0a93a"/><rect x="-3" y="-50" width="6" height="52" fill="#cfd6df"/></g>'
    elif hold == "paleta":
        hd = f'<g transform="translate(-74,40)"><ellipse cx="0" cy="0" rx="42" ry="30" fill="#c49a5a"/><circle cx="-14" cy="-8" r="7" fill="{RED}"/><circle cx="6" cy="-14" r="7" fill="{Y}"/><circle cx="18" cy="4" r="7" fill="{BLUE}"/></g>'
    elif hold == "pakunek":
        hd = f'<g transform="translate(64,40) rotate(8)"><rect x="-34" y="-50" width="68" height="96" rx="6" fill="{WOOD}"/><path d="M-34 -4 H34 M0 -50 V46" stroke="#cfc6ad" stroke-width="6"/></g>'
    elif hold == "notes":
        hd = '<g transform="translate(66,40)"><rect x="-26" y="-34" width="52" height="66" rx="4" fill="#fbf8f0"/><path d="M-16 -18 H16 M-16 -4 H16 M-16 10 H10" stroke="#666" stroke-width="4"/></g>'
    elif hold == "lupa":
        hd = '<g transform="translate(70,26)"><circle cx="0" cy="0" r="24" fill="#cfe7ff" fill-opacity=".35" stroke="#cfd6df" stroke-width="8"/><path d="M16 18 L40 46" stroke="#5a3b22" stroke-width="12" stroke-linecap="round"/></g>'
    return f"""<svg width="{size}" height="{size * 1.3:.0f}" viewBox="-80 -140 160 230" style="overflow:visible;display:block"><g filter="url(#stk)">
<path d="M-62 90 Q-62 12 0 12 Q62 12 62 90 Z" fill="{coat}"/><circle cx="0" cy="-26" r="40" fill="{skin}"/>{hd}</g>{extra}{hat}{eyes}{mouth}</svg>"""


def gwiazdki(on=1, n=3, w=330):
    s = ""
    for i in range(n):
        cx = 55 + i * 110
        pts = " ".join(f"{cx + (46 if k % 2 == 0 else 20) * __import__('math').cos(-1.5708 + k * 0.6283):.1f},{55 + (46 if k % 2 == 0 else 20) * __import__('math').sin(-1.5708 + k * 0.6283):.1f}" for k in range(10))
        s += f'<polygon points="{pts}" fill="{Y if i < on else "#3b4048"}"/>'
    return svgw(w, 110, f"0 0 {w} 110", s)


def zegar2(w=220, label=""):
    lb = f'<text x="0" y="128" text-anchor="middle" font-family="Poppins" font-weight="900" font-style="italic" font-size="40" fill="#fff">{label}</text>' if label else ""
    return (f'<svg width="{w}" height="{w}" viewBox="-110 -110 220 220" style="overflow:visible;display:block"><g filter="url(#stk)"><circle r="92" fill="#fbf8f0"/></g>'
            + "".join(f'<circle cx="{76 * __import__("math").sin(i * 0.5236):.1f}" cy="{-76 * __import__("math").cos(i * 0.5236):.1f}" r="5" fill="#111"/>' for i in range(12))
            + f'<path d="M0 0 V-58" stroke="#111" stroke-width="10" stroke-linecap="round"/><path d="M0 0 L40 20" stroke="{RED}" stroke-width="8" stroke-linecap="round"/><circle r="9" fill="#111"/>{lb}</svg>')


def kalendarz(top, mid, bot="", w=240, col=RED):
    return (f'<div style="position:relative;width:{w}px;background:#fbf8f0;border-radius:16px;box-shadow:0 10px 0 #000;text-align:center;color:#111;font-family:Poppins;border:5px solid #111;overflow:hidden">'
            f'<div style="background:{col};color:#fff;font-weight:900;font-style:italic;font-size:{w * 0.15:.0f}px;padding:10px 0 4px;text-transform:uppercase">{top}</div>'
            f'<div style="font-weight:900;font-size:{w * 0.36:.0f}px;line-height:1.1">{mid}</div>'
            f'<div style="font-weight:800;font-size:{w * 0.12:.0f}px;color:#555;padding-bottom:8px">{bot}</div></div>')


def tabliczka(txt, w=360, col=RED):
    return (f'<div style="position:relative;width:{w}px;padding:20px 0;background:{col};color:#fff;border:6px solid #fff;border-radius:14px;box-shadow:0 10px 0 #000;'
            f'text-align:center;font-family:Poppins;font-weight:900;font-style:italic;font-size:{min(60, int(w / (0.62 * max(1, len(txt)))))}px;text-transform:uppercase;white-space:nowrap">'
            f'<div style="position:absolute;left:50%;top:-34px;width:16px;height:16px;border-radius:50%;background:#cfd6df;transform:translateX(-50%)"></div>{txt}</div>')


def mop(h=240):
    return svgw(h * 0.5, h, "-60 0 120 240", f'<rect x="-6" y="0" width="12" height="170" rx="5" fill="{WOOD}"/><path d="M-50 236 L-36 170 H36 L50 236 Z" fill="#cfd6df"/>'
                + "".join(f'<path d="M{x} 176 V236" stroke="#9aa0a8" stroke-width="5"/>' for x in range(-36, 40, 12)))


def schowek(w=220, h=420, eyes=True):
    e = (f'<g class="eyes"><ellipse cx="{w * 0.62:.0f}" cy="{h * 0.42:.0f}" rx="10" ry="7" fill="#fff"/><ellipse cx="{w * 0.62 + 28:.0f}" cy="{h * 0.42:.0f}" rx="10" ry="7" fill="#fff"/>'
         f'<circle cx="{w * 0.62 + 2:.0f}" cy="{h * 0.42:.0f}" r="4" fill="#111"/><circle cx="{w * 0.62 + 30:.0f}" cy="{h * 0.42:.0f}" r="4" fill="#111"/></g>') if eyes else ""
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="overflow:visible;display:block"><g filter="url(#stk)">'
            f'<rect x="0" y="0" width="{w}" height="{h}" rx="6" fill="#4a3a2a"/></g><rect x="{w * 0.56:.0f}" y="12" width="{w * 0.44 - 12:.0f}" height="{h - 24}" fill="#0a0b0d"/>'
            f'<rect x="12" y="12" width="{w * 0.5:.0f}" height="{h - 24}" fill="#6b5236" transform="skewY(-4)"/>{e}'
            f'<text x="{w * 0.28:.0f}" y="{h * 0.2:.0f}" text-anchor="middle" font-family="Poppins" font-weight="900" font-size="26" fill="#e8e1cf">SCHOWEK</text></svg>')


def schody(w=520):
    d = "M0 340 " + "".join(f"H{i * 80 + 80} V{340 - (i + 1) * 56} " for i in range(6)) + f"H{w} V360 H0 Z"
    return svgw(w, w * 0.7, f"0 0 {w} 364", f'<path d="{d}" fill="#3b4048"/>' + "".join(f'<path d="M{i * 80 + 80} {340 - (i + 1) * 56} H{i * 80 + 160}" stroke="#cfd6df" stroke-width="5"/>' for i in range(5)))


def deska(w=180, h=250):
    grain = "".join(f'<path d="M14 {30 + i * 42} Q{w / 2} {14 + i * 42} {w - 14} {34 + i * 42}" stroke="{WOOD_D}" stroke-width="5" fill="none"/>' for i in range(int((h - 30) / 42)))
    return svgw(w, h, f"0 0 {w} {h}", f'<rect x="0" y="0" width="{w}" height="{h}" rx="8" fill="{WOOD}"/>{grain}')


def rulon(w=260, cross=True):
    c = f'<path d="M20 20 L{w - 20} 150 M{w - 20} 20 L20 150" stroke="{RED}" stroke-width="16" stroke-linecap="round"/>' if cross else ""
    return (f'<svg width="{w}" height="170" viewBox="0 0 {w} 170" style="overflow:visible;display:block"><g filter="url(#stk)">'
            f'<rect x="20" y="50" width="{w - 60}" height="70" rx="35" fill="#efe6cf"/><ellipse cx="{w - 40}" cy="85" rx="22" ry="35" fill="#d8ccab"/></g>'
            f'<ellipse cx="{w - 40}" cy="85" rx="10" ry="18" fill="#a89c7c"/>{c}</svg>')


def drzwi(w=260, h=440, lock=True, open_=False, handle=True):
    leaf = (f'<path d="M0 0 L{w * 0.55:.0f} 30 L{w * 0.55:.0f} {h - 30} L0 {h} Z" fill="#7a5530"/>' if open_ else
            f'<rect x="0" y="0" width="{w}" height="{h}" rx="6" fill="#7a5530"/><rect x="26" y="26" width="{w - 52}" height="{h * 0.4:.0f}" rx="4" fill="#6b4a2a"/><rect x="26" y="{h * 0.5:.0f}" width="{w - 52}" height="{h * 0.42:.0f}" rx="4" fill="#6b4a2a"/>')
    hnd = f'<rect x="{w - 56}" y="{h * 0.46:.0f}" width="40" height="14" rx="6" fill="{GOLD}"/>' if handle and not open_ else ""
    lk = (f'<g transform="translate({w - 40},{h * 0.56:.0f})"><path d="M-18 0 V-16 Q-18 -36 0 -36 Q18 -36 18 -16 V0" stroke="#cfd6df" stroke-width="8" fill="none"/>'
          f'<rect x="-26" y="-4" width="52" height="40" rx="6" fill="{GOLD}"/></g>') if lock and not open_ else ""
    fr = f'<rect x="-14" y="-14" width="{w + 28}" height="{h + 14}" fill="none" stroke="#cfd6df" stroke-width="10"/>'
    light = f'<rect x="0" y="0" width="{w}" height="{h}" fill="{Y}" opacity=".25"/>' if open_ else ""
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="overflow:visible;display:block">{fr}{light}<g filter="url(#stk)">{leaf}</g>{hnd}{lk}</svg>'


def klamka(w=160):
    return svgw(w, w * 0.5, "0 0 160 80", f'<rect x="0" y="20" width="44" height="44" rx="8" fill="{GOLD_D}"/><rect x="30" y="30" width="120" height="20" rx="10" fill="{GOLD}"/>')


def pot(w=120):
    return svgw(w, w, "0 0 120 120", "".join(f'<path d="M{x} {y} Q{x - 12} {y + 22} {x} {y + 30} Q{x + 12} {y + 22} {x} {y} Z" fill="#7fd0ff"/>' for x, y in [(20, 10), (70, 0), (100, 50)]))


def medal(txt, w=220):
    return (f'<svg width="{w}" height="{w * 1.35:.0f}" viewBox="0 0 220 300" style="overflow:visible;display:block"><g filter="url(#stk)">'
            f'<path d="M60 0 L110 110 L160 0 Z" fill="{P}"/><circle cx="110" cy="190" r="92" fill="{GOLD}"/></g><circle cx="110" cy="190" r="70" fill="none" stroke="{GOLD_D}" stroke-width="6"/>'
            f'<text x="110" y="204" text-anchor="middle" font-family="Poppins" font-weight="900" font-style="italic" font-size="{min(40, int(260 / max(1, len(txt))))}" fill="#3a2a08">{txt}</text></svg>')


def sztaluga(w=240):
    return svgw(w, w * 1.3, "0 0 240 312", f'<path d="M40 310 L110 20 L180 310 M110 20 V310" stroke="{WOOD}" stroke-width="14" stroke-linecap="round" fill="none"/>'
                f'<rect x="30" y="60" width="160" height="130" rx="6" fill="#fbf8f0"/><path d="M50 160 Q90 110 120 150 T170 120" stroke="{BLUE}" stroke-width="8" fill="none"/>')


def waga(a="26 h", b="28 h", w=440):
    return (f'<svg width="{w}" height="{w * 0.7:.0f}" viewBox="0 0 440 308" style="overflow:visible;display:block"><g filter="url(#stk)">'
            f'<rect x="210" y="40" width="20" height="230" fill="#cfd6df"/><rect x="140" y="268" width="160" height="30" rx="10" fill="#cfd6df"/>'
            f'<path d="M60 70 L380 70" stroke="#cfd6df" stroke-width="14" stroke-linecap="round"/>'
            f'<path d="M20 170 Q90 230 160 170 Z" fill="{GOLD}"/><path d="M280 170 Q350 230 420 170 Z" fill="{GOLD}"/></g>'
            f'<path d="M60 70 L20 170 M60 70 L160 170 M380 70 L280 170 M380 70 L420 170" stroke="#cfd6df" stroke-width="4"/>'
            f'<text x="90" y="160" text-anchor="middle" font-family="Poppins" font-weight="900" font-style="italic" font-size="44" fill="#fff">{a}</text>'
            f'<text x="350" y="160" text-anchor="middle" font-family="Poppins" font-weight="900" font-style="italic" font-size="44" fill="#fff">{b}</text></svg>')


def szlaban(w=420):
    return svgw(w, w * 0.5, "0 0 420 210", f'<rect x="20" y="60" width="40" height="150" fill="#cfd6df"/><g transform="rotate(-6 40 80)">'
                + "".join(f'<rect x="{60 + i * 50}" y="64" width="50" height="30" fill="{RED if i % 2 == 0 else "#fff"}"/>' for i in range(7)) + '</g>')


def parowiec(w=360):
    return svgw(w, w * 0.6, "0 0 360 216", f'<path d="M10 120 H350 L310 190 H50 Z" fill="#2b2f36"/><rect x="90" y="70" width="180" height="52" fill="#e8e1cf"/>'
                f'<rect x="140" y="20" width="36" height="52" fill="{RED}"/><rect x="200" y="30" width="36" height="42" fill="{RED}"/>'
                + "".join(f'<circle cx="{120 + i * 40}" cy="96" r="9" fill="#2b2f36"/>' for i in range(4)))


def gazeta(head, w=360, rot=0):
    return (f'<div style="width:{w}px;background:#f2ede0;color:#111;border-radius:6px;box-shadow:0 10px 0 #000;padding:18px 22px;box-sizing:border-box;font-family:Poppins;transform:rotate({rot}deg)">'
            f'<div style="font-weight:900;font-size:22px;letter-spacing:3px;border-bottom:4px solid #111;padding-bottom:6px">GAZETA · 1911</div>'
            f'<div style="font-weight:900;font-style:italic;font-size:{min(56, int((w - 40) / (0.62 * max(1, len(head)))))}px;margin:10px 0;text-transform:uppercase;white-space:nowrap">{head}</div>'
            + "".join(f'<div style="height:9px;background:#bdb6a6;margin:7px 0;width:{90 - i * 13}%"></div>' for i in range(4)) + '</div>')


def odcisk(w=260):
    s = "".join(f'<ellipse cx="130" cy="150" rx="{18 + i * 16}" ry="{26 + i * 20}" fill="none" stroke="{Y}" stroke-width="7" stroke-dasharray="{60 + i * 10} 14" transform="rotate({i * 7} 130 150)"/>' for i in range(6))
    return f'<svg width="{w}" height="{w * 1.15:.0f}" viewBox="0 0 260 300" style="overflow:visible;display:block">{s}</svg>'


def kartoteka(w=320):
    dr = "".join(f'<rect x="20" y="{20 + i * 96}" width="280" height="82" rx="8" fill="#6b7078"/><rect x="130" y="{52 + i * 96}" width="60" height="16" rx="6" fill="#cfd6df"/>' for i in range(4))
    return svgw(w, w * 1.3, "0 0 320 416", f'<rect x="0" y="0" width="320" height="410" rx="12" fill="#4a4f5a"/>{dr}')


def lampka(w=200):
    return (f'<svg width="{w}" height="{w * 1.2:.0f}" viewBox="0 0 200 240" style="overflow:visible;display:block">'
            f'<path d="M60 90 L-60 260 H260 L140 90 Z" fill="{Y}" opacity=".18"/><g filter="url(#stk)"><path d="M40 90 Q100 0 160 90 Z" fill="#3b4048"/>'
            f'<rect x="92" y="-40" width="16" height="70" fill="#3b4048"/></g><ellipse cx="100" cy="92" rx="40" ry="12" fill="{Y}" filter="url(#glow)"/></svg>')


def figurka(w=110):
    return svgw(w, w * 1.6, "0 0 110 176", f'<rect x="10" y="150" width="90" height="24" rx="4" fill="#8f98a6"/><path d="M30 150 Q20 90 40 70 Q55 40 70 70 Q90 90 80 150 Z" fill="#cfd6df"/><circle cx="55" cy="40" r="20" fill="#cfd6df"/>')


def pocztowka(w=330, rot=0):
    return (f'<div style="width:{w}px;height:{w * 0.66:.0f}px;background:#fbf8f0;border-radius:10px;box-shadow:0 10px 0 #000;transform:rotate({rot}deg);display:flex;gap:14px;padding:16px;box-sizing:border-box">'
            f'<div style="width:46%;background:{GOLD};border-radius:6px;display:flex;align-items:center;justify-content:center"><div style="width:70%;height:76%;background:#15161a;color:{P};font:900 italic 60px Poppins;display:flex;align-items:center;justify-content:center">?</div></div>'
            f'<div style="flex:1;font:800 20px Poppins;color:#333;line-height:1.3">POZDROWIENIA<br>Z PARYŻA<div style="height:6px;background:#ccc;margin:12px 0 8px"></div><div style="height:6px;background:#ccc;width:70%"></div></div></div>')


def nuty(w=220):
    return f'<svg width="{w}" height="{w * 0.8:.0f}" viewBox="0 0 220 176" style="overflow:visible;display:block"><g filter="url(#stk)" fill="#fff"><path d="M50 140 V30 L170 10 V120" stroke="#fff" stroke-width="12" fill="none"/><ellipse cx="34" cy="144" rx="26" ry="18"/><ellipse cx="154" cy="124" rx="26" ry="18"/></g></svg>'


def usmiech(w=520):
    return (f'<svg width="{w}" height="{w * 0.3:.0f}" viewBox="0 0 520 156" style="overflow:visible;display:block">'
            f'<path d="M30 40 Q140 120 260 100 Q380 120 490 40" stroke="#fff" stroke-width="16" fill="none" stroke-linecap="round" filter="url(#glow)"/></svg>')


def kufer(w=460, open_=True, dust=False):
    clothes = ('<path d="M40 70 Q120 40 200 70 T420 70 V130 H40 Z" fill="#5a6b88"/><path d="M60 90 Q150 70 240 96 T400 90" stroke="#f4f1ea" stroke-width="10" fill="none"/>'
               '<rect x="250" y="60" width="120" height="50" rx="10" fill="#c0392b"/>') if open_ else ""
    hidden = (f'<rect x="30" y="150" width="400" height="10" fill="{Y}"/><rect x="60" y="170" width="300" height="60" rx="6" fill="{WOOD}"/>'
              f'<text x="210" y="212" text-anchor="middle" font-family="Poppins" font-weight="900" font-style="italic" font-size="34" fill="#3a2614">?</text>') if open_ else ""
    dd = "".join(f'<circle cx="{40 + i * 37}" cy="{18 + (i % 3) * 6}" r="{4 + i % 3}" fill="#9aa0a8" opacity=".7"/>' for i in range(11)) if dust else ""
    return (f'<svg width="{w}" height="{w * 0.62:.0f}" viewBox="0 0 460 285" style="overflow:visible;display:block"><g filter="url(#stk)">'
            f'<rect x="10" y="30" width="440" height="230" rx="16" fill="#6b4a2a"/></g><rect x="26" y="46" width="408" height="198" rx="8" fill="#2a1d12"/>'
            f'{clothes}{hidden}<rect x="10" y="30" width="440" height="20" fill="#5a3b22"/>{dd}</svg>')


def lozko(w=420):
    return svgw(w, w * 0.45, "0 0 420 190", f'<rect x="10" y="80" width="400" height="70" rx="10" fill="#8a6038"/><rect x="20" y="60" width="380" height="40" rx="14" fill="#e8e1cf"/>'
                f'<rect x="30" y="40" width="100" height="40" rx="14" fill="#fbf8f0"/><rect x="10" y="20" width="22" height="170" rx="6" fill="#6b4a2a"/><rect x="388" y="60" width="22" height="130" rx="6" fill="#6b4a2a"/>')


def koperta(txt="", w=330):
    return (f'<svg width="{w}" height="{w * 0.66:.0f}" viewBox="0 0 300 198" style="overflow:visible;display:block"><g filter="url(#stk)">'
            f'<rect x="0" y="0" width="300" height="198" rx="12" fill="#f6efdc"/></g><path d="M6 8 L150 100 L294 8" stroke="#c8b98f" stroke-width="7" fill="none"/>'
            f'<text x="150" y="176" text-anchor="middle" font-family="Poppins" font-weight="900" font-style="italic" font-size="{min(34, int(420 / max(1, len(txt))))}" fill="#111">{txt}</text></svg>')


def worek(txt, w=280):
    return (f'<svg width="{w}" height="{w * 1.05:.0f}" viewBox="0 0 280 294" style="overflow:visible;display:block"><g filter="url(#stk)">'
            f'<path d="M100 60 Q60 20 90 10 Q140 30 190 10 Q220 20 180 60 Q270 110 250 220 Q240 290 140 290 Q40 290 30 220 Q10 110 100 60 Z" fill="#c8a56a"/></g>'
            f'<path d="M96 62 Q140 76 184 62" stroke="#7a5530" stroke-width="10" fill="none"/>'
            f'<text x="140" y="200" text-anchor="middle" font-family="Poppins" font-weight="900" font-style="italic" font-size="{min(46, int(420 / max(1, len(txt))))}" fill="#3a2614">{txt}</text></svg>')


def kajdanki2(w=230):
    return (f'<svg width="{w}" height="{w * 0.55:.0f}" viewBox="0 0 230 126" style="overflow:visible;display:block"><g filter="url(#stk)" fill="none" stroke="#cfd6df" stroke-width="14">'
            f'<ellipse cx="55" cy="66" rx="40" ry="44"/><ellipse cx="175" cy="66" rx="40" ry="44"/></g><path d="M96 60 Q115 40 134 60" stroke="#cfd6df" stroke-width="8" fill="none"/></svg>')


def mlotek2(w=240):
    return svgw(w, w * 0.75, "0 0 240 180", f'<rect x="40" y="150" width="160" height="26" rx="8" fill="#5a3b22"/><g transform="rotate(-35 120 80)">'
                f'<rect x="112" y="60" width="18" height="110" rx="8" fill="{WOOD}"/><rect x="70" y="26" width="104" height="50" rx="12" fill="#6b4a2a"/></g>')


def transparent(txt, w=300):
    return (f'<div style="position:relative;width:{w}px;text-align:center"><div style="background:#fbf8f0;color:#111;border:5px solid #111;border-radius:8px;'
            f'font:900 italic {min(48, int(w / (0.62 * max(1, len(txt)))))}px Poppins;padding:12px 0;box-shadow:0 8px 0 #000">{txt}</div>'
            f'<div style="position:absolute;left:30px;top:100%;width:12px;height:70px;background:{WOOD}"></div><div style="position:absolute;right:30px;top:100%;width:12px;height:70px;background:{WOOD}"></div></div>')


def szyba(w=380, h=480):
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="overflow:visible;display:block">'
            f'<rect x="0" y="0" width="{w}" height="{h}" rx="14" fill="#9fd4ff" fill-opacity=".14" stroke="#cfe7ff" stroke-width="12"/>'
            f'<path d="M40 {h * 0.7:.0f} L{w * 0.55:.0f} 40 M80 {h * 0.85:.0f} L{w * 0.75:.0f} 70" stroke="#fff" stroke-width="12" stroke-linecap="round" opacity=".5"/></svg>')


def kogut(w=300):
    return (f'<svg width="{w}" height="{w}" viewBox="0 0 300 300" style="overflow:visible;display:block"><g filter="url(#stk)">'
            f'<path d="M60 170 Q60 90 140 100 Q230 100 240 170 Q240 240 150 240 Q70 240 60 170 Z" fill="#e8e1cf"/>'
            f'<path d="M60 160 Q10 110 30 60 Q60 110 70 120 Q60 80 80 40 Q100 100 100 120 Z" fill="#c0392b"/>'
            f'<path d="M130 240 V285 M170 240 V285" stroke="{Y}" stroke-width="10"/></g>'
            f'<text x="200" y="96" text-anchor="middle" font-family="Poppins" font-weight="900" font-style="italic" font-size="120" fill="{P}">?</text></svg>')


def mapka(w=620):
    """uproszczona mapka: Francja i Włochy jako plamy, strzałka"""
    return (f'<svg width="{w}" height="{w * 0.7:.0f}" viewBox="0 0 620 434" style="overflow:visible;display:block"><g filter="url(#stk)">'
            f'<path d="M60 90 L200 40 L300 90 L320 200 L260 300 L120 300 L60 220 Z" fill="#3a4a6b"/>'
            f'<path d="M380 160 L450 140 L480 200 L540 290 L590 330 L560 360 L510 320 L460 260 L420 220 Z" fill="#3f6b4a"/></g>'
            f'<text x="190" y="190" text-anchor="middle" font-family="Poppins" font-weight="900" font-style="italic" font-size="38" fill="#fff">FRANCJA</text>'
            f'<text x="520" y="130" text-anchor="middle" font-family="Poppins" font-weight="900" font-style="italic" font-size="38" fill="#fff">WŁOCHY</text></svg>')


def os_czasu(w=760):
    return (f'<svg width="{w}" height="180" viewBox="0 0 760 180" style="overflow:visible;display:block">'
            f'<path d="M20 90 H740" stroke="#fff" stroke-width="10" stroke-linecap="round"/><path d="M720 70 L745 90 L720 110" stroke="#fff" stroke-width="10" fill="none"/>'
            f'<circle cx="120" cy="90" r="18" fill="{Y}"/><circle cx="600" cy="90" r="18" fill="{P}"/>'
            f'<text x="120" y="50" text-anchor="middle" font-family="Poppins" font-weight="900" font-style="italic" font-size="44" fill="{Y}">1516</text>'
            f'<text x="120" y="160" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="26" fill="#cfd6df">OBRAZ WE FRANCJI</text>'
            f'<text x="600" y="50" text-anchor="middle" font-family="Poppins" font-weight="900" font-style="italic" font-size="44" fill="{P}">1769</text>'
            f'<text x="600" y="160" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="26" fill="#cfd6df">RODZI SIĘ NAPOLEON</text></svg>')


def build():
    bs = []

    # ── 01 HOOK ──
    b = B(1, "Paryż, rok 1911", "ktoś wynosi obraz", src="źródło: History.com, Smithsonian")
    t0 = A(1, "Paryż")
    b.el(kalendarz("rok", "1911", "Paryż", 250, BLUE), 300, 560, t0 + 0.1, a="drop", rot=-5, z=6)
    b.el(muzeum(620), 900, 620, A(1, "rok 1911") - 0.1, a="su", z=4)
    tk = A(1, "Ktoś wynosi")
    b.el(ludzik(170, "fartuch", "sly", hold="pakunek"), 1350, 720, tk, a="sl", idle="bob", z=7)
    b.el(chyba("(ciii…)", 36, "#3a4450"), 1360, 470, tk + 0.6, rot=6, z=8)
    tn = A(1, "nikt tego")
    b.el(zegar2(200), 1620, 560, A(1, "I przez ponad") - 0.05, a="pop", z=6)
    b.el(ypill("24 H+", 44), 1620, 760, A(1, "dobę"), rot=-3, z=8)
    b.el(stamp("NIKT NIE ZAUWAŻYŁ", 64), 900, 900, tn, a="stamp", rot=-4, z=9)
    b.shake(tn + 0.15, 9)
    bs.append(b)

    # ── 02 ──
    b = B(2, "Kolejka", "tysiące ludzi")
    tt = A(2, "tysiące")
    b.el(glowy(14, 1100, "mix", 2), 720, 840, tt - 0.1, a="wipe", z=5)
    b.el(glowy(10, 800, "mix", 5), 620, 700, tt + 0.3, a="wipe", z=4, snd=False)
    b.el(ypill("NIE DO OBRAZU", 44), 640, 420, A(2, "Nie do obrazu"), rot=-3, z=8)
    tp = A(2, "Do pustej")
    b.el(sciana(360, 440), 1560, 600, tp - 0.15, a="sr", z=6)
    b.el(stamp("DO PUSTEJ ŚCIANY", 54, Y), 1500, 320, tp + 0.3, a="stamp", rot=4, z=9)
    b.shake(tp + 0.45, 7)
    bs.append(b)

    # ── 03 ──
    b = B(3, "Mona Lisa", "wtedy jeszcze nie gwiazda", color=P)
    tm = A(3, "Mona Lisa")
    b.el(zlota_rama(330, 430, "?"), 620, 620, tm - 0.1, a="zoom", idle="float", z=5)
    b.el(tag("MONA LISA (BEZ PODGLĄDU)", Y, 30), 620, 900, tm + 0.4, a="pop", z=8)
    tz = A(3, "wcale nie")
    b.el(T("SŁAWA PRZED 1911:", 40, G, "font-weight:900"), 1290, 440, tz - 0.3, a="fade", z=6, snd=False)
    b.el(gwiazdki(1, 3, 360), 1290, 560, tz - 0.1, a="pop", z=6)
    b.el(ypill("TAKA SOBIE", 46), 1290, 720, A(3, "aż tak sławna"), rot=-3, z=8)
    bs.append(b)

    # ── 04 ──
    b = B(4, "Kradzież stulecia", "jak złodziej zrobił z niej gwiazdę", color=Y)
    tz = A(4, "złodziej")
    b.el(ludzik(220, "fartuch", "sly", hold="pakunek"), 480, 650, tz, a="sl", idle="bob", z=6)
    b.el(tag("ZŁODZIEJ W FARTUCHU", "#fff", 30), 480, 360, tz + 0.4, a="pop", z=8)
    tg = A(4, "największą gwiazdę")
    b.el(zlota_rama(280, 360, "?", glow=True), 1180, 640, tg - 0.3, a="zoom", z=5)
    b.el(gwiazdki(3, 3, 330), 1180, 380, tg, a="pop", idle="pulse", z=7)
    b.sfx("ding", tg + 0.1, 1180)
    b.el(chyba("zupełnie przy okazji", 40), 1180, 880, A(4, "Zupełnie"), rot=-4, z=9)
    bs.append(b)

    # ── 05 KIM I CO ──
    b = B(5, "Najpierw szybko", "skąd obraz w Paryżu", src="źródło: History.com, History Hit")
    tl = A(5, "Leonardo da Vinci")
    b.el(ludzik(190, "leonardo"), 320, 640, tl - 0.1, a="sl", z=6)
    b.el(tag("LEONARDO DA VINCI (RYSUNEK)", Y, 26), 330, 380, tl + 0.3, a="pop", z=8)
    b.el(ypill("POCZ. XVI WIEKU", 36), 330, 900, A(5, "na początku"), rot=-2, z=8)
    tf = A(5, "zabrał ją")
    b.el(mapka(560), 960, 640, tf - 0.2, a="zoom", z=4)
    b.draw("M1100 600 C1060 480 960 470 900 520", tf + 0.3, 0.6, color=Y, w=12, x=960)
    b.draw("M930 492 L898 522 L942 532", tf + 0.85, 0.2, color=Y, w=12, x=920, snd=None)
    tk = A(5, "kupił ją")
    b.el(ludzik(170, "krol", "happy"), 1560, 620, tk, a="sr", z=6)
    b.el(tag("KRÓL FRANCJI", RED, 28), 1560, 380, tk + 0.3, a="pop", z=8)
    b.el(muzeum(220), 1560, 810, A(5, "trafił do Luwru"), a="su", z=7)
    bs.append(b)

    # ── 06 ──
    b = B(6, "Rok 1911", "kolejny portret na ścianie", src="źródło: Smithsonian, NPR")
    tz = A(6, "znawcy")
    b.el(ludzik(150, "okulary", "happy", hold="lupa"), 320, 640, tz, a="sl", z=6)
    b.el(tag("ZNAWCY: ♥", P, 28), 330, 400, tz + 0.4, a="pop", z=8)
    b.el(zlota_rama(230, 300, "?"), 900, 560, A(6, "W 1911") + 0.1, a="pop", z=4)
    tt = A(6, "zwykłych turystów")
    for i in range(3):
        b.el(ludzik(120, "turysta", "ok"), 1250 + 160 * i, 700, tt + 0.15 * i, a="sr", z=6, out=A(6, "Żadnych tłumów") + 0.2 * i, oa="right", od=1.2, snd=i == 0)
    b.el(bubble("ładny portret… idziemy dalej", 34), 1450, 440, A(6, "kolejny portret"), a="pop", z=8)
    b.el(stamp("ZERO KOLEJEK", 62), 900, 880, A(6, "Żadnych kolejek"), a="stamp", rot=-3, z=9)
    bs.append(b)

    # ── 07 ──
    b = B(7, "Nasz bohater", "Vincenzo Peruggia", color=P, src="źródło: History.com, CrimeReads, NPR")
    tv = A(7, "Vincenzo")
    b.el(ludzik(230, "robotnik", "ok", hold="srubokret"), 420, 650, tv - 0.1, a="pop", idle="bob", z=6)
    b.el(tag("VINCENZO PERUGGIA (RYSUNEK)", P, 28), 430, 360, tv + 0.3, a="pop", z=8)
    b.el(pill("WŁOCH · ZŁOTA RĄCZKA", 34), 430, 920, A(7, "złota rączka") - 0.2, z=8)
    tw = A(7, "pracował w Luwrze")
    b.el(muzeum(280), 1000, 470, tw - 0.1, a="pop", z=4)
    tm = A(7, "Montował")
    b.el(zlota_rama(230, 300, "?"), 1300, 680, tm - 0.1, a="pop", z=5)
    b.el('<div style="width:270px;height:340px;border:8px solid #cfe7ff;border-radius:10px;background:rgba(160,210,255,.18)"></div>', 1300, 680, tm + 0.35, a="drop", z=6)
    b.el(ypill("SZKLANE OSŁONY", 40), 1300, 920, tm + 0.6, rot=-2, z=8)
    tn = A(7, "Między innymi")
    b.el(stamp("ON TO MONTOWAŁ", 50, Y), 1560, 400, tn, a="stamp", rot=6, z=9)
    b.el(chyba("ironia", 34), 1700, 520, tn + 0.4, rot=-6, z=10)
    bs.append(b)

    # ── 08 KRADZIEŻ ──
    b = B(8, "Poniedziałek", "21 sierpnia 1911", src="źródło: Smithsonian, NPR, Westport Library")
    tp = A(8, "Poniedziałek")
    b.el(kalendarz("poniedziałek", "21.08", "1911", 300, RED), 380, 640, tp + 0.1, a="drop", rot=-4, z=6)
    tz = A(8, "zamknięty")
    b.el(drzwi(260, 420, lock=False), 960, 650, tz - 0.4, a="pop", z=4)
    b.el(tabliczka("ZAMKNIĘTE", 300), 960, 560, tz, a="drop", rot=-4, z=7)
    b.shake(tz + 0.2, 5)
    tw = A(8, "W środku")
    b.el(ludzik(120, "fartuch", "ok"), 1400, 700, tw, a="su", z=6)
    b.el(mop(200), 1500, 720, tw + 0.2, a="su", z=7, snd=False)
    b.el(ludzik(120, "fartuch", "ok"), 1650, 700, tw + 0.3, a="su", z=6, snd=False)
    b.el(ypill("TYLKO PRACOWNICY", 38), 1480, 880, A(8, "tylko pracownicy"), rot=-2, z=8)
    bs.append(b)

    # ── 09 ──
    b = B(9, "Noc w schowku?", "dwie wersje", src="źródło: History.com, History Hit, Smithsonian")
    tw = A(9, "Według większości")
    b.el(chyba("(według relacji)", 36, "#3a4450"), 480, 330, tw + 0.1, rot=-3, z=9)
    tp = A(9, "przenocował")
    b.el(schowek(220, 420), 480, 640, A(9, "dzień wcześniej") - 0.1, a="pop", z=5)
    b.el(pill("WERSJA 1: NOC W SCHOWKU", 30), 480, 900, tp, z=8)
    td = A(9, "Dla uczciwości")
    b.el(ypill("DLA UCZCIWOŚCI", 42), 960, 330, td, rot=-2, z=9)
    tr = A(9, "wszedł rano")
    b.el(drzwi(220, 360, lock=False, open_=True), 1300, 640, tr - 0.1, a="pop", z=4)
    for i in range(3):
        b.el(ludzik(100, "robotnik" if i != 1 else "fartuch", "ok"), 1480 + 110 * i, 700, A(9, "razem z") + 0.1 * i, a="sr", z=6, snd=i == 0)
    b.el(pill("WERSJA 2: RANO, Z ROBOTNIKAMI", 30), 1420, 900, A(9, "razem z") + 0.3, z=8)
    bs.append(b)

    # ── 10 ──
    b = B(10, "Biały fartuch", "jak cała obsługa", src="źródło: History.com, NPR")
    tf = A(10, "biały fartuch")
    b.el(ludzik(220, "fartuch", "sly"), 520, 660, tf - 0.1, a="pop", idle="bob", z=6)
    b.el(ludzik(130, "fartuch", "ok"), 230, 720, A(10, "cała obsługa"), a="sl", z=5)
    b.el(ludzik(130, "fartuch", "ok"), 790, 720, A(10, "cała obsługa") + 0.15, a="sr", z=5, snd=False)
    tz = A(10, "zdejmuje obraz")
    b.el(sciana(360, 440, glow=True), 1320, 620, A(10, "Podchodzi") - 0.1, a="pop", z=4)
    b.el(zlota_rama(220, 290, "?"), 1320, 620, A(10, "Podchodzi") + 0.2, a="pop", z=5, out=tz + 0.3, oa="left", od=0.6)
    b.el(ypill("4 HACZYKI", 40), 1320, 900, A(10, "czterech haczyków"), rot=-2, z=8)
    tn = A(10, "Nikt nic")
    b.el(bubble("…", 40), 300, 420, tn, a="pop", z=8)
    b.el(stamp("BO BYŁ PRACOWNIKIEM", 50, Y), 960, 360, A(10, "Bo właściwie"), a="stamp", rot=-3, z=9)
    bs.append(b)

    # ── 11 ──
    b = B(11, "Klatka schodowa", "rama zostaje na stopniach", src="źródło: History.com, History Hit, Smithsonian")
    tk = A(11, "Na klatce")
    b.el(schody(560), 420, 720, tk, a="su", z=3)
    tw = A(11, "wyjmuje obraz")
    b.el(zlota_rama(170, 220, "pusto"), 330, 760, tw + 0.2, a="drop", rot=-14, z=5)
    b.el('<div style="width:170px;height:200px;border:7px solid #cfe7ff;border-radius:8px;background:rgba(160,210,255,.16)"></div>', 560, 560, A(11, "szklanej osłony"), a="drop", rot=10, z=5)
    td = A(11, "na desce")
    b.el(deska(200, 270), 1000, 620, td - 0.1, a="pop", z=6)
    b.el(ypill("DESKA, NIE PŁÓTNO", 40), 1000, 900, td + 0.3, rot=-2, z=8)
    tz = A(11, "nie da się")
    b.el(rulon(260), 1450, 470, tz - 0.1, a="pop", z=6)
    b.el(T("NIE ZWINIESZ", 40, RED, "font-weight:900;font-style:italic"), 1450, 610, tz + 0.3, a="pop", z=7)
    tc = A(11, "Chowa")
    b.el(ludzik(190, "fartuch", "sly", hold="pakunek"), 1500, 780, tc, a="sr", z=7)
    bs.append(b)

    # ── 12 ──
    b = B(12, "I teraz klasyka", "drzwi na dole", src="źródło: History.com, History Hit")
    tdz = A(12, "Drzwi na dole")
    b.el(drzwi(300, 500, lock=True), 760, 640, tdz - 0.1, a="pop", z=4)
    b.el(ludzik(200, "fartuch", "shock", hold="pakunek"), 1180, 680, tdz + 0.3, a="sr", idle="jit", z=6)
    tk = A(12, "odkręca klamkę")
    b.el(klamka(170), 1400, 470, tk + 0.2, a="drop", rot=-30, idle="wig", z=8)
    b.el(pot(110), 1080, 430, A(12, "ani drgną") - 0.2, a="pop", z=8)
    b.el(stamp("0 / 1 DRZWI", 64), 1100, 880, A(12, "ani drgną"), a="stamp", rot=-4, z=9)
    b.shake(A(12, "ani drgną") + 0.15, 8)
    bs.append(b)

    # ── 13 ──
    b = B(13, "Hydraulik", "najbardziej pomocny w historii", color=Y, src="źródło: History.com, History Hit, CrimeReads")
    th = A(13, "pojawia się")
    b.el(ludzik(210, "hydraulik", "happy", hold="klucz"), 380, 650, th, a="sl", idle="bob", z=6)
    b.el(tag("HYDRAULIK", BLUE, 30), 380, 360, th + 0.4, a="pop", z=8)
    tw = A(13, "Widzi faceta")
    b.el(ludzik(170, "fartuch", "shock", hold="pakunek"), 1460, 680, tw, a="sr", idle="jit", z=6)
    tm = A(13, "Myśli")
    b.el(bubble("kolega się zatrzasnął!", 34), 560, 420, tm, a="pop", z=8, out=A(13, "I mu otwiera") + 0.2)
    to = A(13, "I mu otwiera")
    b.el(drzwi(260, 440, lock=True), 960, 650, tw - 0.2, a="pop", z=4, out=to, od=0.15)
    b.el(drzwi(260, 440, open_=True), 960, 650, to, a="fade", d=0.15, z=4, snd="swipe")
    tp = A(13, "Najbardziej")
    b.el(medal("POMOCNY", 170), 1210, 430, tp, a="drop", z=9)
    b.el(chyba(size=40), 1240, 900, tp + 0.5, rot=-6, z=10)
    bs.append(b)

    # ── 14 ODKRYCIE ──
    b = B(14, "Cały poniedziałek", "nikt nic", src="źródło: History.com, Smithsonian")
    tn = A(14, "nikt nie zauważa")
    b.el(sciana(400, 480), 700, 620, b.start + 0.3, a="pop", z=4)
    b.el(ludzik(170, "straznik", "ok"), 1250, 680, tn, a="sr", idle="bob", z=6)
    tps = A(14, "Pusta ściana")
    b.el(big("?", 160, P), 700, 620, tps, a="pop", z=7, out=A(14, "Pewnie") + 0.2, oa="pop")
    tpw = A(14, "Pewnie")
    b.el(bubble("pewnie do zdjęć…", 36), 1350, 420, tpw, a="pop", z=8)
    b.el(bubble("albo do czyszczenia", 32), 1560, 800, A(14, "albo do"), a="pop", z=8)
    b.el(stamp("NORMALKA", 70, Y), 700, 315, A(14, "Normalka"), a="stamp", rot=-5, z=9)
    bs.append(b)

    # ── 15 ──
    b = B(15, "Wtorek", "malarz pyta o obraz", src="źródło: History Hit, History.com")
    tw = A(15, "we wtorek")
    b.el(kalendarz("wtorek", "22.08", "1911", 200, RED), 220, 500, tw, a="drop", rot=-5, z=6)
    tm = A(15, "malarz")
    b.el(sztaluga(200), 470, 700, tm, a="pop", z=5)
    b.el(ludzik(170, "malarz", "ok", hold="paleta"), 720, 700, tm + 0.3, a="sl", z=6, snd=False)
    tg = A(15, "a gdzie")
    b.el(bubble("A GDZIE MONA LISA?", 38), 820, 400, tg, a="pop", z=8)
    ts = A(15, "Strażnik idzie")
    b.el(ludzik(160, "straznik", "shock"), 1320, 700, ts, a="sr", idle="jit", z=6)
    for i, occ in enumerate(range(3)):
        tt = A(15, "Szuka", occ)
        b.el(ypill("SZUKA" + "." * (i + 1), 34), 1230 + i * 210, 430 + (i % 2) * 90, tt, rot=(-6, 4, -2)[i], z=8)
    b.draw("M1480 760 Q1620 700 1700 780 M1680 740 L1704 782 L1660 790", A(15, "Szuka", 1), 0.4, color=Y, w=8, x=1600)
    bs.append(b)

    # ── 16 ──
    b = B(16, "Ponad dobę", "zanim ktoś się zorientował", src="źródło: History Hit, Smithsonian, CrimeReads")
    tp = A(16, "ponad dwadzieścia")
    b.el(zegar2(260), 500, 600, b.start + 0.3, a="pop", idle="wig", z=5)
    b.el(big(cnt(b, 0, 24, tp, 1.0, "#+ H"), 120, Y), 500, 880, tp, a="pop", z=7)
    td = A(16, "Dla uczciwości")
    b.el(ypill("DLA UCZCIWOŚCI", 42), 1300, 360, td, rot=-2, z=9)
    b.el(waga("26 h", "28 h", 460), 1300, 680, A(16, "źródła mówią"), a="drop", z=6)
    b.el(T("źródła się różnią", 36, G, "font-weight:800"), 1300, 920, A(16, "albo dwudziestu") , a="fade", z=8, snd=False)
    bs.append(b)

    # ── 17 AFERA ──
    b = B(17, "Afera!", "cały świat szuka obrazu", color=RED, src="źródło: History.com, Smithsonian")
    ta = A(17, "wybucha afera")
    b.shake(ta + 0.2, 12); b.flash.append(ta + 0.15)
    tl = A(17, "Luwr zamknięty")
    b.el(muzeum(380), 330, 520, tl - 0.1, a="pop", z=4)
    b.el(tabliczka("ZAMKNIĘTE 7 DNI", 340), 330, 760, tl + 0.3, a="drop", rot=-4, z=7)
    tp = A(17, "Policja")
    b.el(szlaban(380), 900, 520, tp, a="sl", z=5)
    b.el(ludzik(120, "policjant", "ok"), 820, 760, tp + 0.2, a="su", z=6, snd=False)
    b.el(parowiec(300), 1080, 760, A(17, "na statkach"), a="sr", idle="float", z=5)
    tg = A(17, "Gazety")
    for i in range(3):
        b.el(gazeta("SKRADZIONA!", 300), 1500 + 50 * i, 600 + 60 * i, tg + 0.12 * i, a="drop", rot=(-8, 4, -2)[i], z=6 + i, snd=i == 0)
    bs.append(b)

    # ── 18 ──
    b = B(18, "Odcisk palca", "i nic z tego", src="źródło: CrimeReads, Washington Post")
    to = A(18, "odcisk palca")
    b.el(zlota_rama(260, 340, "pusto"), 420, 620, b.start + 0.3, a="pop", z=4)
    b.el(odcisk(200), 470, 560, to, a="zoom", z=6)
    b.el('<div style="width:200px;height:200px;border-radius:50%;border:14px solid #cfd6df;background:rgba(160,210,255,.12)"></div>', 470, 580, to + 0.4, a="pop", z=7)
    tw = A(18, "według relacji")
    b.el(chyba("(według relacji)", 34, "#3a4450"), 960, 360, tw, rot=-3, z=9)
    b.el(kartoteka(280), 1150, 650, A(18, "kartoteka"), a="su", z=5)
    tn = A(18, "nie pozwala")
    b.el(big("?", 220, P), 1560, 620, tn, a="pop", idle="wig", z=7)
    b.el(stamp("BRAK DOPASOWANIA", 50), 1100, 900, A(18, "do nikogo"), a="stamp", rot=-3, z=9)
    bs.append(b)

    # ── 19 ──
    b = B(19, "Podejrzani", "proszę bardzo", src="źródło: History.com, History Hit, CrimeReads")
    b.el(lampka(200), 960, 420, b.start + 0.3, a="drop", z=3)
    b.el('<div style="width:760px;height:40px;background:#6b4a2a;border-radius:10px;box-shadow:0 8px 0 #000"></div>', 960, 820, b.start + 0.4, a="growx", z=4, snd=False)
    ta = A(19, "Aresztowany")
    b.el(ludzik(180, "poeta", "shock"), 640, 680, ta, a="sl", z=6)
    b.el(tag("GUILLAUME APOLLINAIRE · POETA", Y, 26), 560, 360, A(19, "Guillaume"), a="pop", z=8)
    tz = A(19, "jego znajomy")
    b.el(figurka(100), 260, 800, tz + 0.3, a="pop", z=6)
    b.el(T("małe rzeźby", 34, G, "font-weight:800"), 260, 920, tz + 0.6, a="fade", z=7, snd=False)
    tp = A(19, "Pablo")
    b.el(ludzik(180, "malarz", "shock"), 1280, 680, A(19, "młody malarz") - 0.1, a="sr", z=6)
    b.el(tag("PABLO PICASSO · MALARZ", P, 28), 1380, 360, tp, a="pop", z=8)
    b.shake(tp + 0.2, 7)
    bs.append(b)

    # ── 20 ──
    b = B(20, "Obaj wychodzą", "nic nie mieli wspólnego", src="źródło: History.com, History Hit")
    to = A(20, "Obaj wychodzą")
    b.el(drzwi(240, 400, open_=True), 400, 640, b.start + 0.3, a="pop", z=3)
    b.el(ludzik(140, "poeta", "happy"), 660, 700, to, a="sl", z=5, out=A(20, "Ale Picasso"), oa="right", od=0.8)
    b.el(ludzik(140, "malarz", "happy"), 820, 700, to + 0.2, a="sl", z=5, out=A(20, "Ale Picasso") + 0.1, oa="right", od=0.8, snd=False)
    b.el(stamp("NIEWINNI", 80, GREEN), 760, 400, A(20, "nic wspólnego"), a="stamp", rot=-5, z=9)
    tp = A(20, "Ale Picasso")
    b.el(card(T("PODEJRZANY:", 36, G, "font-weight:900") + big("PICASSO", 90, P), 520, 260, border=P), 1320, 600, tp, a="pop", rot=2, z=6)
    ts = A(20, "scenarzysta")
    b.el(ypill("TEGO NIE WYMYŚLISZ", 40), 1320, 880, A(20, "Tego nie"), rot=-2, z=8)
    b.el(chyba(size=38), 1640, 780, ts, rot=6, z=10)
    bs.append(b)

    # ── 21 ZWROT ──
    b = B(21, "Najdziwniejsze", "kolejka do niczego", color=P, src="źródło: History.com, Smithsonian, History Hit")
    tl = A(21, "znów się otwiera")
    b.el(muzeum(300), 300, 470, tl - 0.1, a="pop", z=4, out=A(21, "Żeby zobaczyć") - 0.2)
    tt = A(21, "tłumami")
    b.el(glowy(12, 1000, "mix", 9), 700, 850, tt - 0.1, a="wipe", z=6)
    b.el(glowy(9, 760, "mix", 13), 620, 720, tt + 0.3, a="wipe", z=5, snd=False)
    b.el(big(cnt(b, 0, 1000, A(21, "Tysiące"), 0.8, "#+"), 110, Y), 820, 420, A(21, "Tysiące"), a="pop", z=8, out=A(21, "Żeby zobaczyć") - 0.1)
    tz = A(21, "pustą ścianę")
    b.el(sciana(380, 460, glow=False), 1500, 650, A(21, "Żeby zobaczyć"), a="sr", z=4)
    b.el(sciana(380, 460, glow=True), 1500, 650, A(21, "cztery haczyki") - 0.1, a="fade", z=5, snd="ding")
    b.el(stamp("PUSTA ŚCIANA", 56, Y), 1500, 340, tz, a="stamp", rot=4, z=9)
    b.punch.append([A(21, "cztery haczyki"), 0.04])
    bs.append(b)

    # ── 22 ──
    b = B(22, "Kafka w kolejce", "serio", src="źródło: Smithsonian, Washington Post, CrimeReads")
    tk = A(22, "Franz Kafka")
    b.el(ludzik(190, "kapelusz", "ok"), 420, 660, tk, a="sl", z=6)
    b.el(tag("FRANZ KAFKA", Y, 30), 420, 360, tk + 0.3, a="pop", z=8)
    tb = A(22, "Maksem Brodem")
    b.el(ludzik(170, "okulary", "ok"), 680, 680, tb - 0.2, a="sl", z=5, snd=False)
    b.el(tag("MAX BROD", "#fff", 28), 720, 460, tb + 0.2, a="pop", z=8)
    to = A(22, "Ogląda pustą")
    b.el(sciana(360, 440), 1300, 600, A(22, "Kafka.") - 0.1, a="sr", z=4)
    b.el(bubble("hm.", 44), 230, 470, to + 0.2, a="pop", z=9)
    tp = A(22, "po kafkowsku")
    b.el(ypill("BARDZIEJ PO KAFKOWSKU SIĘ NIE DA", 38), 960, 920, A(22, "Bardziej"), rot=-2, z=9)
    b.el(chyba(size=36), 1560, 830, tp + 0.3, rot=6, z=10)
    bs.append(b)

    # ── 23 ──
    b = B(23, "Nagle wszędzie", "gazety, pocztówki, piosenki", src="źródło: Smithsonian, History Hit")
    b.el(gazeta("GDZIE ONA JEST?", 340), 330, 520, A(23, "W gazetach"), a="drop", rot=-6, z=5)
    b.el(pocztowka(320), 760, 520, A(23, "na pocztówkach"), a="drop", rot=5, z=6)
    b.el(nuty(170), 1150, 500, A(23, "kabaretowych"), a="pop", idle="sway", z=6)
    b.el(bubble("haha, a gdzie obraz?", 32), 1530, 480, A(23, "w żartach"), a="pop", z=7)
    tu = A(23, "znają ten")
    b.el(glowy(10, 900, "mix", 21), 960, 870, A(23, "Ludzie, którzy") - 0.1, a="wipe", z=5)
    b.el(usmiech(520), 960, 720, tu, a="zoom", z=8, snd="ding")
    bs.append(b)

    # ── 24 GDZIE JEST OBRAZ ──
    b = B(24, "Jeden problem", "obrazu nie ma", src="źródło: History.com, Smithsonian, CrimeReads")
    tj = A(24, "jeden problem")
    b.el(sciana(260, 320), 300, 560, tj, a="pop", z=4, out=A(24, "A Peruggia") - 0.1)
    b.el(stamp("OBRAZU NIE MA", 52), 330, 820, A(24, "Obrazu nie ma"), a="stamp", rot=-4, z=9, out=A(24, "A Peruggia") - 0.1)
    tp = A(24, "A Peruggia")
    b.el(lozko(400), 560, 760, tp, a="sl", z=4)
    b.el(ludzik(160, "robotnik", "sly"), 520, 620, tp + 0.2, a="drop", z=5, snd=False)
    b.el(tag("PERUGGIA · POKÓJ W PARYŻU", P, 28), 560, 380, A(24, "Siedzi"), a="pop", z=8)
    tk = A(24, "kufrze")
    b.el(kufer(520), 1330, 650, tk - 0.4, a="pop", z=6)
    b.el(ypill("PODWÓJNE DNO", 42), 1260, 890, A(24, "podwójnym"), rot=-2, z=8)
    b.punch.append([A(24, "podwójnym"), 0.04])
    bs.append(b)

    # ── 25 ──
    b = B(25, "Policja puka", "i… nic", src="źródło: History.com, Smithsonian")
    tp = A(25, "Policja")
    b.el(drzwi(220, 380, open_=True), 380, 640, tp - 0.1, a="pop", z=3)
    b.el(ludzik(170, "policjant", "ok", hold="notes"), 520, 680, tp + 0.2, a="sl", z=6)
    b.el(bubble("pracował pan w muzeum?", 32), 560, 400, A(25, "pracował w muzeum") - 0.3, a="pop", z=8)
    b.el(ludzik(150, "robotnik", "happy"), 900, 690, A(25, "rozmawia"), a="pop", z=5)
    b.el(lozko(380), 1350, 800, A(25, "I na tym") - 0.2, a="su", z=4)
    tk = A(25, "Nikt nie")
    b.el(kufer(340, open_=False), 1350, 760, A(25, "I na tym"), a="su", z=5, snd=False)
    b.el(ypill("TUTAJ!", 50, P, "#fff"), 1350, 470, tk, a="drop", rot=-4, idle="pulse", z=9)
    b.draw("M1350 520 V640", tk + 0.3, 0.3, color=P, w=12, x=1350)
    bs.append(b)

    # ── 26 ──
    b = B(26, "Mija rok", "i drugi", src="źródło: Smithsonian, CrimeReads")
    tr = A(26, "Mija rok")
    b.el(kalendarz("rok", "1912", "", 220, RED), 380, 560, tr, a="drop", rot=-5, z=6, out=A(26, "Mija drugi") + 0.2, oa="up", od=0.5)
    b.el(kalendarz("rok", "1913", "", 220, BLUE), 380, 560, A(26, "Mija drugi"), a="drop", rot=4, z=7)
    tw = A(26, "W sumie")
    b.el(kufer(480, open_=False, dust=False), 1200, 640, b.start + 0.3, a="pop", z=4, out=tw + 0.5, od=0.6)
    b.el(kufer(480, open_=False, dust=True), 1200, 640, tw + 0.3, a="fade", z=5, snd=False)
    b.el(big(cnt(b, 0, 28, tw, 1.2, "# MIESIĘCY"), 96, Y), 1200, 900, tw + 0.1, a="pop", z=8)
    bs.append(b)

    # ── 27 WPADKA ──
    b = B(27, "Koniec 1913", "list do Florencji", src="źródło: History.com, History Hit")
    tp = A(27, "pisze do")
    b.el(koperta("DO ANTYKWARIUSZA, FLORENCJA", 380), 420, 600, tp, a="drop", rot=-4, z=6)
    ts = A(27, "Podpisuje")
    b.el(tag("PODPIS: „LEONARDO”", Y, 34), 420, 850, ts + 0.2, a="pop", rot=-2, z=8)
    b.el(chyba("(serio)", 40), 760, 920, A(27, "Serio"), rot=6, z=9)
    to = A(27, "oddam")
    b.el(bubble("oddam Mona Lisę Włochom!", 34), 1240, 380, to, a="pop", z=7)
    tl = A(27, "pięćset tysięcy")
    b.el(worek("500 000 LIRÓW", 300), 1320, 680, tl - 0.1, a="drop", z=6)
    b.shake(tl + 0.3, 6); b.sfx("ding", tl + 0.2, 1320)
    bs.append(b)

    # ── 28 ──
    b = B(28, "Sprawdzają", "to ona", src="źródło: History.com, NPR")
    ta = A(28, "Antykwariusz")
    b.el(ludzik(160, "okulary", "ok", hold="lupa"), 300, 680, ta, a="sl", z=6)
    b.el(tag("ANTYKWARIUSZ", "#fff", 28), 300, 400, ta + 0.4, a="pop", z=8)
    td = A(28, "dyrektora")
    b.el(ludzik(160, "cylinder", "ok", hold="lupa"), 560, 680, td, a="sl", z=6)
    b.el(tag("DYREKTOR UFFIZI", Y, 28), 600, 480, td + 0.4, a="pop", z=8)
    b.el(deska(220, 300), 1000, 640, A(28, "Oglądają"), a="pop", z=5)
    tt = A(28, "To ona")
    b.el(stamp("✓ ORYGINAŁ", 66, GREEN), 1000, 400, tt, a="stamp", rot=-4, z=9)
    tn = A(28, "Niedługo")
    b.el(ludzik(170, "robotnik", "sad"), 1460, 620, tn, a="sr", z=6)
    b.el(kajdanki2(200), 1460, 840, A(28, "w rękach"), a="drop", z=8, snd="stamp")
    b.shake(A(28, "w rękach") + 0.3, 6)
    bs.append(b)

    # ── 29 ──
    b = B(29, "Dlaczego?", "patriotyzm czy kasa", src="źródło: History.com, History Hit")
    tpa = A(29, "z patriotyzmu")
    b.el(ypill("„Z PATRIOTYZMU”", 46), 480, 360, tpa, rot=-3, z=8, out=A(29, "Dla uczciwości") - 0.2)
    tn = A(29, "Napoleon")
    b.el(ludzik(190, "napoleon", "ok"), 440, 660, tn - 0.1, a="sl", z=6)
    b.el(tag("NAPOLEON (RYSUNEK)", "#fff", 28), 440, 920, tn + 0.3, a="pop", z=8)
    tnp = A(29, "nieprawda")
    b.el(stamp("NIE ON", 80), 440, 500, tnp, a="stamp", rot=-8, z=9)
    b.el(os_czasu(760), 1220, 560, A(29, "ponad dwieście"), a="wipe", z=5)
    td = A(29, "Dla uczciwości")
    b.el(ypill("DLA UCZCIWOŚCI", 40), 1060, 330, td, rot=-2, z=9)
    b.el(worek("$?", 170), 1440, 820, A(29, "chciał zarobić") - 0.2, a="drop", z=7)
    b.el(T("śledczy: chodziło o pieniądze", 36, G, "font-weight:800"), 1060, 900, A(29, "śledczy"), a="fade", z=8, snd=False)
    bs.append(b)

    # ── 30 ──
    b = B(30, "Wyrok", "rok i 15 dni", src="źródło: Washington Post, History.com, Smithsonian")
    tw = A(30, "Wyrok")
    b.el(mlotek2(230), 330, 560, tw, a="drop", z=6, snd="stamp")
    b.shake(tw + 0.3, 8)
    b.el(card(big("1 ROK", 90, "#fff") + T("+ 15 DNI", 50, Y, "font-weight:900;font-style:italic"), 380, 260), 330, 820, A(30, "rok i"), a="pop", rot=-2, z=7)
    td = A(30, "Dla uczciwości")
    b.el(ypill("DLA UCZCIWOŚCI", 40), 960, 360, td, rot=-2, z=9)
    b.el(big("7–8 MIES.", 96, Y), 960, 560, A(30, "siedem albo"), a="pop", z=7)
    b.el(T("tyle odsiedział (źródła się różnią)", 34, G, "font-weight:800"), 960, 660, A(30, "siedem albo") + 0.4, a="fade", z=7, snd=False)
    tb = A(30, "we Włoszech")
    b.el(glowy(6, 480, "mix", 30), 1400, 830, tb, a="wipe", z=5)
    b.el(transparent("BRAWO?", 260), 1420, 560, A(30, "bohatera") - 0.3, a="drop", rot=4, z=6)
    b.el(chyba("(podobno)", 36), 1720, 420, A(30, "podobno"), rot=6, z=10)
    bs.append(b)

    # ── 31 FINAŁ ──
    b = B(31, "Powrót", "styczeń 1914", src="źródło: History.com, History Hit, Smithsonian")
    tw = A(31, "we Włoszech")
    b.el(mapka(420), 380, 560, tw - 0.2, a="zoom", z=4, out=A(31, "W styczniu") - 0.1)
    b.el(ypill("FLORENCJA", 36), 480, 780, A(31, "Florencji"), rot=-2, z=8, out=A(31, "W styczniu") - 0.1)
    ts = A(31, "W styczniu")
    b.el(kalendarz("styczeń", "1914", "Luwr", 230, BLUE), 330, 620, ts, a="drop", rot=-4, z=6)
    b.el(sciana(330, 400), 1500, 560, ts + 0.2, a="sr", z=4)
    b.el(zlota_rama(200, 260, "?", glow=True), 1500, 560, A(31, "wraca do") + 0.2, a="drop", z=6, snd="ding")
    tp = A(31, "w pierwsze")
    b.el(glowy(11, 900, "mix", 31), 860, 860, tp - 0.1, a="wipe", z=5)
    b.el(big(cnt(b, 0, 100, A(31, "ponad sto"), 1.0, "# 000+"), 100, Y), 860, 470, A(31, "ponad sto"), a="pop", z=8)
    b.el(T("w 2 dni", 44, "#fff", "font-weight:900;font-style:italic"), 860, 580, A(31, "ponad sto") + 0.4, a="pop", z=8, snd=False)
    bs.append(b)

    # ── 32 KONIEC ──
    b = B(32, "Dziś", "miliony co roku", src="źródło: Smithsonian")
    td = A(32, "Dziś co roku")
    tn = A(32, "Nie wiem.")
    b.el(glowy(14, 1200, "mix", 32), 760, 880, td, a="wipe", z=5, out=tn - 0.2)
    b.el(zlota_rama(220, 290, "?"), 760, 520, td + 0.2, a="pop", z=4, out=tn - 0.2)
    b.el(szyba(300, 380), 760, 520, A(32, "kuloodporną"), a="drop", z=6, out=tn - 0.2)
    tz = A(32, "zaczęło się")
    b.el(ludzik(150, "fartuch", "sly", hold="pakunek"), 1380, 620, tz, a="sr", z=6, out=tn - 0.2, oa="right")
    b.el(ludzik(150, "hydraulik", "happy", hold="klucz"), 1640, 640, A(32, "hydraulika"), a="sr", z=6, out=tn - 0.2, oa="right")
    tq = A(32, "Dziwna historia?")
    b.el(big("?", 200, P), 560, 760, tq, out=tn, oa="pop", od=0.2, idle="wig", z=8)
    tb = A(32, "Ale bangla")
    b.el(big("NIE WIEM,", 150), 960, 540, tn + 0.05, a="stamp", z=9)
    b.shake(tn + 0.25, 6)
    b.el(big("ALE BANGLA", 150, Y), 960, 700, tb, a="stamp", z=9)
    b.shake(tb + 0.2, 12); b.flash.append(tb + 0.2); b.punch.append([tb + 0.2, 0.03])
    b.el(chyba(size=52), 1480, 830, tb + 0.45, rot=-8, z=10)
    b.el(zlota_rama(130, 170, "?"), 420, 860, tb + 0.3, rot=-8, idle="bob", z=9)
    bs.append(b)

    # ── 33 ──
    b = B(33, "Następny odcinek", "kogut bez głowy")
    tw = A(33, "Wyślij to")
    tn = A(33, "A w następnym")
    b.el(ypill("WYŚLIJ TO KOMUŚ", 52), 960, 380, tw, rot=-2, out=tn, oa="up", od=0.3)
    b.el(card(T("KTO ZAWSZE MÓWI:<br>„NIKT NIE ZAUWAŻY”", 44, "#fff", "font-weight:900;font-style:italic;text-align:center"), 700, 220), 960, 640, A(33, "kto zawsze"), rot=1, out=tn, oa="down", od=0.3)
    b.el(ludzik(130, "fartuch", "sly", hold="pakunek"), 420, 700, A(33, "nikt nie"), a="sl", out=tn, oa="left", od=0.3)
    ti = tn + 0.15
    b.el(kogut(300), 960, 600, A(33, "kogut") - 0.1, a="drop", idle="wig", z=5)
    b.el(kalendarz("rok", "1945", "", 190, RED), 1440, 620, A(33, "półtora") - 0.1, a="pop", rot=5, z=6)
    b.el(ypill("KOGUT, KTÓRY ŻYŁ BEZ GŁOWY", 44), 960, 900, A(33, "bez głowy") - 0.3, rot=-2, z=9)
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
