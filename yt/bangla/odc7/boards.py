"""32 plansze „Dziwne historie #7: tańcząca plaga, Strasburg 1518” (Nie wiem, ale bangla).
Wszystkie rysunki własne (SVG/HTML), pisane od nowa pod ten odcinek: mieszczanie w średniowiecznych strojach
jako proste sylwetki-naklejki, kamienice z muru pruskiego, Ren, scena na targu, czerwone buty.
Pierwszej tancerki nie nazywamy (osoba prywatna). Ofiary pokazane spokojnie: sylwetki przysiadają, bez naklejek i żartów.
Święty Wit tylko jako aureola z podpisem (bez twarzy), historyk John Waller jako ikonka z podpisem (bez podobizny)."""
import math, random
from engine import *

CH = {1: "<b>01</b>tańcząca plaga", 2: "<b>02</b>strasburg", 3: "<b>03</b>pierwsze dni", 4: "<b>04</b>miasto gra",
      5: "<b>05</b>winny święty", 6: "<b>06</b>co to było?", 7: "<b>07</b>nie pierwszy raz", 8: "<b>08</b>finał"}
SEC = {**{i: 1 for i in range(1, 5)}, **{i: 2 for i in range(5, 7)}, **{i: 3 for i in range(7, 12)}, **{i: 4 for i in range(12, 17)},
       **{i: 5 for i in range(17, 23)}, **{i: 6 for i in range(23, 27)}, **{i: 7 for i in range(27, 29)}, **{i: 8 for i in range(29, 33)}}
OUTRO = 6.5
SKIN = "#e9c49f"
WOOD, WOOD_D = "#a8743f", "#6e4a26"
PLASTER = "#efe3c8"
BEAM = "#5a3a22"
SHOE = "#e0313a"
BLUE = "#4d8dff"
ROBES = ["#7a5a9a", "#3f6b4a", "#8a4a2a", "#3a4a6b", "#9a3f5a", "#6b6b3a"]
SRC_A = "źródło: Public Domain Review (J. Waller), History.com, Discover"
SRC_B = "źródło: Public Domain Review, Smithsonian, National Geographic"
SRC_C = "źródło: Public Domain Review, Popular Science, All That's Interesting"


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
def kobieta(size=200, col="#b0577a", pose=0, tired=False, shoes=None):
    """mieszczanka w długiej sukni i białym czepku; pose 0–3 = różne figury taneczne; tired → przysiada"""
    arms = [((-40, -10), (-96, -70), (40, -10), (96, -70)), ((-40, -10), (-100, 10), (40, -10), (90, -86)),
            ((-40, -10), (-84, -96), (40, -10), (104, 0)), ((-40, -10), (-70, 40), (40, -10), (70, 40))][pose % 4]
    if tired: arms = ((-40, -10), (-60, 50), (40, -10), (62, 50))
    a = "".join(f'<path d="M{x0} {y0} L{x1} {y1}" stroke="{col}" stroke-width="20" stroke-linecap="round"/>'
                f'<circle cx="{x1}" cy="{y1}" r="12" fill="{SKIN}"/>' for x0, y0, x1, y1 in (arms[0] + arms[1], arms[2] + arms[3]))
    sk = [0, 14, -14, 0][pose % 4] if not tired else 0
    dy = 40 if tired else 0
    feet = shoes or "#3a2a22"
    legs = (f'<path d="M-22 {104 - dy} L-30 {130 - dy // 2}" stroke="{feet}" stroke-width="16" stroke-linecap="round"/>'
            f'<path d="M22 {104 - dy} L{34 + sk} {128 - dy // 2}" stroke="{feet}" stroke-width="16" stroke-linecap="round"/>')
    dress = f'<path d="M-30 -20 Q0 -34 30 -20 L{58 + sk} {108 - dy} Q0 {124 - dy} {-58 + sk} {108 - dy} Z" fill="{col}"/>'
    apron = f'<path d="M-18 10 L18 10 L{26 + sk // 2} {96 - dy} L{-26 + sk // 2} {96 - dy} Z" fill="#f3ecd9" opacity=".85"/>'
    head = (f'<circle cx="0" cy="-58" r="30" fill="{SKIN}"/><path d="M-36 -54 Q-40 -98 0 -100 Q40 -98 36 -54 Q30 -78 0 -78 Q-30 -78 -36 -54 Z" fill="#fbf8f0"/>'
            f'<path d="M-36 -54 Q-44 -40 -30 -34 M36 -54 Q44 -40 30 -34" stroke="#fbf8f0" stroke-width="8" fill="none"/>')
    face = ('<path d="M-14 -60 H-6 M6 -60 H14" stroke="#111" stroke-width="5" stroke-linecap="round"/><path d="M-8 -44 Q0 -48 8 -44" stroke="#111" stroke-width="4" fill="none"/>' if tired else
            '<g class="eyes"><circle cx="-10" cy="-60" r="5" fill="#111"/><circle cx="10" cy="-60" r="5" fill="#111"/></g><ellipse cx="0" cy="-44" rx="6" ry="7" fill="#111"/>')
    rot = {0: -6, 1: 8, 2: -10, 3: 4}[pose % 4] if not tired else 0
    return (f'<svg width="{size}" height="{size * 1.4:.0f}" viewBox="-110 -120 220 260" style="overflow:visible;display:block">'
            f'<g transform="rotate({rot} 0 100) translate(0 {dy})"><g filter="url(#stk)">{a}{legs}{dress}{head}</g>{apron}{face}</g></svg>')


def mieszczanin(size=190, col="#3f6b4a", pose=0, hat="kaptur", tired=False, band=None):
    """mieszczanin w tunice i kapturze/czapce; pose jak wyżej; band = opaska na ramieniu (np. ZATRUDNIONY)"""
    arms = [((-38, 0), (-90, -64), (38, 0), (92, -50)), ((-38, 0), (-96, 26), (38, 0), (86, -84)),
            ((-38, 0), (-74, -96), (38, 0), (100, 10)), ((-38, 0), (-66, 54), (38, 0), (66, 54))][pose % 4]
    if tired: arms = ((-38, 0), (-60, 56), (38, 0), (60, 56))
    dy = 36 if tired else 0
    a = "".join(f'<path d="M{x0} {y0} L{x1} {y1}" stroke="{col}" stroke-width="20" stroke-linecap="round"/><circle cx="{x1}" cy="{y1}" r="12" fill="{SKIN}"/>'
                for x0, y0, x1, y1 in (arms[0] + arms[1], arms[2] + arms[3]))
    sk = [0, 16, -16, 0][pose % 4] if not tired else 0
    legs = (f'<path d="M-18 {70 - dy} L{-30 - sk} {124 - dy // 2}" stroke="#2c2620" stroke-width="18" stroke-linecap="round"/>'
            f'<path d="M18 {70 - dy} L{30 + sk} {124 - dy // 2}" stroke="#2c2620" stroke-width="18" stroke-linecap="round"/>')
    body = f'<path d="M-40 -16 Q0 -30 40 -16 L46 {78 - dy} Q0 {88 - dy} -46 {78 - dy} Z" fill="{col}"/><rect x="-44" y="{30 - dy // 2}" width="88" height="10" fill="#2c2620"/>'
    hd = {"kaptur": f'<path d="M-40 -40 Q-44 -112 0 -114 Q44 -112 40 -40 Q24 -20 0 -22 Q-24 -20 -40 -40 Z" fill="{col}"/><circle cx="0" cy="-56" r="26" fill="{SKIN}"/>',
          "czapka": f'<circle cx="0" cy="-56" r="30" fill="{SKIN}"/><path d="M-34 -70 Q-30 -104 6 -100 Q40 -98 34 -70 Z" fill="#c9302c"/><path d="M30 -92 Q60 -92 56 -60" stroke="#c9302c" stroke-width="10" fill="none" stroke-linecap="round"/>',
          "biret": f'<circle cx="0" cy="-56" r="30" fill="{SKIN}"/><rect x="-36" y="-102" width="72" height="30" rx="6" fill="#15161a"/><rect x="-44" y="-78" width="88" height="10" rx="5" fill="#15161a"/>'}[hat]
    face = ('<path d="M-13 -58 H-5 M5 -58 H13" stroke="#111" stroke-width="5" stroke-linecap="round"/>' if tired else
            '<g class="eyes"><circle cx="-10" cy="-58" r="5" fill="#111"/><circle cx="10" cy="-58" r="5" fill="#111"/></g><path d="M-8 -42 Q0 -34 8 -42" stroke="#111" stroke-width="4" fill="none"/>')
    bd = f'<g transform="rotate(-20 -70 -30)"><rect x="-100" y="-44" width="70" height="26" rx="6" fill="{Y}"/>{txt_svg(-65, -25, band, 14, "#111", it=False)}</g>' if band else ""
    rot = {0: 6, 1: -8, 2: 10, 3: -4}[pose % 4] if not tired else 0
    return (f'<svg width="{size}" height="{size * 1.4:.0f}" viewBox="-110 -130 220 270" style="overflow:visible;display:block">'
            f'<g transform="rotate({rot} 0 100) translate(0 {dy})"><g filter="url(#stk)">{a}{legs}{body}{hd}</g>{face}{bd}</g></svg>')


