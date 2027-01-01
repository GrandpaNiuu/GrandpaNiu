# MITM Optimization Report

- Scope: final Fusion `[MITM]` compile output only.
- Guarantee: exact duplicates are removed, and exact tokens may be compacted only when an existing canonical wildcard preserves the same matcher coverage.
- Boundary: Script, URL Rewrite, Header Rewrite, Body Rewrite, Map Local and Rule sections are not rewritten by this stage.
- Reduction policy: no wildcard is created or removed; wildcard range reduction remains disabled.

## Summary

- generated_at: `2027-01-02T06:49:10.126030+08:00`
- mode: `equivalent`
- baseline hostname tokens: `2054`
- baseline unique hostname tokens: `1236`
- normalized hostname tokens: `1191`
- same normalized hostname set: `False`
- same MITM coverage under matcher contract: `True`
- matcher contract: `shadowrocket-mitm-suffix-wildcard-v1`
- non-MITM semantic fingerprint: `bd3133c3ae4c42de748ae377c66cb8638eedec1f61191e4d632716d8f0648507`
- non-MITM fingerprint lines: `2031`
- wildcard count before: `35`
- wildcard count after: `35`
- strict duplicate tokens removed: `818`
- proved wildcard reductions: `0`
- attempted wildcard reductions: `0`
- semantically redundant exact tokens removed: `45`
- attempted semantically redundant removals: `45`
- opaque retained count: `152`
- reductions disabled by missing matcher proof: `0`
- wildcard range reductions kept disabled: `35`
- fallback: `False`
- fallback reason: `none`

## Coverage Validation

- passed: `True`
- deep features: `777`
- resolvable features: `625`
- opaque features: `152`
- baseline uncovered features: `42`
- reasons: `none`

## Source Trace

- Full per-host source trace and compiled-section feature fingerprints are written to `reports/mitm_optimization_report.json`.
- Equivalent compaction evidence records both the exact-token source and the covering-wildcard source in the JSON report.
- This report does not claim every client behavior is globally proven; it states equivalence under the named repository matcher contract.
- Any hostname or dependency that cannot be proven safe is kept in the output.
