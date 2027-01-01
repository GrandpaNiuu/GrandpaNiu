# Contribution and Maintenance Rules

This repository is a personal Shadowrocket / Surge module factory. Changes must keep the project source-first, auditable, and reversible.

## Source-First

Do not maintain generated module files by hand. Update source files first:

- Rules: `Rules/*.list`
- Scripts: `Scripts/*.conf`
- Rewrite and MITM fragments: `Rewrite/Sources/*.conf`
- Profiles: `Rewrite/Profiles/*.conf`
- Remote sources and candidates: `Rewrite/Remotes/*.json`

Then rebuild and validate generated outputs.

## Fusion Boundary

- `Ronghemokuai.sgmodule` (Fusion) is the single public module entry. There is no Stable / Stable Plus / Lite / Full version line anymore; `Release/Module.sgmodule` is a compatibility alias, and `Release/Modules/` per-app modules are diagnostic only.
- Candidate rules go to `Rewrite/Sources/Candidates/` first; rejected ones to `Rewrite/Sources/Rejected/`.
- Never enable Fusion together with a legacy Stable copy.

## Rules

- Add low-risk rules to the appropriate source layer.
- High-risk rules involving images, CDN, HTTPDNS, login, payment, verification, banking, WeChat media, or mini-program resources must stay in manual review or candidate testing first.
- Do not delete rules in bulk. Prefer comment, report, and rollbackable changes.
- Do not use short links, mirror sites, ghproxy, or unknown rule sources as formal sources.

## Scripts

- Unknown scripts are pending by default.
- Obfuscated scripts are blocked.
- Scripts that read or modify Cookie, Token, BoxJS, login state, payment state, member status, account entitlement, encrypted body, protobuf, or binary body require explicit review and manual testing.
- Do not place ordinary App cleanup scripts in YouTube or Zhihu-specific files.

## Required Checks

Run these before submitting changes:

```bash
python3 scripts/build_module.py --build --profile fusion --release --check
python3 scripts/factory_finalize.py --sync-root
python3 scripts/build_release_variants.py
python3 scripts/validate_repository.py
python3 scripts/check_report_freshness.py
python3 scripts/repository_health_check.py
```

If `Scripts/app-cleaner.js` changes, also run:

```bash
node --check Scripts/app-cleaner.js
```

## Reports

Update or generate reports that match the change:

- source, scope, affected App, rollback path
- whether Fusion is affected
- whether manual device testing is required
- whether the result is tested, untested, or manual-review

Do not write "passed" unless there is a real manual test record.