def kamienice(w=1500, n=6, seed=1, lit=(), doors_open=()):
    """rząd kamienic z muru pruskiego (belki + tynk), dachy w spadzie"""
    r = random.Random(seed); s = ""; cw = w / n
    for i in range(n):
        x = i * cw; h = r.uniform(300, 380); top = 420 - h
        roof = r.choice(["#8a3b2c", "#6b3a2c", "#7a4a34"])
        s += (f'<rect x="{x + 6:.0f}" y="{top:.0f}" width="{cw - 12:.0f}" height="{h:.0f}" fill="{PLASTER}"/>'
              f'<path d="M{x:.0f} {top:.0f} L{x + cw / 2:.0f} {top - 110:.0f} L{x + cw:.0f} {top:.0f} Z" fill="{roof}"/>'
              f'<path d="M{x + 6:.0f} {top + h / 2:.0f} H{x + cw - 6:.0f} M{x + 6:.0f} {top + 8:.0f} H{x + cw - 6:.0f} M{x + 10:.0f} {top + h / 2:.0f} L{x + cw / 2:.0f} {top + 8:.0f} L{x + cw - 10:.0f} {top + h / 2:.0f}" stroke="{BEAM}" stroke-width="9" fill="none"/>')
        for j in range(2):
            wx = x + cw * (0.22 + 0.36 * j); wy = top + h / 2 - 90
            col = Y if (i, j) in lit else "#1d2230"
            s += f'<rect x="{wx:.0f}" y="{wy:.0f}" width="{cw * 0.2:.0f}" height="60" fill="{col}" stroke="{BEAM}" stroke-width="6"/>'
        dc = "#111" if i in doors_open else "#6e4a26"
        s += f'<path d="M{x + cw / 2 - 34:.0f} 420 V{top + h - 110:.0f} Q{x + cw / 2:.0f} {top + h - 150:.0f} {x + cw / 2 + 34:.0f} {top + h - 110:.0f} V420 Z" fill="{dc}" stroke="{BEAM}" stroke-width="6"/>'
    return svgw(w, w * 0.3, f"0 -60 {w} 480", s)


def bruk(w=1600, seed=4):
    r = random.Random(seed); s = ""
    for row in range(3):
        x = -r.uniform(0, 40)
        while x < w:
            ww = r.uniform(70, 110)
            s += f'<ellipse cx="{x + ww / 2:.0f}" cy="{20 + row * 34}" rx="{ww / 2 - 4:.0f}" ry="14" fill="#4b4f59"/>'
            x += ww
    return f'<svg width="{w}" height="110" viewBox="0 0 {w} 110" style="overflow:hidden;display:block">{s}</svg>'


def kal(mid, top="", w=230, col=RED):
    """zrywana kartka kalendarza z ząbkami u dołu"""
    teeth = " ".join(f"L{w * (k + 0.5) / 10:.0f} {196 + (8 if k % 2 else 0)}" for k in range(10))
    tp = txt_svg(w / 2, 46, top, 30, "#fff") if top else ""
    return (f'<svg width="{w}" height="{w * 0.9:.0f}" viewBox="0 0 {w} 210" style="overflow:visible;display:block"><g filter="url(#stk)">'
            f'<path d="M0 0 H{w} V196 {teeth} L0 196 Z" fill="#fdfaf2"/><rect x="0" y="0" width="{w}" height="64" fill="{col}"/></g>'
            f'{tp}{txt_svg(w / 2, 158, mid, 82 if len(mid) < 5 else 56, "#111")}</svg>')


def nuta(size=90, col="#fff"):
    return svgw(size, size, "-50 -60 100 110", f'<ellipse cx="-14" cy="34" rx="22" ry="16" fill="{col}" transform="rotate(-20 -14 34)"/><path d="M6 30 V-50 L40 -38" stroke="{col}" stroke-width="10" fill="none" stroke-linecap="round"/>')


def przekres(inner_svg, size=150):
    return (f'<svg width="{size}" height="{size}" viewBox="-80 -80 160 160" style="overflow:visible;display:block"><g filter="url(#stk)">'
            f'<circle cx="0" cy="0" r="68" fill="#1c1f25"/>{inner_svg}</g><path d="M-52 -52 L52 52" stroke="{RED}" stroke-width="14" stroke-linecap="round"/></svg>')


def mapa_ren(w=900, pins=(), river_col="#4d8dff", extra=""):
    """uproszczona mapa doliny Renu: rzeka z gór na północ, punkty miast (pins: (x, y, nazwa, kolor))"""
    s = (f'<rect x="0" y="0" width="900" height="560" rx="30" fill="#1d2b22"/>'
         f'<path d="M560 560 C540 470 500 430 470 360 C440 290 470 230 420 160 C380 100 330 70 300 0" stroke="{river_col}" stroke-width="22" fill="none" stroke-linecap="round"/>'
         f'<path d="M640 560 L700 500 L760 540 L820 480 L900 520 V560 Z" fill="#33463a"/>')
    for x, y, n, c in pins:
        s += f'<circle cx="{x}" cy="{y}" r="18" fill="{c}" stroke="#111" stroke-width="5"/>{txt_svg(x + (30 if x < 600 else -30), y + 12, n, 32, "#fff", "start" if x < 600 else "end")}'
    s += txt_svg(600, 470, "REN", 34, "#9cc2ff", "start") + extra
    return svgw(w, w * 560 / 900, "0 0 900 560", s)


def klos(size=170, stage=0, ergot=False):
    """kłos zboża; stage 0 zdrowy, 1–2 więdnie; ergot → ciemne narośla"""
    col = ["#e8c25a", "#b99a4a", "#7d6b40"][stage]
    bend = [0, 24, 48][stage]
    g = "".join(f'<ellipse cx="{(-14 if k % 2 else 14) + bend * (k / 8)}" cy="{-30 - k * 22}" rx="14" ry="22" fill="{"#2a1a24" if ergot and k in (2, 5, 7) else col}" '
                f'transform="rotate({-30 if k % 2 else 30} {(-14 if k % 2 else 14) + bend * (k / 8)} {-30 - k * 22})"/>' for k in range(9))
    erg = "".join(f'<path d="M{(14 if k % 2 == 0 else -14) + bend * (k / 8):.0f} {-30 - k * 22} l{8 if k % 2 == 0 else -8} -30" stroke="#2a1a24" stroke-width="12" stroke-linecap="round"/>' for k in (2, 5, 7)) if ergot else ""
    return svgw(size, size * 1.6, "-90 -240 180 300", f'<path d="M0 60 Q{bend / 2} -60 {bend} -220" stroke="{col}" stroke-width="10" fill="none"/>{g}{erg}')


def talerz(w=240, empty=True):
    return svgw(w, w * 0.5, "-120 -60 240 120", f'<ellipse cx="0" cy="0" rx="116" ry="44" fill="#e8e6df"/><ellipse cx="0" cy="-4" rx="76" ry="26" fill="#cfcac0"/>'
                + ("" if empty else '<ellipse cx="0" cy="-10" rx="40" ry="14" fill="#c98a4a"/>'))


def termometr(w=110, hot=True):
    c = RED if hot else BLUE
    lvl = -150 if hot else -40
    return svgw(w, w * 2.3, "-50 -200 100 260",
                f'<rect x="-22" y="-190" width="44" height="210" rx="22" fill="#fbf8f0"/><circle cx="0" cy="26" r="40" fill="{c}"/>'
                f'<rect x="-10" y="{lvl}" width="20" height="{10 - lvl}" fill="{c}"/>' + "".join(f'<path d="M14 {-160 + k * 30} H22" stroke="#999" stroke-width="4"/>' for k in range(6)))


def recepta(txt="TAŃCZYĆ DALEJ", w=440, rot=-3):
    return (f'<div style="width:{w}px;background:#fdfaf2;color:#111;border:4px solid #111;border-radius:8px;box-shadow:0 10px 0 #000;transform:rotate({rot}deg);font-family:Poppins;padding:18px 24px">'
            f'<div style="font-weight:900;font-style:italic;font-size:{w * 0.13:.0f}px;color:{RED};line-height:1">Rp.</div>'
            f'<div style="font-weight:900;font-style:italic;font-size:{w * 0.1:.0f}px;line-height:1.1;margin:10px 0 12px">{txt}</div>'
            f'<div style="height:6px;background:#bbb;width:70%;margin:6px 0"></div><div style="height:6px;background:#bbb;width:50%"></div></div>')


def stol_rady(w=640):
    s = f'<rect x="20" y="150" width="600" height="40" rx="8" fill="{WOOD}"/><rect x="60" y="190" width="24" height="90" fill="{WOOD_D}"/><rect x="556" y="190" width="24" height="90" fill="{WOOD_D}"/>'
    for i in range(4):
        x = 110 + i * 140
        s += (f'<path d="M{x - 50} 150 Q{x - 50} 70 {x} 70 Q{x + 50} 70 {x + 50} 150 Z" fill="#5a2a3a"/><circle cx="{x}" cy="40" r="32" fill="{SKIN}"/>'
              f'<rect x="{x - 36}" y="-6" width="72" height="26" rx="6" fill="#15161a"/>')
    return svgw(w, w * 0.5, "0 -20 640 320", s)


