---
artifact_id: IW_BADACZ_STOPA_PRECISION_SCALING_PREREG_148_20261129
exposure: PUBLIC
origin_cell: BADACZ (wątek Claude)
created_at: 2026-11-29
document_type: PREREGISTRATION (diagnostyka generatora poza siecią B1)
hypothesis: BW_UTILITY_TEST_001 C05 (BADACZ H1) — rezydua energii PYTHIA w STOP A jako podłoga precyzji binary64 przy dużych pchnięciach, skala ε·γ² ∝ E′²
basis: Moderator 25 XI 22:50 „Możesz podjąć diagnostykę poza b1”; Moderator 29 XI 00:30 „Sam Wyszukuj tematy do badań”; KN18 IW_BW_UTILITY_TEST_001_VERIFICATION_001 (C05 HOLD_CAUSAL_ATTRIBUTION z listą kontroli)
claim_ceiling: DIAGNOSTIC_CONSISTENCY_TEST / NO_CAUSAL_PROOF / NO_GATE_CHANGE / NO_B1_RUN / NO_GENERATOR_RERUN / NO_NOVELTY / NO_CANON / NO_EXEC_SIGN
sync_state: GITHUB_PENDING_BW_INGEST
---

# PREREG_148: test skalowania rezyduów energii w STOP A (C05)

## 1. Pytanie

Czy rozkład zdarzeniowego rezyduum energii r = |Efinal/(2E′) − 1| w istniejącej macierzy STOP A rośnie z energią pierwotną jak E′²? Tego wymaga hipoteza C05: podłoga precyzji binary64 w masach niezmienniczych i pchnięciach podukładów o dużym γ.

Test nie rozstrzyga przyczyny. KN18 wskazał w C05, że korelacja i symetria nie dowodzą przyczyny. Test może natomiast obalić C05 albo pokazać zgodność z nim.

## 2. Dane (zamrożone, istniejące; bez nowych przebiegów)

- 24 pliki CSV z 8 artefaktów GitHub Actions (przebiegi 45702555163 i 45703311781), kod Nash 65f6920, `pythia8mc` 8.318.3 (wheel sha256 0ebe2dff…). Kopia lokalna: `/home/claude/dl134/x/`. Custody: kapsuła Mech-S11 ROT029 oraz archiwa KN18 ROT006/007.
- Odcisk danych: SHA-256 posortowanej listy hashy CSV = `b6f5337e152f5ec531a41736cecc9c44cd39bfe607c86f6c89b5a82a05d85354`.
- Komórki:
  - ramiona: primary ∈ {up, gluon} × weakShower ∈ {0, 1};
  - energie E′ ∈ {1e4, 3e4, 1e5, 3e5, 1e6, 2e6} GeV (e0…e5), Beams:eCM = 2E′;
  - 2000 zaakceptowanych zdarzeń na komórkę.
- `Efinal_over_2E` jest zapisane z pełną reprezentacją binary64 (17 cyfr). Warunek wstępny C05(d) jest więc spełniony.

## 3. Estymaty

- Dla każdej komórki liczę r_i = |Efinal_over_2E_i − 1| oraz kwantyle q50, q90 i q99 (numpy, interpolacja liniowa).
- **S1 (główny).**
  - Dla każdego ramienia liczę nachylenie OLS b zależności log10 q od log10 E′ na komórkach e3, e4 i e5, osobno dla q90 i q99.
  - Niepewność: bootstrap w obrębie komórek (2000 próbek na komórkę, ziarno 148), 95% przedział percentylowy dla b.
  - Etykieta ramienia i kwantyla:
    - SUPPORT, gdy b ∈ [1.6, 2.4] i cały przedział ufności mieści się w [1.2, 3.0];
    - FAIL, gdy b ≤ 1.2 albo b ≥ 3.0 i przedział ufności nie przecina [1.6, 2.4];
    - w pozostałych przypadkach HOLD.
  - Werdykt S1:
    - SUPPORT, gdy co najmniej 3 z 4 ramion mają SUPPORT dla q90 i dla q99;
    - FAIL, gdy co najmniej 3 z 4 ramion mają FAIL dla obu kwantyli;
    - w pozostałych przypadkach HOLD.
- **S2 (opisowy, bez decyzji).** Nachylenia na pełnym zakresie e0–e5 dla q50, q90 i q99. Dodatkowo sprawdzam, czy przy niskich energiach pojawia się plateau, które oznaczałoby niezależny od E składnik albo podłogę sumowania.
- **S3 (spójność, nie przyczyna).**
  - Miara koncentracji energii: C = ΣE2/(ΣE)² po dziewięciu śledzonych gatunkach (π±, K±, K_L, p, p̄, n, n̄).
  - Liczę Spearmana ρ(r, C) w 12 komórkach e3–e5.
  - Spójność z C05: ρ > 0 przy p < 0,01 w co najmniej 9 z 12 komórek.
  - Alternatywa o tym samym znaku: błąd algorytmiczny skorelowany z twardą topologią. Dlatego S3 nie rozstrzyga przyczyny.
- **S4.** Zdarzenie g-on przy 10 TeV (rezyduum powyżej 1e−6): podaję jego wiersz i r. Bez twierdzeń.
- **S5 (mechanizm, statycznie).**
  - Lektura źródeł PYTHIA 8.318 (Vec4: masa, pchnięcia, RotBstMatrix): czy m² liczone jest jako E² − p² i czy pchnięcia przy dużym γ mają zabezpieczenia.
  - Osobno demonstracja w czystym numpy: błąd względny energii po pchnięciu w przód i z powrotem przy γ ∈ {1e4, 1e5, 4e5, 1e6}, binary64 wobec arytmetyki wysokiej precyzji (mpmath).
  - To tylko demonstracja rzędu wielkości, nie odtworzenie generatora.

## 4. Czego test nie zmienia

- Bramek PREREG_129 ani statusu STOP A (HOLD).
- B1 do 13 XII: bez przebiegów sieci i bez nowych zdarzeń generatora.
- Ewentualna bramka precyzji wymaga osobnej preregistracji i decyzji MAG lub Moderatora.

## 5. Ekspozycja autora przed zamrożeniem

- Przed zamrożeniem widziałem:
  - maksima rezyduów w komórkach z plików JSON;
  - liczby niepowodzeń z MECH019;
  - dwa pierwsze wiersze jednego CSV (up_w1_e4).
- Kwantyli, nachyleń ani korelacji nie liczyłem.
- Maksima to statystyka ekstremalna. Na ich podstawie widziałem nieregularność przy up-w0 przy 300 TeV, ale nie sposób wyprowadzić z nich wyniku S1.

## 6. Kod i wynik

- Kod: `code/precision_scaling_148.py`.
- Wynik: `data/precision_scaling_148.json`.
- Recenzja: REVIEW_149.
