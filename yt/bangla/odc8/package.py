"""Paczka: napisy-pl.srt, opis.txt (rozdziały + źródła), miniaturka.jpg"""
import re, os, asyncio
from boards import build
from engine import FR, CSS, DEFS, FONTS, page, Y, P
from boards import czlowiek, sztaluga, piekarnik, pedzel, notes, COAT, POLICE, chyba as _chyba

OUT = "/home/claude/bangla-yt/odc8/paczka"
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
chap = [(0, "Oszust, który musiał to udowodnić"), (BD[5].start, "Kim był Han van Meegeren"), (BD[8].start, "Obraz z piekarnika"),
        (BD[12].start, "Wielki numer: „nowy Vermeer”"), (BD[16].start, "Göring i jego „Vermeer”"), (BD[20].start, "Areszt i przyznanie się"),
        (BD[27].start, "Bohater narodowy"), (BD[31].start, "Finał")]
for (t1, _), (t2, n) in zip(chap, chap[1:]): assert t2 - t1 >= 10, n
chapters = "\n".join(f"{mmss(t)} {n}" for t, n in chap)

opis = f"""Rok 1945. Holenderska policja zatrzymuje malarza: sprzedał nazistom „skarb narodowy”, czyli obraz Vermeera. Grozi mu nawet kara śmierci. Jedyny ratunek? Udowodnić, że jest oszustem. Han van Meegeren latami podrabiał Vermeera: dodawał do farby bakelit, piekł płótna w piekarniku i wcierał tusz w pęknięcia. Nabrał największego znawcę Vermeera, muzeum w Rotterdamie i samego Hermanna Göringa, który oddał za jedną podróbkę ponad sto prawdziwych obrazów. A potem, żeby się obronić, namalował „Vermeera” jeszcze raz, przy świadkach.

Fakty podajemy wprost. Tam, gdzie źródła się różnią (np. ile obrazów oddał Göring: 127, 137 albo ok. 200), mówimy to otwarcie. Słowa przyznania się i reakcję Göringa podajemy „według relacji” i „podobno”.

{chapters}

Źródła:
• Wikipedia (en): Han van Meegeren
• Essential Vermeer: Han van Meegeren
• History Hit: Nazi Sympathiser or National Hero? The Strange Story of Han van Meegeren
• Messy Nessy Chic (2018): Trolling Nazis and the World with Forged Art
• TheCollector: How Meegeren Forged Paintings So Well It Almost Cost Him His Life
• FutureLearn (kurs „Art Crime”): Han van Meegeren
• Tweede Wereldoorlog in 100 voorwerpen: Christ and the Adulteress
• TIME (1947): Art: The Price of Forgery

Wszystkie rysunki są nasze. „Obrazy” na planszach to puste ramy z kilkoma kreskami, a postacie historyczne to proste sylwetki z podpisem. Głos lektora wygenerowany z pomocą AI.

Znasz kogoś, kto zawsze mówi „to nie podróbka, to wersja inspirowana”? Wyślij mu ten odcinek.
W następnym odcinku „Dziwnych historii”: kot, który był honorowym burmistrzem miasteczka na Alasce.

Nie wiem, ale bangla (chyba).

#historia #ciekawostki #fałszerz #dziwnehistorie #vermeer
"""
tytul = "Oszukał Göringa. A potem musiał udowodnić, że jest oszustem."
tagi = ("Han van Meegeren, fałszerz, Vermeer, Göring, podróbka, fałszerstwo obrazów, Wieczerza w Emaus, sztuka, II wojna światowa, "
        "ciekawostki historyczne, dziwne historie, oszustwo, nie wiem ale bangla")
open(f"{OUT}/opis.txt", "w", encoding="utf-8").write(f"TYTUŁ:\n{tytul}\n\nOPIS:\n{opis}\nTAGI:\n{tagi}\n")

# ── miniaturka 1280x720 (rysowana w 1920x1080, zmniejszana) ──
body = f"""<div class="f" style="background:radial-gradient(1100px 800px at 66% 50%,#3a2f2a,#111317 72%)">{DEFS}
<div style="position:absolute;left:1080px;top:300px;transform:rotate(-3deg)">{sztaluga(420, "zarys")}</div>
<div style="position:absolute;left:1440px;top:520px">{piekarnik(420)}</div>
<div style="position:absolute;left:860px;top:560px">{czlowiek(300, COAT, "beret", 1, prop=pedzel())}</div>
<div style="position:absolute;left:600px;top:640px">{czlowiek(240, POLICE, "czapka", 0, prop=notes())}</div>
<div style="position:absolute;left:380px;top:660px">{czlowiek(220, POLICE, "czapka", 0, prop=notes())}</div>
<div class="big" style="position:absolute;left:60px;top:90px;font-size:170px;color:#fff;transform:rotate(-5deg);text-shadow:0 14px 0 #000">TO MOJA</div>
<div class="big" style="position:absolute;left:60px;top:300px;font-size:170px;color:{Y};transform:rotate(-5deg);text-shadow:0 16px 0 #000">PODRÓBKA!</div>
<div style="position:absolute;left:1560px;top:470px;transform:rotate(8deg)">{_chyba("(chyba)", 56)}</div>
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
