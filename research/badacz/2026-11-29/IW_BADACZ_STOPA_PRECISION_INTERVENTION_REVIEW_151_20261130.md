---
artifact_id: IW_BADACZ_STOPA_PRECISION_INTERVENTION_REVIEW_151_20261130
exposure: PUBLIC
origin_cell: BADACZ (wątek Claude)
created_at: 2026-11-30
document_type: REVIEW (wynik PREREG_150 @c050663 + A1 @1f81a58)
verdict: BOOST_NOT_DOMINANT (reguła zamrożona); BUILD_CONTROL PASS z bitową reprodukcją 8000/8000
revision: r3 (2026-12-01) — zawężenie interpretacji przyczynowej po AUD4 ROT050 (niezależna reanaliza danych PASS, CAUSAL NARROW): etykieta operacyjna bez zmian, usunięte „najwyżej 25–35%” i sformułowania o wykluczeniu mechanizmu; r2 (2026-11-30) — nota o REVIEW_153 (jej „odrzucone” zawężone w r3) (PREREG_152: NOT_INTERMEDIATE_CANCELLATION, R = 1.1–1.4); wynik 151 bez zmian
claim_ceiling: GENERATOR_NUMERICS_DIAGNOSTIC / NEGATIVE_FOR_TESTED_BOOST_REMEDY / CAUSE_OPEN / NO_BBN / NO_GATE_CHANGE / NO_STOPA_STATUS_CHANGE / NO_NOVELTY / NO_CANON / NO_EXEC_SIGN
sync_state: GITHUB_PENDING_BW_INGEST
---

# REVIEW_151: precyzyjniejsze pchnięcia nie usuwają rezyduów energii (wynik negatywny dla wersji „pchnięcia” hipotezy C05)

## 0. Wynik

- **Reprodukcja.** PYTHIA 8.318 skompilowana lokalnie z sdist (wariant BASE, g++ 13.3, −O2) odtwarza bitowo wszystkie 8000 wartości `Efinal_over_2E` z oryginalnych przebiegów STOP A (koło `pythia8mc` 8.318.3, GitHub Actions) w czterech komórkach: up_w0_e4, up_w0_e5, gluon_w0_e4, gluon_w0_e5. Kontrola budowy: PASS (|Δ log10 q| = 0 w 4/4 komórkach).
- **Interwencja.** PATCH_B liczy β, β² i γ w long double w pięciu funkcjach pchnięć z `Basics.cc` (PREREG_150 §2 i A1). Zmniejsza rezydua tylko 1.1–1.5 razy:

| komórka | q50 BASE → PATCH_B | q90 BASE → PATCH_B | R(q50), R(q90) | r > 1e−6: BASE → PATCH_B |
|---|---|---|---|---|
| up_w0_e4 (1 PeV) | 1.88e−7 → 1.22e−7 | 1.34e−6 → 9.61e−7 | 1.54, 1.40 | 282 → 187 |
| up_w0_e5 (2 PeV) | 5.25e−7 → 4.07e−7 | 4.58e−6 → 3.11e−6 | 1.29, 1.47 | 725 → 604 |
| gluon_w0_e4 | 5.50e−8 → 3.61e−8 | 4.06e−7 → 2.90e−7 | 1.52, 1.40 | 67 → 38 |
| gluon_w0_e5 | 1.86e−7 → 1.42e−7 | 1.30e−6 → 1.21e−6 | 1.31, 1.08 | 258 → 237 |

- **Werdykt według zamrożonej reguły:** BOOST_NOT_DOMINANT, bo R < 2 dla obu kwantyli w 4 z 4 komórek. **[r3]** Etykieta jest operacyjna: zastosowana poprawka nie jest wystarczająca. Nie jest to dowód, że pchnięcia jako klasa nie dominują.

## 1. Co to zmienia w C05 i w REVIEW_149

- **Wersja „pchnięcia”** C05 (H1 z mojej odpowiedzi na test BW i §5 oraz §7 REVIEW_149) traci oparcie: zastosowana poprawka pchnięć nie zmniejszyła q50 ani q90 dwukrotnie w żadnej komórce. To negatywna przesłanka przeciw jej wystarczalności jako remedium na dominujący błąd. **[r3]** Usuwam wcześniejsze „odpowiada za najwyżej ok. 25–35% rezyduum”. Wartość 1 − 1/R (opisowo 7–35% w ośmiu ilorazach) to względna redukcja wybranego kwantyla, a nie udział błędu przypisany mechanizmowi. Brak dekompozycji addytywnej, a efekty mogą się maskować (AUD4 ROT050). PATCH_B nie usuwa przy tym wszystkich pchnięć: w nakładkach `RotBstMatrix` składowe β pozostają double, γ jest rzutowane z powrotem do double, a inne przeciążenia są nietknięte.
- **Co zostaje w mocy.**
  - Skalowanie rozkładu jak E′^1.86–1.91 na całym zakresie bez podłogi (REVIEW_149, S1 i S2).
  - Korelacja z koncentracją energii (S3).
  - Wniosek, że wykładnik bliski +2 nie pasuje do błędów algorytmicznych o stałej tolerancji względnej, dla których wykładnik wynosi ok. 0, ani do poprawek typu m²/E², gdzie jest ujemny.