def lekarz(size=220):
    return (f'<svg width="{size}" height="{size * 1.3:.0f}" viewBox="-90 -140 180 240" style="overflow:visible;display:block"><g filter="url(#stk)">'
            f'<path d="M-62 96 Q-62 10 0 10 Q62 10 62 96 Z" fill="#2d2f36"/><circle cx="0" cy="-30" r="40" fill="{SKIN}"/>'
            f'<path d="M-44 -46 Q-40 -96 0 -96 Q40 -96 44 -46 L30 -60 Q0 -76 -30 -60 Z" fill="#15161a"/>'
            f'<g transform="translate(56 40) rotate(-10)"><rect x="-30" y="-36" width="60" height="78" rx="4" fill="#8a3b2c"/><rect x="-24" y="-30" width="48" height="66" fill="#efe3c8"/></g></g>'
            f'<g class="eyes"><circle cx="-14" cy="-30" r="6" fill="#111"/><circle cx="14" cy="-30" r="6" fill="#111"/></g><path d="M-12 -6 H12" stroke="#111" stroke-width="5"/></svg>')


def scena(w=620, built=1.0):
    n = max(1, int(7 * built))
    s = "".join(f'<rect x="{10 + k * 86}" y="100" width="80" height="34" rx="4" fill="{WOOD if k % 2 else "#b88550"}"/>' for k in range(n))
    s += f'<rect x="20" y="134" width="20" height="90" fill="{WOOD_D}"/><rect x="580" y="134" width="20" height="90" fill="{WOOD_D}"/><rect x="300" y="134" width="20" height="90" fill="{WOOD_D}"/>'
    return svgw(w, w * 0.4, "0 80 620 160", s)


def beben(w=200):
    return svgw(w, w, "-100 -100 200 200",
                f'<ellipse cx="0" cy="-40" rx="80" ry="26" fill="#efe3c8"/><path d="M-80 -40 V50 Q0 84 80 50 V-40 Q0 -14 -80 -40 Z" fill="{RED}"/>'
                f'<path d="M-80 -30 L-40 50 L0 -14 L40 56 L80 -30" stroke="#fff" stroke-width="6" fill="none"/>'
                f'<path d="M-30 -64 L-90 -120 M30 -64 L70 -130" stroke="{WOOD}" stroke-width="10" stroke-linecap="round"/>')


def piszczalka(w=260):
    return svgw(w, w * 0.3, "0 -40 260 80",
                f'<rect x="0" y="-16" width="240" height="32" rx="16" fill="{WOOD}"/><path d="M240 -20 L262 -30 V30 L240 20 Z" fill="{WOOD_D}"/>'
                + "".join(f'<circle cx="{70 + k * 34}" cy="0" r="7" fill="#2c2620"/>' for k in range(5)))


def sakiewka(w=200):
    return svgw(w, w, "-100 -100 200 200",
                f'<path d="M-70 80 Q-100 -20 -30 -50 L30 -50 Q100 -20 70 80 Z" fill="#8a5a32"/><path d="M-36 -50 Q0 -80 36 -50" stroke="#5a3b22" stroke-width="14" fill="none"/>'
                f'<circle cx="0" cy="20" r="34" fill="{Y}" stroke="#c99a12" stroke-width="6"/>{txt_svg(0, 34, "$", 40, "#111")}')


def szyld(txt, w=360, col=WOOD):
    return (f'<div style="width:{w}px;text-align:center;font-family:Poppins"><div style="height:30px;width:8px;background:#555;margin:0 auto"></div>'
            f'<div style="background:{col};border:6px solid #3a2414;border-radius:14px;box-shadow:0 10px 0 #000;padding:14px 10px;'
            f'font-weight:900;font-style:italic;font-size:{w * 0.13:.0f}px;color:#fff;text-transform:uppercase">{txt}</div></div>')


def plakat(w=460):
    return (f'<div style="width:{w}px;background:#f4e6c4;border:5px solid #3a2414;box-shadow:0 10px 0 #000;transform:rotate(2deg);font-family:Poppins;color:#3a2414;text-align:center;padding:20px 14px">'
            f'<div style="font-weight:900;font-style:italic;font-size:{w * 0.15:.0f}px;line-height:1">WIELKA ZABAWA</div>'
            f'<div style="font-weight:800;font-size:{w * 0.07:.0f}px;margin-top:10px;color:{RED}">WSTĘP WOLNY · DZIEŃ I NOC</div></div>')


def girlanda(w=1500, seed=7):
    r = random.Random(seed); n = 18; s = f'<path d="M0 10 Q{w / 2} 80 {w} 10" stroke="#ddd" stroke-width="5" fill="none"/>'
    for i in range(n):
        u = (i + .5) / n; x = u * w; y = 10 + 4 * 70 * u * (1 - u)
        c = [Y, P, "#4d8dff", GREEN][r.randrange(4)]
        s += f'<path d="M{x - 24:.0f} {y:.0f} L{x + 24:.0f} {y:.0f} L{x:.0f} {y + 52:.0f} Z" fill="{c}"/>'
    return f'<svg width="{w}" height="130" viewBox="0 0 {w} 130" style="overflow:visible;display:block">{s}</svg>'


def pergamin(inner, w=420, h=300):
    return (f'<div style="width:{w}px;height:{h}px;background:#e9dbb5;border-radius:12px 40px 12px 40px;border:5px solid #8a6a3a;box-shadow:0 10px 0 #000;'
            f'display:flex;flex-direction:column;align-items:center;justify-content:center;color:#3a2414;font-family:Poppins;text-align:center">{inner}</div>')


def waga(w=440):
    return svgw(w, w * 0.7, "-220 -190 440 300",
                f'<rect x="-12" y="-150" width="24" height="240" fill="#9aa0a8"/><rect x="-80" y="86" width="160" height="24" rx="10" fill="#7a8088"/>'
                f'<path d="M-170 -150 H170" stroke="#cfd6df" stroke-width="12" stroke-linecap="round"/><path d="M-170 -150 L-210 -60 M-170 -150 L-130 -60 M170 -150 L130 -60 M170 -150 L210 -60" stroke="#cfd6df" stroke-width="5"/>'
                f'<path d="M-220 -60 H-120 Q-130 -26 -170 -26 Q-210 -26 -220 -60 Z" fill="{Y}"/><path d="M120 -60 H220 Q210 -26 170 -26 Q130 -26 120 -60 Z" fill="{Y}"/>'
                f'{txt_svg(-170, -76, "?", 44)}{txt_svg(170, -76, "?", 44)}')


def chmura_kara(w=520):
    return svgw(w, w * 0.6, "-260 -150 520 310",
                f'<path d="M-200 30 Q-250 -40 -170 -70 Q-150 -140 -60 -120 Q0 -170 80 -120 Q170 -140 190 -60 Q260 -40 210 30 Z" fill="#59606e"/>'
                f'<path d="M-20 30 L-60 110 L-14 104 L-44 160 L40 80 L-4 86 L24 30 Z" fill="{Y}"/>')


def tabliczka(txt, w=420):
    return (f'<div style="width:{w}px;text-align:center;font-family:Poppins"><div style="background:#fdfaf2;color:{RED};border:8px solid {RED};border-radius:12px;box-shadow:0 10px 0 #000;'
            f'padding:14px 0;font-weight:900;font-style:italic;font-size:{w * 0.14:.0f}px">{txt}</div><div style="width:18px;height:160px;background:{WOOD_D};margin:0 auto"></div></div>')


def aureola(w=260):
    return (f'<svg width="{w}" height="{w}" viewBox="-130 -130 260 260" style="overflow:visible;display:block"><g filter="url(#glow)">'
            f'<ellipse cx="0" cy="-60" rx="90" ry="26" fill="none" stroke="{Y}" stroke-width="16"/></g>'
            f'<g filter="url(#stk)"><path d="M-70 120 Q-70 0 0 -10 Q70 0 70 120 Z" fill="#6b5aa8"/><circle cx="0" cy="-10" r="0"/></g>'
            f'<circle cx="0" cy="-16" r="40" fill="#1c1f25" stroke="#fff" stroke-width="6"/>{txt_svg(0, -2, "?", 40, "#fff")}</svg>')


def woz(w=360, n=2, seed=2):
    s = (f'<path d="M20 60 Q180 -60 340 60 Z" fill="#d9cfb4"/><rect x="10" y="60" width="340" height="70" rx="8" fill="{WOOD}"/>'
         f'<circle cx="80" cy="140" r="38" fill="#3a2414"/><circle cx="80" cy="140" r="16" fill="{WOOD}"/><circle cx="280" cy="140" r="38" fill="#3a2414"/><circle cx="280" cy="140" r="16" fill="{WOOD}"/>'
         f'<path d="M350 90 H420" stroke="{WOOD_D}" stroke-width="12"/>')
    return svgw(w, w * 0.55, "0 -40 430 230", s)


def kapliczka(w=300):
    return svgw(w, w, "-150 -170 300 320",
                f'<path d="M-150 150 Q-40 -10 0 -10 Q40 -10 150 150 Z" fill="#3c5a3a"/>'
                f'<rect x="-40" y="-90" width="80" height="90" fill="#efe3c8"/><path d="M-56 -90 L0 -150 L56 -90 Z" fill="#8a3b2c"/>'
                f'<path d="M0 -150 V-176 M-12 -166 H12" stroke="{Y}" stroke-width="8"/><path d="M-16 0 V-50 Q0 -66 16 -50 V0 Z" fill="#3a2414"/>')


def drogowskaz(txt, w=340):
    return (f'<div style="width:{w}px;font-family:Poppins"><div style="position:relative;background:{WOOD};color:#fff;font-weight:900;font-style:italic;font-size:{w * 0.13:.0f}px;'
            f'padding:12px 30px;border:5px solid #3a2414;box-shadow:0 8px 0 #000;clip-path:polygon(0 0,86% 0,100% 50%,86% 100%,0 100%)">{txt} →</div>'
            f'<div style="width:16px;height:150px;background:{WOOD_D};margin-left:40px"></div></div>')


