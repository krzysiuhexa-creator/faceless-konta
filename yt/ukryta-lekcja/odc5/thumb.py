"""Miniaturka odc. 5: maskotka wielka na ekranie telefonu (przednia kamera), wokół malutkie ludziki zapatrzone we własne telefony, żółte „NIKT NIE PATRZY”."""
import math, asyncio, sys
sys.path.insert(0, "/home/claude/faceless/yt/odc5")
from engine import FONTS, CSS, DEFS, MASCOT, page, CH
R = math.pi / 180
def arm(a):
    ex, ey = math.sin(a[0]*R)*72, 175 + math.cos(a[0]*R)*72
    return f"M0 175 L{ex:.1f} {ey:.1f} L{ex+math.sin(a[1]*R)*68:.1f} {ey+math.cos(a[1]*R)*68:.1f}"
# poza: macha do kamery
m = MASCOT.replace('<path id="mL"/>', f'<path d="{arm([-63,35])}"/>').replace('<path id="mR"/>', f'<path d="{arm([110,160])}"/>')
m = m.replace('<path id="lL"/>', '<path d="M0 330 L-40 471"/>').replace('<path id="lR"/>', '<path d="M0 330 L40 471"/>')
m = m.replace('<g id="mhead">', '<g id="mhead" transform="rotate(-6 0 128)">').replace('id="mascot"', 'id="mascot" style="left:880px;top:150px;transform:scale(.88);transform-origin:160px 0"')
x0, y0, w, h, r = 850, 40, 360, 650, 40
phone = (f"M{x0+r} {y0} L{x0+w-r} {y0} Q{x0+w} {y0} {x0+w} {y0+r} L{x0+w} {y0+h-r} Q{x0+w} {y0+h} {x0+w-r} {y0+h} "
         f"L{x0+r} {y0+h} Q{x0} {y0+h} {x0} {y0+h-r} L{x0} {y0+r} Q{x0} {y0} {x0+r} {y0} Z M{x0+w/2-9} {y0+28} a9 9 0 1 1 18 0 a9 9 0 1 1 -18 0 M{x0+w/2-50} {y0+h-24} L{x0+w/2+50} {y0+h-24}")
def tiny(cx, cy):
    return (f"M{cx-9} {cy-30} a9 9 0 1 1 18 0 a9 9 0 1 1 -18 0 M{cx} {cy-21} L{cx} {cy+6} M{cx} {cy+6} L{cx-9} {cy+26} M{cx} {cy+6} L{cx+9} {cy+26} "
            f"M{cx} {cy-14} L{cx+14} {cy-20} M{cx+12} {cy-30} L{cx+22} {cy-30} L{cx+22} {cy-12} L{cx+12} {cy-12} Z")
people = " ".join(tiny(70 + i * 105 + (30 if k % 2 else 0), 520 + k * 85) for k in range(2) for i in range(7))
body = f"""<div class="b" style="width:1280px;height:720px">{DEFS}<div class="board"></div>
<div class="smudge" style="left:820px;top:60px;width:420px;height:420px"></div>
<svg class="lay" style="width:1280px;height:720px"><g filter="url(#chalkp)" style="fill:none;stroke-linecap:round;stroke-linejoin:round">
<path d="{phone}" stroke="#EDEBE4" stroke-width="9" style="visibility:visible"/>
<path d="{people}" stroke="#EDEBE4" stroke-width="5" opacity=".55" style="visibility:visible;filter:blur(1.2px)"/>
<path d="M1100 110 a14 14 0 1 1 28 0 a14 14 0 1 1 -28 0" stroke="#E07A6A" stroke-width="10" style="visibility:visible"/>
</g></svg>
<div class="tx ch cv y" style="visibility:visible;left:40px;top:40px;font-size:190px;transform:rotate(-3deg)">NIKT</div>
<div class="tx ch cv y" style="visibility:visible;left:40px;top:230px;font-size:146px;transform:rotate(-3deg)">NIE PATRZY</div>
{m}<div class="brand" style="left:40px;right:auto;bottom:18px;font-size:38px">ukryta lekcja</div><div class="dust"></div></div>"""
html = page(FONTS, CSS, body, 1280, 720)
open("/home/claude/faceless/yt/odc5/paczka/_thumb.html", "w", encoding="utf-8").write(html)
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        pg = await b.new_page(viewport={"width": 1280, "height": 720})
        await pg.goto("file:///home/claude/faceless/yt/odc5/paczka/_thumb.html", wait_until="networkidle")
        await pg.evaluate("document.fonts.ready.then(()=>0)"); await pg.wait_for_timeout(300)
        await pg.screenshot(path="/home/claude/faceless/yt/odc5/paczka/miniaturka.jpg", type="jpeg", quality=92)
        await b.close()
asyncio.run(main())
