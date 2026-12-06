"""Karuzele w stylu odcinków YouTube (decyzja Krzyśka z 6.12.2026). 1080x1350 px, bez zdjęć – tylko własne rysunki, emoji i tekst.

bangla_yt_slide  – „Nie wiem, ale bangla”: ciemna plansza, czarny pasek z żółtym nagłówkiem (Poppins 900 italic),
                   karty z emoji w białej ramce, papierowe notatki, czerwone pieczątki, plakietka „?!”.
ukryta_yt_slide  – „Ukryta Lekcja”: czarna tablica, kreda (Caveat/Kalam), żółte słowo-klucz, ludzik z dziurką od klucza zamiast głowy.
Teksty mogą mieć <b>…</b> (Bangla: żółte), <em>…</em> (Ukryta: żółta kreda), <br>, &nbsp;.
"""
from templates import links, page, W, H

Y, P, RED, PAPER = "#FFD21F", "#FF4FA0", "#FF3B3B", "#f3ecd9"
CH, YL = "#EDEBE4", "#F5C542"

_GRAIN = ("url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'>"
          "<feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>\")")
_DUST = ("url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='400' height='400'><filter id='n'>"
         "<feTurbulence type='fractalNoise' baseFrequency='.75' numOctaves='3'/><feColorMatrix values='0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .55 0'/>"
         "</filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>\")")

# ───────────────────────── BANGLA ─────────────────────────
BY_FONTS = links(["poppins/600.css", "poppins/800.css", "poppins/900-italic.css", "poppins/800-italic.css"])
BY_CSS = f"""
body{{background:#111317;color:#fff;font-family:'Poppins',sans-serif}}
.e{{font-family:'Noto Color Emoji';font-style:normal;font-weight:400}}
.s{{position:relative;width:1080px;height:1350px;overflow:hidden;background:#111317}}
.s:before{{content:"";position:absolute;inset:0;background:radial-gradient(900px 700px at 55% 60%,rgba(255,255,255,.07),transparent 70%)}}
.grain{{position:absolute;inset:0;opacity:.10;mix-blend-mode:overlay;background-image:{_GRAIN};pointer-events:none}}
.bar{{position:absolute;left:0;right:0;top:0;background:#0a0b0d;padding:62px 64px 40px;border-bottom:6px solid {Y}}}
.bar .chip{{position:absolute;right:56px;top:28px;font-weight:800;font-size:24px;color:{P};letter-spacing:1px;text-transform:uppercase}}
.bar .chip b{{color:#fff;margin-right:10px}}
.h{{font-weight:900;font-style:italic;text-transform:uppercase;color:{Y};line-height:1.0;letter-spacing:-1px}}
.sub{{margin-top:14px;font-weight:600;font-size:36px;color:#e9e9e9;line-height:1.2}}
.body{{position:absolute;left:0;right:0;bottom:170px}}
.card{{position:absolute;background:#1c1f25;border-radius:34px;border:6px solid #fff;box-shadow:0 10px 0 #000;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:10px}}
.card .em{{font-size:150px;line-height:1}}
.card .lab{{font-weight:800;font-size:34px;margin-top:14px;text-transform:uppercase;line-height:1.1}}
.paper{{position:absolute;background:{PAPER};color:#1b1b1b;border-radius:10px;box-shadow:0 12px 0 #000;padding:48px 54px;font-weight:600;font-size:48px;line-height:1.3}}
.paper b{{background:{Y};padding:0 8px;border-radius:6px;font-weight:800}}
.paper .k{{font-weight:800;font-size:26px;color:#7a6f57;letter-spacing:2px;text-transform:uppercase;margin-bottom:12px}}
.stamp{{position:absolute;border:10px solid {RED};color:{RED};font-weight:900;font-style:italic;padding:4px 30px;border-radius:16px;opacity:.93;letter-spacing:2px;text-transform:uppercase;white-space:nowrap}}
.big{{position:absolute;font-weight:900;font-style:italic;color:#111;background:{Y};border-radius:26px;padding:6px 38px 16px;line-height:1;letter-spacing:-4px;box-shadow:0 12px 0 #000;white-space:nowrap}}
.biglab{{position:absolute;font-weight:800;font-size:40px;text-transform:uppercase;line-height:1.15;text-align:center}}
.list{{position:absolute;left:64px;right:64px;display:flex;flex-direction:column;gap:34px}}
.li{{display:flex;align-items:center;gap:26px;background:#1c1f25;border:5px solid #fff;border-radius:26px;box-shadow:0 8px 0 #000;padding:30px 30px}}
.li .ic{{flex:none;font-size:74px;line-height:1}}
.li .t{{font-size:42px;line-height:1.22;font-weight:600}}
.li .t b{{color:{Y};font-weight:800}}
.cta{{position:absolute;left:70px;right:70px;text-align:center;font-weight:900;font-style:italic;text-transform:uppercase;font-size:76px;line-height:1.06}}
.cta b{{color:{Y}}}
.chyba{{position:absolute;padding:8px 28px;border-radius:30px;background:{P};color:#fff;font-weight:900;font-style:italic;font-size:40px;transform:rotate(-6deg);box-shadow:0 6px 0 #000;white-space:nowrap}}
.src{{position:absolute;left:56px;bottom:56px;font-weight:600;font-size:22px;color:#9aa0a8;letter-spacing:1px;text-transform:uppercase;max-width:560px;line-height:1.3}}
.logo{{position:absolute;right:170px;bottom:66px;font-weight:800;font-style:italic;font-size:30px;color:#fff;opacity:.88}}
.badge{{position:absolute;right:56px;bottom:40px;width:94px;height:94px;border-radius:50%;background:{Y};color:#111;font-weight:900;font-style:italic;font-size:48px;
  display:flex;align-items:center;justify-content:center;transform:rotate(-8deg);box-shadow:0 6px 0 #000}}
.swipe{{position:absolute;right:64px;bottom:150px;font-weight:800;font-style:italic;font-size:30px;color:{Y};text-transform:uppercase}}
.dots{{position:absolute;left:0;right:0;bottom:20px;text-align:center;font-size:0}}
.dots i{{display:inline-block;width:14px;height:14px;border-radius:50%;background:#3a3f48;margin:0 6px}}
.dots i.on{{background:{Y}}}
"""

