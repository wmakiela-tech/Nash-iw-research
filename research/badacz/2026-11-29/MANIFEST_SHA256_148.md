---
artifact_id: IW_BADACZ_MANIFEST_SHA256_148_20261129
exposure: PUBLIC
document_type: REPRODUCTION_MANIFEST
claim_ceiling: CUSTODY_ONLY
sync_state: GITHUB_PENDING_BW_INGEST
---

# Manifest SHA-256 dla PREREG_148 i REVIEW_149

Dane wejściowe nie leżą w tym repozytorium. To 24 pliki CSV z 8 artefaktów GitHub Actions (przebiegi 45702555163 i 45703311781; custody: kapsuła Mech-S11 ROT029 oraz archiwa KN18 ROT006/007). Odcisk całości to SHA-256 wyjścia `sha256sum */*.csv` w katalogu z artefaktami.

```
b6f5337e152f5ec531a41736cecc9c44cd39bfe607c86f6c89b5a82a05d85354  (odcisk 24 CSV)
942533fbf33d0c6a9608dbe420b3efa573a30f4cd31b0f2fccf9cb2751f8ece0  pythia8mc-8.318.3.tar.gz (sdist PyPI, tylko lektura źródeł)
b2da2d0dcdd1ff371afcd3b503805df436778fe5c9d870127134918b975cbf6d  code/precision_scaling_148.py
aeba983322cc1274f5c5164d84ec24194ee771023d572ef2935c33f021d5d8cf  code/boost_precision_demo_148.py
9a050566dd7adf3ed8963ed30fadbd69b808342dc739d87061551cbf39fa7acd  data/precision_scaling_148.json
5d5a51afb41d590f5fb515f006f5bb38eaf392ee09ef2de1393a784315be7e39  data/boost_precision_demo_148.json
c8474412ac79bd6f7c57ea4a3eca377d90fe330be6c6643b9156e1382460995b  IW_BADACZ_STOPA_PRECISION_SCALING_PREREG_148_20261129.md
2f284c15d7b7f0db8625bf13f7742660f540abcd3c49118b3813d6e3c3fb602d  IW_BADACZ_STOPA_PRECISION_SCALING_REVIEW_149_20261129.md
```

- Środowisko: Python 3.13.18, numpy 2.5.3, scipy 1.18.1, mpmath 1.4.1.
- Oba skrypty uruchomiłem dwukrotnie; oba JSON wyszły bitowo identyczne (przed 00:37:54, `date`).
- Preregistracja zamrożona w commicie c71b51e, przed jakimkolwiek obliczeniem kwantyli.
- Nie było przebiegów generatora ani sieci BBN. Kod źródłowy PYTHIA tylko przeczytałem; demonstracja to port jednej funkcji (Vec4::bst).
- r2 (30 XI): REVIEW_149 dostało notę o wyniku REVIEW_151; hash zaktualizowany. Wersja r1 jest przypięta w commicie 672da23.
