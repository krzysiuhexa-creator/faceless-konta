"""Napisy .srt, rozdziały i opis pod film."""
import json, re
from boards import build, A, S, F

OUT = "/home/claude/faceless/yt/odc7/paczka"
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
chap = [(0, "Ręka sama sięga do kieszeni"), (board["b05"].start, "To nie wina smartfonów"),
        (board["b07"].start, "Umysł jak szczeniak"), (board["b12"].start, "Eksperyment: 15 minut sam na sam z myślami"),
        (board["b18"].start, "Sposób 1: nie wierz prognozie"), (board["b21"].start, "Sposób 2: pozwól się ponudzić"),
        (board["b24"].start, "Sposób 3: wynieś piłkę z pokoju"), (board["b26"].start, "Ukryta lekcja")]
for (a, _), (b, _) in zip(chap, chap[1:]): assert b - a >= 10, (a, b)
chapters = "\n".join(f"{mmss(t)} {n}" for t, n in chap)
opis = f"""Winda, kolejka, dwie minuty czekania – i ręka sama sięga po telefon. Dlaczego tak trudno posiedzieć 10 minut bez ekranu? To nie słaba wola ani wina twojego pokolenia: umysł jest jak szczeniak, stworzony do zaczepiania świata. Zamknięty w pustym pokoju skomli, a telefon rzuca mu piłkę co trzy sekundy. W tym odcinku: eksperymenty Timothy'ego Wilsona (w tym ten z przyciskiem i impulsem elektrycznym), badanie Ayi Hatano o tym, że czekanie jest przyjemniejsze, niż myślimy, badania nad nudą i 3 sposoby, żeby cisza w głowie przestała być straszna.

{chapters}

Źródła:
• Wilson, Reinhard, Westgate, Gilbert, Ellerbeck, Hahn, Brown, Shaked (2014). Just think: The challenges of the disengaged mind. Science 345(6192), 75–77.
• University of Virginia (EurekAlert, 2014): „Doing something is better than doing nothing for most people, study shows” – omówienie.
• BPS Research Digest (2014) – omówienie badania z impulsami.
• Hatano, Ogulmus, Shigemasu, Murayama (2022). Thinking about thinking: People underestimate how enjoyable and engaging just waiting is. Journal of Experimental Psychology: General.
• American Psychological Association, komunikat prasowy z 28.07.2022 – omówienie.
• Mann, Cadman (2014). Does being bored make us more creative? Creativity Research Journal 26(2), 165–173.
• ScienceDaily / British Psychological Society (2013) – omówienie badań nad nudą.

Badania nad nudą i kreatywnością są niewielkie: traktuj je jak wskazówkę, a nie prawo natury. Zadania z odcinka (3 minuty bez telefonu, czynność bez słuchawek, telefon w innym pokoju) to praktyczne wnioski, a nie wyniki badań. Wykresy to rysunki poglądowe. Głos lektora wygenerowany z pomocą AI.

Jeśli ten odcinek coś ci dał, wyślij go komuś, kto sięga po telefon nawet w windzie.

#psychologia #nuda #telefon
"""
tytul = "dlaczego nie umiesz posiedzieć 10 minut bez telefonu"
tagi = "nuda, telefon, uzależnienie od telefonu, Timothy Wilson, eksperyment z prądem, samemu z myślami, cisza, skupienie, psychologia, samorozwój, mózg, kreatywność"
open(f"{OUT}/opis.txt", "w", encoding="utf-8").write(f"TYTUŁ:\n{tytul}\n\nOPIS:\n{opis}\nTAGI:\n{tagi}\n")
print(chapters); print(len(subs), "napisów")