_ROT = [-4, 3, -2]


def _em(x):
    return f'<span class="e">{x}</span>'


def _hs(text, base=92):
    n = len(text)
    return base if n <= 22 else (80 if n <= 34 else (70 if n <= 48 else 60))


def _by_cards(cards, top):
    n = len(cards)
    if n == 1:
        geo = [(290, 500)]
    elif n == 2:
        geo = [(100, 420), (560, 420)]
    else:
        geo = [(36, 320), (380, 320), (724, 320)]
    out = []
    for k, (c, (x, w)) in enumerate(zip(cards, geo)):
        h = w if n < 3 else 430
        fs = 150 if n < 3 else 130
        out.append(f'<div class="card" style="left:{x}px;top:{top + (20 if k % 2 else 0)}px;width:{w}px;height:{h}px;transform:rotate({_ROT[k % 3]}deg)">'
                   f'<div class="em" style="font-size:{fs}px">{_em(c[0])}</div><div class="lab">{c[1]}</div></div>')
    return "".join(out)


def bangla_yt_slide(p, sl, i, n):
    """sl: head, sub?, chip?, oraz zawartość: cards [[emoji,label]..≤3] | big+big_label | paper (+paper_kicker) | list [[emoji,txt]..≤4] | cta (+cta_small);
    dodatkowo stamp (+stamp_pos [left,top]) i note (paper pod kartami)."""
    if sl.get("follow"):
        sl = {"head": "Nie przegap kolejnych", "chip": "", "follow": True}
    head = sl["head"]
    chip = f'<div class="chip"><b>{i:02d}</b>{sl.get("chip", "")}</div>' if sl.get("chip") else ""
    sub = f'<div class="sub">{sl["sub"]}</div>' if sl.get("sub") else ""
    bar = f'<div class="bar">{chip}<div class="h" style="font-size:{sl.get("hsize", _hs(head))}px">{head}</div>{sub}</div>'
    top = 470 if sl.get("sub") else 400
    body = ""
    if sl.get("cards"):
        body += _by_cards(sl["cards"][:3], top + 40)
        if sl.get("note"):
            body += f'<div class="paper" style="left:120px;right:120px;top:{top + 560}px;transform:rotate(-1deg)">{sl["note"]}</div>'
    if sl.get("big"):
        body += (f'<div class="big" style="left:50%;top:{top + 70}px;transform:translateX(-50%) rotate(-3deg);font-size:{sl.get("big_size", 170)}px">{sl["big"]}</div>'
                 f'<div class="biglab" style="left:80px;right:80px;top:{top + 350}px">{sl.get("big_label", "")}</div>')
        if sl.get("note"):
            body += f'<div class="paper" style="left:120px;right:120px;top:{top + 460}px;transform:rotate(1deg)">{sl["note"]}</div>'
    if sl.get("paper"):
        k = f'<div class="k">{sl["paper_kicker"]}</div>' if sl.get("paper_kicker") else ""
        body += f'<div class="paper" style="left:90px;right:90px;top:{top + 60}px;transform:rotate(-1.5deg)">{k}{sl["paper"]}</div>'
    if sl.get("list"):
        rows = "".join(f'<div class="li"><div class="ic">{_em(a)}</div><div class="t">{b}</div></div>' for a, b in sl["list"][:4])
        body += f'<div class="list" style="top:{top + 50}px">{rows}</div>'
    if sl.get("cta"):
        small = f'<div class="chyba" style="left:50%;top:{top + 520}px;transform:translateX(-50%) rotate(-5deg)">{sl["cta_small"]}</div>' if sl.get("cta_small") else ""
        body += f'<div class="cta" style="top:{top + 180}px">{sl["cta"]}</div>{small}'
    if sl.get("follow"):
        body += (f'<div class="card" style="left:90px;right:90px;top:{top + 30}px;height:300px;transform:rotate(-2deg);border-color:{Y}">'
                 f'<div class="lab" style="font-size:40px;margin:0;color:#9aa0a8">obserwuj na instagramie</div>'
                 f'<div style="font-weight:900;font-style:italic;font-size:76px;color:{Y};margin-top:10px">@niewiemalebangla</div></div>'
                 f'<div class="card" style="left:110px;right:110px;top:{top + 390}px;height:300px;transform:rotate(1.5deg)">'
                 f'<div style="display:flex;align-items:center;gap:26px"><div style="width:110px;height:110px;border-radius:50%;border:6px solid #fff;background:{Y};display:flex;align-items:center;justify-content:center">'
                 f'<div style="width:0;height:0;border-left:40px solid #111;border-top:25px solid transparent;border-bottom:25px solid transparent;margin-left:10px"></div></div>'
                 f'<div style="text-align:left"><div class="lab" style="font-size:34px;margin:0;color:#9aa0a8">całe odcinki na youtube</div>'
                 f'<div style="font-weight:900;font-style:italic;font-size:52px;line-height:1.05">Nie wiem,<br>ale bangla</div></div></div></div>'
                 f'<div class="chyba" style="left:50%;top:{top + 715}px;transform:translateX(-50%) rotate(-5deg);font-size:34px">dziwne historie co tydzień</div>')
    if sl.get("stamp"):
        x, y = sl.get("stamp_pos", [600, top + 520])
        body += f'<div class="stamp" style="left:{x}px;top:{y}px;font-size:{sl.get("stamp_size", 76)}px;transform:rotate(-12deg)">{sl["stamp"]}</div>'
    swipe = '<div class="swipe">przesuń »</div>' if i == 1 and n > 1 else ""
    dots = "".join(f'<i class="{"on" if j == i else ""}"></i>' for j in range(1, n + 1)) if n > 1 else ""
    src = f'<div class="src">Źródło: {p["src"]}</div>' if p.get("src") else ""
    html = (f'<div class="s">{bar}{body}{swipe}{src}<div class="logo">nie wiem, ale bangla</div><div class="badge">?!</div>'
            f'<div class="dots">{dots}</div><div class="grain"></div></div>')
    return page(BY_FONTS, BY_CSS, html)


