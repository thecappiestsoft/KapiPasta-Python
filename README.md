# KapiPasta - Python 🐍

Aplikacja do nauki Pythona z grywalizacją i kapibarą Kapi. Wygląda jak IDE (w stylu PyCharm), ma 12 rozdziałów, 39 lekcji i 936 zadań (PL + EN), po 24 w każdej lekcji. Ostatnie trzy działy (programowanie obiektowe, testy i debugowanie, struktury danych i algorytmy) przygotowują do egzaminu zawodowego **INF.04**. Kod uczniów uruchamia się naprawdę, w przeglądarce, przez [Pyodide](https://pyodide.org).

To statyczna strona: bez serwera, bez bazy i bez kroku budowania w przeglądarce. Wystarczy GitHub Pages.

© 2026 CappySoft.pl

---

## Struktura projektu

```
index.html                  ← strona startowa (GitHub Pages serwuje ją z katalogu głównego)
.nojekyll                   ← wyłącza Jekylla na GitHub Pages
css/
  styles.css                ← cały wygląd: motywy (zmienne CSS), układ IDE, sceny
js/
  data/course.js            ← WYGENEROWANE przez tools/build.py (lekcje PL+EN + runner) – nie edytuj ręcznie
  i18n.js                   ← teksty interfejsu PL/EN, nazwy poziomów, odznaki
  scenes.js                 ← rysunek kapibary (SVG) i animowane sceny do przykładów
  app.js                    ← stan, XP/poziomy/odznaki, Pyodide, widoki, zadania, eksport postępu
  seal.js                   ← sprawdzanie „zapieczętowanych” odpowiedzi (skróty FNV, zaciemnione wyjaśnienia)
  teacher.js                ← panel nauczyciela (PIN, import plików, weryfikacja, efekty kształcenia, CSV)
python/
  runner.py                 ← „piaskownica”: uruchamia kod ucznia, łapie input/print/błędy
content/
  pl/part1_….py             ← PEŁNA treść kursu po polsku (rozdziały 1–3)
  pl/part2_….py             ← rozdziały 4–6
  pl/part3_….py             ← rozdziały 7–9
  pl/part4_dodatkowe.py     ← zadania dopisywane na końcu lekcji (słownik EXTRA)
  en/part*.py               ← tłumaczenie EN (nadpisuje pola wersji PL)
  both/part5_poziom2i3.py   ← zadania DWUJĘZYCZNE poziomu 2 i 3: pola jako krotki ('polski', 'English')
  both/part6_…, part7_…     ← dwujęzyczne zadania dodatkowe (do 8/8/8 w działach 1–9)
  both/part8a_oop.py        ← CAŁE dwujęzyczne działy INF.04 (CH2): programowanie obiektowe,
  both/part8b_testy.py        testy i debugowanie,
  both/part8c_struktury.py    struktury danych i algorytmy
docs/KONTEKST.md            ← opis architektury i decyzji projektowych (dla developerów i asystentów AI)
tools/
  build.py                  ← sprawdza CAŁĄ treść (uruchamia każdy przykład i rozwiązanie) i generuje js/data/course.js
  bundle.py                 ← skleja wszystko w jeden plik dist/kapipasta.html (opcjonalnie)
  devserver.py              ← serwer deweloperski: uruchamia kod lokalnym python3 zamiast Pyodide
.github/workflows/verify.yml ← CI: przy każdym pushu sprawdza treść kursu
```

## Uruchomienie lokalne

```bash
python3 -m http.server 8000
# otwórz http://localhost:8000
```

Strona działa też po zwykłym otwarciu `index.html`, ale Pyodide (uruchamianie kodu) wymaga serwera http(s).

**Tryb deweloperski bez Pyodide** (szybki start, działa offline):

```bash
python3 tools/devserver.py        # http://localhost:8000/?kd=local
```

Z parametrem `?kd=local` kod ucznia trafia do `POST /run` i wykonuje go lokalny `python3` przez ten sam `python/runner.py`. Serwer słucha tylko na 127.0.0.1 – to narzędzie dla developera, nie do publikacji.

## Publikacja na GitHub Pages

1. Utwórz repozytorium i wrzuć do niego zawartość tego folderu (`index.html` musi być w katalogu głównym).
2. **Settings → Pages → Build and deployment → Source: „Deploy from a branch”**, gałąź `main`, folder `/ (root)`.
3. Po chwili aplikacja będzie pod adresem `https://<login>.github.io/<repo>/`.

## Edycja treści (lekcje i zadania)

Treść jest w plikach Pythona w `content/`. Po każdej zmianie uruchom:

```bash
python3 tools/build.py          # sprawdza + generuje js/data/course.js
python3 tools/build.py --check  # tylko sprawdza (tego używa CI)
python3 tools/build.py --only=oop   # sprawdza tylko jeden rozdział (numer albo id), nic nie zapisuje
```

`build.py` **uruchamia** każdy przykład i każde zadanie. Sprawdza, czy:
- poprawna odpowiedź quizu to faktycznie wynik programu (i czy inna opcja nie jest przypadkiem też poprawna),
- kod z uzupełnionymi lukami działa i daje oczekiwany wynik,
- błąd w zadaniu „znajdź błąd” występuje w zaznaczonej linii,
- rozwiązanie wzorcowe przechodzi wszystkie testy, a kod startowy ich NIE przechodzi.

Wyniki przykładów i komunikaty błędów są dopisywane automatycznie, więc nie trzeba ich wpisywać ręcznie.

**Odpowiedzi są „zapieczętowane”.** Do `js/data/course.js` nie trafia poprawna odpowiedź quizu, treść luk ani numer błędnej linii – tylko ich skróty (FNV-1a z solą `SEAL`), a wyjaśnienia, rozwiązania i poprawki są zaciemnione (XOR + base64). Aplikacja porównuje skrót odpowiedzi ucznia. To utrudnia podglądanie odpowiedzi w źródle strony, ale nie jest kryptograficznym zabezpieczeniem. `SEAL` w `tools/build.py` i `js/seal.js` musi być identyczny.

**Zasada INF.04:** nie piszemy quizów „jaki błąd zgłosi kod?” (zapamiętywanie nazw wyjątków). Zamiast nich są zadania „znajdź błąd”. `build.py` zgłasza problem przy `err=True`.

### Rozdział

Rozdziały PL piszesz w `content/pl` (`CH.append(...)`) z tłumaczeniem w `content/en`. Nowe rozdziały wygodniej pisać od razu dwujęzycznie w `content/both` jako `CH2 = [dict(...)]` – każde pole tekstowe może być krotką `('polski', 'English')`, a pomocnicze funkcje `Q`, `QN`, `F`, `B`, `C` (w `part5_poziom2i3.py`) skracają zapis zadań.

```python
CH.append(dict(
  id='petle',                                   # stałe ID (używane w postępie uczniów!)
  icon=dict(rpg='🌀', space='🌌', neutral='🔁'), # ikona w każdym motywie
  name=dict(rpg='Wir Powtórzeń', space='Mgławica Pętli', neutral='Pętle'),
  topic='for, range, while, break, continue',
  lessons=[ ... ]))
```

### Lekcja

```python
dict(id='for', title='for i range()',
     theory="""<p>HTML z teorią…</p>""",
     more="""<p>Dodatkowe treści – rozwinięte od etapu „Praktyk”</p>""",
     ex=[ dict(code='''for i in range(3):\n    print(i)''',
               inp='',            # opcjonalne dane do input()
               lvl=2,             # opcjonalnie: przykład tylko od etapu 2
               scene=dict(s='loop', items=['🍊','🍊','🍊'], cap='Podpis sceny')) ],
     tasks=[ ... ])
```

### Zadania

Każde zadanie ma `t` (typ), `l` (poziom 1–3: Odkrywca / Praktyk / Mistrz) i `q` (treść, HTML). Uczeń widzi zadania o poziomie ≤ wybranego etapu.

**Reguła (pilnowana przez `build.py`):** każda lekcja ma dokładnie **24 zadania = 8 × poziom 1 + 8 × poziom 2 + 8 × poziom 3** (`LEVELS` w `tools/build.py`). Dzięki temu Odkrywca ma 8 zadań w lekcji, Praktyk 16, a Mistrz 24.

Zadania w `content/both/` piszesz raz, w dwóch językach naraz, np. `q=('Co wypisze program?', 'What will the program print?')`. Kod bez polskich słów może być zwykłym tekstem. Testy z `o='@'` mają oczekiwany wynik liczony automatycznie z rozwiązania wzorcowego.

| typ | pola | opis |
|---|---|---|
| `quiz` | `code?`, `opts`, `a` (indeks poprawnej), `out=True` (opcje to wynik programu), `inp?`, `why` | kolejność opcji jest losowana podczas budowania |
| `fill` | `code` z `___` jako lukami, `ans=[[warianty luki 1], …]`, `expect?`, `run=False?`, `why` | porównanie ignoruje spacje i rodzaj cudzysłowu |
| `bug` | `code`, `line` (0-indeksowana), `fix`, `why`, `noerr=True` (błąd logiczny), `cause=True` (Python zgłasza błąd w innej linii niż przyczyna), `loop=True` (nieskończona pętla – nie jest uruchamiany) | komunikat błędu Pythona generuje się sam; `build.py` sprawdza, że `fix` usuwa błąd |
| `code` | `start`, `tests=[dict(i='wejście', o='oczekiwane wyjście')]`, `check?` (asserty po kodzie), `setup?` (np. tworzy plik), `sol`, `hint` | w `check` dostępne są `__src` (kod ucznia) i `__out` (jego wyjście) |

⚠️ **Nie zmieniaj kolejności zadań w opublikowanej lekcji.** ID zadania to `idLekcji-indeks`, więc postęp uczniów jest przypisany do pozycji. Nowe zadania najlepiej dopisywać na końcu lekcji.

### Sceny z kapibarą (`scene=dict(s=…)`)

`say` (tabliczka z wynikiem) · `boxes` (zmienne jako pudełka) · `cards` (wyrażenie → wynik) · `share` (dzielenie // i %) · `fork` (if/else) · `ladder` (if/elif) · `row` (indeksy, wycinki) · `loop` (animacja pętli, opcjonalnie `acc`/`accv`) · `grid` (pętle zagnieżdżone) · `venn` (zbiory) · `dict` (szuflady słownika) · `machine` (funkcja) · `scope` (zasięg) · `dice` (random) · `file` (plik) · `err` (try/except) · `search` (wyszukiwanie) · `sort` (bąbelkowe) · `stack` (rekurencja, scalanie).

Każda scena przyjmuje `cap` (podpis). Pozostałe pola zależą od typu; najlepiej skopiować istniejący przykład. Nowy typ sceny dodajesz jako kolejny `case` w `renderScene()` w `js/scenes.js`.

### Tłumaczenie (EN)

`content/en/*.py` zawiera `CHAPTERS` i `LESSONS` w tej samej kolejności co wersja PL. Wpisujesz tylko pola, które się zmieniają (np. `q`, `why`, `code`, `opts`). Reszta (`a`, `line`, `l`…) jest brana z wersji polskiej. Liczba przykładów i zadań musi się zgadzać, inaczej `build.py` zgłosi błąd.

Kolejny język: dodaj `content/<kod>/`, rozszerz `tools/build.py` (słownik `CHS`) i dopisz teksty w `js/i18n.js` (`UI.<kod>`, `WORDS`, `BADGES`).

## Interfejs, motywy, grywalizacja

- **Teksty UI** → `js/i18n.js` (`UI.pl`, `UI.en`). W kodzie używaj `tr('klucz')`.
- **Motywy** → `css/styles.css`, sekcja „themes”: klasy `.rpg/.space/.neutral` × `.light/.dark` definiują zmienne CSS (kolory IDE i kolorowania składni).
- **Nazwy poziomów i rozdziałów w motywach** → `WORDS` w `js/i18n.js`.
- **Odznaki** → `BADGES` w `js/i18n.js` (warunek `f` dostaje statystyki ucznia).
- **XP** → `BASE` i `award()` w `js/app.js`. Progi poziomów → `LVT()`.
- **Cel dnia** (50 XP) → `addXP()` w `js/app.js`.

## Skala ocen 1–6

Liczona w `gradeOf()` w `js/app.js` dla lekcji, rozdziału i całego kursu, zawsze z zadań etapu ucznia.

Skala jest taka sama jak w KapiPasta-Django: ocena wynika wyłącznie z procentu punktów, a 6 to próg 100%.

**Ustawienia** (Panel nauczyciela → ⚙️ Oceny i odblokowanie działów):

| ustawienie | domyślnie | do wyboru |
|---|---|---|
| progi % dla ocen 2 / 3 / 4 / 5 / 6 | 30 / 50 / 75 / 90 / 100 | dowolne rosnące 1–100 |
| zadanie rozwiązane po podejrzeniu rozwiązania | ½ pkt | 0 / ½ / 1 pkt |

Gwiazdki: ★★★ = ocena 6, ★★½ = 5, ★★ = 4, ★½ = 3, ★ = 2, ½★ = rozpoczęte. Osobny znak – **kapibara w biretce** – oznacza, że wszystkie zadania zostały rozwiązane za pierwszym razem, bez podglądu rozwiązania.

**Progi domyślne w punktach (½ pkt za zadanie po podglądzie):**

| ocena | próg | Odkrywca (8) | Praktyk (16) | Mistrz (24) |
|---|---|---|---|---|
| 6 | 100% | 8 | 16 | 24 |
| 5 | ≥ 90% | 7,5 | 14,5 | 22 |
| 4 | ≥ 75% | 6 | 12 | 18 |
| 3 | ≥ 50% | 4 | 8 | 12 |
| 2 | ≥ 30% | 2,5 | 5 | 7,5 |
| 1 | < 30% | mniej | mniej | mniej |

### Kod klasy i odblokowanie działów

W tym samym oknie nauczyciel zaznacza **odblokowane działy** i opcjonalnie dołącza własne progi. Powstaje **kod klasy** `KAPI-<maska działów>[-G<progi>R<podgląd>]-<suma kontrolna>` i **link** `…/#unlock-kapi-…`. Uczeń wkleja kod w Ustawienia → Mój postęp albo po prostu otwiera link. Nowy kod zastępuje poprzedni (można więc też zablokować działy z powrotem). Uczeń nie ma przycisku „odblokuj wszystko”. Bez kodu kolejny dział odblokowuje się po zrobieniu 50% poprzedniego.

## Czas i wychodzenie z aplikacji

- Czas jest liczony osobno dla każdego zadania: od pokazania do poprawnej odpowiedzi, bez czasu spędzonego poza aplikacją. Jeden ciągły odcinek liczy się maksymalnie przez 15 min.
- Wyjście z okna lub przełączenie karty (`blur` / `visibilitychange`) trwające ≥ 2 s jest liczone. Zapisywane są łączna liczba i czas, a także liczba i czas w każdej lekcji. Uczeń widzi komunikat, że nauczyciel to zobaczy.
- Dane trafiają do pliku postępu (`time`, `away`, `awayL`). Panel nauczyciela pokazuje je w tabeli, w szczegółach ucznia i w eksporcie CSV.

## Uruchamianie Pythona

`js/app.js` → obiekt `Py`: ładuje Pyodide z CDN w Web Workerze (z limitem czasu). Jeśli worker nie zadziała, ładuje go w głównym wątku. Kod ucznia wykonuje `python/runner.py`: podstawia `input()` danymi z pola „Dane wejściowe”, przechwytuje `print`, ogranicza liczbę wykonanych linii (ochrona przed nieskończonymi pętlami) i zwraca numer linii błędu. Ten sam runner wykorzystuje `tools/build.py`, więc testy lokalne i w przeglądarce działają identycznie.

## Postęp ucznia i panel nauczyciela

- Postęp zapisuje się w `localStorage` przeglądarki (klucz `pykapi-v1`, panel nauczyciela `pykapi-teacher-v1`).
- **Mój postęp** eksportuje zakodowany plik `.txt` (format `PYKAPI1.<z|p>.<suma>.<dane>`): JSON → deflate → XOR → base64url + suma kontrolna FNV. Chroni to przed przypadkową lub ręczną edycją, ale nie jest kryptograficznym zabezpieczeniem.
- Plik postępu (wersja 2) zawiera też kod, którym uczeń zaliczył każde zadanie z kodem (`proof`), czasy wyjść z aplikacji w lekcjach (`awayT`), wybrany wygląd IDE i motyw.
- **Panel nauczyciela**: import wielu plików lub kodów, tabela klasy z oceną, czasem (⏱), wyjściami z aplikacji (👀) i **weryfikacją** (🛡️), mapa postępu w rozdziałach, **efekty kształcenia INF.04** (O1–O8), najtrudniejsze zadania, szczegóły ucznia, eksport CSV.
- **Weryfikacja** ponownie uruchamia zapisany kod ucznia na testach zadania (w przeglądarce nauczyciela). Zadanie oznaczone jako zaliczone bez działającego kodu jest podejrzane.
- **PIN nauczyciela**: min. 6 cyfr, zapisany jako PBKDF2-SHA256 (250 000 iteracji, losowa sól). Po 5 błędnych próbach panel blokuje się na chwilę.
- ⚠️ Nie zmieniaj `SALT` ani formatu `payload()` w `js/app.js`, bo stare pliki uczniów przestaną się wczytywać. Nowe pola dodawaj tak, żeby stare pliki nadal działały.

## Licencja

MIT – zob. plik [LICENSE](LICENSE). © 2026 CappySoft.pl
