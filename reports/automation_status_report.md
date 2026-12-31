# Automation Status Report

- Generated at: 2026-12-31 23:03:28 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Current commit: `41e05070`
- Overall status: `warn`
- Blocking findings: 0
- Warnings: 3

## Workflow Status

| Workflow | Cadence | Required | State | Latest run | Latest completed | Last success | Success age | Notes |
|---|---|---:|---|---|---|---|---:|---|
| `daily-module-update.yml` | daily, Beijing 00:37 | yes | ok | [52852640357](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52852640357) / completed | [52852640357](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52852640357) / success | [52852640357](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52852640357) / 2026-12-31 06:26:34 +0800 | 16.6h | ok |
| `daily-audit-and-repair.yml` | daily, Beijing 00:43 | yes | ok | [52852987710](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52852987710) / completed | [52852987710](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52852987710) / success | [52852987710](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52852987710) / 2026-12-31 06:28:08 +0800 | 16.6h | ok |
| `daily-invalid-source-repair.yml` | daily, Beijing 00:49 | yes | ok | [52853630208](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52853630208) / completed | [52853630208](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52853630208) / success | [52853630208](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52853630208) / 2026-12-31 06:32:15 +0800 | 16.5h | ok |
| `upstream-collect.yml` | daily, Beijing 00:55 | yes | ok | [52853714668](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52853714668) / completed | [52853714668](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52853714668) / success | [52853714668](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52853714668) / 2026-12-31 06:32:49 +0800 | 16.5h | ok |
| `scheduled-module-update.yml` | daily, Beijing 01:07 | yes | ok | [52855414231](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52855414231) / completed | [52855414231](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52855414231) / success | [52855414231](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52855414231) / 2026-12-31 06:44:24 +0800 | 16.3h | ok |
| `upstream-app-module-sync.yml` | daily, Beijing 01:19 | yes | ok | [52986439836](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52986439836) / completed | [52986439836](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52986439836) / success | [52986439836](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52986439836) / 2026-12-31 23:01:50 +0800 | 2m | ok |
| `daily-schedule-watchdog.yml` | daily, Beijing 04:30 | yes | warn | [52986890062](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52986890062) / in_progress | [52876530056](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52876530056) / failure | n/a / n/a | n/a | self-check (non-blocking): no successful completed run found<br>self-check (non-blocking): latest completed run is failure<br>latest run is in_progress |
| `repository-health.yml` | weekly, Sunday Beijing 01:37 | yes | ok | [52174761086](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52174761086) / completed | [52174761086](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52174761086) / success | [52174761086](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52174761086) / 2026-12-28 05:34:55 +0800 | 89.5h | ok |
| `module-factory-build.yml` | push/manual | observe | ok | [52986078009](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52986078009) / completed | [52986078009](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52986078009) / success | [52986078009](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52986078009) / 2026-12-31 22:59:20 +0800 | 4m | ok |
| `pages-deploy.yml` | Module Factory / watchdog / manual | observe | ok | [52986322926](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52986322926) / completed | [52986322926](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52986322926) / success | [52986322926](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52986322926) / 2026-12-31 22:59:59 +0800 | 3m | ok |
| `workflow-failure-issue.yml` | workflow_run | observe | ok | [52986713760](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52986713760) / completed | [52986713760](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52986713760) / success | [52986713760](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52986713760) / 2026-12-31 23:02:06 +0800 | 1m | ok |

## Policy

- Daily maintenance workflows should have a successful completed run within 40 hours.
- The watchdog itself is allowed 48 hours, and its own status is reported as a non-blocking warning: a checker must not deadlock on its own past failures, because the current run succeeding is how it recovers.
- Repository health is weekly and should have a successful completed run within 9 days.
- Push-triggered and workflow-run issue workflows are observed but do not block on age.
- A latest failure on an older commit is a warning, not a blocker, when a fresh successful run still exists and the current commit is newer.
- Local API/network failures do not block local development; strict mode in the watchdog blocks real stale or failed scheduled automation.
