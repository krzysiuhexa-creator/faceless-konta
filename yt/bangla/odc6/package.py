"""Paczka: napisy-pl.srt, opis.txt (rozdziały + źródła), miniaturka.jpg"""
import re, os, asyncio
from boards import build
from engine import FR, CSS, DEFS, FONTS, page, Y, P
from boards import kogut, bilet, stodola, slonce

OUT = "/home/claude/bangla-yt/odc6/paczka"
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
chap = [(0, "Kogut, który przeżył siekierę"), (BD[5].start, "Farma we Fruita, wrzesień 1945"), (BD[7].start, "Cios i noc w skrzynce po jabłkach"),
        (BD[11].start, "Jak to możliwe? Mózg pod kątem"), (BD[16].start, "Kariera: Cudowny Mike"), (BD[23].start, "Naśladowcy i zagadka głowy"),
        (BD[25].start, "Motel w Phoenix"), (BD[28].start, "Zwrot i festiwal")]
for (t1, _), (t2, n) in zip(chap, chap[1:]): assert t2 - t1 >= 10, n
chapters = "\n".join(f"{mmss(t)} {n}" for t, n in chap)

opis = f"""Kolorado, 10 września 1945. Rolnik bierze siekierę, kogut traci głowę… i idzie dalej. Nie przez minutę. Przez półtora roku. Mike, „Cudowny kurczak bez głowy”, jeździł z objazdowym pokazem po Ameryce, trafił do magazynu „Life” i księgi rekordów, a według różnych źródeł zarabiał ok. 4500 dolarów miesięcznie. Jak to w ogóle możliwe? Siekiera poszła za wysoko, a kurzy mózg siedzi w czaszce pod kątem. Jest też zwrot akcji: strzykawka, motel w Phoenix i tajemnica, którą rolnik trzymał latami.

Fakty podajemy wprost. Anegdoty oznaczamy jako „podobno” albo „według relacji”. Tam, gdzie źródła się różnią (powód ścięcia: targ czy kolacja z teściową, wysokość zarobków, los głowy: kot czy słoik), mówimy to otwarcie. Rolnika, jego rodziny i promotora nie podajemy z nazwiska.

{chapters}

Źródła:
• Scientific American (blog Running Ponies): Meet Miracle Mike, the Chicken Who Lived for 18 Months Without His Head
• Guinness World Records (2024): The unbelievable tale of the chicken that lived headless for over a year
• BBC (przedruk: RNZ, 2015): How a chicken with no head survived for 18 months
• Mental Floss: Mike the Headless Chicken: How a Botched Beheading Birthed a Sideshow Celebrity
• Snopes: Did ‘Mike the Headless Chicken’ Live for 18 Months After Losing His Head?
• Today I Found Out: The Chicken Who Lived Without His Head for 18 Months
• History.co.uk: The unbelievable story of Mike the headless chicken

Wszystkie rysunki są nasze. Kogut jest kreskówkowy, bez drastycznych scen.

Znasz kogoś, kto mówi, że rano bez kawy nie myśli? Wyślij mu ten odcinek.
W następnym odcinku „Dziwnych historii”: tańcząca plaga, Strasburg 1518.

Nie wiem, ale bangla (chyba).

#historia #ciekawostki #kogutmike #dziwnehistorie #bezgłowy
"""
tytul = "Ten kogut żył półtora roku bez głowy. I został gwiazdą."
tagi = ("kogut bez głowy, Mike kogut, Mike the Headless Chicken, kurczak bez głowy, Fruita Kolorado, ciekawostki historyczne, "
        "dziwne historie, historia USA, rekord Guinnessa, ciekawostki o zwierzętach, objazdowy pokaz, nie wiem ale bangla")
open(f"{OUT}/opis.txt", "w", encoding="utf-8").write(f"TYTUŁ:\n{tytul}\n\nOPIS:\n{opis}\nTAGI:\n{tagi}\n")

# ── miniaturka 1280x720 (rysowana w 1920x1080, zmniejszana) ──
body = f"""<div class="f" style="background:radial-gradient(1100px 800px at 66% 46%,#2f3b52,#111317 72%)">{DEFS}
<div style="position:absolute;left:0;top:0;width:1920px;height:1080px;opacity:.45;background-image:linear-gradient(rgba(255,255,255,.04) 2px,transparent 2px),linear-gradient(90deg,rgba(255,255,255,.04) 2px,transparent 2px);background-size:60px 60px"></div>
<div style="position:absolute;left:0;right:0;bottom:0;height:200px;background:#3f6b33"></div>
<div style="position:absolute;left:1600px;top:60px;opacity:.9">{slonce(230)}</div>
<div style="position:absolute;left:1500px;top:440px;opacity:.95">{stodola(360)}</div>
<div style="position:absolute;left:960px;top:200px">{kogut(760, head=False)}</div>
<div style="position:absolute;left:1560px;top:250px;font-size:120px;color:{Y};font-weight:900;text-shadow:0 8px 0 #000">★</div>
<div style="position:absolute;left:1580px;top:780px;transform:rotate(9deg)">{bilet(250)}</div>
<div class="big" style="position:absolute;left:60px;top:150px;font-size:230px;color:#fff;transform:rotate(-5deg);text-shadow:0 14px 0 #000">BEZ</div>
<div class="big" style="position:absolute;left:60px;top:400px;font-size:230px;color:{Y};transform:rotate(-5deg);text-shadow:0 16px 0 #000">GŁOWY</div>
<div class="big" style="position:absolute;left:90px;top:690px;font-size:84px;color:#fff;transform:rotate(-3deg);text-shadow:0 8px 0 #000">18 MIESIĘCY</div>
<div class="chyba" style="position:absolute;left:120px;top:850px;font-size:70px;padding:10px 44px;border-radius:60px;transform:rotate(-8deg)">(chyba)</div>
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
