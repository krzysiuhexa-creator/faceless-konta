# Procedura dzienna – konta faceless

Codziennie rano przygotuj i **zaplanuj** posty w Metricool dla czterech kont Krzyśka. 21.11.2026 Krzysiu zdecydował: pełny automat, posty publikują się same, bez jego zatwierdzania. Wyjątek: posty oznaczone `review: true` (patrz krok 5a) idą jako szkic do ręcznego zatwierdzenia. Pisz do niego po polsku.

| Konto | Metricool blogId | Język |
|---|---|---|
| @marketminute.pl (Market Minute pl) | 8253009 | PL |
| @marketminuteng (Market Minute eng) | 8253033 | EN |
| @niewiemalebangla (Nie wiem ale bangla (chyba)) | 8252917 | PL |
| @ukryta.lekcja (Ukryta Lekcja) | 8254291 | PL |

**Nigdy** nie twórz postów w marce `krzysiuhexa` (blogId 8229647). Posty tworzysz jako zaplanowane z automatyczną publikacją (`draft: false`, `autoPublish: true`, tak robi build.py). Jako szkic (`draft: true`) tylko posty z `review: true`. Skoro nikt nie zatwierdza, jakość pilnujesz sam (krok 5a).

> **Decyzja Krzyśka z 6.12.2026 (obowiązuje, zastępuje stare zasady Bangli i Ukrytej Lekcji):** na @niewiemalebangla i @ukryta.lekcja **żadnych zdjęć z Canvy ani starych szablonów** (`bangla_carousel`, `bangla_photo`, `ukryta_carousel` – archiwum). Zostają rolki z automatu YouTube (`yt/PROCEDURA-YT.md`, gałąź `wideo`) plus **3–4 karuzele tygodniowo na konto w stylu odcinków YT**: `bangla_yt` i `ukryta_yt` (format niżej). Krok 3a (Canva) pomijasz zawsze.
>
> | Dzień | Konto | Typ |
> |---|---|---|
> | pn, śr, pt, nd – 18:00 | Bangla | `bangla_yt`, 4–6 slajdów + automatyczny slajd „obserwuj” |
> | wt, czw, sob – 19:00 | Ukryta Lekcja | `ukryta_yt`, 5–8 slajdów + automatyczny slajd „obserwuj” |
>
> W pozostałe dni na tych kontach nic nie robisz. Treść: **najwyżej 1 karuzela tygodniowo na konto to skrót odcinka YT**, jeśli kanał w ostatnich 7 dniach opublikował odcinek (sprawdź `yt/stan.json` na gałęzi `wideo` albo `getScheduledPosts` z `youtube` i statusem `PUBLISHED`). Skrót: hak, 2–4 najciekawsze fakty z odcinka, ostatni slajd „Cały odcinek: kanał „<nazwa>” na YouTube” (bez linku). Fakty bierzesz ze scenariusza odcinka i jego źródeł. Pozostałe karuzele to **nowe tematy**: Bangla – dziwne historie i ciekawostki (aktualne z 24–48 h albo ponadczasowe, zasady treści Bangli niżej); Ukryta – jedno zjawisko psychologiczne według `yt/ukryta-lekcja/SCHEMAT.md` (hak → „to nie słaba wola, to…” → mechanizm → dowód z badania → ukryta lekcja) albo przypowieść. Tematy nie powtarzają się z ostatnich 30 dni (sprawdź `posts/*/spec.json`) ani z bieżącego odcinka. Kroki 1a i 1b sprawdzasz codziennie dla wszystkich czterech marek. Muzyka w podsumowaniu także dla tych karuzel.

## Plan dnia (D = dzisiejsza data w Europe/Warsaw)

| Godzina | Konto | Typ |
|---|---|---|
Każde konto: rano, w południe, po południu i wieczorem.

