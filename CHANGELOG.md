# Changelog

## 2027-01-01 automation recovery, false-positive fixes, performance

- Recovered the Oct-Dec 2026 automation outage: kelee upstream migrated to the hub Loon DSL format on 2026-10-02 and the sync converter silently produced invalid Shadowrocket lines; converter now supports the full hub DSL, unknown DSL is counted and reported, never passed through verbatim.
- Fixed watchdog self-lock: its own past failures are non-blocking warnings; strict check still blocks on other stale/failed workflows (40h freshness, watchdog 48h).
- JD (#255) and Bilibili (#256) false positives: removed `api.m.jd.com` from the generic app-cleaner, stopped disabling JD HTTPDNS, removed duplicated basicConfig rewrites; Bilibili comment-preload script default off (opt-in via argument). Awaiting device retest.
- CI hardening: failure artifacts (30-day retention) for sync/watchdog/Module Factory, job timeouts on all workflows, read-only PR CI.
- Module audit: removed no-op flightradar24 and dead NetEase scripts, restored crunchyroll body rewrite, removed Spotify module entirely per owner decision, absorbed only low-risk Meituan Shark ad-domain rules.
- Performance: Body Rewrite delpaths compaction (1447 -> 654), app-cleaner host anchoring and core-API exclusions, Zhihu dedupe, invalid atomic-group regex normalization.
- Converted 16 pure-JSON JS scripts to jq Body Rewrites (Script 41 -> 25) with fixture equivalence tests; admitted LOWERTOP Cleaner safe subset with daily upstream auto-sync and converter-enforced exclusions (push/payment/sign-in/config).
- Governance: GitHub Actions pinned to full SHAs, Dependabot weekly, automation-failure escalation after 72h/3 failures, failure runbook.

## v1.3 governance and health reports - 2026-05-30

- Strengthened daily module validation.
- Added compatibility source migration audit.
- Added security policy, contribution rules, script review checklist, MITM policy, and versioning policy.
- Added `full.conf` as a non-default full coverage testing profile.
- Added App coverage matrix, change impact report, and workflow health report generators.
- Added backup manifest.
- Clarified profile release-sync semantics by removing the unused `write_release_only` field.
- Kept PrivacyLite 404 under observation because it has only one recorded failed day.

## v1.2 source-first governance - 2026-05-30

- Added Zhihu enhancement.
- Added `lite.conf`.
- Added repository validation and health check scripts.
- Added repository health workflow.
- Expanded trusted low-risk remote rule candidates while keeping scripts pending.

## v1.1 source-driven factory - 2026-05-29

- Refactored the module factory into a source-driven build.
- Default build reads `Rules/`, `Scripts/`, `Rewrite/Sources/`, `Rewrite/Remotes/`, and `Rewrite/Profiles/`.
- Finalize syncs Release back to the root module.
- Added stable backups and factory reports.

## v1.0 initial maintenance system - 2026-05-25

- Added one-click import, fallback import page, and module update URL.
- Added daily update workflow.
- Added maintenance and troubleshooting documentation.
- Added trusted remote source registry and basic reports.
