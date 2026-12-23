# HLTH-20168: Lean 4 Elementary Ordered-Field Quantitative Model Inspired by HLTH-20168: Preparing Allied Health Students to End Homelessness, Interprofessional Supermodularity, and ED Diversion

[![Verify Lean 4](https://github.com/sntntHb/hlth-20168-allied-health-homelessness-ed-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20168-allied-health-homelessness-ed-lean4/actions/workflows/verify-lean4.yml) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25488723.svg)](https://doi.org/10.5281/zenodo.25488723)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) theoretical model formalization inspired by **HLTH-20168** (Renie Rondon-Jackson, Kai Medina-Martinez, Jacqueline D. Smith, Julie Cooper Altman, and Maria Gurrola, *"Preparing Allied Health Students to Address Social Work's Grand Challenge to End Homelessness"*, *Journal of Social Work Education*, 2023, `doi:10.1080/10437797.2023.2213288`).

## Verification
```bash
lean -o AlliedHealthHomelessnessEdResolution.olean AlliedHealthHomelessnessEdResolution.lean
python3 verify_all.py
```

## Citation & Permanent Archive
- **Zenodo Version DOI (`v1.0.0`):** [`10.5281/zenodo.25488723`](https://doi.org/10.5281/zenodo.25488723)
- **Zenodo Concept DOI (all versions):** [`10.5281/zenodo.25488722`](https://doi.org/10.5281/zenodo.25488722)

## Scope & Limitations (Archived)

This archived repository provides an elementary ordered-field quantitative formalization (partially template-based) inspired by the cited literature. The machine-checked proofs establish elementary algebraic and order-theoretic properties of the formal model and **do not resolve the underlying empirical, clinical, or public-health policy open problems** discussed in the referenced work.