| Godzina | Konto | Typ |
|---|---|---|
| 08:00 | Ukryta Lekcja | `ukryta_carousel` z 1 slajdem (`genre: karta`): karta „lekcja dnia” (zdjęcie + 1–3 zdania) |
| 08:30 | Market Minute PL + EN | `mm_carousel`: najważniejszy temat dnia z krypto lub biznesu, 4–5 slajdów |
| 09:30 | Bangla | `bangla_carousel`: news dnia ze świata albo z Polski |
| 12:00 | Market Minute PL + EN | `mm_carousel`: drugi temat (np. spółka, AI, gospodarka, Polska), 3–4 slajdy |
| 12:30 | Ukryta Lekcja | `ukryta_carousel` `genre: historia`: prawdziwa historia/badanie, 8–10 slajdów (Instagram przez API przyjmuje najwyżej 10) |
| 13:00 | Bangla | `bangla_carousel`: ciekawostka „nie wiedziałeś, że…” |
| 15:30 | Market Minute PL + EN | `mm_numbers`: karta liczbowa (np. Bitcoin, Ethereum, kurs złotego, indeks giełdowy) |
| 16:30 | Ukryta Lekcja | `ukryta_carousel` z 1 slajdem (`genre: karta`): druga karta „lekcja dnia” |
| 17:00 | Bangla | `bangla_carousel`: viral / temat z internetu (bez zdjęć ludzi) |
| 19:30 | Market Minute PL + EN | `mm_carousel`: trzeci temat dnia, 3–4 slajdy |
| 20:30 | Bangla | `bangla_carousel`: dziwna albo śmieszna historia ze świata |
| 21:00 | Ukryta Lekcja | `ukryta_carousel` `genre: przypowiesc`: przypowieść, 8–10 slajdów |
| pn, śr, pt | Bangla (półautomat) | `bangla_photo`: najgorętszy temat polskiego internetu jako nakładka do zdjęcia, które Krzysiu dodaje sam |

Jeśli nie znajdziesz dość sprawdzonych tematów, zrób **mniej postów**. Nigdy nie wypełniaj planu na siłę.

## Kroki

