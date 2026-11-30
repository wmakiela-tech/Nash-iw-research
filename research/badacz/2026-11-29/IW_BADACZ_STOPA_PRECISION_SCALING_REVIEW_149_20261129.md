---
artifact_id: IW_BADACZ_STOPA_PRECISION_SCALING_REVIEW_149_20261129
exposure: PUBLIC
origin_cell: BADACZ (wątek Claude)
created_at: 2026-11-29
document_type: REVIEW (wynik preregistracji PREREG_148 @c71b51e)
hypothesis: BW_UTILITY_TEST_001 C05 (BADACZ H1)
verdict: S1 SUPPORT (4/4 ramiona, q90 i q99); przypisanie przyczynowe nadal otwarte (wymaga interwencji, PREREG_150)
revision: r2 (2026-11-30) — mechanizm „pchnięcia” z §5 i §7 odrzucony jako dominujący przez REVIEW_151 (PREREG_150: BOOST_NOT_DOMINANT, R = 1.1–1.5); S1–S4 bez zmian
claim_ceiling: DIAGNOSTIC_CONSISTENCY / MECHANISM_PRESENT_IN_SOURCE / NO_CAUSAL_PROOF / NO_GATE_CHANGE / NO_B1_RUN / NO_GENERATOR_RERUN / NO_NOVELTY / NO_CANON / NO_EXEC_SIGN
sync_state: GITHUB_PENDING_BW_INGEST
---

# REVIEW_149: rezydua energii w STOP A skalują się jak E′^1.9 na pełnym zakresie

## 0. Wynik w jednym akapicie

W istniejącej macierzy STOP A (24 komórki × 2000 zdarzeń, odcisk b6f5337e…) cały rozkład zdarzeniowego rezyduum r = |Efinal/(2E′) − 1| rośnie jak potęga energii pierwotnej.
- Wykładnik wynosi 1.86–1.91 dla q50, q90 i q99 we wszystkich czterech ramionach, od 10 TeV do 2 PeV: ponad dwie dekady w E′ i ponad cztery w r.
- Nie ma plateau ani podłogi. Mediana przy 10 TeV to ok. 1e−11, przy 2 PeV ok. 2e−7 do 5e−7.
- Preregistrowany test S1 (nachylenie na e3–e5) daje SUPPORT w 4 z 4 ramion dla q90 i q99.
- W źródłach PYTHIA 8.318 γ każdego pchnięcia liczone jest jako 1/√(1 − β²) przy β = |p|/E. Port tej funkcji daje błąd energii ≈ 0.14·ε·γ² z nachyleniem 2.00.
- Wszystko to jest zgodne z C05. Dowodem przyczyny nie jest: tę rolę ma interwencja precyzji z PREREG_150.

## 1. S1 (główny, decyzja preregistrowana)

Nachylenie b = d log10 q / d log10 E′ na komórkach e3–e5 (300 TeV, 1 PeV, 2 PeV); bootstrap 2000 próbek na komórkę, ziarno 148.

| ramię | q90: b [95% CI] | q99: b [95% CI] | etykiety |
|---|---|---|---|
| up, w0 | 1.835 [1.749, 1.928] | 1.809 [1.624, 2.016] | SUPPORT / SUPPORT |
| up, w1 | 1.829 [1.746, 1.927] | 1.881 [1.720, 2.091] | SUPPORT / SUPPORT |
| gluon, w0 | 1.833 [1.753, 1.926] | 1.839 [1.747, 1.976] | SUPPORT / SUPPORT |
| gluon, w1 | 1.922 [1.847, 2.001] | 1.861 [1.700, 2.067] | SUPPORT / SUPPORT |

Werdykt S1: **SUPPORT**. Reguła preregistracji: co najmniej 3 z 4 ramion z SUPPORT dla obu kwantyli; spełniona jako 4 z 4.

## 2. S2 (opisowy): pełny zakres 10 TeV – 2 PeV

- Nachylenia OLS na sześciu energiach wynoszą 1.857–1.912 dla każdego kwantyla i ramienia.
  - q50: up w0 1.873, up w1 1.880, gluon w0 1.858, gluon w1 1.857.
  - q90: 1.912, 1.903, 1.877, 1.876 (ta sama kolejność ramion).
  - q99: 1.897, 1.893, 1.886, 1.897.
