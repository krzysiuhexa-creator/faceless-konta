"""Miniaturka odc. 4: maskotka w progu otwartych drzwi, pusty dymek, żółte „PO CO?”."""
import math, asyncio, sys
sys.path.insert(0, "/home/claude/faceless/yt/odc4")
from engine import FONTS, CSS, DEFS, MASCOT, page, CH
R = math.pi / 180
def arm(a):
    ex, ey = math.sin(a[0]*R)*72, 175 + math.cos(a[0]*R)*72
    return f"M0 175 L{ex:.1f} {ey:.1f} L{ex+math.sin(a[1]*R)*68:.1f} {ey+math.cos(a[1]*R)*68:.1f}"
# poza „drapie się w głowę”: jedna ręka przy głowie, druga opuszczona
m = MASCOT.replace('<path id="mL"/>', f'<path d="{arm([-63,35])}"/>').replace('<path id="mR"/>', f'<path d="{arm([125,200])}"/>')
m = m.replace('<path id="lL"/>', '<path d="M0 330 L-40 471"/>').replace('<path id="lR"/>', '<path d="M0 330 L40 471"/>')
m = m.replace('<g id="mhead">', '<g id="mhead" transform="rotate(10 0 128)">').replace('id="mascot"', 'id="mascot" style="left:790px;top:225px;transform:scale(.92);transform-origin:160px 0"')
# drzwi wokół maskotki, uchylone skrzydło po prawej, podłoga
frame = "M780 700 L780 150 L1120 150 L1120 700 M760 700 L1260 700"
leaf = "M1120 150 L1230 190 L1230 690 L1120 700 M1205 440 a8 8 0 1 1 0.1 0"
curtain = " ".join(f"M{x} 160 C{x+12} 330 {x-12} 520 {x} 690" for x in (800, 830, 1075, 1100))
bubble = "M560 140 C520 140 500 90 545 75 C550 35 610 25 630 55 C660 20 730 30 730 75 C770 80 770 140 725 145 C700 175 640 170 625 150 C600 170 565 165 560 140 Z M760 185 a9 9 0 1 1 0.1 0"
body = f"""<div class="b" style="width:1280px;height:720px">{DEFS}<div class="board"></div>
<div class="smudge" style="left:600px;top:40px;width:600px;height:260px"></div>
<svg class="lay" style="width:1280px;height:720px"><g filter="url(#chalkp)" style="fill:none;stroke-linecap:round;stroke-linejoin:round">
<path d="{frame}" stroke="#EDEBE4" stroke-width="8" style="visibility:visible"/>
<path d="{leaf}" stroke="#EDEBE4" stroke-width="7" opacity=".8" style="visibility:visible"/>
<path d="{curtain}" stroke="#E07A6A" stroke-width="6" opacity=".8" style="visibility:visible"/>
<path d="{bubble}" stroke="#EDEBE4" stroke-width="6" style="visibility:visible"/>
</g></svg>
<div class="tx ch cv y" style="visibility:visible;left:40px;top:200px;font-size:240px;transform:rotate(-4deg)">PO CO?</div>
<div class="tx ch cv" style="visibility:visible;left:50px;top:480px;font-size:74px;transform:rotate(-2deg)">efekt drzwi</div>
{m}<div class="brand" style="left:50px;right:auto;bottom:24px;font-size:40px">ukryta lekcja</div><div class="dust"></div></div>"""
html = page(FONTS, CSS, body, 1280, 720)
open("/home/claude/faceless/yt/odc4/paczka/_thumb.html", "w", encoding="utf-8").write(html)
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        pg = await b.new_page(viewport={"width": 1280, "height": 720})
        await pg.goto("file:///home/claude/faceless/yt/odc4/paczka/_thumb.html", wait_until="networkidle")
        await pg.evaluate("document.fonts.ready.then(()=>0)"); await pg.wait_for_timeout(300)
        await pg.screenshot(path="/home/claude/faceless/yt/odc4/paczka/miniaturka.jpg", type="jpeg", quality=92)
        await b.close()
asyncio.run(main())
