"""Napisy .srt, rozdziały i opis pod film."""
import json, re
from boards import build, A, S, F

OUT = "/home/claude/faceless/yt/odc5/paczka"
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
chap = [(0, "Wszyscy widzieli?"), (board["b06"].start, "Efekt reflektora i przednia kamera"),
        (board["b10"].start, "Badanie z koszulką"),
        (board["b13"].start, "Gorsze dni wyglądu"), (board["b15"].start, "Sposób 1: policz i podziel"),
        (board["b16"].start, "Sposób 2: kamera widza"), (board["b17"].start, "Sposób 3: nazwij to"),
        (board["b18"].start, "Ukryta lekcja")]
for (a, _), (b, _) in zip(chap, chap[1:]): assert b - a >= 10, (a, b)
chapters = "\n".join(f"{mmss(t)} {n}" for t, n in chap)
opis = f"""Potykasz się w progu sklepu i masz wrażenie, że widział to cały świat? Psychologowie nazywają to efektem reflektora. Twój mózg działa jak telefon z włączoną przednią kamerą: na własnym ekranie widzisz siebie wielko i na środku, a w cudzym kadrze jesteś małą, rozmazaną postacią w tle. W tym odcinku: eksperyment Thomasa Gilovicha z „obciachową” koszulką, co pokazały kolejne badania i 3 sposoby, żeby zerknąć na siebie z cudzego kadru.

{chapters}

Źródła:
• Gilovich, Medvec, Savitsky (2000). The spotlight effect in social judgment: An egocentric bias in estimates of the salience of one's own actions and appearance. Journal of Personality and Social Psychology 78(2), 211–222.
• Psychology Today: „Stuck in Your Own Spotlight Misery” (2022) – omówienie.
• Gilovich, Kruger, Medvec (2002). The spotlight effect revisited: Overestimating the manifest variability of our actions and appearance. Journal of Experimental Social Psychology 38(1), 93–99.
• Savitsky, Epley, Gilovich (2001). Do others judge us as harshly as we think? Overestimating the impact of our failures, shortcomings, and mishaps. Journal of Personality and Social Psychology 81(1), 44–56.
• Psychology Today: „People Don't Judge You as Harshly as You Think” (2024) – omówienie.
• Savitsky, Gilovich (2003). The illusion of transparency and the alleviation of speech anxiety. Journal of Experimental Social Psychology 39(6), 618–625.
• Colby College, CogBlog: „The spotlight effect” – omówienie.

Wykresy w odcinku to rysunki poglądowe, zaokrąglone do wyników badania. Reguła „podziel na dwa” to uproszczenie, nie prawo natury. Głos lektora wygenerowany z pomocą AI.

Jeśli ten odcinek coś ci dał, wyślij go komuś, kto po każdej wpadce myśli, że wszyscy widzieli.

#psychologia #efektreflektora #samorozwój
"""
tytul = "dlaczego wydaje ci się, że wszyscy na ciebie patrzą"
tagi = "efekt reflektora, spotlight effect, wszyscy na mnie patrzą, wstyd, nieśmiałość, Thomas Gilovich, psychologia społeczna, stres przed wystąpieniem, złudzenie przejrzystości, pewność siebie, lęk społeczny, psychologia, samorozwój, mózg"
open(f"{OUT}/opis.txt", "w", encoding="utf-8").write(f"TYTUŁ:\n{tytul}\n\nOPIS:\n{opis}\nTAGI:\n{tagi}\n")
print(chapters); print(len(subs), "napisów")
