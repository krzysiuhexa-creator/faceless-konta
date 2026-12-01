"""Miniaturka odc. 3: maskotka na trybunach z megafonem, na boisku mała zgubiona maskotka, żółte „A TY?”."""
import math, asyncio, sys
sys.path.insert(0, "/home/claude/faceless/yt/odc3")
from engine import FONTS, CSS, DEFS, MASCOT, page, CH
R = math.pi / 180
def arm(a):
    ex, ey = math.sin(a[0]*R)*72, 175 + math.cos(a[0]*R)*72
    return f"M0 175 L{ex:.1f} {ey:.1f} L{ex+math.sin(a[1]*R)*68:.1f} {ey+math.cos(a[1]*R)*68:.1f}"
m = MASCOT.replace('<path id="mL"/>', f'<path d="{arm([-118,-100])}"/>').replace('<path id="mR"/>', f'<path d="{arm([63,-35])}"/>')
m = m.replace('<path id="lL"/>', '<path d="M0 330 L-60 400 L-60 470"/>').replace('<path id="lR"/>', '<path d="M0 330 L60 400 L60 470"/>')
m = m.replace('<g id="mhead">', '<g id="mhead" transform="rotate(-6 0 128)">').replace('id="mascot"', 'id="mascot" style="left:930px;top:118px;transform:scale(.78);transform-origin:160px 0"')
# boisko w dole po lewej, mała zgubiona maskotka przy piłce
field = "M40 470 L840 470 L840 700 L40 700 Z M440 470 L440 700 M440 585 m-55 0 a55 55 0 1 1 110 0 a55 55 0 1 1 -110 0"
small = "M574 585 a26 26 0 1 1 52 0 a26 26 0 1 1 -52 0 M600 612 L600 660 M600 625 L572 645 M600 625 L628 645 M600 660 L585 690 M600 660 L615 690"
ball = "M650 680 a10 10 0 1 1 0.1 0"
stands = "M860 520 L1280 520 M860 585 L1280 585 M860 650 L1180 650 M860 520 L860 720"
mega = "M950 320 L850 275 L850 375 L950 340 Z M950 320 L980 320 L980 340 L950 340"
body = f"""<div class="b" style="width:1280px;height:720px">{DEFS}<div class="board"></div>
<div class="smudge" style="left:600px;top:40px;width:600px;height:260px"></div>
<svg class="lay" style="width:1280px;height:720px"><g filter="url(#chalkp)" style="fill:none;stroke-linecap:round;stroke-linejoin:round">
<path d="{field}" stroke="#EDEBE4" stroke-width="6" opacity=".8" style="visibility:visible"/>
<path d="{stands}" stroke="#EDEBE4" stroke-width="6" opacity=".7" style="visibility:visible"/>
<path d="{small}" stroke="#EDEBE4" stroke-width="7" style="visibility:visible"/>
<path d="{ball}" stroke="#E07A6A" stroke-width="6" style="visibility:visible"/>
<path d="M560 540 l-20 -30 M640 540 l20 -30 M600 525 l0 -34" stroke="#E07A6A" stroke-width="6" style="visibility:visible"/>
<path d="{mega}" stroke="#F5C542" stroke-width="7" style="visibility:visible"/>
<path d="M830 325 L750 315 M835 290 L770 260 M835 360 L770 390" stroke="#F5C542" stroke-width="6" style="visibility:visible"/>
</g></svg>
<div class="tx ch cv y" style="visibility:visible;left:50px;top:0px;font-size:270px;transform:rotate(-3deg)">A TY?</div>
<div class="tx ch cv" style="visibility:visible;left:60px;top:300px;font-size:78px;transform:rotate(-2deg)">innym: świetne rady</div>
{m}<div class="brand" style="right:40px;bottom:20px;font-size:40px">ukryta lekcja</div><div class="dust"></div></div>"""
html = page(FONTS, CSS, body, 1280, 720)
open("/home/claude/faceless/yt/odc3/paczka/_thumb.html", "w", encoding="utf-8").write(html)
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        pg = await b.new_page(viewport={"width": 1280, "height": 720})
        await pg.goto("file:///home/claude/faceless/yt/odc3/paczka/_thumb.html", wait_until="networkidle")
        await pg.evaluate("document.fonts.ready.then(()=>0)"); await pg.wait_for_timeout(300)
        await pg.screenshot(path="/home/claude/faceless/yt/odc3/paczka/miniaturka.jpg", type="jpeg", quality=92)
        await b.close()
asyncio.run(main())