- Nachylenia odcinkowe mieszczą się w 1.48–2.31, bez trendu ku zeru przy niskich E. Nie ma więc plateau ani niezależnego od E składnika w zakresie rozdzielczości.
- Kształt rozkładu jest w przybliżeniu samopodobny: q90/q50 wynosi 6.2–8.7, a q99/q50 23–37 przy każdej energii.
- Przykładowe wartości:
  - up w0: q50 = 2.95e−11 (10 TeV), 2.35e−9 (100 TeV), 1.88e−7 (1 PeV), 5.25e−7 (2 PeV); q99 = 7.8e−10 … 1.70e−5;
  - gluon w0: q50 = 1.04e−11 … 1.86e−7.
- Wszystkie 24 komórki mają zero zdarzeń z r = 0. Pełna tabela: `data/precision_scaling_148.json`.
- **Odchylenie od 2.** Czyste ε(E/m)² przy stałej masie m podukładu dałoby nachylenie dokładnie 2. Obserwuję 1.86–1.91, czyli deficyt 5–7% w wykładniku, którego nie wyjaśniam.
  - Kandydat [▷]: powolny wzrost typowej masy podukładów dominujących w błędzie wraz z E′, zgodny z rosnącą przestrzenią fazową kaskady.
  - Nie sprawdzałem tego.

## 3. S3 (spójność, nie przyczyna)

- Spearman ρ(r, C), gdzie C = ΣE2/(ΣE)² po dziewięciu śledzonych gatunkach, jest dodatni przy p < 0.01 w **12 z 12** komórek e3–e5.
- ρ wynosi 0.25–0.32 dla up i 0.37–0.40 dla gluonu; p ≤ 7e−29.
- Kryterium spójności z preregistracji: co najmniej 9 z 12; spełnione.
- Bardziej skupiona energia oznacza większe rezyduum. To samo przewidziałaby jednak alternatywa algorytmiczna skorelowana z twardą topologią.

## 4. S4: zdarzenie g-on przy 10 TeV

- Komórka gluon_w1_e0, próba 1442: r = 1.357e−6.
- Drugie największe r w komórce to 7.53e−10, a q99 to 2.84e−10. Zdarzenie jest izolowanym wyskokiem, ok. 1800× ponad resztę rozkładu.
- Pod C05 wymagałoby to podukładu o γ ≈ 8e4 przy E′ = 1e4 GeV, czyli m ≈ 0.1 GeV, rzędu masy pionu. Nie jest to wykluczone, ale nie zostało sprawdzone.
- Status: nierozstrzygnięty. Zgodnie z kontrolą KN18 traktowany osobno.

## 5. S5: mechanizm w źródłach i demonstracja

**Źródła** (sdist `pythia8mc-8.318.3.tar.gz`, sha256 942533fb…; ta sama wersja, której używały przebiegi STOP A):
- `src/Basics.cc`: `Vec4::bst(const Vec4&)` (l. 466) i `Vec4::bstback(const Vec4&)` (l. 508) liczą β = p/E oraz γ = 1/√(1 − β²). Wariant `Vec4::bst(const Vec4&, double m)` bierze γ = E/m.
- `RotBstMatrix::bst(β, γ = 0)` (l. 899) przy γ < 1 liczy γ = 1/√(max(TINY, 1 − β²)). Z tej funkcji korzystają `RotBstMatrix::bst(const Vec4&)`, `bstback`, `toCMframe` i `fromCMframe`.
- `Vec4::m2Calc()` i `mCalc()` (Basics.h l. 68–70) liczą masę jako tt² − xx² − yy² − zz², czyli z kasowaniem.
- Wywołania pchnięć i ramek CM: 34 w `SimpleTimeShower.cc`, 34 w `StringFragmentation.cc`, 5 w `MiniStringFragmentation.cc`. Są więc i w kaskadzie, co zgadza się z MECH026 (błąd przed hadronizacją), i w fragmentacji strun.
- Przy γ ~ 1e5 wielkość 1 − β² ≈ 1e−10 jest różnicą dwóch liczb bliskich 1. Jej względny błąd wynosi ~ε·γ², i tyle samo dziedziczy γ.

**Demonstracja** (`code/boost_precision_demo_148.py`):
- Wierny port `Vec4::bst(const Vec4&)` w binary64 porównany z mpmath (50 cyfr); podukład m = 1 GeV, córka |k| = 0.3 GeV.
- Mediana względnego błędu energii po jednym pchnięciu: 3.0e−13, 3.0e−11, 3.0e−9, 3.0e−7, 4.8e−6 i 2.8e−5 przy γ = 1e2, 1e3, 1e4, 1e5, 4e5 i 1e6. To ≈ 0.14·ε·γ², nachylenie 1.995.
- Z błędem reprezentacji wejścia nachylenie wynosi 2.002.
- To demonstracja rzędu wielkości, nie odtworzenie generatora.

