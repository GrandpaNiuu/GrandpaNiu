# MITM Optimization Report

- Scope: final Fusion `[MITM]` compile output only.
- Guarantee: exact duplicates are removed, and exact tokens may be compacted only when an existing canonical wildcard preserves the same matcher coverage.
- Boundary: Script, URL Rewrite, Header Rewrite, Body Rewrite, Map Local and Rule sections are not rewritten by this stage.
- Reduction policy: no wildcard is created or removed; wildcard range reduction remains disabled.

## Summary

- generated_at: `2027-01-01T00:28:09.196901+08:00`
- mode: `equivalent`
- baseline hostname tokens: `2053`
- baseline unique hostname tokens: `1236`
- normalized hostname tokens: `1191`
- same normalized hostname set: `False`
- same MITM coverage under matcher contract: `True`
- matcher contract: `shadowrocket-mitm-suffix-wildcard-v1`
- non-MITM semantic fingerprint: `6434aad66b47f9ae30dc46a3de62b9be1dd2597030a34f0ef07e437dae3b5c06`
- non-MITM fingerprint lines: `2765`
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
- deep features: `1569`
- resolvable features: `1401`
- opaque features: `168`
- baseline uncovered features: `43`
- reasons: `none`

## Source Trace

- Full per-host source trace and compiled-section feature fingerprints are written to `reports/mitm_optimization_report.json`.
- Equivalent compaction evidence records both the exact-token source and the covering-wildcard source in the JSON report.
- This report does not claim every client behavior is globally proven; it states equivalence under the named repository matcher contract.
- Any hostname or dependency that cannot be proven safe is kept in the output.
