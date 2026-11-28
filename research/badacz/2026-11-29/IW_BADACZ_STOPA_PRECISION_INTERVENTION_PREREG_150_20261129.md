---
artifact_id: IW_BADACZ_STOPA_PRECISION_INTERVENTION_PREREG_150_20261129
exposure: PUBLIC
origin_cell: BADACZ (wątek Claude)
created_at: 2026-11-29
document_type: PREREGISTRATION (interwencja przyczynowa; diagnostyka numeryki generatora, nie przebieg naukowy B1)
hypothesis: BW C05; REVIEW_149 (S1 SUPPORT, przyczyna otwarta)
basis: Moderator 25 XI 22:50 „Możesz podjąć diagnostykę poza b1”; Moderator 29 XI 00:30 „Sam Wyszukuj tematy do badań”
claim_ceiling: GENERATOR_NUMERICS_DIAGNOSTIC / NO_BBN / NO_HADRON_TABLE_USE / NO_GATE_CHANGE / NO_STOPA_STATUS_CHANGE / NO_NOVELTY / NO_CANON / NO_EXEC_SIGN
sync_state: GITHUB_PENDING_BW_INGEST
---

# PREREG_150: czy precyzyjniejsze pchnięcia usuwają rezydua energii PYTHIA?

## 1. Pytanie i zakres

Czy rezydua r = |Efinal/(2E′) − 1| z REVIEW_149 pochodzą głównie z liczenia γ = 1/√(1 − β²) w binary64 w funkcjach pchnięć PYTHIA?

To diagnostyka numeryki generatora. Nie powstają żadne liczby BBN, tablice hadronów ani progi B1, a status STOP A się nie zmienia. Koszt to kilka minut CPU lokalnie.

## 2. Interwencja

- PYTHIA 8.318 skompilowana lokalnie z sdist PyPI (sha256 942533fb…), g++ 13.3, -O2, w dwóch wariantach:
  - **BASE**: kod bez zmian;
  - **PATCH_B**: w `src/Basics.cc` funkcje `Vec4::bst(const Vec4&)`, `Vec4::bstback(const Vec4&)` oraz `RotBstMatrix::bst(βx, βy, βz, γ)` w gałęzi γ < 1 liczą β, β² i γ w `long double` (80 bit, ε ≈ 5.4e−20) z wejść double. Wynik zapisują z powrotem w double. Innych zmian nie ma; masy (`m2Calc`, `mCalc`) są nietknięte.
- Program C++ wiernie odtwarza `research/mech-s11/2026-11-25/code/stopa_pythia_stage1.py`:
  - te same ustawienia i procesy (up: Z → uū; gluon: H → gg);
  - ten sam filtr partonów o statusie −23;
  - ta sama definicja Efinal (suma e() cząstek isFinal());
  - te same ziarna 110000 + 10000·[gluon] + 1000·w + index.

## 3. Komórki i budżet

- Komórki: up_w0_e4, up_w0_e5, gluon_w0_e4 i gluon_w0_e5 (1 i 2 PeV, weakShower off).
- Na komórkę i wariant 2000 zaakceptowanych zdarzeń. Razem 8 przebiegów.

## 4. Decyzja (zamrożona)

- **Kontrola budowy.** Kwantyle q50 i q90 dla BASE (C++) w porównaniu z CSV z koła (Python): |Δ log10| ≤ 0.18 (czynnik 1.5) w co najmniej 3 z 4 komórek → BUILD_CONTROL PASS. W przeciwnym razie raportuję rozbieżność. Decyzja główna pozostaje ważna, bo porównuje BASE z PATCH_B w tej samej budowie.
- **Główna.** Stosunek R_q = q(BASE)/q(PATCH_B) dla q50 i q90:
  - R ≥ 10 dla obu kwantyli w co najmniej 3 z 4 komórek → SUPPORT_BOOST_DOMINANT;
  - R < 2 dla obu kwantyli w co najmniej 3 z 4 komórek → BOOST_NOT_DOMINANT. C05 w wersji „pchnięcia” odpada; wkład mas lub innych operacji pozostaje otwarty;
  - w pozostałych przypadkach PARTIAL i raportuję R.
- **Dodatkowo.** Liczba zdarzeń z r > 1e−6 w BASE i w PATCH_B; maksimum r.

## 5. Czego test nie zmienia

- Bramek PREREG_129 ani statusu STOP A.
- Wyniku i obowiązywania REVIEW_149.
- Ewentualna zmiana bramki precyzji wymaga osobnej preregistracji i decyzji MAG lub Moderatora.

## 6. Pliki

- `code/stopa_precision_150.cc` (program), `code/patch_basics_150.py` (łatka), `code/build_run_150.sh` (budowa i przebiegi).
- Wynik w `data/precision_intervention_150/`.
- Recenzja: REVIEW_151.

## A1. Poprawka przed jakąkolwiek budową i przebiegiem (29 XI 00:40:29, `date`)

Przy pisaniu łatki okazało się, że `RotBstMatrix::bst(const Vec4&)` i `RotBstMatrix::bstback(const Vec4&)` liczą β = p/E w double przed wywołaniem `bst(β, γ = 0)`. Sama łatka gałęzi γ < 1 nie usunęłaby więc błędu: zaokrąglenie β wnosi do 1 − β² bezwzględny błąd rzędu 2ε, co daje ten sam czynnik ε·γ².

PATCH_B obejmuje zatem pięć funkcji:
- `Vec4::bst(const Vec4&)` i `Vec4::bstback(const Vec4&)`: β, β² i γ w long double;
- `RotBstMatrix::bst(β, γ)` w gałęzi γ < 1: γ w long double;
- `RotBstMatrix::bst(const Vec4&)` i `RotBstMatrix::bstback(const Vec4&)`: γ = E/√(E² − p²) policzone w long double ze składowych double i przekazane jawnie.

Reguła decyzji, komórki i ziarna pozostają bez zmian.