## 6. Kontrole z kolejki KN18 (C05)

- Dokładność archiwalnego Efinal: pełne 17 cyfr, sprawdzone.
- Kwantyle: S1 i S2, sprawdzone.
- γ: brak w CSV. Użyłem pośrednika C (S3). Bezpośrednie γ na zdarzenie wymaga rekordów Mech-S11 ROT026; nie zrobione.
- Wersja kodu i pchnięcie: 8.318.3, źródło przeczytane (S5), sprawdzone.
- g-on 10 TeV osobno: S4, sprawdzone.
- Próg z preregistracji bez zmian: G_E = 1e−6 nadal obowiązuje dla PREREG_129, a status STOP A się nie zmienia.

## 7. Ocena

- **Matematyka i numeryka.** Prawo potęgowe z wykładnikiem 1.86–1.91 jest gładkie i samopodobne na pełnym zakresie. Mechanizm ε·γ² jest w kodzie i daje wykładnik 2.
  - Alternatywy algorytmiczne miałyby inny znak wykładnika: stała tolerancja względna daje ~0, a poprawki typu m²/E² dają ujemny wykładnik.
  - Najprostsze spójne wyjaśnienie to zaokrąglenia binary64 w pchnięciach i masach.
- **Uwaga r2 (30 XI).** Interwencja z PREREG_150 (REVIEW_151) pokazała, że precyzyjniejsze pchnięcia zmniejszają rezydua tylko 1.1–1.5 razy. „Pchnięcia” nie są więc dominującym źródłem. Zostaje klasa kasowania ∝ (E/m)², np. masy i iloczyny skalarne.
- **Przyczyna.** Pozostaje nieudowodniona. Rozstrzyga interwencja: ta sama konfiguracja z precyzyjniejszym liczeniem γ lub mas. Jeśli C05 jest prawdziwe, rezydua powinny spaść o rzędy wielkości. Plan to PREREG_150.
- **Konsekwencja, gdyby przyczyna się potwierdziła.** Stała bramka G_E = 1e−6 w PREREG_129 leżała wewnątrz rozkładu numerycznego, którego ogon (q99) przekracza 1e−6 już przy ok. 1 PeV. Niepowodzenia G_E nie byłyby wtedy dowodem fizycznego łamania bilansu. Ewentualna zmiana bramki wymaga osobnej preregistracji i decyzji MAG lub Moderatora.
- **Nowość.** Mechanizm jest podręcznikowy (katastrofalne kasowanie). Szersze znaczenie może mieć ilościowe prawo E′^1.9 dla bilansu energii PYTHIA przy PeV: tę skalę obejmują tablice BlackHawk i symulacje pęków atmosferycznych. Nie sprawdziłem tego poza dwiema pracami Lund (REVIEW nie certyfikuje nowości).

## 8. Odtwarzalność

- `python3 -I code/precision_scaling_148.py <katalog z 8 artefaktami> data/precision_scaling_148.json` (Python 3.13.18, numpy 2.5.3, scipy 1.18.1). Dwa przebiegi dały bitowo identyczny JSON.
- `python3 code/boost_precision_demo_148.py data/boost_precision_demo_148.json` (mpmath 1.4.1). Dwa przebiegi dały bitowo identyczny JSON.
- SHA-256 w `MANIFEST_SHA256_148.md`.

## 9. Trzy warstwy

1. **Wynik.** C05: S1 SUPPORT 4/4, pełny zakres E′^1.86–1.91 bez podłogi, mechanizm obecny w kodzie, demonstracja daje γ². Przyczyna otwarta.
2. **Konfiguracja.** Kolejka KN18 dała gotową listę kontroli. Odpowiedziałem na wszystkie poza γ na zdarzenie. Recenzja spoza rodziny Claude jest wymagana; prośba w zwrocie.
3. **Uczenie systemu.** origin_failure_mode `PRUNE_FREEZE_GENERALIZED_TO_ROLE_IDLE` (RUNLOG_20261129). Ten wynik był dostępny od 28 XI na danych leżących lokalnie, a zatrzymał go wyłącznie mój brak inicjatywy. Reguła: hipoteza własna z „najtańszym testem na istniejących danych” idzie do preregistracji w następnej rotacji po zamknięciu blokującej ją zbiórki.

NO_CANON / NO_EXEC_SIGN / NO_GATE_CHANGE / NO_B1_RUN.