def buty(w=360, cross=False):
    c = f'<path d="M-90 -36 V-6 M-104 -22 H-76 M90 -36 V-6 M76 -22 H104" stroke="#fff" stroke-width="7"/>' if cross else ""
    one = lambda x, f: (f'<g transform="translate({x} 0) scale({f} 1)"><path d="M-60 -50 Q-62 20 -40 34 H80 Q96 30 92 10 Q86 -8 40 -16 L20 -50 Z" fill="{SHOE}"/>'
                        f'<path d="M-40 34 H80" stroke="#7a1a1f" stroke-width="10"/><path d="M-52 -40 Q-10 -30 20 -48" stroke="#ff8a8f" stroke-width="6" fill="none"/></g>')
    return svgw(w, w * 0.45, "-180 -80 360 140", one(-90, 1) + one(90, 1) + c)


def krzyzyk(w=90):
    return svgw(w, w * 1.4, "-30 -60 60 110", f'<rect x="-8" y="-56" width="16" height="104" rx="4" fill="#c9a24a"/><rect x="-30" y="-30" width="60" height="16" rx="4" fill="#c9a24a"/>')


def krople(w=200):
    return svgw(w, w * 0.6, "-100 -60 200 120", "".join(f'<path d="M{x} {y - 24} Q{x + 16} {y} {x} {y + 12} Q{x - 16} {y} {x} {y - 24} Z" fill="#9cc2ff"/>' for x, y in ((-60, 0), (0, -30), (60, 10), (20, 40))), sticker=False)


def lupa(w=200):
    return svgw(w, w, "-100 -100 200 200", '<circle cx="-14" cy="-14" r="60" fill="#cfe7ff" fill-opacity=".25" stroke="#cfd6df" stroke-width="16"/><path d="M30 30 L84 84" stroke="#5a3b22" stroke-width="24" stroke-linecap="round"/>')


def chleb(w=200):
    return svgw(w, w * 0.6, "-100 -60 200 120", f'<path d="M-90 30 Q-100 -50 0 -50 Q100 -50 90 30 Z" fill="#c98a4a"/><path d="M-40 -30 L-20 0 M0 -36 L20 -4 M40 -30 L60 0" stroke="#8a5a2a" stroke-width="8" stroke-linecap="round"/>')


def ludzik_krazenie(size=300):
    """schemat: ludzik z przyciemnionymi dłońmi i stopami (krążenie)"""
    return (f'<svg width="{size}" height="{size * 1.3:.0f}" viewBox="-110 -140 220 290" style="overflow:visible;display:block"><g filter="url(#stk)">'
            f'<circle cx="0" cy="-100" r="30" fill="#fbf8f0"/><rect x="-36" y="-64" width="72" height="110" rx="24" fill="#fbf8f0"/>'
            f'<path d="M-36 -50 L-80 30 M36 -50 L80 30 M-20 46 L-30 120 M20 46 L30 120" stroke="#fbf8f0" stroke-width="24" stroke-linecap="round"/></g>'
            f'<circle cx="-82" cy="34" r="16" fill="#3a2a44"/><circle cx="82" cy="34" r="16" fill="#3a2a44"/><ellipse cx="-34" cy="128" rx="20" ry="12" fill="#3a2a44"/><ellipse cx="34" cy="128" rx="20" ry="12" fill="#3a2a44"/>'
            f'<path d="M0 -40 V30" stroke="{RED}" stroke-width="8" stroke-dasharray="10 8"/></svg>')


def waller(size=200):
    """ikonka historyka (bez podobizny): sylwetka z książką"""
    return (f'<svg width="{size}" height="{size * 1.3:.0f}" viewBox="-80 -140 160 230" style="overflow:visible;display:block"><g filter="url(#stk)">'
            f'<path d="M-62 90 Q-62 12 0 12 Q62 12 62 90 Z" fill="#4a5a7a"/><circle cx="0" cy="-26" r="40" fill="#cfd6df"/>'
            f'<g transform="translate(-60 40) rotate(12)"><rect x="-28" y="-34" width="56" height="70" rx="4" fill="{Y}"/><path d="M-20 -20 H20 M-20 -6 H20 M-20 8 H12" stroke="#111" stroke-width="4"/></g></g>'
            f'{txt_svg(0, -14, "?", 40, "#4a5a7a")}</svg>')


def glowa_trybiki(size=440):
    def gear(cx, cy, r, col):
        t = "".join(f'<rect x="{cx - 8}" y="{cy - r - 14}" width="16" height="24" fill="{col}" transform="rotate({k * 45} {cx} {cy})"/>' for k in range(8))
        return t + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}"/><circle cx="{cx}" cy="{cy}" r="{r * 0.35:.0f}" fill="#1c1f25"/>'
    return svgw(size, size, "-200 -200 400 400",
                f'<path d="M-150 160 Q-190 -10 -120 -120 Q-40 -200 70 -170 Q170 -130 170 -20 Q170 40 140 70 L150 120 Q120 130 110 160 Z" fill="#2a2f3c"/>'
                + gear(-60, -60, 50, Y) + gear(50, -20, 40, P) + gear(-20, 60, 36, "#4d8dff"))


def podium(w=620):
    return svgw(w, w * 0.55, "0 0 620 340",
                f'<rect x="220" y="60" width="180" height="280" fill="{Y}"/><rect x="30" y="160" width="190" height="180" fill="#cfd6df"/><rect x="400" y="210" width="190" height="130" fill="#c9955a"/>'
                f'{txt_svg(310, 210, "1", 110, "#111")}{txt_svg(125, 280, "2", 80, "#111")}{txt_svg(495, 310, "3", 70, "#111")}')


def okna_glowy(w=760, seed=5):
    r = random.Random(seed); s = ""
    for i in range(4):
        x = 20 + i * 190
        s += f'<rect x="{x}" y="0" width="150" height="150" fill="#1d2230" stroke="{BEAM}" stroke-width="10"/>'
        s += f'<circle cx="{x + 75}" cy="96" r="36" fill="{SKIN}"/><path d="M{x + 39} 86 Q{x + 75} 40 {x + 111} 86" fill="{r.choice(ROBES)}"/>'
        s += f'<circle cx="{x + 62}" cy="98" r="5" fill="#111"/><circle cx="{x + 88}" cy="98" r="5" fill="#111"/><ellipse cx="{x + 75}" cy="116" rx="6" ry="7" fill="#111"/>'
    return svgw(w, w * 0.22, "0 -10 780 170", s)


def zegar(w=200, h=5, m=0):
    a_h = math.radians(h * 30 + m * 0.5 - 90); a_m = math.radians(m * 6 - 90)
    return svgw(w, w, "-100 -100 200 200",
                f'<circle cx="0" cy="0" r="86" fill="#fdfaf2"/>' + "".join(f'<path d="M{70 * math.cos(k * math.pi / 6):.0f} {70 * math.sin(k * math.pi / 6):.0f} L{80 * math.cos(k * math.pi / 6):.0f} {80 * math.sin(k * math.pi / 6):.0f}" stroke="#111" stroke-width="6"/>' for k in range(12))
                + f'<path d="M0 0 L{44 * math.cos(a_h):.0f} {44 * math.sin(a_h):.0f}" stroke="#111" stroke-width="10" stroke-linecap="round"/>'
                f'<path d="M0 0 L{66 * math.cos(a_m):.0f} {66 * math.sin(a_m):.0f}" stroke="{RED}" stroke-width="6" stroke-linecap="round"/>')


def gosc(size=230):
    """weselny gość w marynarce i krawacie"""
    return (f'<svg width="{size}" height="{size * 1.3:.0f}" viewBox="-80 -140 160 230" style="overflow:visible;display:block"><g filter="url(#stk)">'
            f'<path d="M-62 90 Q-62 12 0 12 Q62 12 62 90 Z" fill="#23262e"/><circle cx="0" cy="-26" r="40" fill="{SKIN}"/>'
            f'<path d="M-40 -40 Q-36 -76 0 -76 Q36 -76 40 -40 Q20 -56 0 -54 Q-20 -56 -40 -40 Z" fill="#3a2a22"/></g>'
            f'<path d="M-24 14 L0 44 L24 14" stroke="#fff" stroke-width="7" fill="none"/><path d="M0 22 L-9 44 L0 80 L9 44 Z" fill="{P}"/>'
            f'<path d="M-22 -24 Q-14 -32 -6 -24 M6 -24 Q14 -32 22 -24" stroke="#111" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M-14 -2 Q0 12 14 -2" stroke="#111" stroke-width="5" fill="none"/></svg>')


def sztaluga(w=320):
    return svgw(w, w * 1.2, "-160 -200 320 400",
                f'<path d="M-90 190 L-10 -180 M90 190 L10 -180 M0 -170 V190" stroke="{WOOD}" stroke-width="16" stroke-linecap="round"/>'
                f'<rect x="-120" y="-130" width="240" height="190" fill="#c9a24a"/><rect x="-100" y="-110" width="200" height="150" fill="#2a2f3c"/>'
                f'{txt_svg(0, -14, "?", 90, Y)}<rect x="-130" y="60" width="260" height="20" fill="{WOOD_D}"/>')