1. **Repozytorium:** dodaj `krzysiuhexa-creator/faceless-konta` (add_repo, access push), sklonuj (`git clone --depth 1`), wejdź do katalogu, uruchom `bash tools/setup.sh`. Jeśli `posts/D/metricool.json` już istnieje, przerwij (dzień zrobiony) i napisz o tym krótko.
1a. **Połączenia w Metricool:** wywołaj `getBrandSettings`. Marki 8253009, 8253033, 8252917 i 8254291 muszą mieć `networksData.instagramData`. Jeśli którejś brakuje, i tak zaplanuj jej posty (zapiszą się), ale **pierwsza linijka podsumowania** to: „⚠️ Rozłączone w Metricool: <marki>. Posty tych kont NIE wyjdą, dopóki ich nie podłączysz (marka → Connections → Instagram → Connect, w przeglądarce aktywne właściwe konto Instagram). Pierwszy post: <godzina>”.
1b. **Czy wczorajsze posty naprawdę wyszły:** dla każdej z marek 8253009, 8253033, 8252917 i 8254291 wywołaj `getScheduledPosts` (od D−1 00:00 do D 00:00, strefa Europe/Warsaw) i sprawdź `providers[].status` każdego posta na Instagramie. Każdy status inny niż `PUBLISHED` (np. `ERROR`, także „published with some warnings”, albo post, który po swojej godzinie wciąż jest `PENDING`) wpisz na **samej górze podsumowania** (nad ostrzeżeniem z kroku 1a, jeśli oba wystąpią): „⚠️ Wczoraj nie wyszło poprawnie: <konto, godzina, temat> – <detailedStatus w kilku słowach>”. Jeśli powód to ograniczenie konta przez Instagram („Instagram restricted activity on the account”), dopisz: „Instagram ogranicza konto <nazwa>. Sprawdź w aplikacji: Ustawienia → Status konta”. Nie zmieniaj ani nie usuwaj tych postów. Dzisiejsze posty i tak planujesz normalnie, chyba że Krzysiu każe inaczej.
2. **Research (WebSearch):** newsy z ostatnich 24–48 h. Każdy fakt i każda liczba muszą być w **co najmniej 2 niezależnych źródłach**. Ceny podawaj z datą i godziną. Zanotuj źródła.
3. **Spec:** zapisz `posts/D/spec.json` według formatu niżej.
3a. **Zdjęcia do Ukrytej Lekcji (Canva):** wymyśl kadry na cały dzień (3–4 na każdą karuzelę i 1 na każdą kartę, razem najwyżej 10) i dla każdego wywołaj `generate-image` (Canva) z `aspectRatio: "PORTRAIT_3_4"`. Prompt po angielsku, zawsze w tym schemacie: „Black and white cinematic photo, <scena>, film grain, no text”. Ludzie tylko od tyłu, w cieniu, z daleka albo same dłonie; nigdy twarz znanej osoby, nawet gdy historia jest o prawdziwym człowieku (wtedy pokaż miejsce, przedmiot, sylwetkę). Bez logo, marek, napisów. Każde zadanie sprawdzaj `get-generate-image-job` co kilka sekund, aż będzie `SUCCESS`; zanotuj `media id`. Potem **jedno** `create-design` na cały dzień (zużywa 1 użycie Premium AI w Canvie, więc nie rób kilku) z `references` = wszystkie media id i briefem: „A N-page portrait design (1080x1440, 3:4). Page 1 contains ONLY referenced photo 1, page 2 ONLY photo 2 … Each photo full-bleed, edge to edge. No text, no shapes, no logos.” Sprawdzaj `get-create-design-async-job` aż `completed`, potem `export-design` (`{"type":"jpg","quality":92,"width":1080}`) i pobierz każdy link `curl -sS -o posts/D/ukryta/img/<nazwa>.jpg "<url>"` (kolejność stron = kolejność zdjęć). Sprawdź, że pliki mają 1080×1440, i obejrzyj je (Read). Jeśli Canva nie działa albo zdjęcie wyszło źle (napisy, dziwne dłonie, rozpoznawalna twarz), wygeneruj je jeszcze raz najwyżej raz; jeśli dalej nie działa, pomiń dziś Ukrytą Lekcję i napisz o tym w podsumowaniu. Jeśli Canva odpowie, że skończył się limit (np. „exceeded your credit quota”), nie ponawiaj: od razu pomiń Ukrytą Lekcję i napisz w podsumowaniu „Canva: skończył się limit AI”.
4. **Budowa:** `cd tools && python3 build.py ../posts/D/spec.json`. Jeśli są ostrzeżenia (`warnings`), skróć teksty i zbuduj ponownie, aż lista będzie pusta.
5. **Kontrola:** obejrzyj `posts/D/podglad.png` i co najmniej jeden pełny slajd z każdego posta (narzędzie Read). Z Ukrytej Lekcji obejrzyj wszystkie slajdy (np. sklej je w jedną planszę PIL-em) i sprawdź, czy kolejne slajdy z tym samym zdjęciem mają różne kadry (`pos`/`zoom`). Sprawdź: brak nachodzących tekstów, emoji się wyświetlają, polskie znaki są poprawne, fakty zgadzają się ze źródłami.
5a. **Druga kontrola (jak redaktor, który nie pisał tych postów):** nikt już tego nie zatwierdza, więc przejdź każdy post jeszcze raz od zera: każda liczba, nazwa, data i nazwisko na slajdach i w opisie zgadza się z zanotowanymi źródłami; opis mówi to samo co slajdy; polski bez literówek; zdjęcia z Canvy bez napisów, zniekształceń i rozpoznawalnych twarzy. Popraw, co trzeba, i zbuduj ponownie. Ustaw w spec `"review": true` (szkic do ręcznego zatwierdzenia zamiast automatu), gdy post dotyczy: śmierci, katastrofy, przemocy lub tragedii; polityki; zdrowia i medycyny (choroby, leczenie, leki, diety, porady zdrowotne); zarzutów wobec konkretnej osoby lub firmy (śledztwa, oskarżenia, pozwy); albo gdy źródła się różnią lub masz choć cień wątpliwości. Lepiej jeden szkic za dużo niż błąd na profilu.
   - Wyjątek (decyzja Krzyśka z 22.11.2026): historie z Ukrytej Lekcji o badaniach psychologicznych (np. szczęście, relacje, nawyki, motywacja) idą automatem, nawet jeśli pada w nich zdanie o zdrowiu, o ile jest to sprawdzony wynik badania (2 źródła), opisany jako związek, a nie dowód przyczyny, i bez porad medycznych.
