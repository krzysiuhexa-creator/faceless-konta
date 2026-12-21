"""Miniaturka odc. 7: maskotka na krześle w pustym pokoju, ręka sama sięga do telefonu na podłodze, szczeniak skomli przy drzwiach, żółte „10 MINUT?”."""
import math, asyncio, sys
sys.path.insert(0, "/home/claude/faceless/yt/odc7")
from engine import FONTS, CSS, DEFS, MASCOT, page, CH
R = math.pi / 180
def arm(a):
    ex, ey = math.sin(a[0]*R)*72, 175 + math.cos(a[0]*R)*72
    return f"M0 175 L{ex:.1f} {ey:.1f} L{ex+math.sin(a[1]*R)*68:.1f} {ey+math.cos(a[1]*R)*68:.1f}"
# poza: maskotka siedzi na krześle, prawa ręka sama wyciąga się w dół do telefonu na podłodze
m = MASCOT.replace('<path id="mL"/>', f'<path d="{arm([-63,35])}"/>').replace('<path id="mR"/>', f'<path d="{arm([40,20])}"/>')
m = m.replace('<path id="lL"/>', '<path d="M0 330 L-80 340 L-80 471"/>').replace('<path id="lR"/>', '<path d="M0 330 L60 340 L60 471"/>')
m = m.replace('<g id="mhead">', '<g id="mhead" transform="rotate(12 0 128)">').replace('id="mascot"', 'id="mascot" style="left:760px;top:150px;transform:scale(.85);transform-origin:160px 0"')
chair = "M820 590 L820 400 M820 470 L990 470 L990 590 M840 470 L840 590"
phone = "M1060 560 L1160 560 Q1172 560 1172 572 L1172 600 Q1172 612 1160 612 L1060 612 Q1048 612 1048 600 L1048 572 Q1048 560 1060 560 Z"
reach = "M935 430 C990 470 1030 520 1050 548 M1030 520 L1050 548 L1022 552"
door = "M120 230 L120 610 L330 610 L330 230 Z M300 420 a10 10 0 1 1 0.1 0"
pup = ("M380 560 C372 520 460 512 490 534 C506 548 500 574 486 578 L392 578 C378 576 374 568 380 560 Z "
       "M396 576 L394 610 M418 578 L420 610 M462 578 L464 610 M482 576 L486 610 "
       "M520 500 a32 28 0 1 1 0.1 0 M548 506 C572 506 572 522 550 524 M498 478 C476 474 474 508 492 516 M528 494 a4 4 0 1 1 0.1 0 "
       "M380 546 C356 534 356 508 370 496")
whine = "M330 470 q-20 -14 -6 -30 M340 500 q-26 -6 -18 -30"
floor = "M60 612 L1240 612"
body = f"""<div class="b" style="width:1280px;height:720px">{DEFS}<div class="board"></div>
<div class="smudge" style="left:680px;top:120px;width:520px;height:480px"></div>
<svg class="lay" style="width:1280px;height:720px"><g filter="url(#chalkp)" style="fill:none;stroke-linecap:round;stroke-linejoin:round">
<path d="{floor} {chair} {door} {pup}" stroke="#EDEBE4" stroke-width="8" style="visibility:visible"/>
<path d="{phone} {reach} {whine}" stroke="#F5C542" stroke-width="8" style="visibility:visible"/>
</g></svg>
<div class="tx ch cv y" style="visibility:visible;left:40px;top:40px;font-size:150px;transform:rotate(-4deg)">10 MINUT?</div>
{m}<div class="brand" style="left:40px;right:auto;bottom:18px;font-size:38px">ukryta lekcja</div><div class="dust"></div></div>"""
html = page(FONTS, CSS, body, 1280, 720)
open("/home/claude/faceless/yt/odc7/paczka/_thumb.html", "w", encoding="utf-8").write(html)
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        pg = await b.new_page(viewport={"width": 1280, "height": 720})
        await pg.goto("file:///home/claude/faceless/yt/odc7/paczka/_thumb.html", wait_until="networkidle")
        await pg.evaluate("document.fonts.ready.then(()=>0)"); await pg.wait_for_timeout(300)
        await pg.screenshot(path="/home/claude/faceless/yt/odc7/paczka/miniaturka.jpg", type="jpeg", quality=92)
        await b.close()
asyncio.run(main())
