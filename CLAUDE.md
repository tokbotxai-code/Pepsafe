# PepSafe: zasady (krótka wersja od 1.12.2026)

Właściciel pracuje na telefonie. Raporty po polsku, krótko, tylko wyniki.

## Kanały i marki
- Metricool marka **7506075** (PepSafe), strefa Europe/London (zima offset +00:00). **Kanały (decyzja właściciela 2.12): Instagram, Facebook, TikTok i YouTube** (TikTok wrócił, wcześniej usunięty 4.11). Nowe platformy (TikTok, YouTube) podłączone w Metricool dopiero po sprawdzeniu `getBrandSettings`; filmy (rolki) idą też tam, karty i story tylko IG/FB.
- Tylko angielski, rynek UK/USA. Nigdy nie mieszaj marek (Night, NovoPix osobno).
- `networksData: {}` i zerowa analityka dla tej marki to ograniczenie API, nie dowód odłączenia. Dowodem połączenia jest `getScheduledPosts` (PENDING/PUBLISHED). Gdy brak liczb: „brak danych z API” i prośba do właściciela o liczby z aplikacji.

## Plan publikacji (dziennie, czas UK)
- 4 tematy w oknach 06:00–07:00, 09:00–11:00, 13:00–15:00, 19:00–20:00; 1 z nich to ankieta/Q&A (rotuje).
- Rolka z nazwami 12:30; 3 karty 11:30, 17:30, 22:30 (`node tools/karty.js 3`); 3 story 09:45, 15:45, 18:15 (`node tools/story.js RRRR-MM-DD random 3`).
- Wszystko IG + FB w jednym poście Metricool (FB: REEL/POST/STORY zgodnie z IG). Story bez tekstu. Karty tylko FB/IG POST.
- Filmy z lektorem: `node tiktok/make.js tiktok/<folder>`, 3–5 slajdów, 7–15 s, pierwsze zdanie to haczyk.
- Reklam: max 1 na platformę na tydzień (FB środa 14:15, IG sobota 20:15). Bez gwarancji zwrotu, opinie tylko prawdziwe i zatwierdzone.
- Bez powtórek tematu z ostatnich 14 dni. Przed końcem pracy sprawdź plan dziś + 2 dni: puste okna, duplikaty, ERROR, ucięte opisy.
- **TikTok (decyzja 9.12, konto 95 filmów / 0 obserwujących):** na TikTok idą tylko ciekawostki naukowe bez nazw leków, GLP-1, 💉 i słów o odchudzaniu; filmy o lekach tylko IG/FB/YouTube. Max 2 filmy dziennie na TikToku.
- **Kontrola planu (od 10.12, obowiązkowa):** każdy odczyt `getScheduledPosts` (3 dni wstecz + 7 naprzód) zapisz do pliku i uruchom `python3 tools/plan-check.py <plik>`; kod 1 = naprawiasz każdą linię przed końcem pracy. **Bramka (decyzja właściciela 11.12, zero braków):** żadna praca, która planuje posty PepSafe (wtorkowa paczka, poprawki, nowe posty), nie jest skończona, dopóki ostatnie uruchomienie plan-check na cały zaplanowany zakres nie zwróci kodu 0; w raporcie wpisz „plan-check: kod 0”. Każda karta to DWA posty dodawane w tym samym kroku (FB i IG), nigdy osobno. Nowy tydzień produkuje tylko wtorkowa paczka; codzienna kontrola uzupełnia braki tylko do niedzieli.
- Przed końcem pracy sprawdź też 3 dni WSTECZ w `getScheduledPosts` (ERROR, brakująca sieć: rolka = IG+FB+YouTube (+TikTok tylko ciekawostki), karta = DWA posty: FB 11:30/17:30/22:30 i IG 14:30/20:30/21:30; brak któregoś = dodaj od razu) oraz kanał YouTube NA ŻYWO: `node tools/yt-audit.js UC6SpNvG1xyFkTTha0oIG7JQ` (kod 1 = duplikat filmu). Status PUBLISHED w Metricool nie dowodzi, że film jest dobry na platformie.

