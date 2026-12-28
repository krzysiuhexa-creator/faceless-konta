"""Miniaturka odc. 8: przekrój dwóch mieszkań za ścianą; po lewej maskotka wystawia ciężkie pudło pod drzwi „JUTRO”,
po prawej za ścianą obcy w kapeluszu i płaszczu otwiera drzwi i widzi stos pudeł; żółte „OD JUTRA?”."""
import math, asyncio, sys
sys.path.insert(0, "/home/claude/faceless/yt/odc8")
from engine import FONTS, CSS, DEFS, MASCOT, page, CH
R = math.pi / 180
def arm(a):
    ex, ey = math.sin(a[0]*R)*72, 175 + math.cos(a[0]*R)*72
    return f"M0 175 L{ex:.1f} {ey:.1f} L{ex+math.sin(a[1]*R)*68:.1f} {ey+math.cos(a[1]*R)*68:.1f}"
# poza: maskotka pcha pudło w prawo (obie ręce wyciągnięte do przodu)
m = MASCOT.replace('<path id="mL"/>', f'<path d="{arm([70,90])}"/>').replace('<path id="mR"/>', f'<path d="{arm([80,95])}"/>')
m = m.replace('<path id="lL"/>', '<path d="M0 330 L-40 471"/>').replace('<path id="lR"/>', '<path d="M0 330 L40 471"/>')
m = m.replace('<g id="mhead">', '<g id="mhead" transform="rotate(-6 0 128)">').replace('id="mascot"', 'id="mascot" style="left:60px;top:200px;transform:scale(.8);transform-origin:160px 0"')
def rect(x, y, w, h): return f"M{x} {y} L{x+w} {y} L{x+w} {y+h} L{x} {y+h} Z"
def box(x, y, w, h): return rect(x, y, w, h) + f" M{x+w/2-12:.0f} {y} L{x+w/2-12:.0f} {y+h} M{x+w/2+12:.0f} {y} L{x+w/2+12:.0f} {y+h} M{x} {y} L{x-16} {y-22} M{x+w} {y} L{x+w+16} {y-22}"
floor = "M30 640 L1250 640"
wall = "M640 250 L640 640"
door = rect(500, 330, 120, 310) + " M600 490 a7 7 0 1 1 0.1 0"
boxes = box(300, 520, 150, 120) + " " + box(520, 560, 100, 80) + " " + box(680, 540, 130, 100) + " " + box(700, 440, 100, 90) + " " + box(830, 570, 110, 70)
cx, cy, s = 1040, 520, 1.7
q = lambda v: round(v * s)
stranger = (f"M{cx-q(20)} {cy-q(70)} a{q(20)} {q(20)} 0 1 1 {q(40)} 0 a{q(20)} {q(20)} 0 1 1 {-q(40)} 0 "
            f"M{cx-q(16)} {cy-q(48)} L{cx-q(36)} {cy+q(40)} L{cx+q(36)} {cy+q(40)} L{cx+q(16)} {cy-q(48)} "
            f"M{cx-q(10)} {cy+q(40)} L{cx-q(14)} {cy+q(70)} M{cx+q(10)} {cy+q(40)} L{cx+q(14)} {cy+q(70)} "
            f"M{cx-q(22)} {cy-q(30)} L{cx-q(60)} {cy} M{cx+q(22)} {cy-q(30)} L{cx+q(48)} {cy+q(10)} "
            f"M{cx-q(38)} {cy-q(86)} L{cx+q(38)} {cy-q(86)} M{cx-q(20)} {cy-q(86)} L{cx-q(18)} {cy-q(116)} L{cx+q(18)} {cy-q(116)} L{cx+q(20)} {cy-q(86)}")
door2 = rect(860, 330, 120, 310)
qm = "M1150 300 C1150 260 1210 260 1210 300 C1210 330 1180 330 1180 360 M1180 390 a5 5 0 1 1 0.1 0"
body = f"""<div class="b" style="width:1280px;height:720px">{DEFS}<div class="board"></div>
<div class="smudge" style="left:600px;top:200px;width:600px;height:420px"></div>
<svg class="lay" style="width:1280px;height:720px"><g filter="url(#chalkp)" style="fill:none;stroke-linecap:round;stroke-linejoin:round">
<path d="{floor} {wall} {door} {door2} {stranger}" stroke="#EDEBE4" stroke-width="8" style="visibility:visible"/>
<path d="{boxes} {qm}" stroke="#F5C542" stroke-width="8" style="visibility:visible"/>
</g></svg>
<div class="tx ch cv" style="visibility:visible;left:505px;top:285px;font-size:40px">JUTRO</div>
<div class="tx ch cv y" style="visibility:visible;left:40px;top:30px;font-size:150px;transform:rotate(-4deg)">OD JUTRA?</div>
{m}<div class="brand" style="left:40px;right:auto;bottom:18px;font-size:38px">ukryta lekcja</div><div class="dust"></div></div>"""
html = page(FONTS, CSS, body, 1280, 720)
open("/home/claude/faceless/yt/odc8/paczka/_thumb.html", "w", encoding="utf-8").write(html)
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        pg = await b.new_page(viewport={"width": 1280, "height": 720})
        await pg.goto("file:///home/claude/faceless/yt/odc8/paczka/_thumb.html", wait_until="networkidle")
        await pg.evaluate("document.fonts.ready.then(()=>0)"); await pg.wait_for_timeout(300)
        await pg.screenshot(path="/home/claude/faceless/yt/odc8/paczka/miniaturka.jpg", type="jpeg", quality=92)
        await b.close()
asyncio.run(main())