# ───────────────────────── UKRYTA LEKCJA ─────────────────────────
UY_FONTS = links(["caveat/700.css", "kalam/400.css", "kalam/700.css"])
UY_CSS = f"""
body{{background:#15191a;color:{CH};font-family:'Kalam',cursive}}
.s{{position:relative;width:1080px;height:1350px;overflow:hidden;background:radial-gradient(900px 900px at 50% 42%,#272c2d,#15191a 78%)}}
.dust{{position:absolute;inset:0;opacity:.16;mix-blend-mode:screen;pointer-events:none;background-image:{_DUST}}}
.smudge{{position:absolute;border-radius:60px;background:rgba(255,255,255,.035);filter:blur(18px);height:110px}}
.ch{{filter:url(#chalk)}}
.title{{position:absolute;left:80px;right:80px;top:110px;font-family:'Caveat';font-weight:700;line-height:1.02}}
.title em,.ln em,.box em{{font-style:normal;color:{YL}}}
.kick{{position:absolute;left:84px;top:62px;font-size:30px;opacity:.72;letter-spacing:1px}}
.lines{{position:absolute;left:84px;display:flex;flex-direction:column;gap:22px}}
.ln{{line-height:1.25}}
.ln.dim{{opacity:.72}}
.box{{position:absolute;border:6px solid {CH};border-radius:16px;padding:18px 34px;text-align:center}}
.box.y{{border-color:{YL}}}
.box .n{{font-family:'Caveat';font-weight:700;line-height:1}}
.box .l{{font-size:32px;margin-top:6px}}
.bub{{position:absolute;border:5px solid {CH};border-radius:44px;padding:10px 32px;font-size:40px;line-height:1.25;white-space:nowrap}}
.bars{{position:absolute;display:flex;align-items:flex-end;gap:70px}}
.bars .b{{display:flex;flex-direction:column;align-items:center;gap:10px;font-size:32px}}
.bars .col{{width:150px;border:7px solid {CH};border-bottom:none;background:repeating-linear-gradient(-45deg,rgba(237,235,228,.16) 0 6px,transparent 6px 22px)}}
.bars .col.y{{border-color:{YL};background:repeating-linear-gradient(-45deg,rgba(245,197,66,.22) 0 6px,transparent 6px 22px)}}
.bars .v{{font-family:'Caveat';font-weight:700;font-size:64px}}
.base{{position:absolute;height:0;border-top:7px solid {CH}}}
.brand{{position:absolute;right:64px;bottom:50px;font-family:'Caveat';font-weight:700;font-size:46px;letter-spacing:2px;opacity:.8;color:{YL}}}
.src{{position:absolute;left:64px;bottom:58px;font-size:24px;opacity:.6;max-width:600px;line-height:1.3}}
.swipe{{position:absolute;left:84px;bottom:110px;font-family:'Caveat';font-weight:700;font-size:44px;color:{YL}}}
.dots{{position:absolute;left:0;right:0;bottom:22px;text-align:center;font-size:0}}
.dots i{{display:inline-block;width:12px;height:12px;border-radius:50%;background:rgba(237,235,228,.25);margin:0 6px}}
.dots i.on{{background:{YL}}}
"""
_DEFS = """<svg width="0" height="0" style="position:absolute"><filter id="chalk"><feTurbulence type="fractalNoise" baseFrequency="1.2" numOctaves="2" result="n"/>
<feDisplacementMap in="SourceGraphic" in2="n" scale="3"/><feComponentTransfer><feFuncA type="table" tableValues="0 .85 .95"/></feComponentTransfer></filter></svg>"""

