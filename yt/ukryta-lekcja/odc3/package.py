"""Napisy .srt, rozdziały i opis pod film."""
import json, re
from boards import build, A, S, F

OUT = "/home/claude/faceless/yt/odc3/paczka"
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
        p_clean = p.strip()
        if not p_clean: continue
        c0 = txt.index(p_clean, c); c1 = c0 + len(p_clean); c = c1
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
chap = [(0, "Mędrzec dla innych, nie dla siebie"), (board["b03"].start, "Paradoks Salomona"),
        (board["b08"].start, "Kibic na trybunach i zawodnik na boisku"), (board["b10"].start, "Badanie: zdrada partnera czy przyjaciela?"),
        (board["b14"].start, "Sposób 1: mów do siebie po imieniu"), (board["b16"].start, "Sposób 2: zrób z siebie przyjaciela"),
        (board["b17"].start, "Sposób 3: cztery pytania"), (board["b18"].start, "Ukryta lekcja")]
for (a, _), (b, _) in zip(chap, chap[1:]): assert b - a >= 10, (a, b)
chapters = "\n".join(f"{mmss(t)} {n}" for t, n in chap)

opis = f"""Dla innych jesteś mędrcem: w trzydzieści sekund wiesz, co przyjaciółka powinna zrobić. A kiedy to samo dzieje się tobie, cała ta mądrość znika. Psychologowie nazywają to paradoksem Salomona. W tym odcinku: dlaczego to nie głupota, tylko odległość, co pokazały badania Igora Grossmanna i Ethana Krossa, i 3 sposoby, żeby pożyczyć tę mądrość samemu sobie.

{chapters}

Źródła:
• Grossmann, Kross (2014). Exploring Solomon's paradox: Self-distancing eliminates the self-other asymmetry in wise reasoning about close relationships in younger and older adults. Psychological Science 25(8), 1571–1580.
• Association for Psychological Science: „The (Paradoxical) Wisdom of Solomon” – omówienie badania.
• Kross i in. (2014). Self-talk as a regulatory mechanism: How you do it matters. Journal of Personality and Social Psychology 106(2), 304–324.
• University of Michigan, Department of Psychology: „Talking in the 3rd person lowers anxiety” (2014) – omówienie.
• Biblia, 1 Księga Królewska, rozdziały 3 i 11.

Wykres w odcinku to rysunek poglądowy, nie dokładne dane z badania. Imię „Kasia” to tylko przykład. Głos lektora wygenerowany z pomocą AI.

Jeśli ten odcinek coś ci dał, wyślij go komuś, kto zawsze ma dobrą radę dla innych.

#psychologia #samorozwój #paradoksSalomona
"""
tytul = "dlaczego innym dajesz świetne rady, a sobie żadnych"
tagi = "paradoks Salomona, rady dla innych, dystans do siebie, mówienie do siebie po imieniu, mówienie w trzeciej osobie, Ethan Kross, Igor Grossmann, mądrość, podejmowanie decyzji, stres, psychologia, samorozwój, emocje, jak sobie doradzić"
open(f"{OUT}/opis.txt", "w", encoding="utf-8").write(f"TYTUŁ:\n{tytul}\n\nOPIS:\n{opis}\nTAGI:\n{tagi}\n")
print(chapters); print(len(subs), "napisów")
