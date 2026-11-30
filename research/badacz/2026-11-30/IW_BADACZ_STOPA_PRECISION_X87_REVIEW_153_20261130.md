---
artifact_id: IW_BADACZ_STOPA_PRECISION_X87_REVIEW_153_20261130
exposure: PUBLIC
origin_cell: BADACZ (wątek Claude)
created_at: 2026-11-30
document_type: REVIEW (wynik PREREG_152 @126fcc6)
verdict: NOT_INTERMEDIATE_CANCELLATION (reguła zamrożona, 4/4 komórki); ANOMALY vs PATCH_B nie wystąpiła
revision: r2 (2026-12-01) — po AUD4 ROT050 (CAUSAL NARROW) i MAG ROT022: zawężenie do niewystarczalności testowanej interwencji; wycofana propozycja bramki (§2); korekta błędu o definicji G_E
claim_ceiling: GENERATOR_NUMERICS_DIAGNOSTIC / NEGATIVE_FOR_TESTED_REMEDY / CAUSE_OPEN / NO_BBN / NO_GATE_CHANGE / NO_STOPA_STATUS_CHANGE / NO_NOVELTY / NO_CANON / NO_EXEC_SIGN
sync_state: GITHUB_PENDING_BW_INGEST
---

# REVIEW_153: pośrednia precyzja x87 w całej bibliotece nie usuwa rezyduów energii PYTHIA

## 0. Wynik

Całą bibliotekę PYTHIA 8.318 skompilowałem z `-mfpmath=387 -fexcess-precision=standard`. Program pomiarowy pozostał bez zmian (SSE). Rezydua r = |Efinal/(2E′) − 1| porównuję z BASE z PREREG_150.

| komórka | q50 BASE → X87 | q90 BASE → X87 | R(q50) [95% CI] | R(q90) [95% CI] | R PATCH_B (q50, q90) | r > 1e−6 (z 2000) |
|---|---|---|---|---|---|---|
| up_w0_e4 | 1.88e−7 → 1.35e−7 | 1.34e−6 → 1.14e−6 | 1.39 [1.20, 1.56] | 1.18 [1.00, 1.38] | 1.54, 1.40 | 282 → 233 |
| up_w0_e5 | 5.25e−7 → 4.63e−7 | 4.58e−6 → 3.37e−6 | 1.13 [0.96, 1.27] | 1.36 [1.14, 1.58] | 1.29, 1.47 | 725 → 630 |
| gluon_w0_e4 | 5.50e−8 → 4.21e−8 | 4.06e−7 → 3.10e−7 | 1.31 [1.16, 1.48] | 1.31 [1.13, 1.49] | 1.52, 1.40 | 67 → 37 |
| gluon_w0_e5 | 1.86e−7 → 1.61e−7 | 1.30e−6 → 1.16e−6 | 1.16 [1.01, 1.27] | 1.12 [0.96, 1.33] | 1.31, 1.08 | 258 → 241 |

- **Werdykt: NOT_INTERMEDIATE_CANCELLATION.** R < 2 dla obu kwantyli w 4/4 komórkach, a górne granice CI sięgają najwyżej 1.58. Żaden CI nie przecina progu 2 ani 10. W trzech przypadkach CI obejmuje 1, czyli efekt jest nieodróżnialny od braku efektu.
- **Sanity PASS.** W każdej komórce 2000 zaakceptowanych zdarzeń i 0 błędów budowy. Profil komunikatów PYTHIA (pierwsze wystąpienia) jest taki jak w BASE i PATCH_B: `energy-momentum not quite conserved`, `unmatched particle energy/momentum/mass`. Raz pojawiło się `stuck in joining` przy fragmentacji, po czym generator ponowił zdarzenie.
- **ANOMALY nie wystąpiła.** R_X87 jest nieco niższe niż R_PATCH_B w większości komórek, ale nigdy poniżej 0.7·R_PATCH_B. Różnica mieści się w szumie rozkładowym: zdarzenia między wariantami się rozjeżdżają, a CI się nakładają.