6. **Wysyłka grafik:** `git add posts/D && git commit -m "Posty D" && git -c push.negotiate=true push`. Sprawdź `curl -sI` na jeden link raw z każdego posta (ma być 200 i `content-type: image/jpeg`). Grafiki postów muszą być JPEG (`.jpg`): Instagram przez API nie przyjmuje PNG, post kończy się błędem „Unknown”. build.py robi to sam; nie podmieniaj na PNG.
7. **Metricool:** dla każdego wpisu w `posts/D/metricool.json` wywołaj `createScheduledPost` z dokładnie tymi polami `blogId`, `date`, `info` (build.py ustawia `draft: false`, a przy `review: true` `draft: true`). W odpowiedzi sprawdź, że `draft` się zgadza. Jeśli jakiś się nie uda, zanotuj błąd i idź dalej. Godzina posta nie może być w przeszłości: jeśli przebieg się spóźnił, przesuń taki post na najbliższą pełną godzinę i zbuduj ponownie.
8. **Wiadomość do Krzyśka** (ostatnia odpowiedź, krótko; jeśli krok 1b znalazł błędy, zacznij od nich i wyślij też powiadomienie push):
   - lista zaplanowanych postów: konto, godzina, temat w 3–5 słowach;
   - osobno (jeśli są) szkice `review` do ręcznego zatwierdzenia, każdy z powodem w kilku słowach;
   - podgląd: `https://github.com/krzysiuhexa-creator/faceless-konta/blob/main/posts/D/podglad.png`;
   - w pn/śr/pt nakładka do zdjęcia: link raw do `zdjecie-<slug>-nakladka.png`, opis do wklejenia i co ma być na zdjęciu (`photo_hint`). Instrukcja: w Canvie zdjęcie na całą stronę 1080×1350, nakładka na wierzch, eksport PNG;
   - **muzyka:** do każdego posta propozycja pasującego utworu z biblioteki Instagrama (tytuł i wykonawca, 1–2 opcje, nastrój pasujący do tematu, np. synthwave do gier, spokojny lo-fi do rynków, spokojne pianino albo ambient do Ukrytej Lekcji). Metricool nie dodaje muzyki do karuzel, więc Krzysiu dodaje ją po publikacji w aplikacji Instagram: post → ⋯ → Edytuj → Dodaj muzykę. Nie podawaj tekstów piosenek;
   - ewentualne błędy;
   - na końcu: „Posty wyjdą same. Żeby coś zatrzymać: Metricool → Planer → post → Usuń. Szkice do zatwierdzenia: Planer → szkice → Zaplanuj”.

## Zasady treści