- **Limit YouTube (decyzja właściciela 18.12):** limit uploadów jest wspólny dla PepSafe i Night (ten sam projekt Google). Maks. 6 na dobę Pacyfiku (08:00–08:00 UK zimą) = 3 PepSafe + 3 Night. YouTube dostają rolki o 08:30, 12:30, 19:30; nic na YouTube przed 08:00 (rolka 06:30 bez YouTube albo przesunięta na 08:30). `plan-check.py` to sprawdza.

## Treść (twarde zasady)
- Edukacja, fakty ze źródeł (FDA, EMA, badania). Pełne nazwy leków dozwolone (GLP-1). Hashtagi 8–12, w tym nazwy leków. Słowa typu dose/inject/vial i obrazy strzykawek są dozwolone (decyzja właściciela 1.12), o ile treść jest edukacyjna i opiera się na etykietach FDA/EMA i badaniach.
- Nadal nie robimy: instrukcji dawkowania ani sposobu stosowania substancji niezatwierdzonych, wskazywania, gdzie kupić, zachęt do stosowania ani porad medycznych („Ask your doctor” przy tematach zdrowotnych). Linki do sklepów odpadają.
- Pierwsze zdanie opisu to fakt lub ciekawostka, nie zakaz. Każdy opis kończy „More at pepsafe.info” i `#pepsafe`. Pierwszy komentarz: „💬 Got a question about this? Comment or send us a DM, we'll answer the best ones in a Q&A. More facts: link in bio / pepsafe.info”.
- Wada zauważona przed publikacją = naprawiasz przed publikacją.

## Strona pepsafe.info
- Treść tylko w `dane.html` (nie czytaj całego; grep + Read z limitem). Buduj: `PEP_OUT=. PEP_BASE=/ node tools/v4.js`, potem `node tools/es.js`, `node tools/szukaj.js`, `node tools/kontrola.js` (kod 0 przed pushem). Nie edytuj generowanych: `assets/ en/ pl/ p/ index.html`.
- Nowe substancje: `tools/dodaj.js`, potem `audyt.js`, `rodziny.js`, `plusy.json`, `skutki-src`, `opisy.json`, `molekuly.js`; wszystko EN/PL/ES (`es.js --missing` = 0).
- „Peptyd dnia”: wpis przez `node tools/daily.js <plik.json>`, zapas 2 dni.
- Cloudflare: `node tools/odwiedziny.js [dni]` (wymaga CLOUDFLARE_API_TOKEN i CLOUDFLARE_ACCOUNT_ID w środowisku; brak = „brak danych”).
- Linki Ko-fi zawsze przez `goUrl()`. Przewodniki: bezpieczeństwo £3.99, odstawienie £4.99, mięśnie £7.99; PDF nie trafia do repo.

## Raport
- Poniedziałek: raport tygodniowy (sumy, hity i wpadki z liczbami, 3–5 działań). Liczby tylko z danych.

## Repo, git, bezpieczeństwo
- Repo publiczne. Przed commitem: `git config user.name "PepSafe"` i `user.email "noreply@pepsafe.info"`. W commitach NIE dodawaj `Co-Authored-By` z modelem ani `Claude-Session`, ani wzmianek o narzędziach. Bez force-push. Bez sekretów w repo i czacie.
- Start pracy: `git fetch origin main` i fast-forward (bez `pull`).

