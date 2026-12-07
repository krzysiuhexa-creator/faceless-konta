"""Paczka: napisy-pl.srt, opis.txt (rozdziały + źródła), miniaturka.jpg"""
import re, os, asyncio
from boards import build
from engine import FR, CSS, DEFS, FONTS, page, Y, P
from boards import swinka, okret, BLUE

OUT = "/home/claude/bangla-yt/odc4/paczka"
os.makedirs(OUT, exist_ok=True)
bs = build(); BD = {b.fid: b for b in bs}

def tc(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h:02d}:{m:02d}:{int(s):02d},{min(999, int(round((s - int(s)) * 1000))):03d}"

def tchar(fid, c):
    for cs, ce, ts, te in FR[fid]["map"]:
        if cs <= c <= ce: return ts + (c - cs) / max(1, ce - cs) * (te - ts)
    return FR[fid]["t1"]

subs = []
for fid in sorted(FR):
    txt = FR[fid]["text"]; parts = []
    for m in re.finditer(r"[^.?!…:]+[.?!…:]*\s*", txt):
        seg = m.group(0)
        if len(seg.strip()) > 56:
            cur = ""
            for p in re.split(r"(?<=,)\s+", seg):
                if len(cur) + len(p) > 56 and cur: parts.append(cur); cur = p + " "
                else: cur += p + " "
            if cur.strip(): parts.append(cur)
        else: parts.append(seg)
    merged = []
    for p in parts:
        if merged and len(merged[-1].strip()) + len(p.strip()) <= 28: merged[-1] = merged[-1].rstrip() + " " + p
        else: merged.append(p)
    c = 0
    for p in merged:
        pc = p.strip()
        if not pc: continue
        c0 = txt.index(pc, c); c1 = c0 + len(pc); c = c1
        t0, t1 = tchar(fid, c0), tchar(fid, c1)
        if t1 - t0 < 0.9: t1 = t0 + 0.9
        line = pc
        if len(line) > 40:
            words, l1 = line.split(), ""
            while words and len(l1) + len(words[0]) < len(line) / 2 + 4: l1 += words.pop(0) + " "
            line = l1.strip() + "\n" + " ".join(words)
        subs.append([t0, t1, line])
for i in range(len(subs) - 1):
    subs[i][1] = min(subs[i][1], subs[i + 1][0] - 0.02)
with open(f"{OUT}/napisy-pl.srt", "w", encoding="utf-8") as f:
    for i, (a, b, l) in enumerate(subs, 1): f.write(f"{i}\n{tc(a)} --> {tc(b)}\n{l}\n\n")

def mmss(t): t = int(t); return f"{t // 60}:{t % 60:02d}"
chap = [(0, "Jeden strzał, dwa mocarstwa"), (BD[5].start, "Sporna wyspa San Juan"), (BD[10].start, "Świnia w ziemniakach"),
        (BD[15].start, "Eskalacja: wojsko i okręty"), (BD[21].start, "Admirał i zdrowy rozsądek"), (BD[27].start, "Wojna na imprezy i wyrok"),
        (BD[32].start, "Koniec")]
for (t1, _), (t2, n) in zip(chap, chap[1:]): assert t2 - t1 >= 10, n
chapters = "\n".join(f"{mmss(t)} {n}" for t, n in chap)

