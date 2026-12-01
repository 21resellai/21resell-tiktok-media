# 21RESELL: instrukcja dla Claude (przeniesienie z poprzedniego czatu)

Ten plik to pełny kontekst współpracy z 21Resell. Wrzuć go do Projektu w Claude Team (wiedza projektu, „Project knowledge”) razem z obrazkami:
- `21resell_wyglad_filmow.jpg`: jak wyglądają filmy,
- `21resell_story_slajdy.jpg`: slajdy do wyróżnionych story,
- `21resell_ikony_zestaw.jpg`: okładki wyróżnionych story.

Claude, czytając to: trzymaj się tego stylu i tych zasad. Cały kod jest w publicznym repo GitHub **`21resellai/21resell-tiktok-media`** (gałąź `main`). Sklonuj je na starcie każdej pracy nad filmami.

---

## 1. Kim jest użytkownik i czym jest 21Resell

- **21Resell** (strona **21resell.pl**) sprzedaje e-booki z poradnikiem zakupów hurtowych oraz **osobiście zweryfikowaną bazę dostawców** ciuchów: vintage, markowe bluzy, kurtki, buty. Idea: kupujesz tanio u dostawcy i sprzedajesz drożej na Vinted, OLX czy Allegro.
- **Konta TikTok:**
  - **polskie:** ciemne motywacyjne filmy (bez CTA), czasem jasny motyw;
  - **angielskie „@21resell_mindset”:** rynek UK, ceny w £, Vinted;
  - konto z awatarem **„21Resell Scales”**.
- **Discord:** −5% rabatu po dołączeniu (link u góry strony 21resell.pl).
- **Jak pisać do użytkownika:** po polsku, na luzie i konkretnie. Najczęściej pisze z telefonu, więc:
  - **pliki wysyłaj pojedynczo, nigdy w ZIP-ie** (na telefonie nie rozpakuje);
  - mów krótko, co zrobiłeś.

## 2. Branding

- **Kolory:**
  - fiolet główny `#8B5CF6`;
  - jasny fiolet `#B49BFF` / `#C9B6FF` / `#A78BFA`;
  - ciemny fiolet `#7C3AED` / `#6D28D9`;
  - tło `#07060B` (prawie czarne);
  - biel;
  - akcent zysku mięta `#7CF2B0` (oszczędnie);
  - minus i przekreślenia `#FF6B8A`.
- **Font:** **Poppins Bold** WIELKIMI LITERAMI, z rozstrzeleniem liter (~0,13 em). Akcent szeryfowy (kursywa Lora) tylko w grafikach na story.
- **Efekt:** świecenie (glow) fioletu i bieli, słowa wjeżdżają z rozmycia.
- **Logo:** „21” (2 białe, 1 fioletowe) oraz napis 21Resell.
- **Czego nie pokazujemy w obrazie:** logo marek modowych (Nike, North Face itd.) ani prawdziwych osób. Kafelek Vinted (turkusowy „V”) jest OK.

## 3. Filmy: styl, który działa (NAJWAŻNIEJSZE)

Podgląd: `21resell_wyglad_filmow.jpg`.

**Format i technika**
- 9:16, 1080×1920, **60 fps**, rozmycie ruchu, długość ~22–30 s.
- **Ciągły ruch:** zero statycznych klatek. Lekki zoom w każdej scenie, szybkie przejścia z rozmyciem, „hit” z flashem i wstrząsem na mocnych słowach.

**Tło**
- Domyślnie **czarne** z szarą poświatą w środku.
- Na życzenie **białe, czyste** (`"bg": "light"`): ciemny granat zamiast czerni, nasycony fiolet, lawendowe przejście u góry i u dołu.
- Zimą może padać śnieg (`"theme": "winter"`, tylko na czarnym).

**Elementy**
- Pigułki: białe z czarnym tekstem, fioletowe z ceną.
- Białe ludziki i stickmany.
- Fioletowa bluza lecąca łukiem do kafelka Vinted z ceną.
- Telefon z powiadomieniami „Sprzedane!” albo przelewami.
- Kalendarz liczący dni, koło miesięcy, siatka 365 kropek.
- Duża liczba pod reflektorem z licznikiem.
- Schodki z ludzikiem wchodzącym na szczyt.
- Przekreślone wymówki, paragon, zegar, kanapa z oknem.

**Dramaturgia**
- Hak w pierwszej sekundzie, potem zwrot.
- Dalej jedna rzecz: kupujesz tanio i sprzedajesz drożej na Vinted.
- Następnie ×3 dziennie, upływ czasu i duża kwota.
- Na końcu puenta z 2–4 słów.
- **Bez CTA na końcu.** Bez „link w bio”, bez nazwy profilu, bez dat.