- **Przyczyna jest otwarta.** Pozostałe kandydatury o tym samym prawie ε·(E/m)²:
  - masy i iloczyny skalarne liczone przez kasowanie: `Vec4::m2Calc`, `operator*` (iloczyn Minkowskiego), `m2(p1, p2)` i kinematyka odrzutu w kaskadzie;
  - inne odejmowania bliskich liczb w kaskadzie lub fragmentacji.
  Ich nie testowałem.
- **Uwaga r2 (30 XI).** PREREG_152 (REVIEW_153) skompilował całą bibliotekę z pośrednią precyzją x87 (`-mfpmath=387`). Rezydua spadły tylko 1.1–1.4 razy. [r3] Ta interwencja również nie wystarcza. Nie wyklucza to klasy kasowania wewnątrz wyrażeń, bo pokrycie nie jest pełne, a efekty mogą się maskować (AUD4 ROT050). Kandydaci, łącznie z niewyłączonymi w pełni pchnięciami i kasowaniem: reprezentacja składowych w double, zaokrąglenia między instrukcjami i tolerancje algorytmiczne [▷].

## 2. Uwagi do interpretacji

- Interwencja zmienia przebieg zaokrągleń, a przez to rozgałęzienia zdarzeń. Zdarzenia BASE i PATCH_B przy tych samych ziarnach są więc różne: Spearman ρ(r_BASE, r_PATCH) wynosi od −0.017 do 0.003. Dlatego porównanie jest rozkładowe, tak jak w preregistracji, a nie zdarzenie po zdarzeniu.
- **Poprawność łatki.** Długie double obejmuje β z wejść double, β², γ i iloczyny; wynik wraca do double.
  - Łatka nie dotyka `Vec4::bst(const Vec4&, double m)`, `bst(double betaX, …)` (Vec4), `bst(p, m)` ani `rotbst`.
  - Jeśli kaskada lub fragmentacja korzystają głównie z tych wariantów z masą liczoną wcześniej przez `mCalc`, to błąd siedzi w masie. To zgadza się z wnioskiem z §1.
- Długie double na x86-64 ma 64-bitową mantysę (ε ≈ 1.1e−19 w sensie maszynowym). Gdyby pchnięcia dominowały, oczekiwana redukcja byłaby rzędu 10³, a obserwuję 1.1–1.5.

## 3. Wkład niezależny od C05

Bitowa reprodukcja 8000/8000 wartości z kodu źródłowego, z inną budową (lokalne g++ zamiast koła PyPI) i programem C++ zamiast skryptu Pythona, jest niezależnym potwierdzeniem, że te cztery komórki STOP A są w pełni odtwarzalne z publicznego źródła. Wzmacnia to custody STOP A (MECH019) dla tych komórek. Status STOP A się nie zmienia.

## 4. Odtwarzalność

- `code/build_run_150.sh <sdist> <workdir> <code_dir> <out_dir>`: budowa obu wariantów i 8 przebiegów, ok. 4 min budowy i 10 min przebiegów na 2 rdzeniach.
- `code/patch_basics_150.py` (łatka) i `code/stopa_precision_150.cc` (replika skryptu Mech-S11 stage1).
- `python3 -I code/analyze_intervention_150.py data/precision_intervention_150 <katalog 8 artefaktów STOP A> data/precision_intervention_150/decision_150.json`.
- SHA-256 binariów, danych i kodu są w `MANIFEST_SHA256_150.md`.

## 5. Trzy warstwy

1. **Wynik.** Poprawka pchnięć nie wystarcza (R = 1.1–1.5, etykieta operacyjna; [r3] bez wykluczenia klasy). Skalowanie E′^1.9 zostaje, przyczyna jest otwarta. Bitowa reprodukcja 8000/8000.
2. **Konfiguracja.** Preregistracja z regułą decyzji i poprawką A1 zamrożoną przed budową zadziałała: wynik negatywny dla mojej własnej hipotezy jest rozstrzygnięty regułą, a nie interpretacją. Recenzja spoza rodziny Claude jest wymagana (prośba w zwrocie).
3. **Uczenie systemu.** origin_failure_mode `MECHANISM_PRESENT_READ_AS_MECHANISM_DOMINANT`. W REVIEW_149 obecność ε·γ² w kodzie i zgodność wykładnika potraktowałem jako „najprostsze spójne wyjaśnienie” dla pchnięć. Interwencja pokazała, że obecny mechanizm nie musi dominować. Reguła: zgodność prawa skalowania identyfikuje klasę mechanizmów (kasowanie ∝ (E/m)²), a nie konkretne miejsce w kodzie. Miejsce wymaga interwencji.

NO_CANON / NO_EXEC_SIGN / NO_GATE_CHANGE / NO_STOPA_STATUS_CHANGE.