opis = f"""W 1859 roku na wyspie San Juan pada jeden strzał. Amerykański farmer zabija świnię brytyjskiej Kompanii Zatoki Hudsona, która ryła mu w ziemniakach. Kilka tygodni później Stany Zjednoczone i Wielka Brytania stoją naprzeciw siebie: setki żołnierzy, armaty i brytyjskie okręty wojenne w zatoce. Historia Wojny o Świnię: od niejasnego traktatu z 1846 roku, przez admirała, który nie chciał wojny o świnię, dwanaście lat wspólnej okupacji i wspólne święta, aż po wyrok rozjemcy, cesarza Wilhelma I, w 1872 roku.

Fakty podajemy wprost. Anegdoty oznaczamy jako „podobno” albo „według relacji”. Tam, gdzie źródła się różnią (liczba osadników, liczba brytyjskich żołnierzy, kwota zaproponowana za świnię), mówimy to otwarcie. Osób prywatnych nie podajemy z nazwiska.

{chapters}

Źródła:
• National Park Service, San Juan Island National Historical Park: The Pig War
• National Park Service: strona o gospodarstwie farmera z tej historii (San Juan Island)
• HistoryLink.org: Pig War (Essay 5037)
• The Canadian Encyclopedia: The Pig War
• Smithsonian Magazine: Boar War
• Library of Congress, Worlds Revealed: Bungled Borders in the Pacific Northwest, part 2
• Modern Farmer: Inside the Great Pig War of 1859
• Island Histories (San Juan Island): British and Americans Made Their Own Fun During the Joint Occupation
• TheCollector: When the US and Great Britain Nearly Went to War Over a Pig

Wszystkie rysunki są nasze. Postacie historyczne to rysunkowe ikonki, nie portrety. Strony sporu pokazujemy kolorami, bez prawdziwych flag i herbów.

Znasz kogoś, kto potrafi się pokłócić o drobiazg? Wyślij mu ten odcinek.
W następnym odcinku „Dziwnych historii”: jak ukradziono Mona Lisę i dlaczego dzięki temu stała się sławna.

Nie wiem, ale bangla (chyba).

#historia #ciekawostki #wojnaoświnię #dziwnehistorie #absurdyhistorii
"""
tytul = "USA i Wielka Brytania prawie poszły na wojnę. O świnię."
tagi = ("Wojna o Świnię, Pig War, wojna o świnię 1859, wyspa San Juan, San Juan Island, USA i Wielka Brytania, ciekawostki historyczne, "
        "dziwne historie, absurdy historii, historia Ameryki, Kompania Zatoki Hudsona, George Pickett, nie wiem ale bangla")
open(f"{OUT}/opis.txt", "w", encoding="utf-8").write(f"TYTUŁ:\n{tytul}\n\nOPIS:\n{opis}\nTAGI:\n{tagi}\n")

# ── miniaturka 1280x720 (rysowana w 1920x1080, zmniejszana) ──
body = f"""<div class="f" style="background:radial-gradient(1100px 800px at 60% 60%,#22303f,#111317 70%)">{DEFS}
<div style="position:absolute;left:0;top:0;width:1920px;height:1080px;opacity:.5;background-image:linear-gradient(rgba(255,255,255,.04) 2px,transparent 2px),linear-gradient(90deg,rgba(255,255,255,.04) 2px,transparent 2px);background-size:60px 60px"></div>
<div style="position:absolute;left:0;top:820px;width:1920px;height:260px;background:#1d3b57"></div>
<div style="position:absolute;left:1020px;top:740px;width:660px;height:170px;border-radius:50%;background:#3e6b37;border:10px solid #fff"></div>
<div style="position:absolute;left:1130px;top:300px">{swinka(470, mood="shock")}</div>
<div style="position:absolute;left:640px;top:690px;transform:rotate(-4deg)">{okret(430, BLUE)}</div>
<div style="position:absolute;left:1560px;top:690px;transform:rotate(4deg)">{okret(400, "#ff3b3b", flip=True)}</div>
<div class="big" style="position:absolute;left:70px;top:90px;font-size:190px;color:#fff;transform:rotate(-4deg);text-shadow:0 14px 0 #000">WOJNA</div>
<div class="big" style="position:absolute;left:80px;top:300px;font-size:230px;color:{Y};transform:rotate(-5deg);text-shadow:0 16px 0 #000">O ŚWINIĘ</div>
<div class="chyba" style="position:absolute;left:120px;top:600px;font-size:76px;padding:10px 44px;border-radius:60px;transform:rotate(-8deg)">(chyba)</div>
<div class="grain"></div></div>"""
open(f"{OUT}/_thumb.html", "w", encoding="utf-8").write(page(FONTS, CSS, body, 1920, 1080))

async def thumb():
    from playwright.async_api import async_playwright
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        pg = await b.new_page(viewport={"width": 1920, "height": 1080})
        await pg.goto(f"file://{OUT}/_thumb.html", wait_until="networkidle"); await pg.evaluate("document.fonts.ready.then(()=>0)"); await pg.wait_for_timeout(300)
        await pg.screenshot(path=f"{OUT}/_thumb_full.png")
        await b.close()
asyncio.run(thumb())
os.system(f"ffmpeg -loglevel error -y -i {OUT}/_thumb_full.png -vf scale=1280:720:flags=lanczos -q:v 2 {OUT}/miniaturka.jpg")
print(len(subs), "napisów;", chapters.replace("\n", " | "))