- **Wszystko własne.** Teksty piszesz sam, bez kopiowania zdań ze źródeł (cytat najwyżej kilka słów). Bez zdjęć, logo i grafik z internetu. Wizualnie tylko szablony, emoji i liczby.
- **Źródła** na grafice (`src`) i w opisie.
- **Market Minute:** zero porad inwestycyjnych, bez „kupuj/sprzedawaj”, bez pewnych prognoz. Prognozy tylko jako „analitycy szacują” ze źródłem. Stopka z zastrzeżeniem dodaje się sama. Tematy: krypto, giełda, duże firmy, gospodarka. Wersja EN to ta sama treść w naturalnym angielskim (daty w formacie „Nov 21, 2026”, liczby „$1.2B”).
- **Bangla:** luźny ton, krótkie zdania, emoji. „(chyba)” wolno tylko w żarcie, nigdy przy fakcie. Polityka wyłącznie informacyjnie, bez komentarza i bez żartów. Bez tragedii, śmierci, przemocy, ofiar przestępstw, chorób i dzieci jako tematów do śmiechu. Bez osób prywatnych z imienia i nazwiska. O znanych osobach tylko sprawdzone fakty, bez plotek i oskarżeń.
- **Ukryta Lekcja** (styl: czarno-białe zdjęcie na każdym slajdzie, 1–3 krótkie zdania, na końcu lekcja):
  - Codziennie 4 posty: dwie karuzele (12:30 `historia`, 21:00 `przypowiesc`) i dwie karty (8:00, 16:30, `genre: karta`, 1 slajd). Karta: zdjęcie i 1–3 zdania lekcji własnymi słowami (krótkie, do zapisania), w `<em>` najważniejsze słowa. Cytat znanej osoby tylko wtedy, gdy znajdziesz go w 2 wiarygodnych źródłach z autorem (np. w jego książce, wywiadzie); w internecie mnóstwo cytatów jest fałszywie przypisanych, więc w razie wątpliwości pisz własnymi słowami. Karty nie powtarzają lekcji z karuzel tego samego dnia.
  - `przypowiesc`: krótka przypowieść albo bajka z morałem, opowiedziana własnymi słowami. Nie udawaj, że to prawdziwe wydarzenie, i nie przypisuj jej konkretnemu narodowi czy mistrzowi, jeśli tego nie sprawdzisz w 2 źródłach. W pierwszej linijce opisu napisz „Przypowieść.”.
  - `historia`: prawdziwe badanie, wydarzenie albo życiorys. Każdy fakt, liczba, rok i nazwisko w co najmniej 2 niezależnych źródłach; źródła w opisie. Żadnego „naukowcy udowodnili”, jeśli badanie tylko coś sugeruje. Zwrot akcji musi być prawdziwy.
  - Budowa: slajd 1 to hak z niedomkniętą historią (max ~110 znaków, puenta w `<em>`). Potem po jednym kroku historii na slajd (1–2 zdania, max ~150 znaków). Jeśli jest mocna liczba, daj slajd z `big`/`big2`. Przedostatni slajd to zwrot albo wniosek, ostatni (`noimg`) to lekcja dla czytelnika i w `<em>` zachęta do udostępnienia („Wyślij to komuś, kto…”). Najwyżej jedno `<em>` na slajd.
  - Zdjęcia: 3–4 na karuzelę i 1 na kartę, razem najwyżej 10 na dzień (limit referencji w jednym `create-design`). Każde zdjęcie karuzeli na 2–4 slajdach, ale z innym kadrem (`pos`, `zoom` 1.3–2.2, `dark` 0.15–0.55, ciemniej na slajdach z większą ilością tekstu).
  - Opis w stylu Mental Aspect: 3–4 krótkie akapity wyjaśniające psychologię za historią, bez kopiowania, potem źródła (przy `historia`) i 4–5 hashtagów, zawsze `#ukrytalekcja`.
  - Ton spokojny, dojrzały. Bez obietnic typu „działa od pierwszego wieczoru”, bez porad medycznych i terapeutycznych. Omijaj samobójstwa, samookaleczenia, przemoc, zaburzenia odżywiania.
  - Na razie budujemy zasięgi: nie dawaj CTA „napisz słowo w komentarzu”, tylko udostępnienie lub zapis.
  - Oznaczenie AI (`isAiGenerated`) dodaje się samo.
