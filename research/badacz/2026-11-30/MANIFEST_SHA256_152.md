---
artifact_id: IW_BADACZ_MANIFEST_SHA256_152_20261130
exposure: PUBLIC
document_type: REPRODUCTION_MANIFEST
claim_ceiling: CUSTODY_ONLY
sync_state: GITHUB_PENDING_BW_INGEST
---

# Manifest SHA-256 dla PREREG_152 i REVIEW_153

```
942533fbf33d0c6a9608dbe420b3efa573a30f4cd31b0f2fccf9cb2751f8ece0  pythia8mc-8.318.3.tar.gz (sdist PyPI)
c14d92b6746d5b61d7bee4e192d573dfb84703d1664f26d209d8ec614a4c36f8  ../2026-11-29/code/stopa_precision_150.cc (program, bez zmian)
8e688fbdececc63990d6d4d6fe27698ce55e3069927723f1a745c82e8116ce48  ../2026-11-29/data/precision_intervention_150/decision_150.json (BASE i PATCH_B; CSV w MANIFEST_SHA256_150.md)
69aeaebedbc4d66ce3a1980955892e5ea38aa5c51ae716227c050a7e492a2b14  code/build_run_152.sh
9993bb2bc3f21a669266c5e76f6c92a10db0fb8255bebcdce3ed3f4d16ba93e2  code/analyze_x87_152.py
ef2c126c7168610ad046b6abd829cb57336e14768d6767c5a4f2131d7c924315  data/precision_x87_152/x87_up_w0_e4.csv
3409b990314ed09bede737ffc697795d7f93f5c7902cdaa11e7c276d5771e02b  data/precision_x87_152/x87_up_w0_e5.csv
289ffa3591785d6945482141ba47d0ad4a3922dc70802cf283de8443a12bad17  data/precision_x87_152/x87_gluon_w0_e4.csv
1280b6e225b545d8985af825dbe2815f6d378d4e02940413b66425608805aeb7  data/precision_x87_152/x87_gluon_w0_e5.csv
dae1423990d9802a2b0e36272093e47201eaa8cc4e017061e2279b9d9964db08  data/precision_x87_152/decision_152.json
4da021e149ac35def9acaa4baa2e8533ed409f6618c786dec3421b5308a7c4e0  IW_BADACZ_STOPA_PRECISION_X87_PREREG_152_20261130.md
31aedda0787bfe5b7788e8175b6a10427896f86b83dc23d735037703446f076f  IW_BADACZ_STOPA_PRECISION_X87_REVIEW_153_20261130.md
```

- Toolchain: g++ (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0; flagi biblioteki: `-O2 -std=c++17 -fPIC -w -mfpmath=387 -fexcess-precision=standard`; program pomiarowy: `-O2 -std=c++17 -fPIC -w` (SSE); x86-64, 2 rdzenie.
- Budowa i przebiegi: 30 XI, 22:55:45–23:05:36 (`date`). Preregistracja i kod: commit 126fcc6, przed budową.

## Binaria (lokalne, poza repozytorium)
```
f68cc2f05c670f849ac6f676c00974de02eb871dffc9df0be0238f3d1de5c1ea  <workdir>/obj_x87/Basics.o
4cfe10a1cade97748dbbcdddcd55031a6b07e07593609bd02fc64094ff2558b6  <workdir>/run_x87
```

## Liczniki przebiegów
```
up_w0_e4 accepted=2000 failed=0 rejected=0
up_w0_e5 accepted=2000 failed=0 rejected=0
gluon_w0_e4 accepted=2000 failed=0 rejected=0
gluon_w0_e5 accepted=2000 failed=0 rejected=0
```

- `build_run_152.sh` zapisuje logi, hashe binariów i toolchain w `<workdir>/logs152`, poza repozytorium. Ich treść merytoryczna jest powyżej.