# pozy ludzika: (lewa ręka, prawa ręka) – ścieżki od barku (0,175)
_ARMS = {
    "hang": ("M0 175 L-16 245 L-20 313", "M0 175 L16 245 L20 313"),
    "hips": ("M0 175 L-62 218 L-10 262", "M0 175 L62 218 L10 262"),
    "point": ("M0 175 L-66 142 L-132 112", "M0 175 L62 218 L10 262"),
    "wave": ("M0 175 L-16 245 L-20 313", "M0 175 L58 130 L72 60"),
    "shrug": ("M0 175 L-62 205 L-112 150", "M0 175 L62 205 L112 150"),
    "think": ("M0 175 L-62 218 L-10 262", "M0 175 L52 225 L30 150"),
    "wow": ("M0 175 L-60 120 L-80 50", "M0 175 L60 120 L80 50"),
}


def mascot(x, y, pose="hips", s=0.9, flip=False):
    la, ra = _ARMS.get(pose, _ARMS["hips"])
    tr = f"scale({-s},{s})" if flip else f"scale({s})"
    return f"""<svg class="ch" style="position:absolute;left:{x}px;top:{y}px;overflow:visible" width="1" height="1"><g transform="{tr}">
<g stroke="{CH}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" fill="none">
<path d="M0 -10 a62 62 0 1 1 -0.1 0" fill="{CH}" stroke="none"/><path d="M-34 84 L-48 128 L48 128 L34 84 Z" fill="{CH}" stroke="none"/>
<ellipse cx="-22" cy="44" rx="9" ry="9" fill="#1d2122" stroke="none"/><ellipse cx="22" cy="44" rx="9" ry="9" fill="#1d2122" stroke="none"/>
<path d="M0 128 L0 330"/><path d="{la}"/><path d="{ra}"/><path d="M0 330 L-30 400 L-40 470"/><path d="M0 330 L30 400 L40 470"/></g></g></svg>"""