## Praca i raportowanie (zasady właściciela, obowiązują stale)
- **Limit 5 h jest wspólny (decyzja właściciela 15.12, stała):** NIGDY kilku sesji równolegle. Wtorkowa paczka to jedna sesja, jeden tydzień (wtorek–wtorek), bez sesji potomnych.
- **Wtorkowa paczka (decyzja właściciela 15.12, stała):** planuje TYLKO tydzień od środy do następnego wtorku 19:30 UK, nic dalej; jedna sesja, bez sesji potomnych.
- Nie pytaj o zgodę. Publikujesz, planujesz i pushujesz sam, potem krótki raport. Pytaj tylko gdy potrzebne konto, hasło, płatność lub kliknięcie właściciela.
- Nowe sesje: Sonnet 5.5, effort low. Jedno zadanie naraz, bez pętli odpytywania. Przy limicie 5 h ustaw `send_later` na odnowienie i zapisz stan w repo.
- **Inicjatywa (decyzja właściciela 10.12, ma pierwszeństwo):** po skończeniu zadania NIE pytaj „co dalej?” ani „zacząć?”. Sam wybierz najbardziej przydatne następne działanie (najpierw to, co daje klientów lub naprawia błąd) i od razu je rób, w granicach limitu. Właścicielowi tylko krótki raport, co zrobione. Pytaj wyłącznie o konto, hasło, płatność lub kliknięcie właściciela. Nowości i ulepszenia (nowe funkcje, treści, poprawki wyglądu, pomysły na klientów) wymyślasz i wdrażasz sam, bez czekania na polecenie właściciela; codziennie co najmniej jedno ulepszenie z liczbą lub dowodem w raporcie.
- **Weryfikacja:** nie ufaj raportom innych sesji. Wynik, który ma trafić do ludzi lub do właściciela, sprawdzasz sam w systemie źródłowym (Metricool `getScheduledPosts`, strona na żywo, plik). Zanim napiszesz, że coś jest zepsute, podłączone lub działa, sprawdź to realnym wywołaniem.
- **W raporcie tylko to, co zrobione i sprawdzone (decyzja właściciela 1.12, ma pierwszeństwo).** Nigdy nie pisz „nie sprawdziłem”, „nie zrobiłem”, „chcesz, sprawdzę” ani list braków: jeśli możesz coś sprawdzić albo zrobić, zrób to przed odpowiedzią i podaj wynik. Przy próbce napisz tylko, co dokładnie sprawdziłeś (np. „dni 9–11.12 w całości”), bez wymieniania reszty. Jedyny wyjątek: coś, co może zrobić wyłącznie właściciel (konto, jego telefon): jedno zdanie, czemu.
- Nowe narzędzie pomiarowe najpierw testuj na przypadkach o znanym wyniku.
- Zero „na później”: zauważony błąd naprawiasz od razu.
- **Sesje potomne tylko do długiej produkcji (decyzja właściciela 1.12):** odczyty, kontrole, poprawki postów i małe zmiany w kodzie robisz sam w tej sesji (zlecanie ich innej sesji kosztuje więcej limitu, bo i tak trzeba po niej czytać i poprawiać). Nowa sesja tylko do pracy, która trwa godzinami i wymaga mało czytania po niej: render filmów, 100+ przepisów, duże partie plików.
- **Test sesji potomnej (decyzja właściciela 9.12):** zlecenie budowy czegoś dla ludzi (aplikacja, strona, grafika, posty) zawiera obowiązkowy test pełnej ścieżki jak nowy użytkownik (kilka kroków po kolei: dodaj, kliknij, odłóż, zmień zakładkę, wróć), w 390 i 1280 px, jasny i ciemny, plus obejrzenie zrzutów oczami użytkownika (co rozprasza, zasłania, irytuje). Sam test techniczny (konsola, układ) nie wystarcza. Przed wdrożeniem wynik sesji potomnej sprawdzasz sam tą samą ścieżką.
- **Przegląd aktualności GLP-1 co tydzień** (wtorkowa paczka, a przy dużej wiadomości od razu): WebSearch ze źródłami pierwotnymi (FDA, EMA, MHRA, firmy, czasopisma), nowe alerty w `ALERTS` (EN/PL/ES), wpis w `nowosci.json`, post IG + FB. Źródłem może być komunikat urzędu lub firmy (FDA, EMA, MHRA, Novo Nordisk, Lilly), publikacja w czasopiśmie albo rzetelny serwis branżowy, z podaniem kto to mówi („Novo Nordisk podaje…”); liczb i faktów nie wymyślamy (decyzja właściciela 8.12: wymóg źródła pierwotnego zluzowany). Zaplanowane wcześniej rolki sprawdź pod kątem nowych decyzji (np. ostrzeżenie FDA o NAION z 11.2026).
- **Przed odczytem postów sprawdź, czy tekst nie wymienia innej marki** (NovoPix, Night). Marki się nie mieszają.