- **Bangla, 4 posty dziennie:** jeśli nie ma 4 świeżych (24–48 h) tematów sprawdzonych w 2 źródłach, dopełnij ponadczasową ciekawostką (nauka, zwierzęta, historia, rekordy), też sprawdzoną w 2 źródłach. Nigdy nie podawaj starej wiadomości jako dzisiejszej; przy ciekawostce nie pisz „dziś”/„właśnie”.
- **Market Minute, 4 posty dziennie:** w weekend, gdy giełdy stoją, 12:00 może być tematem z krypto, AI albo polskiej gospodarki z ostatnich dni. Gdy nie ma czwartego sprawdzonego tematu, zrób 3 posty, nie wypełniacz.
- Pisz neutralnie płciowo, gdy to możliwe.
- Opis posta: 1. linijka to hak, potem 2–3 krótkie linijki, wezwanie („Przesuń 👉”, „Wyślij to komuś, kto…”, pytanie do komentarzy), źródła, 3–5 hashtagów. Market Minute kończy opis linijką „Informacja, nie porada inwestycyjna.” / „Information, not financial advice.”
- Kolor akcentu Bangla zmieniaj między postami: `#FFD21F`, `#FF4FA0`, `#3EE6C1`, `#7CFF4F`, `#FF8A3D`.

## Format `spec.json`

Teksty mogą mieć `<b>…</b>` (wyróżnienie) i `&nbsp;` (twarda spacja, np. `115,8&nbsp;mld&nbsp;$`). Bez innych znaczników.

