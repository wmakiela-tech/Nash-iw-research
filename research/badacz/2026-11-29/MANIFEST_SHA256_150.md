---
artifact_id: IW_BADACZ_MANIFEST_SHA256_150_20261130
exposure: PUBLIC
document_type: REPRODUCTION_MANIFEST
claim_ceiling: CUSTODY_ONLY
sync_state: GITHUB_PENDING_BW_INGEST
---

# Manifest SHA-256 dla PREREG_150 i REVIEW_151

```
942533fbf33d0c6a9608dbe420b3efa573a30f4cd31b0f2fccf9cb2751f8ece0  pythia8mc-8.318.3.tar.gz (sdist PyPI)
b6f5337e152f5ec531a41736cecc9c44cd39bfe607c86f6c89b5a82a05d85354  (odcisk 24 CSV STOP A, kontrola budowy)
72ab00a0ffd03d4f2b8fedea91e73f2294f132f183f3c4b1f7bf874e74390b3d  code/build_run_150.sh
0d112e135c74aca164bd1aba9c8083fe36a94e4fd50794f9cc08dad58863be01  code/patch_basics_150.py
c14d92b6746d5b61d7bee4e192d573dfb84703d1664f26d209d8ec614a4c36f8  code/stopa_precision_150.cc
67fe762d8259a635aa62ea2f9c1ba00fba1972ac76a6285e050a99eab8ebebe8  code/analyze_intervention_150.py
a02888b98617662fc7bc25206b7ec5c04e48ae8731245ae87192fa698a42024c  data/precision_intervention_150/base_gluon_w0_e4.csv
7f6dfc15b69e9de329d23c104c44c32e6840737986db2f3f9bd5386ed9c6a891  data/precision_intervention_150/base_gluon_w0_e5.csv
e61780669234794adf308dc158976b0d2ec3251f6f08596032b8192eb77315d7  data/precision_intervention_150/base_up_w0_e4.csv
a766ceed81396d96ca6b2585c271985ee40cce32b2733bb230682cd960aa4832  data/precision_intervention_150/base_up_w0_e5.csv
8b24b4768877c86e2d0b7785dc448a0665a5633fd0a6c323711d77379c9a1ca4  data/precision_intervention_150/patch_gluon_w0_e4.csv
1147d0da2145a83c1764c4db62dc2536d6c881e8ba36b8726d8128b57bd97781  data/precision_intervention_150/patch_gluon_w0_e5.csv
6474616f0d6578a209a40d10e6e1a07c08e08f04fc57571c68b3a60896c24e16  data/precision_intervention_150/patch_up_w0_e4.csv
1ec9ae636adacaa4e272bd5b5690bfb263d6f7cadaa24319b8116d1479ddb025  data/precision_intervention_150/patch_up_w0_e5.csv
8e688fbdececc63990d6d4d6fe27698ce55e3069927723f1a745c82e8116ce48  data/precision_intervention_150/decision_150.json
ac118975306281962590266d8b64b170cf156507bf875038c848ae0030cb8714  IW_BADACZ_STOPA_PRECISION_INTERVENTION_PREREG_150_20261129.md
2376b957580f36b0cee11c0c8ddedf523c52772770eabb055c03cc77fb1fc4c7  IW_BADACZ_STOPA_PRECISION_INTERVENTION_REVIEW_151_20261130.md
```

- Toolchain: g++ (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0; flagi -O2 -std=c++17 -fPIC; x86-64, 2 rdzenie.
- Budowa i przebiegi: 30 XI, 22:36–22:48 (`date`).
- Pierwsza próba budowy (22:33) przerwała się na braku makra XMLDIR w Pythia.cc. Poprawiłem wyłącznie skrypt budowy; obiekty usunąłem i zbudowałem od nowa. Łatka, program i reguła decyzji pozostały bez zmian.

## Binaria (lokalne, poza repozytorium)
```
30ed0a529714b229e94f690ee6fd43ef8b8ab3066d0767ca4f0c1cb4110d73ef  <workdir>/obj_base/Basics.o
08cde79dbd30eaaa30adaa6525ce80ebf109868cf7c639bd47fe87ea91e2574c  <workdir>/obj_patch/Basics.o
5b9a28f63641646b7ec21c30e549d820ca504677e42d02e48e10b58d78894c76  <workdir>/run_base
bcd290d92345f596ea82cb7fa13d82e086843adb79708c3e37a992eb1d3ae3b8  <workdir>/run_patch
```

## Liczniki przebiegów
```
BASE:
up_w0_e4 accepted=2000 failed=0 rejected=0
up_w0_e5 accepted=2000 failed=0 rejected=0
gluon_w0_e4 accepted=2000 failed=0 rejected=0
gluon_w0_e5 accepted=2000 failed=0 rejected=0
PATCH_B:
up_w0_e4 accepted=2000 failed=0 rejected=0
up_w0_e5 accepted=2000 failed=0 rejected=0
gluon_w0_e4 accepted=2000 failed=0 rejected=0
gluon_w0_e5 accepted=2000 failed=0 rejected=0
```

- `build_run_150.sh` zapisuje w katalogu danych także `run_log_*.txt`, `binaries_sha256.txt` i `toolchain.txt`. Nie są commitowane, bo bramka publikacji wymaga metadanych w plikach .txt. Ich treść merytoryczna (hashe binariów, toolchain, liczniki) jest powyżej.
