"""Napisy .srt, rozdziały i opis pod film."""
import json, re
from boards import build, A, S, F

OUT = "/home/claude/faceless/yt/odc4/paczka"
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
chap = [(0, "Po co ja tu przyszedłem?"), (board["b06"].start, "Teatr: kurtyna i rekwizyty"),
        (board["b10"].start, "Badanie: drzwi a pamięć"), (board["b13"].start, "Dla uczciwości: badanie z 2021"),
        (board["b15"].start, "Sposób 1: powiedz to na głos"), (board["b16"].start, "Sposób 2: jedna rzecz w głowie"),
        (board["b17"].start, "Sposób 3: wróć głową, nie nogami"), (board["b18"].start, "Ukryta lekcja")]
for (a, _), (b, _) in zip(chap, chap[1:]): assert b - a >= 10, (a, b)
chapters = "\n".join(f"{mmss(t)} {n}" for t, n in chap)

opis = f"""Wstajesz po ładowarkę, wchodzisz do kuchni i… pustka. Znasz to? To nie skleroza. Psychologowie nazywają to granicą zdarzenia: przejście przez drzwi działa na pamięć jak kurtyna w teatrze, za którą znikają rekwizyty poprzedniej sceny. W tym odcinku: co pokazały eksperymenty Gabriela Radvansky'ego, co dodało badanie z 2021 roku i 3 sposoby, żeby myśl przeszła z tobą przez próg.

{chapters}

Źródła:
• Radvansky, Krawietz, Tamplin (2011). Walking through doorways causes forgetting: Further explorations. Quarterly Journal of Experimental Psychology 64(8), 1632–1645.
• University of Notre Dame: „Walking through doorways causes forgetting, new research shows” (2011) – omówienie.
• BPS Research Digest: „How walking through a doorway increases forgetting” (2011) – omówienie.
• McFadyen, Nolan, Pinocy, Buteri, Baumann (2021). Doorways do not always cause forgetting: a multimodal investigation. BMC Psychology 9, 41.
• MacLeod, Gopie, Hourihan, Neary, Ozubko (2010). The production effect: Delineation of a phenomenon. Journal of Experimental Psychology: Learning, Memory, and Cognition 36(3), 671–685.
• MacLeod, Bodner (2017). The production effect in memory. Current Directions in Psychological Science 26(4), 390–395 – omówienie.
• Smith (1979). Remembering in and out of context. Journal of Experimental Psychology: Human Learning and Memory 5(5), 460–471.
• Smith, Vela (2001). Environmental context-dependent memory: A review and meta-analysis. Psychonomic Bulletin & Review 8(2), 203–220 – omówienie.

Wykres w odcinku to rysunek poglądowy, nie dokładne dane z badania. Głos lektora wygenerowany z pomocą AI.

Jeśli ten odcinek coś ci dał, wyślij go komuś, kto ciągle staje na środku kuchni i nie wie po co.

#psychologia #pamięć #samorozwój
"""
tytul = "dlaczego zapominasz, po co wszedłeś do pokoju"
tagi = "efekt drzwi, zapominanie, po co wszedłem do pokoju, pamięć, granica zdarzenia, Gabriel Radvansky, efekt produkcji, pamięć kontekstowa, koncentracja, rozkojarzenie, mózg, jak lepiej zapamiętywać, psychologia, samorozwój"
open(f"{OUT}/opis.txt", "w", encoding="utf-8").write(f"TYTUŁ:\n{tytul}\n\nOPIS:\n{opis}\nTAGI:\n{tagi}\n")
print(chapters); print(len(subs), "napisów")
