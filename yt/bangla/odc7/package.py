"""Paczka: napisy-pl.srt, opis.txt (rozdziały + źródła), miniaturka.jpg"""
import re, os, asyncio
from boards import build
from engine import FR, CSS, DEFS, FONTS, page, Y, P
from boards import kobieta, mieszczanin, buty, kamienice, bruk, nuta, ROBES

OUT = "/home/claude/bangla-yt/odc7/paczka"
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
chap = [(0, "Kobieta, która zaczęła tańczyć"), (BD[5].start, "Strasburg, 1518: głód i strach"), (BD[7].start, "14 lipca: pierwsze dni"),
        (BD[12].start, "Miasto wynajmuje orkiestrę"), (BD[17].start, "Winny: święty Wit"), (BD[23].start, "Co to było? Sporysz czy głowa"),
        (BD[27].start, "To nie był pierwszy raz"), (BD[29].start, "Finał")]
for (t1, _), (t2, n) in zip(chap, chap[1:]): assert t2 - t1 >= 10, n
chapters = "\n".join(f"{mmss(t)} {n}" for t, n in chap)

opis = f"""Strasburg, lato 1518. Kobieta wychodzi przed dom i zaczyna tańczyć. Bez muzyki i bez powodu. Po kilku dniach tańczy ponad 30 osób, a po miesiącu, według kroniki, dotkniętych jest około 400. Lekarze uznają, że to „gorąca krew”, i zalecają… tańczyć dalej. Miasto oddaje sale cechów na parkiety, stawia scenę na targu i płaci muzykom. Potem zmienia zdanie, zakazuje tańca i obwinia świętego Wita. Co to w ogóle było? Sporysz na zbożu czy masowa choroba psychogenna?

Fakty podajemy wprost. Tam, gdzie źródła są niejasne albo się różnią (liczba ofiar, czerwone buty, przyczyna), mówimy to otwarcie. Pierwszej tancerki nie podajemy z imienia.

{chapters}

Źródła:
• The Public Domain Review: The Dancing Plague of 1518 (John Waller)
• History.com: What Was the Dancing Plague of 1518?
• Discover Magazine: Dancing Till Death: The Mystery Behind Dancing Manias
• National Geographic (2025): The dancing plague of 1518
• Smithsonian Magazine (2016): The Strange Case of Dancing Mania
• Popular Science: The mysterious dancing plague that killed people in 1518
• All That's Interesting: Inside The Dancing Plague Of 1518

Wszystkie rysunki są nasze. Mieszczanie to proste sylwetki, bez drastycznych scen. Głos lektora wygenerowany z pomocą AI.

Znasz kogoś, kto na każdym weselu mówi „jeszcze jedna piosenka i idziemy”? Wyślij mu ten odcinek.
W następnym odcinku „Dziwnych historii”: fałszerz, który sprzedał podrobionego Vermeera.

Nie wiem, ale bangla (chyba).

#historia #ciekawostki #tańczącaplaga #dziwnehistorie #średniowiecze
"""
tytul = "Całe miasto tańczyło. I nie mogło przestać."
tagi = ("tańcząca plaga, Strasburg 1518, dancing plague, choreomania, epidemia tańca, święty Wit, taniec świętego Wita, sporysz, "
        "masowa histeria, ciekawostki historyczne, dziwne historie, średniowiecze, nie wiem ale bangla")
open(f"{OUT}/opis.txt", "w", encoding="utf-8").write(f"TYTUŁ:\n{tytul}\n\nOPIS:\n{opis}\nTAGI:\n{tagi}\n")

# ── miniaturka 1280x720 (rysowana w 1920x1080, zmniejszana) ──
crowd = "".join(f'<div style="position:absolute;left:{x}px;top:{y}px;transform:scale({sc})">{(kobieta if i % 2 == 0 else mieszczanin)(200, ROBES[i % 6], i)}</div>'
                for i, (x, y, sc) in enumerate(((980, 430, .9), (1180, 400, 1.0), (1380, 440, .95), (1580, 410, 1.0), (1090, 560, 1.1), (1450, 570, 1.1))))
body = f"""<div class="f" style="background:radial-gradient(1100px 800px at 66% 46%,#3a2f4a,#111317 72%)">{DEFS}
<div style="position:absolute;left:760px;top:120px;opacity:.55">{kamienice(1200, 4, 3)}</div>
<div style="position:absolute;left:700px;top:930px">{bruk(1300)}</div>
{crowd}
<div style="position:absolute;left:1040px;top:830px;transform:rotate(-6deg)">{buty(420)}</div>
<div style="position:absolute;left:1700px;top:130px">{nuta(120)}</div>
<div class="big" style="position:absolute;left:60px;top:170px;font-size:190px;color:#fff;transform:rotate(-5deg);text-shadow:0 14px 0 #000">NIE MOGLI</div>
<div class="big" style="position:absolute;left:60px;top:400px;font-size:190px;color:{Y};transform:rotate(-5deg);text-shadow:0 16px 0 #000">PRZESTAĆ</div>
<div class="big" style="position:absolute;left:90px;top:660px;font-size:96px;color:#fff;transform:rotate(-3deg);text-shadow:0 8px 0 #000">STRASBURG 1518</div>
<div class="chyba" style="position:absolute;left:1500px;top:330px;font-size:56px;padding:8px 36px;border-radius:60px;transform:rotate(8deg)">(chyba)</div>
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
