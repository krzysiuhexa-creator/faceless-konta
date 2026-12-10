"""Paczka: napisy-pl.srt, opis.txt (rozdziały + źródła), miniaturka.jpg"""
import re, os, asyncio
from boards import build
from engine import FR, CSS, DEFS, FONTS, page, Y, P
from boards import zlota_rama, sciana, ludzik, glowy, GOLD

OUT = "/home/claude/bangla-yt/odc5/paczka"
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
chap = [(0, "Pusta ściana w Luwrze"), (BD[5].start, "Skąd Mona Lisa w Paryżu i kim był Peruggia"), (BD[8].start, "Kradzież: fartuch, deska i hydraulik"),
        (BD[14].start, "Nikt nie zauważa"), (BD[17].start, "Afera: Apollinaire i Picasso"), (BD[21].start, "Kolejka do pustej ściany"),
        (BD[24].start, "Kufer z podwójnym dnem"), (BD[27].start, "Wpadka i wyrok"), (BD[31].start, "Powrót do Luwru")]
for (t1, _), (t2, n) in zip(chap, chap[1:]): assert t2 - t1 >= 10, n
chapters = "\n".join(f"{mmss(t)} {n}" for t, n in chap)

opis = f"""Paryż, 21 sierpnia 1911. Facet w białym fartuchu zdejmuje ze ściany Luwru Mona Lisę, chowa ją pod fartuch, a pomocny hydraulik otwiera mu drzwi. Przez ponad dobę nikt niczego nie zauważa. A potem tysiące ludzi stoją w kolejce, żeby zobaczyć… pustą ścianę i cztery haczyki. Historia kradzieży, która zrobiła z Mona Lisy najsłynniejszy obraz świata: od Vincenzo Peruggii, przez aresztowanego Apollinaire'a i przesłuchiwanego Picassa, aż po kufer z podwójnym dnem i list podpisany „Leonardo”.

Fakty podajemy wprost. Anegdoty oznaczamy jako „podobno” albo „według relacji”. Tam, gdzie źródła się różnią (czy Peruggia nocował w schowku, po ilu godzinach zauważono brak obrazu, motyw kradzieży, ile miesięcy odsiedział), mówimy to otwarcie. Osób prywatnych nie podajemy z nazwiska.

{chapters}

Źródła:
• History.com: The Heist That Made the Mona Lisa Famous
• History Hit: 10 Facts About the Audacious Theft of the Mona Lisa
• Smithsonian Magazine: Stolen: How the Mona Lisa Became the World's Most Famous Painting
• The Washington Post (przedruk: The Spokesman-Review, 2019): How the 1911 theft of the Mona Lisa made it the world's most famous painting
• CrimeReads: The Mona Lisa Wasn't Really That Famous Until It Was Stolen in 1911
• NPR (2011): The Theft That Made The 'Mona Lisa' A Masterpiece
• Westport Library: Theft of the Mona Lisa

Wszystkie rysunki są nasze. Samego obrazu nie pokazujemy. Postacie historyczne to rysunkowe ikonki, nie portrety.

Znasz kogoś, kto zawsze mówi, że nikt nie zauważy? Wyślij mu ten odcinek.
W następnym odcinku „Dziwnych historii”: kogut, który żył półtora roku bez głowy.

Nie wiem, ale bangla (chyba).

#historia #ciekawostki #monalisa #dziwnehistorie #kradzieżstulecia
"""
tytul = "Ukradli Mona Lisę. I dopiero wtedy stała się sławna."
tagi = ("Mona Lisa, kradzież Mona Lisy, Mona Lisa 1911, Luwr, Vincenzo Peruggia, Leonardo da Vinci, Picasso podejrzany, Apollinaire, "
        "Kafka pusta ściana, ciekawostki historyczne, dziwne historie, kradzież stulecia, historia sztuki, nie wiem ale bangla")
open(f"{OUT}/opis.txt", "w", encoding="utf-8").write(f"TYTUŁ:\n{tytul}\n\nOPIS:\n{opis}\nTAGI:\n{tagi}\n")

# ── miniaturka 1280x720 (rysowana w 1920x1080, zmniejszana) ──
body = f"""<div class="f" style="background:radial-gradient(1100px 800px at 62% 50%,#2a2433,#111317 70%)">{DEFS}
<div style="position:absolute;left:0;top:0;width:1920px;height:1080px;opacity:.5;background-image:linear-gradient(rgba(255,255,255,.04) 2px,transparent 2px),linear-gradient(90deg,rgba(255,255,255,.04) 2px,transparent 2px);background-size:60px 60px"></div>
<div style="position:absolute;left:1060px;top:80px">{sciana(520, 640, glow=True)}</div>
<div style="position:absolute;left:1000px;top:770px">{glowy(9, 760, "mix", 7)}</div>
<div style="position:absolute;left:1560px;top:330px;transform:rotate(6deg)">{ludzik(270, "fartuch", "sly", hold="pakunek")}</div>
<div class="big" style="position:absolute;left:60px;top:120px;font-size:200px;color:#fff;transform:rotate(-4deg);text-shadow:0 14px 0 #000">PUSTA</div>
<div class="big" style="position:absolute;left:70px;top:350px;font-size:220px;color:{Y};transform:rotate(-5deg);text-shadow:0 16px 0 #000">ŚCIANA</div>
<div class="big" style="position:absolute;left:90px;top:640px;font-size:84px;color:#fff;transform:rotate(-3deg);text-shadow:0 8px 0 #000">KRADZIEŻ MONA LISY</div>
<div class="chyba" style="position:absolute;left:120px;top:820px;font-size:70px;padding:10px 44px;border-radius:60px;transform:rotate(-8deg)">(chyba)</div>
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
