# KapiPasta - Python – kontekst projektu

Krótki opis „dlaczego tak, a nie inaczej” dla developerów i asystentów AI, którzy będą rozwijać aplikację. Instrukcja edycji treści jest w [README.md](../README.md).

## Cel

Gamifikowana aplikacja do nauki Pythona dla uczniów szkół średnich, przygotowująca też do egzaminu zawodowego **INF.04** (projektowanie, programowanie i testowanie aplikacji). Siostrzany projekt: KapiPasta-Django (nauka Django). Część rozwiązań – skala ocen, kod klasy, panel nauczyciela, efekty kształcenia – jest celowo wspólna, żeby nauczyciel korzystał z obu aplikacji tak samo.

## Najważniejsze decyzje

| decyzja | powód |
|---|---|
| Statyczna strona (GitHub Pages), bez backendu | zero kosztów i administracji dla szkoły; postęp ucznia żyje w `localStorage` i w pliku eksportu |
| Python w przeglądarce przez Pyodide w Web Workerze | prawdziwy CPython, nieskończona pętla nie blokuje interfejsu (worker można zabić) |
| Jeden `python/runner.py` dla przeglądarki, `build.py` i `devserver.py` | wynik w testach budowania = wynik u ucznia |
| Treść jako pliki Pythona (`content/`), a nie JSON | łatwe wieloliniowe stringi z kodem, komentarze, funkcje pomocnicze |
| `build.py` uruchamia każde zadanie w obu językach | żadna odpowiedź w quizie nie może być błędna; CI pilnuje, że `js/data/course.js` jest aktualny i deterministyczny (`random.seed(2026)`) |
| Odpowiedzi zapieczętowane (`SEAL`, FNV-1a, XOR) | uczeń nie znajdzie odpowiedzi w źródle strony jednym Ctrl+F; to tylko utrudnienie, nie kryptografia |
| 8 / 8 / 8 zadań w lekcji | Odkrywca 8, Praktyk 16, Mistrz 24 – proste przeliczanie na oceny |
| Ocena = tylko % punktów (6 = 100%) | jak w KapiPasta-Django; „bezbłędność” to osobny znak (kapibara w biretce), nie warunek oceny |
| Brak quizów „jaki błąd zgłosi kod?” | wymóg nauczyciela: INF.04 sprawdza umiejętność, a nie pamięć nazw wyjątków → zadania „znajdź błąd” |
| Kod klasy zamiast konta nauczyciela | nie ma serwera; kod `KAPI-…` (lub link `#unlock-kapi-…`) niesie maskę działów i progi z sumą kontrolną |
| Plik postępu z kodem rozwiązań (`proof`) | nauczyciel może ponownie uruchomić kod ucznia (🛡️ weryfikacja) i wykryć ręcznie podrobiony postęp |

## Mapa plików

- `index.html` – szkielet strony, kolejność skryptów: `data/course.js` → `seal.js` → `i18n.js` → `scenes.js` → `app.js` → `teacher.js`.
- `js/app.js` – stan `S` (zapis w `localStorage`), XP i odznaki, oceny (`gradeOf`, `GDEF`), kod klasy (`makeUnlockCode` / `parseUnlockCode`), obiekt `Py` (Pyodide / tryb lokalny), widoki IDE (PyCharm lub VS Code), piaskownica z plikami i terminalem, eksport i import postępu.
- `js/teacher.js` – PIN (PBKDF2), import plików uczniów, tabela, szczegóły, weryfikacja, efekty kształcenia (`OUTCOMES`), CSV.
- `js/scenes.js` – SVG kapibary (nakrycie głowy zależy od motywu: rycerski hełm / skafander / pomarańcza) i sceny przykładów.
- `js/seal.js` – `unseal`, `isQuizRight`, `isBlankRight`, `isLineRight`.
- `tools/build.py` – ładowanie, weryfikacja, pieczętowanie, zapis `js/data/course.js`.
- `tools/bundle.py` – jeden plik HTML (`dist/kapipasta.html`), np. do udostępnienia offline.
- `tools/devserver.py` – serwer na 127.0.0.1 z `POST /run` dla `?kd=local`.

## Efekty kształcenia (panel nauczyciela)

| kod | efekt | działy |
|---|---|---|
| O1 | zmienne, typy, operatory, wejście/wyjście | start, dane |
| O2 | instrukcje warunkowe i pętle | warunki, pętle |
| O3 | teksty i struktury danych | teksty, kolekcje, struktury |
| O4 | funkcje i moduły | funkcje, rozszerzenia |
| O5 | wyjątki i pliki | rozszerzenia |
| O6 | algorytmy | algorytmy, struktury |
| O7 | programowanie obiektowe | oop |
| O8 | testowanie i debugowanie | algorytmy, testy |

Mapowanie jest w `OUTCOMES` w `js/teacher.js`. Nowy dział trzeba tam dopisać.

## Rzeczy, których nie wolno zmieniać bez migracji

- `SALT` i format `payload()` w `js/app.js` – stare pliki postępu przestaną się wczytywać.
- Klucze `localStorage`: `pykapi-v1`, `pykapi-teacher-v1`.
- `SEAL` – musi być taki sam w `tools/build.py` i `js/seal.js`.
- ID rozdziałów i lekcji oraz **kolejność zadań** w lekcji (ID zadania = `idLekcji-indeks`). Nowe zadania dopisuj na końcu.
- Kolejność rozdziałów – maska w kodzie klasy to bity według pozycji rozdziału.

## Z KapiPasta-Django świadomie NIE przeniesiono

Postman, podgląd bazy danych, DevTools, panel admina i terminal `manage.py` (specyficzne dla Django), a także dodatkowe motywy (zostały trzy: rpg / space / neutral).