**Lektor**
- ElevenLabs, głos **„Maisie – Friendly Casual Neighbor”**, voice_id `QtY3JBOUKEB5xzrRfOKc`, model v3. Mówi też po polsku.
- **Pauzy skrócone do ~0,2 s, cisza na końcu wycięta.** Głos nie może być ucięty: każdy fragment ma zapas 40 ms i miękkie wejście i wyjście.

**Dźwięk**
- PL: **sama lektorka**, bez muzyki (`"music": false`).
- EN i automatyzacja: lektorka + oryginalny podkład z `make_bed.py`. Muzyka na 0,30 i ścisza się pod głosem (sidechain).

**Przekleństwa**
- Mile widziane w hakach: „kurwa”, „ja pierdolę”, „co ty odpierdalasz”.
- Lektorka mówi je w całości, na ekranie są maskowane: **K\*RWA, P\*ERDOLĘ**.
- Lubiane tematy: walenie konia, scrollowanie, wymówki, „od jutra / od nowego roku”, zima, święta, Black Friday, prezenty.

**Liczby**
- Realne: kupno 20–40 zł, sprzedaż 80–180 zł (UK: £2–10 → £15–60).
- Liczone dokładnie i spójnie w całym filmie.
- Przy dużych kwotach przypis „\* PRZYKŁAD: 90 ZŁ ZYSKU × 3 DZIENNIE × 30 DNI”.
- Bez obietnic typu „gwarantowany zarobek”. W EN tryb przypuszczający: „could”.

**Napisy na ekranie**
- Krótkie: 1–2 linie, 2–4 słowa.
- Długie same się zmniejszają, nigdy nie wychodzą poza ekran.

**Opisy pod filmem**
- 2–3 słowa z kropką + 🖤, np. „Odłóż to. Zacznij zarabiać. 🖤”.
- W EN dodatkowo 5 hashtagów: `#motivation #success #vinted #vintedseller #resell`.

## 4. Jak zrobić film (procedura)

1. **Sklonuj repo i sprawdź narzędzia:** `git clone https://github.com/21resellai/21resell-tiktok-media && cd 21resell-tiktok-media`. Potrzebne są Python, Playwright, Google Chrome w `/usr/bin/google-chrome`, ffmpeg i fonty Poppins.
2. **Napisz scenariusz JSON** jak w `examples/pl/K1.json` (czarne), `L1.json` (białe) czy `M2.json` (hak z milionem). Każda scena ma:
   - `say` (tekst lektora);
   - `title` (frazy z kolorem `w` / `p` / `r`);
   - `visual` (typ i parametry);
   - opcjonalnie `number`, `pill`, `fx: "hit"`, `final: true`.

   Typy wizualizacji są w `engine/scenes.js` → `VIS`: crowd, couch, spot, walk, item, flip, items, icons, parcels, feed, transfer, notif, calendar, week, cards, receipt, wheel, stairs, step, fork, clock, hourglass, dots, thermo, bars, season, head, glyph, split, pause, wardrobe.
3. **Sprawdź kadry przed renderem:** `python3 engine/make.py SKRYPT.json /tmp/X --silent --stills-only` i obejrzyj `/tmp/X/sheet.jpg`.
4. **Lektor:**
   - **Przez API** (jeśli `api.elevenlabs.io` jest dozwolone w sieci środowiska i jest Network secret `xi-api-key`): `make.py` sam generuje głos endpointem `with-timestamps`.
   - **Inaczej:** wygeneruj głos w ElevenLabs w przeglądarce użytkownika (ma tam konto) albo poproś użytkownika o wklejenie tekstu i wrzucenie pliku MP3/WAV.
5. **Render:**
   - `python3 engine/make.py SKRYPT.json /tmp/X --wav GŁOS.mp3`, wynik w `/tmp/X/final.mp4` + `qa.json`.
   - Sprawdź czasy scen, które wypisuje skrypt. Gdy dopasowanie się rozjedzie (zdarza się przy kilku zdaniach w jednej scenie), wpisz ręcznie okna `[start, koniec]` do pliku i użyj `--vo okna.json`. Przykłady: `examples/pl/*_vo.json`.
6. **QA:** klatka z każdej sceny (ffmpeg, kafelki), ffprobe: 1080×1920, jest audio, 15–60 s.
7. **Dostarczenie:**
   - wyślij MP4 w czacie;
   - **od razu zapisz go do folderu Google Drive „21Scales”**: na komputerze `G:\My Drive\21Scales` przez połączony folder w aplikacji Claude na komputerze; angielskie do podfolderu `EN`;
   - konektor Google Drive przepuszcza tylko ~3 MB na plik, więc filmów nim nie wgrywaj.

## 5. Automatyzacja konta EN (@21resell_mindset): plan

