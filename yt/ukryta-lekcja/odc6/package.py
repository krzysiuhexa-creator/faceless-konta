"""Napisy .srt, rozdziały i opis pod film."""
import json, re
from boards import build, A, S, F

OUT = "/home/claude/faceless/yt/odc6/paczka"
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
chap = [(0, "Czytasz trzy razy i… pustka"), (board["b07"].start, "Krzywa zapominania Ebbinghausa"),
        (board["b09"].start, "Studnia i wiadro"), (board["b12"].start, "Eksperyment: czytanie czy przypominanie"),
        (board["b15"].start, "Sposób 1: zamknij i wyciągnij"), (board["b16"].start, "Sposób 2: wróć, zanim zapomnisz"),
        (board["b17"].start, "Sposób 3: nie ufaj uczuciu „umiem”"), (board["b19"].start, "Ukryta lekcja")]
for (a, _), (b, _) in zip(chap, chap[1:]): assert b - a >= 10, (a, b)
chapters = "\n".join(f"{mmss(t)} {n}" for t, n in chap)
opis = f"""Czytasz notatki trzy razy, wszystko wydaje się jasne, a na egzaminie pustka? To nie słaba pamięć, tylko metoda. Czytanie jest jak zaglądanie do studni: widzisz wodę, więc wydaje ci się, że ją masz. A na egzaminie trzeba ją wyciągnąć. W tym odcinku: krzywa zapominania Ebbinghausa, eksperyment Roedigera i Karpickego, w którym przypominanie wygrało z ponownym czytaniem, i 3 sposoby, żeby wiedza została w głowie na dłużej.

{chapters}

Źródła:
• Roediger, Karpicke (2006). Test-enhanced learning: Taking memory tests improves long-term retention. Psychological Science 17(3), 249–255.
• Washington University in St. Louis, The Source: „Repeated test-taking better for retention than repeated studying” (2006) – omówienie.
• Hendrix College, biuletyn „Testing effect” – omówienie.
• Karpicke, Butler, Roediger (2009). Metacognitive strategies in student learning: Do students practise retrieval when they study on their own? Memory 17(4), 471–479.
• Queen's University: „6 Ineffective Study Methods” – omówienie.
• Ebbinghaus (1885). Über das Gedächtnis.
• Murre, Dros (2015). Replication and analysis of Ebbinghaus' forgetting curve. PLoS ONE 10(7), e0120644.
• Cepeda, Vul, Rohrer, Wixted, Pashler (2008). Spacing effects in learning: A temporal ridgeline of optimal retention. Psychological Science 19(11), 1095–1102.
• Wikipedia: „Forgetting curve” – omówienie.

Wykresy w odcinku to rysunki poglądowe. Przykład „egzamin za 5 tygodni → powtórka po tygodniu” to przeliczenie reguły ok. 1/5 czasu do testu: kierunek, a nie przepis co do dnia. Głos lektora wygenerowany z pomocą AI.

Jeśli ten odcinek coś ci dał, wyślij go komuś, kto właśnie trzeci raz czyta te same notatki.

#psychologia #nauka #efekttestowania
"""
tytul = "dlaczego zapominasz to, czego się uczyłeś"
tagi = "jak się uczyć, efekt testowania, krzywa zapominania, Ebbinghaus, zapominanie, nauka do egzaminu, pamięć, powtórki, Roediger Karpicke, psychologia, samorozwój, mózg"
open(f"{OUT}/opis.txt", "w", encoding="utf-8").write(f"TYTUŁ:\n{tytul}\n\nOPIS:\n{opis}\nTAGI:\n{tagi}\n")
print(chapters); print(len(subs), "napisów")
