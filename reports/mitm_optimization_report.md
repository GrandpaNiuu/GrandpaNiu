# MITM Optimization Report

- Scope: final Fusion `[MITM]` compile output only.
- Guarantee: exact duplicates are removed, and exact tokens may be compacted only when an existing canonical wildcard preserves the same matcher coverage.
- Boundary: Script, URL Rewrite, Header Rewrite, Body Rewrite, Map Local and Rule sections are not rewritten by this stage.
- Reduction policy: no wildcard is created or removed; wildcard range reduction remains disabled.

## Summary

- generated_at: `2026-12-22T07:30:34.983105+08:00`
- mode: `equivalent`
- baseline hostname tokens: `2054`
- baseline unique hostname tokens: `1237`
- normalized hostname tokens: `1192`
- same normalized hostname set: `False`
- same MITM coverage under matcher contract: `True`
- matcher contract: `shadowrocket-mitm-suffix-wildcard-v1`
- non-MITM semantic fingerprint: `809e9356ecfa5f9e18e8a7dd943c9e9b63e91a1bb17db167f9f9f8fa03dc592d`
- non-MITM fingerprint lines: `2763`
- wildcard count before: `34`
- wildcard count after: `34`
- strict duplicate tokens removed: `817`
- proved wildcard reductions: `0`
- attempted wildcard reductions: `0`
- semantically redundant exact tokens removed: `45`
- attempted semantically redundant removals: `45`
- opaque retained count: `168`
- reductions disabled by missing matcher proof: `0`
- wildcard range reductions kept disabled: `34`
- fallback: `False`
- fallback reason: `none`

## Coverage Validation

- passed: `True`
- deep features: `1567`
- resolvable features: `1399`
- opaque features: `168`
- baseline uncovered features: `43`
- reasons: `none`

## Source Trace

- Full per-host source trace and compiled-section feature fingerprints are written to `reports/mitm_optimization_report.json`.
- Equivalent compaction evidence records both the exact-token source and the covering-wildcard source in the JSON report.
- This report does not claim every client behavior is globally proven; it states equivalence under the named repository matcher contract.
- Any hostname or dependency that cannot be proven safe is kept in the output.
