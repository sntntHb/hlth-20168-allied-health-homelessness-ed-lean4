# HLTH-20168: Pure Lean 4 Formal Resolution of HLTH-20168: Preparing Allied Health Students to End Homelessness, Interprofessional Supermodularity, and ED Diversion

[![Verify Lean 4](https://github.com/sntntHb/hlth-20168-allied-health-homelessness-ed-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20168-allied-health-homelessness-ed-lean4/actions/workflows/verify-lean4.yml)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) formalization addressing **HLTH-20168** (Renie Rondon-Jackson, Kai Medina-Martinez, Jacqueline D. Smith, Julie Cooper Altman, and Maria Gurrola, *"Preparing Allied Health Students to Address Social Work's Grand Challenge to End Homelessness"*, *Journal of Social Work Education*, 2023, `doi:10.1080/10437797.2023.2213288`).

## Verification
```bash
lean -o AlliedHealthHomelessnessEdResolution.olean AlliedHealthHomelessnessEdResolution.lean
python3 verify_all.py
```