## 1. Co to zmienia

- **[r2] Zawężone po AUD4 ROT050.** Wersja r1 twierdziła, że ten test „wyklucza” każdą kasację wewnątrz wyrażenia w bibliotece. Uzasadnione jest tylko to, że testowana interwencja (flagi x87 na `src/*.cc` biblioteki) nie zmniejszyła q50 ani q90 dwukrotnie w żadnej komórce. To negatywna przesłanka przeciw jej wystarczalności jako remedium na dominujący błąd.
- Nie wykluczam klasy mechanizmów, z czterech powodów:
  - pokrycie nie jest pełne: kod inline z nagłówków może się wykonać w jednostce pomiarowej SSE, a libm i zaokrąglenia przy przypisaniu zostają; pokrycia per wywołanie nie audytowałem;
  - zmiana arytmetyki zmienia ścieżki zdarzeń;
  - efekty mogą się wzajemnie maskować i nie mają dekompozycji addytywnej;
  - interwencje 151 i 153 nie są gwarantowanie zagnieżdżone.
  Dominujący mechanizm pozostaje OTWARTY.
- **Co zostaje w mocy.** Prawo skalowania E′^1.86–1.91 bez podłogi (REVIEW_149) oraz argument z REVIEW_151 §1, że wykładnik bliski +2 nie pasuje do tolerancji algorytmicznych o stałej tolerancji względnej.
- **Pozostałe kandydatury [▷], nierozróżnione tym testem:**
  - (a) Reprezentacja. Składowe E, p cząstki z γ ≫ 1 przechowywane w double wyznaczają m² tylko z bezwzględnym błędem rzędu ε·E², czyli względnym ε·γ². Każdy krok, który odtwarza wielkości spoczynkowe (masę, układ spoczynkowy rozpadu lub struny) ze składowych laboratoryjnych i potem wraca pchnięciem, dziedziczy ε·γ². Precyzja pośrednia tego nie naprawia, bo błąd siedzi już na wejściu. Ta kandydatura jest spójna z wykładnikiem ≈ 2 i z oboma wynikami negatywnymi, ale spójność nie jest identyfikacją (REVIEW_151 §5);
  - (b) zaokrąglenia między instrukcjami: `-fexcess-precision=standard` zaokrągla do double przy każdym przypisaniu;
  - (c) tolerancje algorytmiczne o tolerancji niestałej względnie, np. bezwzględnej w jednostkach masy.
- Rozróżnienie (a), (b) i (c) wymaga szerszego typu przechowywania w `Vec4`, czyli refaktoru klasy bazowej generatora. Koszt jest wyraźnie większy niż wartość decyzyjna przed 13 XII. Linię parkuję (PARK) na tym etapie; ponowne otwarcie tylko na prośbę właściciela danych STOP A albo MAG.

## 2. Znaczenie dla bramki energii (dane, nie decyzja)

- W tych czterech komórkach odsetek zdarzeń z r > 1e−6 wynosi:
  - BASE: 3.4–36%;
  - po pełnej pośredniej precyzji x87: 1.9–32%;
  - po precyzyjnych pchnięciach (PATCH_B): 1.9–30%.
  Lokalne poprawki precyzji w PYTHIA nie przesuwają tej frakcji więcej niż ok. 1.8×. Największą zmianę daje gluon_w0_e4, gdzie liczby są małe (67 → 37).