```json
{
 "date": "2026-11-21",
 "posts": [
  {"type": "mm_carousel", "slug": "nvidia", "time": "09:00",
   "pl": {"tag": "BIZNES", "date": "21.11.2026", "src": "Źródła: NVIDIA, Reuters", "caption": "…",
     "slides": [
      {"kind": "cover", "kicker": "NVIDIA", "title": "Krótki nagłówek, max ~60 znaków", "big": "+103%", "big_label": "przychody rok do roku", "down": false},
      {"kind": "bullets", "title": "Co się stało", "items": ["3–4 punkty, każdy max ~70 znaków"]},
      {"kind": "bars", "title": "Przychody w kwartale", "a_label": "rok temu", "a_value": "57,0 mld $", "a": 57.0, "b_label": "teraz", "b_value": "115,8 mld $", "b": 115.8, "note": "1 zdanie"},
      {"kind": "bullets", "title": "Co dalej", "items": ["max 3 punkty"], "stat": "≈130 mld $", "stat_label": "krótki podpis"},
      {"kind": "why", "title": "Dlaczego to ważne", "text": "1–2 zdania, max ~170 znaków"}
     ]},
   "en": {"tag": "BUSINESS", "date": "Nov 21, 2026", "src": "Sources: …", "caption": "…", "slides": ["… to samo po angielsku …"]}},

  {"type": "mm_numbers", "slug": "btc", "time": "13:00",
   "pl": {"tag": "KRYPTO", "date": "21.11.2026", "kicker": "BITCOIN W LICZBACH", "value": "64&#8239;146&nbsp;$", "value_label": "stan na 21.11, 8:00",
          "chart": {"points": [92873, 81443, 64146], "labels": ["rok temu", "miesiąc temu", "dziś"]},
          "rows": [["vs wczoraj", "−1,3%", "dn"], ["vs miesiąc temu", "−21,2%", "dn"], ["Ethereum", "1 797 $", ""]],
          "src": "Źródło: …", "caption": "…"},
   "en": {"…": "…"}},

  {"type": "bangla_carousel", "slug": "glosny", "time": "20:00", "accent": "#FFD21F", "src": "Guinness World Records / AP", "caption": "…",
   "slides": [
    {"kind": "cover", "title": "Nagłówek, max ~55 znaków", "sub": "Podtytuł, max ~60 znaków", "emoji": "📢", "big": "122,4 dB",
     "tags": [["🪚", "piła łańcuchowa"], ["✈️", "start odrzutowca"], ["🚑", "syrena z bliska"]]},
    {"kind": "rows", "title": "Kto to?", "rows": [["🇦🇺", "max 4 wiersze, każdy max ~80 znaków, <b>wyróżnienie</b>"]]},
    {"kind": "bars", "title": "Porównanie", "sub": "…", "bars": [["121,7 dB", "1994<br>„quiet!”", false], ["122,4 dB", "2026<br>„now!”", true]], "note": "1–2 zdania"},
    {"kind": "rows", "title": "Bonus", "rows": [["🤫", "max 3 wiersze, gdy jest cta"]], "cta": "Wyślij to komuś, kto…", "cta_small": "Żart z (chyba)"}
   ]},

  {"type": "ukryta_carousel", "slug": "pianka", "time": "21:00", "genre": "historia", "name": "UKRYTA LEKCJA", "accent": "#F5C542",
   "music": ["Ludovico Einaudi – Experience"], "caption": "…",
   "slides": [
    {"img": "ukryta/img/pianka.jpg", "pos": "center 25%", "fs": 70, "text": ["Hak, 1–2 zdania.", "Pół wieku później <em>wszystko się odwróciło.</em>"]},
    {"img": "ukryta/img/pianka.jpg", "pos": "35% 88%", "zoom": 2.0, "dark": 0.1, "text": ["Jeden krok historii."]},
    {"img": "ukryta/img/egzamin.jpg", "dark": 0.5, "fs": 54, "big": "12", "label": "podpis", "big2": "3", "label2": "podpis", "text": ["Zdanie pod liczbami."]},
    {"noimg": true, "fs": 62, "text": ["Lekcja.", "<em>Wyślij to komuś, kto…</em>"]}
   ]},

  {"type": "bangla_photo", "slug": "gta6", "accent": "#FF4FA0", "title": "Nagłówek", "sub": "Podtytuł", "src": "Źródło", "caption": "…", "photo_hint": "co ma być na zdjęciu"}
 ]
}
```

- `mm_carousel`: od 2 do 5 slajdów, pierwszy zawsze `cover`, ostatni najlepiej `why`. `big` może być pusty; `down: true` maluje liczbę na czerwono. Przy złych wiadomościach (spadki) dodaj w `pl` i `en` pole `"mood": "down"`: wyróżnienia będą czerwone zamiast zielonych.
- `mm_numbers`: `rows[][2]` to klasa: `"dn"` (czerwony), `"upc"` (zielony) albo `""`. Wykres opcjonalny (2–5 punktów).
- `bangla_carousel`: od 1 do 4 slajdów, pierwszy zawsze `cover`. `big` (krótki, max ~10 znaków) i `tags` (0–3) są opcjonalne.
- Okładka Bangla: zamiast `emoji` możesz dać `"hero": "GTA 6"` (duży napis, 1–6 znaków, `hero_size` domyślnie 300). Wtedy nie dawaj `tags`. Hero jest lepszy, gdy temat ma krótką, rozpoznawalną nazwę (gra, firma, liczba). Hero to zwykły tekst naszą czcionką, nigdy logo ani stylizacja cudzej marki.
- `ukryta_carousel`: karuzela 8–10 slajdów, karta (`genre: karta`) dokładnie 1 slajd z `img` i `fs` 66–76 (twardy limit 10: przy automatycznej publikacji Instagram nie przyjmie więcej, build.py przerwie). Ścieżki `img` są względem `posts/D/`. `fs` domyślnie 64 (okładka 70, slajdy z liczbami lub dłuższym tekstem 54–58). Jeśli build zgłasza „za dużo tekstu”, skróć tekst albo zmniejsz `fs`. W tekście wolno `<em>…</em>` (żółte wyróżnienie) i `<mark>…</mark>` (żółte tło).
### Karuzele w stylu odcinków YT (od 6.12.2026)

