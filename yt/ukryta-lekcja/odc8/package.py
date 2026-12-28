"""Napisy .srt, rozdziały i opis pod film."""
import json, re
from boards import build, A, S, F

OUT = "/home/claude/faceless/yt/odc8/paczka"
import os; os.makedirs(OUT, exist_ok=True)
bs = build()

def tc(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h:02d}:{m:02d}:{int(s):02d},{int(round((s - int(s)) * 1000)):03d}"

def tchar(fid, c):
    for cs, ce, ts, te in F[fid]["map"]:
        if cs <= c <= ce:
            return ts + (c - cs) / max(1, ce - cs) * (te - ts)
    return F[fid]["t1"]

subs = []
for fid in sorted(F):
    txt = F[fid]["text"]
    # dziel na zdania, długie zdania po przecinkach, maks ~60 znaków
    parts, pos = [], 0
    for m in re.finditer(r"[^.?!…:]+[.?!…:”]*\s*", txt):
        seg = m.group(0)
        if len(seg.strip()) > 60:
            sub, cur = re.split(r"(?<=,)\s+", seg), ""
            for p in sub:
                if len(cur) + len(p) > 60 and cur:
                    parts.append(cur); cur = p + " "
                else:
                    cur += p + " "
            if cur.strip(): parts.append(cur)
        else:
            parts.append(seg)
    merged = []
    for p in parts:
        if merged and len(merged[-1].strip()) + len(p.strip()) <= 30: merged[-1] = merged[-1] + p
        else: merged.append(p)
    parts = merged
    c = 0
    for p in parts:
        p_clean = re.sub(r"\s+", " ", p.strip())
        if not p_clean: continue
        try: c0 = txt.index(p_clean, c)
        except ValueError: print("BRAK", repr(p_clean), repr(txt[c:c+80])); raise
        c1 = c0 + len(p_clean); c = c1
        t0, t1 = tchar(fid, c0), tchar(fid, c1)
        if t1 - t0 < 0.9: t1 = t0 + 0.9
        line = p_clean
        if len(line) > 42:
            words, l1 = line.split(), ""
            while words and len(l1) + len(words[0]) < len(line) / 2 + 4: l1 += words.pop(0) + " "
            line = l1.strip() + "\n" + " ".join(words)
        subs.append([t0, t1, line])
for i in range(len(subs) - 1):  # bez nakładania
    subs[i][1] = min(subs[i][1], subs[i + 1][0] - 0.02)
with open(f"{OUT}/napisy-pl.srt", "w", encoding="utf-8") as f:
    for i, (a, b, l) in enumerate(subs, 1):
        f.write(f"{i}\n{tc(a)} --> {tc(b)}\n{l}\n\n")

def mmss(t):
    t = int(t); return f"{t // 60}:{t % 60:02d}"
board = {b.name: b for b in bs}
chap = [(0, "„Od jutra” – znasz to?"), (board["b05"].start, "To nie lenistwo"),
        (board["b06"].start, "Sąsiad za ścianą"), (board["b10"].start, "Badania: przyszły ty jak obcy"),
        (board["b17"].start, "Sposób 1: zobacz go"), (board["b21"].start, "Sposób 2: napisz do niego"),
        (board["b24"].start, "Sposób 3: licz w dniach"), (board["b27"].start, "Ukryta lekcja")]
for (a, _), (b, _) in zip(chap, chap[1:]): assert b - a >= 10, (a, b)
chapters = "\n".join(f"{mmss(t)} {n}" for t, n in chap)
opis = f"""Jedenasta w nocy, telefon w ręku i postanowienie: od jutra wstaję wcześniej. Rano drzemka, druga drzemka i ta sama obietnica przesunięta o dzień. Dlaczego tak robimy? To nie lenistwo ani słaba wola: głowa widzi przyszłego ciebie trochę jak obcego sąsiada zza ściany, któremu łatwo zostawić pod drzwiami ciężkie pudła. W tym odcinku: badanie ze skanerem mózgu zespołu Hala Hershfielda, eksperyment Emily Pronin z obrzydliwą miksturą, wirtualne lustro z postarzoną twarzą, list do siebie za 20 lat i liczenie w dniach zamiast w latach. Plus 3 sposoby, żeby jutrzejszy ty przestał dostawać same rachunki.

{chapters}

Źródła:
• Ersner-Hershfield, Wimmer, Knutson (2009). Saving for the future self: Neural measures of future self-continuity predict temporal discounting. Social Cognitive and Affective Neuroscience 4(1), 85–92.
• Pronin, Olivola, Kennedy (2008). Doing unto future selves as you would do unto others: Psychological distance and decision making. Personality and Social Psychology Bulletin 34(2), 224–236.
• Hershfield, Goldstein, Sharpe, Fox, Yeykelis, Carstensen, Bailenson (2011). Increasing saving behavior through age-progressed renderings of the future self. Journal of Marketing Research 48, S23–S37.
• Rutchick, Slepian, Reyes, Pleskus, Hershfield (2018). Future self-continuity is associated with improved health and increases exercise behavior. Journal of Experimental Psychology: Applied.
• Lewis, Oyserman (2015). When does the future begin? Time metrics matter, connecting present and future selves. Psychological Science.
• Omówienia: Nautilus („Why We Procrastinate”), NPR (2012, „Your Virtual Future Self Wants You To Save Up”), NYU Stern, Psyche („How to connect with your future self”), Association for Psychological Science, USC News.

Zadania z odcinka (konkretny poranek, pięć zdań do siebie za 20 lat, licznik dni do terminu) to praktyczne wnioski, a nie wyniki badań. Liczby na planszach z zadaniami to przykłady. Wykresy to rysunki poglądowe. Głos lektora wygenerowany z pomocą AI.

Jeśli ten odcinek coś ci dał, wyślij go komuś, kto zawsze zaczyna „od jutra”.

#psychologia #prokrastynacja #odjutra
"""
tytul = "dlaczego obiecujesz sobie, że od jutra będzie inaczej"
tagi = "od jutra, prokrastynacja, odkładanie na później, przyszły ja, Hal Hershfield, Emily Pronin, motywacja, nawyki, psychologia, samorozwój, mózg, postanowienia"
open(f"{OUT}/opis.txt", "w", encoding="utf-8").write(f"TYTUŁ:\n{tytul}\n\nOPIS:\n{opis}\nTAGI:\n{tagi}\n")
print(chapters); print(len(subs), "napisów")
