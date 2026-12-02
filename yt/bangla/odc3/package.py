"""Paczka: napisy-pl.srt, opis.txt (rozdziały + źródła), miniaturka.jpg"""
import re, os, asyncio
from boards import build
from engine import FR, CSS, DEFS, FONTS, page, Y, P
from boards import emu, truck

OUT = "/home/claude/bangla-yt/odc3/paczka"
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
chap = [(0, "Australia idzie na wojnę z ptakami"), (BD[5].start, "Przeciwnik: emu"), (BD[7].start, "Skąd ta wojna"),
        (BD[12].start, "Runda 1"), (BD[22].start, "Runda 2"), (BD[27].start, "Zwrot"), (BD[32].start, "Koniec")]
for (t1, _), (t2, n) in zip(chap, chap[1:]): assert t2 - t1 >= 10, n
chapters = "\n".join(f"{mmss(t)} {n}" for t, n in chap)

opis = f"""W 1932 roku Australia wysłała wojsko na wojnę. Z ptakami. Dwa karabiny maszynowe, dziesięć tysięcy naboi i ciężarówka do pościgu kontra około dwudziestu tysięcy emu. Historia Wielkiej Wojny z Emu: od pszenicznych farm w Australii Zachodniej, przez dwie rundy walki, aż po majora, który na koniec zaczął chwalić przeciwnika.

Fakty podajemy wprost. Legendy oznaczamy jako „podobno” albo „według relacji”. Liczby z raportu majora (986 zabitych ptaków, 2500 rannych) historycy uważają za zawyżone i mówimy to otwarcie. Ptaki pokazujemy rysunkowo, bez scen zabijania.

{chapters}

Źródła:
• Encyclopaedia Britannica: Emu War
• Wikipedia: Emu War
• Australian Geographic: Looking back: Australia's Emu Wars
• History Hit: The Great Emu War
• Scientific American (blog): The Great Emu War
• Encyclopaedia Britannica: Emu; NSW National Parks: Emu
• Parlament Australii: Australia's Coat of Arms

Wszystkie rysunki są nasze. Major Meredith i minister to rysunkowe ikonki, nie portrety. Herb to uproszczony rysunek, nie kopia.

Znasz kogoś, kto zawsze mówi, że da radę ze wszystkim? Wyślij mu ten odcinek.
W następnym odcinku „Dziwnych historii”: wojna, w której zginęła tylko świnia.

Nie wiem, ale bangla (chyba).

#historia #ciekawostki #emu #australia #dziwnehistorie
"""
tytul = "Australia wypowiedziała wojnę ptakom. I przegrała."
tagi = ("Wielka Wojna z Emu, wojna z emu, Emu War, emu, Australia, Australia 1932, major Meredith, ciekawostki historyczne, "
        "dziwne historie, historia Australii, absurdy historii, ptaki, nie wiem ale bangla")
open(f"{OUT}/opis.txt", "w", encoding="utf-8").write(f"TYTUŁ:\n{tytul}\n\nOPIS:\n{opis}\nTAGI:\n{tagi}\n")

# ── miniaturka 1280x720 (rysowana w 1920x1080, zmniejszana) ──
body = f"""<div class="f" style="background:radial-gradient(1100px 800px at 70% 60%,#2a2f37,#111317 70%)">{DEFS}
<div style="position:absolute;left:0;top:0;width:1920px;height:1080px;opacity:.5;background-image:linear-gradient(rgba(255,255,255,.04) 2px,transparent 2px),linear-gradient(90deg,rgba(255,255,255,.04) 2px,transparent 2px);background-size:60px 60px"></div>
<div style="position:absolute;left:1180px;top:90px;transform:rotate(-4deg)">{emu(640, helmet=True, mood="smug", medal=True)}</div>
<div style="position:absolute;left:1000px;top:780px;transform:rotate(172deg)">{truck(420, with_gun=False)}</div>
<div class="big" style="position:absolute;left:70px;top:110px;font-size:150px;color:#fff;transform:rotate(-4deg);text-shadow:0 14px 0 #000">ARMIA KONTRA</div>
<div class="big" style="position:absolute;left:90px;top:290px;font-size:170px;color:#fff;transform:rotate(-4deg);text-shadow:0 14px 0 #000">PTAKI</div>
<div class="big" style="position:absolute;left:100px;top:490px;font-size:260px;color:{Y};transform:rotate(-6deg);text-shadow:0 16px 0 #000">1:0 <span style="font-size:150px">DLA EMU</span></div>
<div class="chyba" style="position:absolute;left:560px;top:850px;font-size:80px;padding:10px 44px;border-radius:60px;transform:rotate(-8deg)">(chyba)</div>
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
