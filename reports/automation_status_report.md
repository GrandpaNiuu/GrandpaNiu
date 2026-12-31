# Automation Status Report

- Generated at: 2026-12-31 23:39:00 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Current commit: `9a36c571`
- Overall status: `ok`
- Blocking findings: 0
- Warnings: 0

## Workflow Status

| Workflow | Cadence | Required | State | Latest run | Latest completed | Last success | Success age | Notes |
|---|---|---:|---|---|---|---|---:|---|
| `daily-module-update.yml` | daily, Beijing 00:37 | yes | ok | [52852640357](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52852640357) / completed | [52852640357](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52852640357) / success | [52852640357](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52852640357) / 2026-12-31 06:26:34 +0800 | 17.2h | ok |
| `daily-audit-and-repair.yml` | daily, Beijing 00:43 | yes | ok | [52852987710](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52852987710) / completed | [52852987710](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52852987710) / success | [52852987710](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52852987710) / 2026-12-31 06:28:08 +0800 | 17.2h | ok |
| `daily-invalid-source-repair.yml` | daily, Beijing 00:49 | yes | ok | [52853630208](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52853630208) / completed | [52853630208](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52853630208) / success | [52853630208](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52853630208) / 2026-12-31 06:32:15 +0800 | 17.1h | ok |
| `upstream-collect.yml` | daily, Beijing 00:55 | yes | ok | [52853714668](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52853714668) / completed | [52853714668](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52853714668) / success | [52853714668](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52853714668) / 2026-12-31 06:32:49 +0800 | 17.1h | ok |
| `scheduled-module-update.yml` | daily, Beijing 01:07 | yes | ok | [52855414231](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52855414231) / completed | [52855414231](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52855414231) / success | [52855414231](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52855414231) / 2026-12-31 06:44:24 +0800 | 16.9h | ok |
| `upstream-app-module-sync.yml` | daily, Beijing 01:19 | yes | ok | [52986439836](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52986439836) / completed | [52986439836](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52986439836) / success | [52986439836](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52986439836) / 2026-12-31 23:01:50 +0800 | 37m | ok |
| `daily-schedule-watchdog.yml` | daily, Beijing 04:30 | yes | ok | [52986890062](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52986890062) / completed | [52986890062](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52986890062) / success | [52986890062](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52986890062) / 2026-12-31 23:03:57 +0800 | 35m | ok |
| `repository-health.yml` | weekly, Sunday Beijing 01:37 | yes | ok | [52174761086](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52174761086) / completed | [52174761086](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52174761086) / success | [52174761086](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52174761086) / 2026-12-28 05:34:55 +0800 | 90.1h | ok |
| `module-factory-build.yml` | push/manual | observe | ok | [52992118783](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52992118783) / in_progress | [52991876186](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52991876186) / success | [52991876186](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52991876186) / 2026-12-31 23:37:57 +0800 | 1m | ok |
| `pages-deploy.yml` | Module Factory / watchdog / manual | observe | ok | [52992145139](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52992145139) / completed | [52992145139](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52992145139) / success | [52992145139](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52992145139) / 2026-12-31 23:38:32 +0800 | 0m | ok |
| `workflow-failure-issue.yml` | workflow_run | observe | ok | [52992227546](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52992227546) / completed | [52992227546](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52992227546) / success | [52992227546](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52992227546) / 2026-12-31 23:38:40 +0800 | 0m | ok |

## Policy

- Daily maintenance workflows should have a successful completed run within 40 hours.
- The watchdog itself is allowed 48 hours, and its own status is reported as a non-blocking warning: a checker must not deadlock on its own past failures, because the current run succeeding is how it recovers.
- Repository health is weekly and should have a successful completed run within 9 days.
- Push-triggered and workflow-run issue workflows are observed but do not block on age.
- A latest failure on an older commit is a warning, not a blocker, when a fresh successful run still exists and the current commit is newer.
- Local API/network failures do not block local development; strict mode in the watchdog blocks real stale or failed scheduled automation.
