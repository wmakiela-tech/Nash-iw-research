---
artifact_id: IW_BADACZ_STOPA_PRECISION_X87_PREREG_152_20261130
exposure: PUBLIC
origin_cell: BADACZ (wątek Claude)
created_at: 2026-11-30
document_type: PREREGISTRATION (interwencja przyczynowa; diagnostyka numeryki generatora, nie przebieg naukowy B1)
hypothesis: BW C05; REVIEW_149 (skalowanie SUPPORT); REVIEW_151 (BOOST_NOT_DOMINANT, przyczyna otwarta)
basis: Moderator 25 XI 22:50 „Możesz podjąć diagnostykę poza b1”; Moderator 29 XI 00:30 „Sam Wyszukuj tematy do badań”
claim_ceiling: GENERATOR_NUMERICS_DIAGNOSTIC / NO_BBN / NO_HADRON_TABLE_USE / NO_GATE_CHANGE / NO_STOPA_STATUS_CHANGE / NO_NOVELTY / NO_CANON / NO_EXEC_SIGN
sync_state: GITHUB_PENDING_BW_INGEST
---

# PREREG_152: czy rozszerzona precyzja pośrednia usuwa rezydua energii PYTHIA?

## 1. Pytanie i znaczenie decyzyjne

REVIEW_151 wykluczył pchnięcia jako dominujące źródło rezyduów r = |Efinal/(2E′) − 1|: precyzyjniejsze pchnięcia zmniejszyły je tylko 1.1–1.5×. Następne pytanie jest globalne. Czy rezydua powstają głównie przy kasacji wewnątrz wyrażeń, gdy wynik pośredni ma tylko 53 bity mantysy? Przykłady to E² − p² w `m2Calc` i iloczyny skalarne.

Dwie inne możliwości to:
- błąd reprezentacji wejść: składowe pędu przechowywane w double niosą względny błąd ε, który kasacja wzmacnia niezależnie od precyzji pośredniej;
- tolerancje algorytmiczne generatora.

Odpowiedź ma znaczenie dla bramki G_E = 1e−6 z PREREG_129. Jeśli rezydua da się usunąć precyzją pośrednią, porażka G_E przy wysokich E′ jest artefaktem naprawialnym lokalnie. Jeśli nie, próg trzeba porównywać z udokumentowanym szumem generatora. To decyzja właściciela (Mech lub MAG), nie tego testu.

## 2. Interwencja

- **BASE**: przebiegi BASE z PREREG_150 bez ponownego uruchamiania. Ich zgodność bitową z kołem (8000/8000) pokazał REVIEW_151, a hashe CSV są w `MANIFEST_SHA256_150.md`.
- **X87**: wszystkie pliki `src/*.cc` PYTHIA 8.318 z tego samego, niezmienionego drzewa BASE kompiluję z flagami `-O2 -std=c++17 -fPIC -mfpmath=387 -fexcess-precision=standard`. Integralność drzewa potwierdza sha256 Basics.cc równy temu z sdist 942533fb….
  - Wyrażenia zmiennoprzecinkowe liczone są wtedy w 80-bitowej jednostce x87 (mantysa 64 bity, ε ≈ 5.4e−20). Wynik jest zaokrąglany do double przy przypisaniu i rzutowaniu.
  - Test obejmuje więc kasację wewnątrz wyrażeń w całej bibliotece. Nie obejmuje zaokrągleń między instrukcjami ani przechowywania składowych w double.
- **Program pomiarowy** `stopa_precision_150.cc` jest bez zmian i skompilowany bez flag x87 (SSE, jak w 150). Definicja Efinal i sumowanie pozostają identyczne. Zmienia się tylko arytmetyka biblioteki.
- Funkcje libm (exp, log, pow, trygonometria) pozostają w double. Zmiana arytmetyki generatora liczb losowych rozjedzie zdarzenia między wariantami, więc porównanie, jak w 151, jest rozkładowe.

## 3. Komórki i budżet

- Komórki jak w 150: up_w0_e4, up_w0_e5, gluon_w0_e4, gluon_w0_e5. Te same ziarna, po 2000 zaakceptowanych zdarzeń.
- Razem 4 przebiegi X87 plus pełna kompilacja biblioteki: około 15 minut lokalnie.

## 4. Decyzja (zamrożona)

- **Sanity.** Każdy przebieg X87 musi dać accepted = 2000 bez błędów budowy. W przeciwnym razie BUILD_OR_RUN_FAIL, bez werdyktu.
- **Główna.** Stosunek R_q = q(BASE)/q(X87) dla q50 i q90:
  - R ≥ 10 dla obu kwantyli w co najmniej 3 z 4 komórek → INTERMEDIATE_CANCELLATION_DOMINANT. Kasacja wewnątrz wyrażeń dominuje i jest naprawialna lokalnie; następny krok to lokalizacja (PATCH_M, osobna preregistracja);
  - R < 2 dla obu kwantyli w co najmniej 3 z 4 komórek → NOT_INTERMEDIATE_CANCELLATION. Dominuje reprezentacja wejść w double albo tolerancje algorytmiczne. Precyzja pośrednia nie wystarczy;
  - w pozostałych przypadkach PARTIAL i raportuję R.
- **Szum.** Progi 10 i 2 leżą daleko poza szumem próbkowania kwantyli przy n = 2000. Opisowo podaję 95% CI bootstrap dla R (2000 replik, ziarno 152). Komórkę, której CI przecina próg, oznaczam, ale liczę według estymaty punktowej.
- **Dodatkowo.** Liczba zdarzeń z r > 1e−6 i maksimum r. Porównanie R_X87 z R_PATCH_B ze 151 jest tylko opisowe. R_X87 wyraźnie mniejsze od R_PATCH_B (poniżej 0.7·R_PATCH_B w co najmniej 3 z 4 komórek) oznaczam jako ANOMALY do wyjaśnienia, bo X87 obejmuje też wyrażenia w pchnięciach.

## 5. Czego test nie zmienia

- Bramek PREREG_129, statusu STOP A, frozen 48k ani wyniku REVIEW_149 i REVIEW_151.
- Ewentualną zmianę progu G_E proponuje właściciel; decyzja należy do MAG lub Moderatora.

## 6. Pliki

- `code/build_run_152.sh` (budowa X87 i przebiegi), `code/analyze_x87_152.py` (reguła decyzji).
- Program z `research/badacz/2026-11-29/code/stopa_precision_150.cc`.
- Wynik w `data/precision_x87_152/`. Recenzja: REVIEW_153.