Bez zdjęć: tylko tekst, emoji i rysunki z kodu (`tools/yt_style.py`). Przedostatni slajd (ostatni w spec) to wezwanie do udostępnienia/zapisu. **Ostatni slajd „obserwuj na Instagramie + całe odcinki na YouTube” build.py dokłada sam** (decyzja Krzyśka z 6.12.2026) – nie wpisuj go do spec i licz go do limitu 10 slajdów. W opisie posta przed hashtagami dopisz linijkę „Obserwuj @<konto> i zajrzyj na kanał „<nazwa>” na YouTube.” Pole `src` (źródła) obowiązkowe przy faktach.

```json
{"type": "bangla_yt", "slug": "czekoladowy-snieg", "time": "18:00", "src": "CBS News, Smithsonian", "caption": "…",
 "slides": [
  {"head": "Nagłówek, max ~45 znaków", "sub": "podtytuł (opcjonalnie)", "chip": "dziwne historie", "cards": [["🍫", "kakao"], ["💨", "silny wiatr"], ["🚗", "brązowe auta"]], "stamp": "serio"},
  {"head": "Co się stało?", "chip": "usterka", "list": [["⚙️", "max 4 wiersze, <b>wyróżnienie</b> na żółto"]]},
  {"head": "Liczba", "big": "157", "big_label": "krótki podpis", "note": "opcjonalna kartka pod liczbą"},
  {"head": "Reakcja firmy", "paper_kicker": "oświadczenie, w skrócie", "paper": "Tekst na kartce, <b>wyróżnienie</b>."},
  {"head": "Wyślij to komuś", "cta": "kto chciałby tam <b>mieszkać</b>", "cta_small": "żart z (chyba)"}
 ]},
{"type": "ukryta_yt", "slug": "zimna-woda", "time": "19:00", "src": "Kahneman i in., Psychological Science (1993)", "caption": "…",
 "slides": [
  {"title": "dlaczego <em>koniec</em> zmienia całe wspomnienie", "lines": ["max 4–5 krótkich linijek", "słowo-klucz w <em>em</em>"], "pose": "think"},
  {"kicker": "eksperyment, 1993", "title": "ręka w zimnej wodzie", "box": {"n": "14°C", "l": "przez 60 sekund"}, "lines": ["…"], "pose": "point"},
  {"title": "która próba gorsza?", "bars": {"a": ["krótsza", "60 s", 60], "b": ["dłuższa", "90 s", 90]}, "lines": ["…"], "pose": "shrug"},
  {"title": "<em>ukryta lekcja:</em>", "lines": ["…"], "pose": "wave"}
 ]}
```

- Bangla: na slajd jedno z: `cards` (1–3), `big`, `list` (≤4), `paper`, `cta`; `stamp` opcjonalnie (`stamp_pos: [x, y]`). Nagłówek z `head` (krótki, wersaliki robią się same).
- Ukryta: styl tablicy i kredy, małe litery jak w odcinkach, max ~8 słów na linijkę, jedno `<em>` na slajd. Pozy ludzika: `hips`, `point`, `wave`, `shrug`, `think`, `wow`, `none`; `bubble` to dymek przy ludziku. Oznaczenie AI dodaje się samo.
- build.py ostrzega, gdy tekst wychodzi poza planszę: wtedy skracasz.

- Każdy post może mieć `"review": true`: wtedy idzie do Metricool jako szkic do ręcznego zatwierdzenia zamiast automatycznej publikacji (kiedy, patrz krok 5a).
- Nazwy `slug`: małe litery, bez polskich znaków, unikalne w danym dniu.
