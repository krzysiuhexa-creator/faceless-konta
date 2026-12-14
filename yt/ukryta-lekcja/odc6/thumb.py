"""Miniaturka odc. 6: studnia z kołowrotem i wiadrem, maskotka przy korbie, żółte „WYCIĄGNIJ”."""
import math, asyncio, sys
sys.path.insert(0, "/home/claude/faceless/yt/odc6")
from engine import FONTS, CSS, DEFS, MASCOT, page, CH
R = math.pi / 180
def arm(a):
    ex, ey = math.sin(a[0]*R)*72, 175 + math.cos(a[0]*R)*72
    return f"M0 175 L{ex:.1f} {ey:.1f} L{ex+math.sin(a[1]*R)*68:.1f} {ey+math.cos(a[1]*R)*68:.1f}"
# poza: jedna ręka na korbie, głowa pochylona nad studnią
m = MASCOT.replace('<path id="mL"/>', f'<path d="{arm([-100,-60])}"/>').replace('<path id="mR"/>', f'<path d="{arm([63,-35])}"/>')
m = m.replace('<path id="lL"/>', '<path d="M0 330 L-40 471"/>').replace('<path id="lR"/>', '<path d="M0 330 L40 471"/>')
m = m.replace('<g id="mhead">', '<g id="mhead" transform="rotate(-14 0 128)">').replace('id="mascot"', 'id="mascot" style="left:1000px;top:205px;transform:scale(.8);transform-origin:160px 0"')
cx, top, w, h = 870, 430, 300, 250
x0, x1 = cx - w / 2, cx + w / 2
well = f"M{x0} {top} L{x0} {top+h} L{x1} {top+h} L{x1} {top} "
for r in range(2):
    yy = top - 40 * (r + 1); xx = x0 - 24 + (0 if r == 0 else 34)
    while xx < x1 + 24 - 50:
        well += f"M{xx:.0f} {yy+40} L{xx:.0f} {yy} L{xx+66:.0f} {yy} L{xx+66:.0f} {yy+40} "; xx += 70
winch = (f"M{x0} {top-80} L{x0} {top-300} M{x1} {top-80} L{x1} {top-300} M{x0-40} {top-280} L{cx} {top-370} L{x1+40} {top-280} "
         f"M{x0} {top-210} L{x1} {top-210} M{x1} {top-210} L{x1+60} {top-210} L{x1+60} {top-160} M{cx} {top-210} L{cx} {top+120}")
bucket = f"M{cx-40} {top+120} L{cx+40} {top+120} L{cx+30} {top+190} L{cx-30} {top+190} Z M{cx-40} {top+120} C{cx-40} {top+70} {cx+40} {top+70} {cx+40} {top+120}"
wpts = " ".join(f"{x0+12+i*23:.0f} {top+h-28+(8 if i%2 else -8)}" for i in range(12))
water = f"M{wpts.replace(' ', ' L', 0)}"
pts = [(x0 + 12 + i * 23, top + h - 28 + (8 if i % 2 else -8)) for i in range(12)]
water = "M" + " L".join(f"{x:.0f} {y}" for x, y in pts)
body = f"""<div class="b" style="width:1280px;height:720px">{DEFS}<div class="board"></div>
<div class="smudge" style="left:680px;top:120px;width:520px;height:480px"></div>
<svg class="lay" style="width:1280px;height:720px"><g filter="url(#chalkp)" style="fill:none;stroke-linecap:round;stroke-linejoin:round">
<path d="{well} {winch}" stroke="#EDEBE4" stroke-width="9" style="visibility:visible"/>
<path d="{bucket}" stroke="#F5C542" stroke-width="9" style="visibility:visible"/>
<path d="{water}" stroke="#F5C542" stroke-width="8" style="visibility:visible"/>
</g></svg>
<div class="tx ch cv y" style="visibility:visible;left:30px;top:270px;font-size:148px;transform:rotate(-5deg)">WYCIĄGNIJ</div>
{m}<div class="brand" style="left:40px;right:auto;bottom:18px;font-size:38px">ukryta lekcja</div><div class="dust"></div></div>"""
html = page(FONTS, CSS, body, 1280, 720)
open("/home/claude/faceless/yt/odc6/paczka/_thumb.html", "w", encoding="utf-8").write(html)
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        pg = await b.new_page(viewport={"width": 1280, "height": 720})
        await pg.goto("file:///home/claude/faceless/yt/odc6/paczka/_thumb.html", wait_until="networkidle")
        await pg.evaluate("document.fonts.ready.then(()=>0)"); await pg.wait_for_timeout(300)
        await pg.screenshot(path="/home/claude/faceless/yt/odc6/paczka/miniaturka.jpg", type="jpeg", quality=92)
        await b.close()
asyncio.run(main())