- Codziennie zaplanowane zadanie w chmurze ~10:45 (Europe/Warsaw):
  - research: sezon, pogoda, święta UK, trendy Vinted;
  - nowy temat, bez powtórki przez 14 dni;
  - scenariusz → render → QA.
- Publikacja przez **Metricool** (brand 8288777, TikTok): post o 15:00 Europe/Warsaw z `autoPublish true`, `draft false`, `isAigc true`.
  - **Nigdy story.** Maks. 1 post dziennie.
- Hosting: film trafia na chwilę na gałąź `media` repo (`media_upload.sh up/down`), Metricool kopiuje go do siebie, a gałąź się czyści. Filmy nie mogą zostać publicznie.
- Po sukcesie powiadomienie: „Dzisiejszy TikTok „<hasło>” (temat: …) wychodzi o 15:00. Jeśli Ci się nie podoba, usuń go w Metricool przed 15:00.” Przy błędzie nic nie publikuj, tylko powiadom.
- **Status: niewłączone.** Najpierw użytkownik musi zaakceptować testowy film o Black Friday (`examples/2026-11-27_black_friday.json`), a dostęp do API ElevenLabs musi działać.
- Stare zadanie „TikTok 21resell_mindset – awaryjny post 19:10” było do wyłączenia przy włączaniu nowego.

## 6. Grafiki

- **Okładki wyróżnionych story** (koło 1080×1080, treść w środku): podgląd `21resell_ikony_zestaw.jpg`.
  - Style: A fioletowy gradient + biała ikona, B czarny neon, C jasna lawenda + fiolet.
  - Ikony: zacznij tu, dostawcy, opinie, FAQ, wyniki, e-book, porady, sklep, ceny, ciuchy, społeczność, wiadomości, start, dostęp.
  - Warianty START / ZACZNIJ TU / POCZĄTEK.
  - Generatory: `extras/icons/gen10.py` (+ `shot8.py`).
- **Wyróżniona story „START”** (3 slajdy 1080×1920): podgląd `21resell_story_slajdy.jpg`. Generator: `extras/story/make2.py`.
  1. Na czym polega reselling: kupujesz tanio → sprzedajesz drożej → powtarzasz.
  2. Jedyne, czego potrzebujesz: dobrego dostawcy. I możesz zaczynać. To tyle.
  3. CTA: 21resell.pl + osobiście zweryfikowana baza dostawców + „−5% po dołączeniu do Discorda (link u góry strony 21resell.pl)”.

  Wersje: V1 karta na tle strony (tło ~3–20% widoczności), V2 czarny neon, V3 jasna. Treść zostaw na środku: górę i dół zasłania interfejs TikToka.
- **Awatary:** „21Resell Scales” i „21Resell Mindset” (ludzik z koszulką nad głową, nad nim „21”). Generatory: `extras/icons/gen6–8.py`.

## 7. Historia: co już powstało (żeby nie powtarzać tematów)

| Seria | Temat i hak | Tło / dźwięk |
|---|---|---|
| PL1–3 | „Każdy to skroluje”, „Niech się śmieją”, „Zacznij teraz” | czarne, lektor |
| GTA6 1–2 | GTA 6 „pojutrze/jutro”, misja (lektor mówi „gie te a sześć”) | czarne |
| Vinted 1–4 | hak z ikoną Vinted; 9:16 i 16:9; z muzyką i bez | czarne |
| R1–3 (mot) | wymówki / za rok / czas, bez CTA | czarne, lektor |
| E1–3 (EN) | Excuses / A year from now / Time (£5 → £50, ×3 dziennie) | czarne, lektor |
| W1–3 | „Co ty kurwa robisz”, sezon, „Ile jeszcze” (zima) | czarne, lektor |
| K1–3 | Black Friday „Oni wydają, ty zarabiasz”; „Nie od stycznia, od dziś”; „Zarób na prezenty” | czarne, lektor |
| L1–3 | „Zacznij od szafy”; „Zrób pierwszą”; „Nie potrzebujesz fortuny” (rundy reinwestycji) | **białe**, lektor |
| M1–3 | walenie konia: „Kurwa, znowu?”; „1 000 000 zł za walenie konia?”; „Kurwa, policz to” (120 h rocznie = 1 460 ogłoszeń) | czarne, lektor |

Pliki są w folderze Google Drive „21Scales”, a scenariusze w `examples/pl/`.

## 8. Zasady pracy

- Zanim zaczniesz renderować, pokaż scenariusz i kadry tylko wtedy, gdy temat jest nowy albo ryzykowny. Przy zwykłych prośbach „daj kolejne 3” po prostu rób, a dopiero wtedy pokaż efekt.
- Zawsze 3 filmy naraz, jeśli użytkownik nie powie inaczej.
- Nie zostawiaj filmów publicznie w sieci.
- Nie wpisuj haseł ani kart. Logowania i płatności robi użytkownik.