def ukryta_yt_slide(p, sl, i, n):
    """sl: title (Caveat, <em> = żółte), kicker?, lines [str..≤5] (Kalam), dim [indeksy linii przygaszonych]?,
    box {n, l, yellow?} | bars {a:[label,val,h], b:[label,val,h]} | bubble, pose (hips/point/wave/shrug/think/wow/none), fs (wielkość linii)."""
    if sl.get("follow"):
        sl = {"title": "chcesz więcej <em>takich lekcji?</em>", "pose": "wave", "follow": True}
    t = sl.get("title", "")
    ts = sl.get("tsize", 104 if len(t) <= 26 else (88 if len(t) <= 44 else 76))
    kick = f'<div class="kick ch">{sl["kicker"]}</div>' if sl.get("kicker") else ""
    title = f'<div class="title ch" style="font-size:{ts}px">{t}</div>' if t else ""
    pose = sl.get("pose", "hips")
    has_m = pose != "none"
    top = sl.get("top", 420)
    right = 330 if has_m else 84
    body = ""
    if sl.get("box"):
        b = sl["box"]
        body += (f'<div class="box ch{" y" if b.get("yellow", True) else ""}" style="left:84px;top:{top}px">'
                 f'<div class="n{" " if b.get("yellow", True) else ""}" style="font-size:{b.get("size", 150)}px;color:{YL if b.get("yellow", True) else CH}">{b["n"]}</div>'
                 f'<div class="l">{b.get("l", "")}</div></div>')
        top += b.get("h", 300)
    if sl.get("bars"):
        br = sl["bars"]
        mx = max(br["a"][2], br["b"][2])
        cols = ""
        for key, cl in (("a", ""), ("b", " y")):
            lab, val, hv = br[key]
            cols += f'<div class="b"><div class="v">{val}</div><div class="col{cl}" style="height:{int(260 * hv / mx)}px"></div><div>{lab}</div></div>'
        body += f'<div class="bars ch" style="left:110px;top:{top}px;height:400px">{cols}</div>'
        top += 430
    if sl.get("lines"):
        fs = sl.get("fs", 60)
        dim = set(sl.get("dim", []))
        lns = "".join(f'<div class="ln{" dim" if k in dim else ""}">{x}</div>' for k, x in enumerate(sl["lines"]))
        body += f'<div class="lines ch" style="top:{top}px;right:{right}px;font-size:{fs}px">{lns}</div>'
    if sl.get("follow"):
        body += (f'<div class="box ch y" style="left:84px;top:{top}px;text-align:left"><div class="l" style="font-size:38px;margin:0;opacity:.8">obserwuj na instagramie</div>'
                 f'<div class="n" style="font-size:96px;color:{YL}">@ukryta.lekcja</div></div>'
                 f'<div class="box ch" style="left:84px;top:{top + 270}px;text-align:left"><div class="l" style="font-size:38px;margin:0;opacity:.8">całe odcinki na youtube</div>'
                 f'<div class="n" style="font-size:84px">▶ Ukryta Lekcja</div></div>'
                 f'<div class="lines ch" style="top:{top + 540}px;right:{right}px;font-size:46px"><div class="ln dim">co tydzień jedno zjawisko,</div><div class="ln dim">które zmienia, jak myślisz.</div></div>')
    if sl.get("bubble") and has_m:
        body += f'<div class="bub ch" style="right:140px;top:{sl.get("bubble_top", 700)}px">{sl["bubble"]}</div>'
    m = mascot(sl.get("mx", 880), sl.get("my", 820), pose, flip=sl.get("flip", False)) if has_m else ""
    smudges = "".join(f'<div class="smudge" style="left:{x}px;top:{y}px;width:{w}px"></div>' for x, y, w in [(60, 300, 820), (120, 620, 760), (40, 960, 700)])
    swipe = '<div class="swipe ch">przesuń →</div>' if i == 1 and n > 1 else ""
    dots = "".join(f'<i class="{"on" if j == i else ""}"></i>' for j in range(1, n + 1)) if n > 1 else ""
    src = f'<div class="src ch">źródło: {p["src"]}</div>' if (p.get("src") and i == n) else ""
    html = (f'{_DEFS}<div class="s">{smudges}{kick}{title}{body}{m}{swipe}{src}<div class="brand ch">ukryta lekcja</div>'
            f'<div class="dots">{dots}</div><div class="dust"></div></div>')
    return page(UY_FONTS, UY_CSS, html)