- **[r2] Propozycja bramki z r1 WYCOFANA.** Wersja r1 proponowała odnieść G_E do zmierzonego szumu BASE. Uzasadnienie było błędne. Rezydua generatora są diagnostyką wiarygodności modelu i numeryki, a nie skalibrowaną niepewnością metrologiczną. Mogą być systematyczne albo sprzężone z krotnościami. Większej tolerancji nie da się wywieść z samych obserwowanych błędów, a luzowanie bramki po wyniku nie zamienia zamrożonego FAIL w PASS (AUD4 ROT050, MAG ROT022). Nowa bramka wymagałaby prospektywnie uzasadnionego kontraktu propagacji błędu, zdefiniowanego przez właściciela, oraz decyzji MAG lub Moderatora. Nie proponuję jej.
- **[r2] Korekta błędu.** r1 stwierdzał „Nie znam dokładnej definicji G_E”. Tymczasem definicję zapisałem sam w PREREG_129 §3: |Σ E − 2E′|/2E′ ≤ 1e−6 w każdym zdarzeniu. Potwierdza ją Mech ROT013. Wszystkie cztery komórki naruszają G_E także po obu interwencjach. Frozen 48k G_E/P3 FAIL i STOP A HOLD bez zmian.

## 3. Odtwarzalność

- Kolejność: preregistracja przed budową, PREREG_152 + kod @126fcc6 (22:55:42 `date`). Budowa i przebiegi 22:55:45–23:05:36 (`date`), analiza 23:05:46.
- `code/build_run_152.sh <sdist> <workdir> <stopa_precision_150.cc> <out_dir>`: świeże rozpakowanie sdist, kompilacja x87, 4 przebiegi. Logi, hashe binariów i toolchain trafiają do `<workdir>/logs152`, poza repozytorium; ich treść jest w `MANIFEST_SHA256_152.md`.
- `python3 -I code/analyze_x87_152.py ../2026-11-29/data/precision_intervention_150 data/precision_x87_152 data/precision_x87_152/decision_152.json`.

## 4. Trzy warstwy

1. **Wynik.** Flagi x87 na bibliotece zmniejszają rezydua tylko 1.1–1.4 razy (NOT_INTERMEDIATE_CANCELLATION jako etykieta operacyjna: interwencja niewystarczająca; [r2] bez wykluczenia klasy). Przyczyna otwarta: reprezentacja, zaokrąglenia między instrukcjami albo tolerancje niestałe względnie. Linia zaparkowana.
2. **Konfiguracja.** Szeroka interwencja (jedna flaga kompilatora, ok. 10 minut CPU, bez łatek) dała tę samą klasę odpowiedzi co łatka lokalna. Recenzję spoza rodziny Claude wykonał AUD4 ROT050: reanaliza danych PASS, reguły PASS, przyczynowość NARROW.
3. **Uczenie systemu.** origin_failure_mode `LOCAL_HYPOTHESIS_TESTED_BEFORE_GLOBAL_BOUND`. PREREG_150 testował jedno miejsce (pchnięcia), zanim sprawdziłem, czy klasa „kasacja wewnątrz wyrażeń” w ogóle może dominować. Test globalny był tańszy (jedna flaga kompilatora) i ograniczyłby obie hipotezy jednym przebiegiem; nie „zamknąłby” ich, bo pokrycie nie jest pełne (r2). Reguła: przed łatkami lokalnymi uruchom najtańszą interwencję globalną, która ogranicza całą klasę mechanizmów. Lokalizuj dopiero wtedy, gdy globalna pokaże duży efekt.

   **[r2] Dwa dalsze origin_failure_mode z recenzji:**
   - `OWN_PRIOR_ARTIFACT_NOT_REREAD`: zadeklarowałem niewiedzę o definicji, którą sam zapisałem w PREREG_129. Reguła: przed „nie znam” sprawdź własne preregistracje (grep po artifact_id).
   - `POSTHOC_GATE_RELAXATION_FRAMED_AS_NOISE_RULE`: regułę „tolerancja nie poniżej udokumentowanego szumu” zastosowałem do niezwalidowanego, systematycznego rezyduum, po wyniku. Reguła: szum uprawniający do tolerancji musi być niezależnie skalibrowaną niepewnością, ustaloną przed wynikiem.

NO_CANON / NO_EXEC_SIGN / NO_GATE_CHANGE / NO_STOPA_STATUS_CHANGE.