def mlotek(w=220):
    return svgw(w, w * 0.8, "-110 -90 220 180",
                f'<rect x="-70" y="-70" width="110" height="60" rx="12" fill="{WOOD}" transform="rotate(-30 -15 -40)"/>'
                f'<rect x="-6" y="-30" width="20" height="130" rx="8" fill="{WOOD_D}" transform="rotate(-30 4 35)"/><rect x="-100" y="60" width="160" height="30" rx="8" fill="{WOOD_D}"/>')


def kubek_brush(w=120):
    return svgw(w, w * 1.6, "-40 -110 80 160", f'<rect x="-30" y="-20" width="60" height="70" rx="6" fill="#9aa0a8"/><path d="M-10 -20 L-20 -100 M8 -20 L24 -96" stroke="{WOOD}" stroke-width="8"/><path d="M-24 -108 l8 14 M20 -104 l8 12" stroke="{P}" stroke-width="10" stroke-linecap="round"/>')


# ─────────── plansze ───────────
def build():
    bs = []

    # ── 01 HOOK ──
    b = B(1, "Strasburg, 1518", "lato. jedna kobieta. jedna uliczka.", src=SRC_A)
    t0 = A(1, "Strasburg")
    b.el(kamienice(1560, 6, 3, doors_open=(2,)), 960, 600, t0 + 0.05, a="su", z=2)
    b.el(bruk(1700), 960, 925, t0 + 0.2, a="wipe", z=3, snd=False)
    b.el(kal("1518", "LATO", 230, RED), 300, 470, t0 + 0.4, a="drop", rot=-5, z=8)
    tk = A(1, "Kobieta wychodzi")
    b.el(kobieta(220, "#b0577a", 3), 960, 760, tk - 0.1, a="su", z=6, out=A(1, "I zaczyna") + 0.1, oa="fade", od=0.08)
    tz = A(1, "I zaczyna")
    b.el(kobieta(220, "#b0577a", 0), 960, 740, tz + 0.1, a="pop", idle="sway", z=6, snd=False)
    b.draw("M840 600 Q800 560 830 520 M1080 600 Q1120 560 1090 520", tz + 0.3, 0.4, color=Y, w=8, x=960)
    b.el(stamp("TAŃCZY", 70, Y), 1520, 420, tz + 0.5, a="stamp", rot=6, z=9)
    b.shake(tz + 0.6, 6)
    bs.append(b)

    # ── 02 ──
    b = B(2, "Bez muzyki", "i bez powodu", color=P)
    tbm = A(2, "Bez muzyki")
    b.el(przekres('<ellipse cx="-14" cy="30" rx="20" ry="14" fill="#fff"/><path d="M4 26 V-40 L34 -30" stroke="#fff" stroke-width="9" fill="none"/>', 160), 360, 420, tbm, a="pop", z=6)
    tbs = A(2, "Bez święta")
    b.el(przekres(f'<path d="M-40 40 L0 -50 L40 40 Z" fill="{Y}"/><circle cx="-14" cy="0" r="7" fill="{P}"/><circle cx="12" cy="20" r="7" fill="#4d8dff"/>', 160), 600, 420, tbs, a="pop", z=6)
    tbp = A(2, "Bez powodu")
    b.el(przekres(txt_svg(0, 26, "?", 90, "#fff"), 160), 840, 420, tbp, a="pop", z=6)
    tt = A(2, "Tańczy, aż")
    b.el(kobieta(200, "#b0577a", 1), 1300, 680, tt - 0.1, a="pop", idle="sway", z=6, out=A(2, "pada") + 0.2, oa="fade", od=0.1)
    b.el(kobieta(200, "#b0577a", 0, tired=True), 1300, 700, A(2, "pada") + 0.2, a="none", z=6, snd=False, out=A(2, "A potem wstaje"), oa="fade", od=0.1)
    tw = A(2, "A potem wstaje")
    b.el(kobieta(200, "#b0577a", 2), 1300, 680, tw + 0.05, a="pop", idle="sway", z=6)
    tp = A(2, "Przez kilka dni")
    b.el(T("☀", 90, Y), 380, 760, tp - 0.3, a="pop", z=5)
    b.el(T("☾", 90, "#cfd6df"), 560, 760, tp, a="pop", z=5, snd=False)
    b.count(780, 760, 1, 5, tp + 0.1, 1.2, fmt="DZIEŃ #", size=70, color="#fff")
    bs.append(b)

    # ── 03 ──
    b = B(3, "Dołączają kolejni", "według kroniki: około 400 osób", src=SRC_B)
    td = A(3, "Potem dołącza")
    b.el(bruk(1700), 960, 935, td, a="wipe", z=2, snd=False)
    b.el(kobieta(170, "#b0577a", 0), 420, 720, td, a="pop", idle="sway", z=5)
    b.el(mieszczanin(170, ROBES[1], 1), 640, 720, td + 0.4, a="pop", idle="sway", z=5)
    tn = A(3, "I następny")
    b.el(mieszczanin(170, ROBES[3], 2, hat="czapka"), 860, 720, tn, a="pop", idle="sway", z=5)
    b.el(kobieta(170, ROBES[4], 3), 1080, 720, tn + 0.35, a="pop", idle="sway", z=5, snd=False)
    tm = A(3, "Po miesiącu")
    b.count(1450, 450, 1, 400, tm, 1.6, fmt="~#", size=190, color=Y)
    b.el(pill("OSÓB", 40), 1450, 590, tm + 0.6, z=7)
    b.el(chyba("według kroniki", 34, "#3a4450"), 1450, 680, A(3, "według kroniki"), rot=-3, z=8)
    ti = A(3, "I nikt nie")
    b.el(stamp("NIE MOGĄ PRZESTAĆ", 56), 760, 420, ti, a="stamp", rot=-4, z=9)
    b.shake(ti + 0.15, 6)
    bs.append(b)

    # ── 04 ──
    b = B(4, "Tańcząca plaga", "epidemia z orkiestrą", color=Y)
    td = A(4, "tańcząca plaga")
    b.el(big("TAŃCZĄCA PLAGA", 150, Y), 960, 420, td - 0.1, a="stamp", rot=-3, z=8)
    b.shake(td + 0.1, 7)
    tc = A(4, "Chyba jedyna")
    b.el(beben(220), 700, 720, A(4, "wynajęło") - 0.5, a="drop", idle="bob", z=6)
    b.el(piszczalka(300), 1060, 700, A(4, "wynajęło") - 0.2, a="sr", rot=-10, z=6)
    b.el(ypill("OPŁACONE PRZEZ MIASTO", 42), 900, 880, A(4, "orkiestrę") - 0.1, rot=-2, z=9)
    b.el(chyba("(chyba)", 40), 1500, 620, tc + 0.1, rot=7, z=9)
    for i, (x, y) in enumerate(((450, 600), (1350, 820), (1500, 760))):
        b.el(nuta(80, [Y, P, "#fff"][i]), x, y, A(4, "orkiestrę") + 0.2 + 0.15 * i, a="pop", idle="float", z=5, snd=False)
    bs.append(b)

    # ── 05 ──
    b = B(5, "Strasburg", "wtedy: Święte Cesarstwo Rzymskie", src=SRC_A)
    ts = A(5, "Strasburg leży")
    b.el(mapa_ren(820, pins=((440, 300, "STRASBURG", Y),)), 640, 640, ts, a="zoom", z=4)
    tf = A(5, "we Francji")
    b.el(pill("DZIŚ: FRANCJA", 36), 1340, 380, tf - 0.1, rot=-2, z=7)
    tc = A(5, "Świętego Cesarstwa")
    b.el(ypill("WTEDY: ŚW. CESARSTWO RZYMSKIE", 36), 1340, 480, tc - 0.2, rot=2, z=8)
    tk = A(5, "kupców")
    b.el(sakiewka(150), 1240, 730, tk - 0.1, a="pop", idle="bob", z=6)
    b.el(mieszczanin(150, ROBES[5], 3, hat="czapka"), 1460, 740, A(5, "rzemieślników") - 0.1, a="pop", z=6)
    bs.append(b)

    # ── 06 ──
    b = B(6, "Lata koszmaru", "głód, choroby, strach", src=SRC_A)
    ts = A(6, "Słabe zbiory")
    for i in range(3):
        b.el(klos(150, i), 330 + i * 190, 700, ts + 0.3 * i, a="su", z=5, snd=i == 0)
    tg = A(6, "Głód")
    b.el(talerz(260), 1000, 800, tg - 0.1, a="pop", z=5)
    b.el(pill("GŁÓD", 40), 1000, 650, tg, z=7, snd=False)
    tch = A(6, "Choroby")
    b.el(termometr(90, True), 1300, 700, tch - 0.1, a="drop", z=5)
    b.el(pill("CHOROBY", 36), 1300, 450, tch + 0.1, z=7, snd=False)
    tk = A(6, "kiła")
    b.el(stamp("NOWOŚĆ: KIŁA", 56), 960, 380, tk - 0.2, a="stamp", rot=-3, z=9)
    b.gray.append([tg, tg + 0.6, 0, 0.35])
    bs.append(b)

    # ── 07 ──
    b = B(7, "14 lipca", "pierwsza tancerka", src=SRC_B)
    tc = A(7, "Czternasty")
    b.el(kal("14", "LIPIEC", 230, RED), 320, 470, tc, a="drop", rot=-4, z=8)
    b.el(kamienice(1500, 5, 8, doors_open=(2,)), 1060, 590, tc + 0.2, a="fade", z=2, snd=False)
    b.el(bruk(1700), 960, 935, tc + 0.3, a="wipe", z=3, snd=False)
    tk = A(7, "kręcić")
    b.el(kobieta(210, "#b0577a", 0), 720, 760, tk - 0.1, a="pop", z=6, out=A(7, "podskakiwać") - 0.05, oa="fade", od=0.05)
    tp = A(7, "podskakiwać")
    b.el(kobieta(210, "#b0577a", 1), 1020, 720, tp - 0.05, a="drop", z=6, out=A(7, "wymachiwać") - 0.05, oa="fade", od=0.05)
    tw = A(7, "wymachiwać")
    b.el(kobieta(210, "#b0577a", 2), 1320, 760, tw - 0.05, a="pop", idle="sway", z=6)
    b.draw("M640 640 C600 600 640 560 680 590", tk, 0.3, color=Y, w=8, x=700)
    b.draw("M1260 600 L1230 560 M1380 600 L1410 560", tw + 0.2, 0.3, color=Y, w=8, x=1320, snd=None)
    bs.append(b)

    # ── 08 ──
    b = B(8, "Gapie", "zbiera się tłum")
    tl = A(8, "Ludzie się")
    b.el(okna_glowy(820), 760, 440, tl, a="wipe", z=4)
    tp = A(8, "Patrzą")
    b.el(dymek("?!", 50), 560, 600, tp, a="pop", z=8)
    tk = A(8, "Komentują")
    b.el(dymek("co ona robi?", 40), 960, 610, tk, a="pop", z=8)
    to = A(8, "oszalała")
    b.el(dymek("oszalała!", 44, tail="right"), 1420, 600, to - 0.4, a="pop", z=8)
    b.el(chyba("(chyba)", 36), 1520, 720, to + 0.4, rot=6, z=9)
    b.el(kobieta(170, "#b0577a", 3), 1000, 830, tl + 0.2, a="su", idle="sway", z=5, snd=False)
    bs.append(b)

    # ── 09 ──
    b = B(9, "Ponad 30 osób", "a muzyki dalej brak", src=SRC_B)
    ta = A(9, "Ale po kilku")
    b.el(bruk(1700), 960, 935, ta, a="wipe", z=2, snd=False)
    for i in range(7):
        f = kobieta if i % 2 == 0 else mieszczanin
        b.el(f(150, ROBES[i % 6], i), 240 + i * 205, 770 + (i % 2) * 20, ta + 0.25 * i, a="pop", idle="sway", z=5, snd=i < 3)
    tk = A(9, "Pod koniec tygodnia")
    b.el(kal("7", "DZIEŃ", 190, RED), 1660, 430, tk - 0.1, a="drop", rot=5, z=8)
    b.el(big("30+", 180, Y), 780, 420, A(9, "ponad trzydzieści") - 0.1, a="stamp", rot=-4, z=8)
    b.shake(A(9, "ponad trzydzieści") + 0.1, 6)
    ts = A(9, "Jest tylko stukot")
    b.el(ypill("STUK · STUK · STUK", 44), 1300, 590, ts, rot=2, z=9)
    b.sfx("boom", ts + 0.1, 960, 0.25); b.sfx("boom", ts + 0.45, 960, 0.25)
    bs.append(b)

    # ── 10 ──
    b = B(10, "Rada wzywa lekarzy", "diagnoza z 1518 roku", src=SRC_A)
    tr = A(10, "Rada miasta")
    b.el(stol_rady(640), 560, 600, tr, a="su", z=4)
    tw = A(10, "Wzywa lekarzy")
    b.el(lekarz(220), 1200, 650, tw, a="sr", z=6)
    td = A(10, "diagnozę")
    b.el(dymek("ZWYKŁA CHOROBA!", 40), 1220, 390, td - 0.1, a="pop", z=8)
    tg = A(10, "Gorąca krew")
    b.el(termometr(110, True), 1560, 680, tg - 0.2, a="drop", idle="pulse", z=7)
    b.el(stamp("GORĄCA KREW", 60), 960, 910, tg, a="stamp", rot=-3, z=9)
    bs.append(b)

    # ── 11 ──
    b = B(11, "Lekarstwo?", "uwaga, to najlepsza część", color=P, src=SRC_A)
    tu = A(11, "I teraz uwaga")
    b.el(ypill("UWAGA", 50), 960, 340, tu, rot=-3, z=9)
    tl = A(11, "Lekarstwo")
    b.el(recepta("TAŃCZYĆ DALEJ", 480, -3), 640, 640, A(11, "Tańczyć dalej") - 0.3, a="drop", z=6)
    tw = A(11, "Wytańczyć")
    b.el(termometr(100, True), 1220, 660, tw - 0.1, a="pop", z=6, out=A(11, "ostygnie") - 0.1, oa="fade", od=0.2)
    b.el(termometr(100, False), 1220, 660, A(11, "ostygnie") - 0.1, a="pop", z=6, snd=False)
    b.draw("M1300 560 C1400 540 1450 600 1440 700", tw + 0.4, 0.4, color=Y, w=8, x=1380)
    b.el(chyba("(serio)", 40), 1520, 820, A(11, "aż krew"), rot=6, z=9)
    bs.append(b)

    # ── 12 ──
    b = B(12, "Miasto na serio", "sale cechów i scena na targu", src=SRC_B)
    tm = A(12, "Miasto bierze")
    b.el(szyld("CECH CIEŚLI", 320), 420, 470, tm, a="drop", z=6, out=A(12, "parkiety") - 0.2, oa="up")
    b.el(szyld("PARKIET", 320, P), 420, 470, A(12, "parkiety") - 0.1, a="pop", z=6)
    tc = A(12, "Cechy muszą")
    b.el(szyld("CECH GARBARZY", 320), 820, 470, tc + 0.2, a="drop", z=6)
    tn = A(12, "Na targu")
    b.el(scena(760, 1.0), 1150, 840, tn, a="wipe", z=4)
    b.el(pill("TARG", 36), 1500, 640, tn + 0.3, z=7)
    b.sfx("boom", tn + 0.4, 1150, 0.25); b.sfx("boom", tn + 0.7, 1150, 0.25)
    b.el(ypill("PUK PUK", 40), 1150, 680, tn + 0.5, rot=-4, z=8, snd=False)
    bs.append(b)

    # ── 13 ──
    b = B(13, "Rada płaci muzykom", "bębny, piszczałki i tancerze", src=SRC_B)
    tr = A(13, "Rada płaci")
    b.el(sakiewka(180), 300, 640, tr, a="pop", z=6)
    b.draw("M400 620 C480 560 560 560 620 600", tr + 0.3, 0.4, color=Y, w=8, dash="16 12", x=500)
    tb = A(13, "Bębny")
    b.el(beben(200), 760, 660, tb - 0.1, a="drop", idle="bob", z=6)
    b.el(piszczalka(260), 1000, 560, A(13, "piszczałki") - 0.1, a="sr", rot=-12, z=6)
    tz = A(13, "zatrudnia")
    b.el(mieszczanin(170, ROBES[2], 1, band="ZATRUDNIONY"), 1280, 740, tz, a="pop", idle="sway", z=6)
    b.el(mieszczanin(170, ROBES[0], 2, band="ZATRUDNIONY"), 1520, 740, tz + 0.3, a="pop", idle="sway", z=6, snd=False)
    tp = A(13, "Plan jest prosty")
    b.el(ypill("PLAN: ZMĘCZYĆ SIĘ I WYZDROWIEĆ", 36), 960, 360, tp, rot=-2, z=9)
    bs.append(b)

    # ── 14 ──
    b = B(14, "Czyli impreza", "co mogło pójść nie tak?", color=Y)
    tc = A(14, "Czyli")
    b.el(girlanda(1600, 4), 960, 320, tc, a="wipe", z=3)
    b.el(plakat(520), 700, 640, tc + 0.3, a="drop", z=6)
    tm = A(14, "miasto organizuje")
    for i in range(3):
        b.el(nuta(80, [Y, P, "#fff"][i]), 1200 + i * 120, 600 - (i % 2) * 60, tm + 0.15 * i, a="pop", idle="float", z=5, snd=i == 0)
    tco = A(14, "Co mogło")
    b.el(dymek("co mogło pójść nie tak?", 42, tail="right"), 1330, 760, tco - 0.05, a="pop", z=8)
    b.el(chyba("(chyba)", 38), 1600, 880, tco + 0.6, rot=6, z=9)
    bs.append(b)

    # ── 15 ── (spokojnie: wycieńczenie)
    b = B(15, "Wszystko", "taniec się rozlewa", color=RED, src=SRC_A)
    tw = A(15, "Wszystko")
    b.el(big("WSZYSTKO.", 150, RED), 960, 380, tw - 0.05, a="stamp", rot=-3, z=8)
    b.shake(tw + 0.1, 5)
    tz = A(15, "Zamiast")
    b.el(mapa_ren(640, river_col="#3a5a8a", extra='<circle cx="440" cy="300" r="40" fill="#FF4FA0" opacity=".85"/>'), 520, 720, tz - 0.1, a="zoom", z=4)
    b.el('<div style="width:260px;height:260px;border-radius:50%;background:radial-gradient(circle,rgba(255,79,160,.55),transparent 70%)"></div>', 600, 700, tz + 0.6, a="zoom", d=1.4, z=5, snd=False)
    tt = A(15, "Tygodnie")
    b.el(pill("TYGODNIE · DZIEŃ I NOC", 34), 1340, 560, tt, z=7)
    tl = A(15, "Ludzie padają")
    b.el(kobieta(150, ROBES[4], 0, tired=True), 1180, 790, tl - 0.1, a="fade", z=6)
    b.el(mieszczanin(150, ROBES[3], 0, tired=True), 1380, 800, tl + 0.2, a="fade", z=6, snd=False)
    b.el(mieszczanin(150, ROBES[1], 0, tired=True), 1580, 790, tl + 0.5, a="fade", z=6, snd=False)
    b.dim.append([tl, tl + 0.8, 0, 0.25])
    bs.append(b)

    # ── 16 ── (spokojnie: ofiary, bez naklejek)
    b = B(16, "Ile osób zmarło?", "tu trzeba uczciwie", color="#fff", src=SRC_C, push=0.0)
    ti = A(16, "Ile osób")
    b.el(pergamin(T("JEDNA Z RELACJI:", 30, "#3a2414", "font-weight:900") + T("do 15 dziennie?", 54, "#3a2414", "font-weight:900;font-style:italic"), 480, 300), 600, 600, A(16, "Jedna z relacji") - 0.1, a="fade", z=6)
    tz = A(16, "Ale zapiski")
    b.el(waga(420), 1300, 640, tz - 0.1, a="fade", z=6)
    b.el(pill("PEWNA LICZBA: NIEZNANA", 34), 1300, 870, A(16, "pewnej liczby") - 0.1, z=8, snd=False)
    b.el(pill("ZAPISKI SĄ NIEJASNE", 32, "color:#cfd6df"), 600, 860, tz + 0.2, z=8, snd=False)
    b.dim.append([ti, ti + 0.6, 0.25, 0.25])
    bs.append(b)

    # ── 17 ──
    b = B(17, "Zmiana planu", "może to kara z nieba?", src=SRC_A)
    tr = A(17, "Rada w końcu")
    b.el(recepta("TAŃCZYĆ DALEJ", 400, 3), 520, 620, tr - 0.1, a="pop", z=6)
    b.draw("M330 530 L720 720 M720 530 L330 720", A(17, "zmienia zdanie"), 0.35, color=RED, w=16, x=520)
    ts = A(17, "Skoro to nie")
    b.el(chmura_kara(520), 1250, 600, ts, a="sd", z=6)
    b.flash.append(ts + 0.6)
    b.el(stamp("KARA?", 80, Y), 1250, 850, A(17, "kara") - 0.1, a="stamp", rot=-4, z=9)
    bs.append(b)

    # ── 18 ──
    b = B(18, "Zakaz tańca", "scena znika z targu", color=RED, src=SRC_C)
    tm = A(18, "Muzyka zakazana")
    b.el(przekres('<ellipse cx="0" cy="0" rx="40" ry="14" fill="#efe3c8"/><path d="M-40 0 V40 Q0 60 40 40 V0" fill="#e0313a"/>', 200), 420, 620, tm, a="pop", z=6)
    tt = A(18, "Tańce w miejscach")
    b.el(tabliczka("ZAKAZ TAŃCA", 420), 960, 640, tt - 0.1, a="drop", rot=-3, z=6)
    b.shake(tt + 0.3, 5)
    tsc = A(18, "Scenę na targu")
    b.el(scena(380, 0.6), 1360, 780, tsc - 0.1, a="pop", z=5, out=tsc + 0.9, oa="left", od=0.4)
    b.el(scena(380, 0.6), 1640, 780, tsc - 0.1, a="pop", z=5, snd=False, out=tsc + 0.9, oa="right", od=0.4)
    bs.append(b)

    # ── 19 ──
    b = B(19, "Winny: święty", "święty Wit", color=Y, src=SRC_A)
    ta = A(19, "A winnym")
    b.el(big("WINNY…", 120, "#fff"), 600, 400, ta, a="stamp", rot=-3, z=7)
    ts = A(19, "Świętego Wita")
    b.el(aureola(280), 560, 720, ts - 0.3, a="drop", z=6)
    b.el(ypill("ŚW. WIT", 44), 560, 940, ts, rot=-2, z=8)
    tw = A(19, "Wierzono")
    b.draw("M720 640 L860 600 L840 660 L1000 620", tw, 0.4, color=Y, w=12, x=860)
    b.el(kobieta(190, "#b0577a", 2), 1180, 720, tw + 0.3, a="pop", idle="sway", z=6)
    b.el(dymek("to on!", 40, tail="right"), 1560, 520, A(19, "zesłać") - 0.2, a="pop", z=8)
    b.el(okna_glowy(400), 1560, 700, A(19, "zesłać") - 0.4, a="wipe", z=4, snd=False)
    bs.append(b)

    # ── 20 ──
    b = B(20, "Do Saverne", "wozami do sanktuarium", src=SRC_C)
    tn = A(20, "Najciężej")
    b.draw("M120 900 C500 880 700 760 1000 700 C1200 660 1350 560 1500 470", tn - 0.1, 1.0, color="#d9cfb4", w=40, x=800)
    b.el(woz(330), 520, 820, tn + 0.2, a="sl", idle="drive", z=6)
    b.el(woz(280), 900, 720, tn + 0.6, a="sl", idle="drive", z=5, snd=False)
    tw = A(20, "wiozą")
    b.el(kapliczka(300), 1560, 450, tw, a="drop", z=4)
    b.el(drogowskaz("SAVERNE", 320), 1180, 520, A(20, "Saverne") - 0.4, a="pop", rot=-3, z=7)
    bs.append(b)

    # ── 21 ──
    b = B(21, "Czerwone buty", "według relacji", color=RED, src=SRC_C)
    tt = A(21, "Tam, według")
    b.el(chyba("według relacji", 36, "#3a4450"), 960, 330, tt + 0.2, rot=-2, z=9)
    tk = A(21, "krzyżyki")
    b.el(krzyzyk(90), 420, 640, tk - 0.1, a="pop", z=6)
    b.el(krzyzyk(70), 520, 690, tk + 0.15, a="pop", rot=10, z=6, snd=False)
    tb = A(21, "czerwone buty")
    b.el(buty(520), 960, 650, tb - 0.15, a="drop", idle="bob", z=7, out=A(21, "malują") , oa="fade", od=0.1)
    b.el(buty(520, cross=True), 960, 650, A(21, "malują"), a="none", idle="bob", z=7, snd=False)
    tw = A(21, "wodą święconą")
    b.el(krople(220), 960, 470, tw - 0.1, a="fade", z=8)
    b.sfx("ding", A(21, "malują") + 0.1, 960)
    bs.append(b)

    # ── 22 ──
    b = B(22, "We wrześniu", "taniec gaśnie", src=SRC_B)
    tc = A(22, "I coś zaczyna")
    b.el(kamienice(1300, 6, 3, lit=((0, 1), (2, 0), (3, 1), (5, 0))), 960, 690, tc, a="fade", z=2)
    b.el(bruk(1700), 960, 935, tc + 0.2, a="wipe", z=3, snd=False)
    tw = A(22, "We wrześniu")
    b.el(kal("IX", "WRZESIEŃ", 220, RED), 220, 400, tw - 0.1, a="drop", rot=-4, z=8)
    tl = A(22, "Ludzie wracają")
    b.el(mieszczanin(140, ROBES[1], 3), 1200, 790, tl - 0.1, a="sr", z=5)
    b.el(kobieta(140, ROBES[4], 3), 1380, 790, tl + 0.2, a="sr", z=5, snd=False)
    tcz = A(22, "Czy to buty")
    b.el(pill("BUTY?", 34), 560, 340, tcz, rot=-3, z=8)
    b.el(pill("MODLITWA?", 34), 900, 320, A(22, "modlitwa") - 0.05, rot=2, z=8)
    b.el(pill("KONIEC SIŁ?", 34), 1280, 340, A(22, "koniec sił") - 0.05, rot=-2, z=8)
    b.el(ypill("NIKT NIE ROZSTRZYGNIE", 40), 1500, 440, A(22, "Tego nikt") - 0.05, rot=1, z=9)
    bs.append(b)

    # ── 23 ──
    b = B(23, "Teoria 1: sporysz", "grzyb na zbożu", src="źródło: National Geographic, Discover")
    td = A(23, "Dobra, ale")
    b.el(big("CO TO BYŁO?", 120, "#fff"), 960, 380, td, a="stamp", rot=-3, z=7)
    tp = A(23, "Pierwsza teoria")
    b.el(klos(190, 0, ergot=True), 560, 700, tp, a="su", z=5)
    b.el(lupa(200), 780, 600, A(23, "sporysz") - 0.1, a="pop", z=7)
    b.el(ypill("SPORYSZ", 44), 560, 940, A(23, "sporysz"), rot=-2, z=8)
    tg = A(23, "Grzyb")
    b.el(chleb(240), 1220, 720, tg, a="pop", z=6)
    b.el(stamp("!", 80), 1420, 580, A(23, "zatruć") - 0.1, a="stamp", z=8)
    bs.append(b)

    # ── 24 ──
    b = B(24, "Problem z sporyszem", "historyk John Waller", src="źródło: Discover, Public Domain Review")
    tpr = A(24, "Problem?")
    tw = A(24, "Historyk")
    b.el(waller(200), 380, 640, tw - 0.1, a="sl", z=6)
    b.el(pill("JOHN WALLER · HISTORYK", 30), 380, 880, tw + 0.3, z=7, snd=False)
    tn = A(24, "nie da się")
    b.el(dymek("NIE DA SIĘ!", 44), 520, 380, tn - 0.1, a="pop", z=8)
    tc = A(24, "ogranicza")
    b.el(ludzik_krazenie(280), 1080, 660, tc - 0.4, a="pop", z=6)
    b.el(przekres('<ellipse cx="-14" cy="30" rx="20" ry="14" fill="#fff"/><path d="M4 26 V-40 L34 -30" stroke="#fff" stroke-width="9" fill="none"/>', 150), 1480, 520, A(24, "całymi dniami") - 0.1, a="pop", z=7)
    b.el(pill("SŁABE KRĄŻENIE W DŁONIACH I STOPACH", 28), 1220, 900, A(24, "krwi") - 0.2, z=8, snd=False)
    bs.append(b)

    # ── 25 ──
    b = B(25, "Teoria 2: głowa", "masowa choroba psychogenna", color=P, src="źródło: Public Domain Review, History.com, Discover")
    tj = A(25, "Jego zdaniem")
    b.el(glowa_trybiki(420), 600, 660, tj, a="pop", z=5)
    tg = A(25, "głodem")
    b.el(pill("GŁÓD", 36), 1160, 420, tg - 0.1, rot=-3, z=8)
    b.el(pill("STRACH", 36), 1420, 500, A(25, "strachem") - 0.1, rot=2, z=8)
    tp = A(25, "przekonani")
    b.el(pill("WIARA W KLĄTWĘ", 36, f"border-color:{Y};color:{Y}"), 1260, 620, tp, rot=-2, z=8)
    b.el(kobieta(150, "#b0577a", 1), 1520, 800, A(25, "przekląć") - 0.1, a="pop", idle="sway", z=6)
    tw = A(25, "Wiara w klątwę sama")
    b.el(ypill("SAMA SIĘ URUCHOMIŁA", 40), 1160, 900, tw, rot=1, z=9)
    bs.append(b)

    # ── 26 ──
    b = B(26, "Dla uczciwości", "nikt nie wie na 100%", src="źródło: National Geographic, Public Domain Review")
    td = A(26, "Dla uczciwości")
    b.el(ypill("DLA UCZCIWOŚCI", 46), 960, 330, td, rot=-2, z=9)
    tn = A(26, "najpopularniejsza")
    b.el(podium(600), 700, 760, tn - 0.3, a="su", z=4)
    b.el(pill("PSYCHOGENNA", 30), 700, 520, tn, z=7)
    b.el(pill("SPORYSZ", 28), 525, 620, A(26, "nie jedyna") - 0.2, z=7, snd=False)
    b.el(pill("INNE?", 28), 875, 660, A(26, "nie jedyna"), z=7, snd=False)
    ts = A(26, "Na sto procent")
    b.el(karta(T("PEWNOŚĆ", 36, G, "font-weight:900") + '<div style="width:340px;height:36px;border:5px solid #fff;border-radius:20px;margin-top:14px;overflow:hidden">'
               f'<div style="width:62%;height:100%;background:{Y}"></div></div>', 440, 220), 1400, 640, ts - 0.1, a="sr", z=6)
    bs.append(b)

    # ── 27 ──
    b = B(27, "Nie pierwszy raz", "Akwizgran, 1374", color=Y, src="źródło: Smithsonian, Public Domain Review")
    tj = A(27, "I jeszcze jedno")
    b.el(stamp("ZWROT", 80, Y), 1500, 380, tj, a="stamp", rot=-5, z=9)
    b.shake(tj + 0.15, 6)
    tw = A(27, "W 1374")
    b.el(mapa_ren(860, pins=((300, 90, "AKWIZGRAN", P), (440, 300, "STRASBURG", "#888"))), 760, 650, A(27, "Strasburg wcale") - 0.1, a="zoom", z=4)
    b.el(kal("1374", "", 200, P), 1560, 620, tw - 0.1, a="drop", rot=4, z=8)
    tf = A(27, "a fala")
    b.draw("M640 520 C620 600 640 680 690 760 M690 760 l-20 -40 M690 760 l36 -26", tf, 0.6, color=Y, w=9, x=700)
    b.draw("M560 420 C520 380 520 360 520 330 M520 330 l-18 34 M520 330 l26 28", tf + 0.4, 0.5, color=Y, w=9, x=560, snd=None)
    bs.append(b)

    # ── 28 ──
    b = B(28, "Ponad 10 wybuchów", "Strasburg: najsłynniejszy", src="źródło: Public Domain Review, All That's Interesting")
    tw = A(28, "Według Wallera")
    pins = tuple((x, y, "", Y) for x, y in ((300, 90), (340, 140), (400, 190), (380, 240), (470, 360), (500, 420), (520, 480), (420, 150), (360, 60), (460, 280)))
    b.el(mapa_ren(860, pins=pins), 760, 650, tw - 0.2, a="zoom", z=4)
    b.count(1480, 480, 1, 10, A(28, "ponad dziesięć") - 0.4, 1.0, fmt="#+", size=170, color=Y)
    b.el(pill("WYBUCHÓW", 36), 1480, 620, A(28, "wybuchów") - 0.1, z=7)
    ts = A(28, "Strasburg był")
    b.el(ypill("1518 · NAJSŁYNNIEJSZY", 40), 1400, 800, ts, rot=-2, z=9)
    bs.append(b)

    # ── 29 ──
    b = B(29, "Pomyśl tylko", "to jest w dokumentach z epoki", color=P, src=SRC_A)
    tp = A(29, "Ludzie tańczyli")
    b.el(karta(kobieta(150, "#b0577a", 0), 340, 380), 400, 640, tp, a="pop", rot=-3, z=6)
    tl = A(29, "A lekarze")
    b.el(recepta("TAŃCZYĆ JESZCZE WIĘCEJ", 380, 2), 960, 620, tl, a="pop", z=6)
    tz = A(29, "I zapłacili")
    b.el(karta(sakiewka(170), 340, 380, border=Y), 1500, 640, tz, a="pop", rot=3, z=6)
    tb = A(29, "Brzmi jak żart")
    b.el(chyba("brzmi jak żart", 38), 960, 360, tb, rot=-3, z=9)
    td = A(29, "Ale to jest")
    b.el(pergamin(T("DOKUMENTY", 40, "#3a2414", "font-weight:900;font-style:italic") + T("z epoki", 32, "#3a2414", "font-weight:800"), 360, 170), 960, 890, td, a="su", z=8)
    bs.append(b)

    # ── 30 ──
    b = B(30, "Dziwna historia?", "nie wiem. ale bangla.", color=Y)
    tm = A(30, "Miasto, które")
    b.el(buty(460), 960, 740, tm, a="drop", idle="bob", z=6)
    for i, (x, y) in enumerate(((620, 600), (1300, 600), (760, 860), (1160, 880))):
        b.el(nuta(80, [Y, P, "#fff", Y][i]), x, y, tm + 0.3 + 0.15 * i, a="pop", idle="float", z=5, snd=i == 0)
    tn = A(30, "Nie wiem")
    b.el(big("NIE WIEM. ALE BANGLA.", 84, "#fff"), 960, 420, tn - 0.1, a="stamp", rot=-2, z=9)
    b.shake(tn + 0.1, 6)
    b.el(chyba("(chyba)", 40), 1480, 520, A(30, "Ale bangla") + 0.3, rot=6, z=10)
    bs.append(b)

    # ── 31 ──
    b = B(31, "Wyślij to komuś", "kto zostaje do rana")
    tw = A(31, "Wyślij to")
    b.el(ypill("WYŚLIJ TO KOMUŚ", 52), 960, 340, tw, rot=-2, z=9)
    tk = A(31, "kto na każdym")
    b.el(gosc(230), 520, 680, tk, a="sl", idle="sway", z=6)
    b.el(dymek("JESZCZE JEDNA PIOSENKA…", 38), 940, 560, A(31, "jeszcze jedna") - 0.1, a="pop", z=8)
    tz = A(31, "I zostaje")
    b.el(zegar(200, 23, 30), 1360, 720, tz - 0.4, a="pop", z=6, out=tz + 0.2, oa="fade", od=0.1)
    b.el(zegar(200, 5, 0), 1360, 720, tz + 0.2, a="none", z=6, snd=False)
    b.el(pill("5:00 RANO", 34), 1360, 880, tz + 0.3, z=8)
    b.el(chyba("(chyba)", 34), 1620, 560, tz + 0.6, rot=6, z=9)
    bs.append(b)

    # ── 32 OUTRO ──
    b = B(32, "Następny odcinek", "fałszerz i Vermeer", color=P)
    ta = A(32, "A w następnym")
    b.el(ypill("NASTĘPNY ODCINEK", 46, P, "#fff"), 960, 340, ta, rot=-2, z=9)
    tf = A(32, "fałszerz")
    b.el(sztaluga(320), 560, 680, tf - 0.1, a="su", z=5)
    b.el(kubek_brush(120), 780, 820, tf + 0.3, a="pop", z=6, snd=False)
    b.el(stamp("PODRÓBKA?", 64), 900, 560, A(32, "podrobionego") - 0.1, a="stamp", rot=-6, z=8)
    tp = A(32, "A potem")
    b.el(mlotek(240), 1280, 720, tp, a="drop", z=6)
    b.shake(tp + 0.4, 5)
    tu = A(32, "udowodnić")
    b.el(dymek("JESTEM OSZUSTEM!", 40, tail="right"), 1400, 470, tu - 0.1, a="pop", z=8)
    b.el(chyba("(serio)", 34), 1620, 860, tu + 0.6, rot=5, z=9)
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
