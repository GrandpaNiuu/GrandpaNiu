# Automation Status Report

- Generated at: 2026-12-31 22:59:01 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Current commit: `3505a57a`
- Overall status: `fail`
- Blocking findings: 2
- Warnings: 2

## Workflow Status

| Workflow | Cadence | Required | State | Latest run | Latest completed | Last success | Success age | Notes |
|---|---|---:|---|---|---|---|---:|---|
| `daily-module-update.yml` | daily, Beijing 00:37 | yes | ok | [52852640357](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52852640357) / completed | [52852640357](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52852640357) / success | [52852640357](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52852640357) / 2026-12-31 06:26:34 +0800 | 16.5h | ok |
| `daily-audit-and-repair.yml` | daily, Beijing 00:43 | yes | ok | [52852987710](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52852987710) / completed | [52852987710](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52852987710) / success | [52852987710](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52852987710) / 2026-12-31 06:28:08 +0800 | 16.5h | ok |
| `daily-invalid-source-repair.yml` | daily, Beijing 00:49 | yes | ok | [52853630208](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52853630208) / completed | [52853630208](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52853630208) / success | [52853630208](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52853630208) / 2026-12-31 06:32:15 +0800 | 16.4h | ok |
| `upstream-collect.yml` | daily, Beijing 00:55 | yes | ok | [52853714668](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52853714668) / completed | [52853714668](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52853714668) / success | [52853714668](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52853714668) / 2026-12-31 06:32:49 +0800 | 16.4h | ok |
| `scheduled-module-update.yml` | daily, Beijing 01:07 | yes | ok | [52855414231](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52855414231) / completed | [52855414231](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52855414231) / success | [52855414231](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52855414231) / 2026-12-31 06:44:24 +0800 | 16.2h | ok |
| `upstream-app-module-sync.yml` | daily, Beijing 01:19 | yes | fail | [52856160223](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52856160223) / completed | [52856160223](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52856160223) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `daily-schedule-watchdog.yml` | daily, Beijing 04:30 | yes | warn | [52876530056](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52876530056) / completed | [52876530056](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52876530056) / failure | n/a / n/a | n/a | self-check (non-blocking): no successful completed run found<br>self-check (non-blocking): latest completed run is failure |
| `repository-health.yml` | weekly, Sunday Beijing 01:37 | yes | ok | [52174761086](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52174761086) / completed | [52174761086](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52174761086) / success | [52174761086](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52174761086) / 2026-12-28 05:34:55 +0800 | 89.4h | ok |
| `module-factory-build.yml` | push/manual | observe | ok | [52986078009](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52986078009) / in_progress | [52984577814](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52984577814) / success | [52984577814](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52984577814) / 2026-12-31 22:48:20 +0800 | 11m | ok |
| `pages-deploy.yml` | Module Factory / watchdog / manual | observe | ok | [52984754108](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52984754108) / completed | [52984754108](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52984754108) / success | [52984754108](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52984754108) / 2026-12-31 22:49:00 +0800 | 10m | ok |
| `workflow-failure-issue.yml` | workflow_run | observe | ok | [52984848280](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52984848280) / completed | [52984848280](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52984848280) / success | [52984848280](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52984848280) / 2026-12-31 22:49:10 +0800 | 10m | ok |

## Policy

- Daily maintenance workflows should have a successful completed run within 40 hours.
- The watchdog itself is allowed 48 hours, and its own status is reported as a non-blocking warning: a checker must not deadlock on its own past failures, because the current run succeeding is how it recovers.
- Repository health is weekly and should have a successful completed run within 9 days.
- Push-triggered and workflow-run issue workflows are observed but do not block on age.
- A latest failure on an older commit is a warning, not a blocker, when a fresh successful run still exists and the current commit is newer.
- Local API/network failures do not block local development; strict mode in the watchdog blocks real stale or failed scheduled automation.
