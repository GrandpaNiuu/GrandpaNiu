# Automation Status Report

- Generated at: 2026-12-06 06:48:55 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Current commit: `2b511af7`
- Overall status: `fail`
- Blocking findings: 4
- Warnings: 0

## Workflow Status

| Workflow | Cadence | Required | State | Latest run | Latest completed | Last success | Success age | Notes |
|---|---|---:|---|---|---|---|---:|---|
| `daily-module-update.yml` | daily, Beijing 00:37 | yes | ok | [47578897059](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47578897059) / in_progress | [47447102032](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47447102032) / success | [47447102032](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47447102032) / 2026-12-05 07:30:43 +0800 | 23.3h | ok |
| `daily-audit-and-repair.yml` | daily, Beijing 00:43 | yes | ok | [47447263798](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47447263798) / completed | [47447263798](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47447263798) / success | [47447263798](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47447263798) / 2026-12-05 07:31:06 +0800 | 23.3h | ok |
| `daily-invalid-source-repair.yml` | daily, Beijing 00:49 | yes | ok | [47447619825](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47447619825) / completed | [47447619825](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47447619825) / success | [47447619825](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47447619825) / 2026-12-05 07:33:36 +0800 | 23.3h | ok |
| `upstream-collect.yml` | daily, Beijing 00:55 | yes | ok | [47447729704](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47447729704) / completed | [47447729704](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47447729704) / success | [47447729704](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47447729704) / 2026-12-05 07:34:08 +0800 | 23.2h | ok |
| `scheduled-module-update.yml` | daily, Beijing 01:07 | yes | ok | [47449263843](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47449263843) / completed | [47449263843](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47449263843) / success | [47449263843](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47449263843) / 2026-12-05 07:46:14 +0800 | 23.0h | ok |
| `upstream-app-module-sync.yml` | daily, Beijing 01:19 | yes | fail | [47450783983](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47450783983) / completed | [47450783983](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47450783983) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `daily-schedule-watchdog.yml` | daily, Beijing 04:30 | yes | fail | [47468218725](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47468218725) / completed | [47468218725](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47468218725) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `repository-health.yml` | weekly, Sunday Beijing 01:37 | yes | ok | [46322567394](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46322567394) / completed | [46322567394](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46322567394) / success | [46322567394](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46322567394) / 2026-11-30 07:19:38 +0800 | 143.5h | ok |
| `module-factory-build.yml` | push/manual | observe | ok | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / completed | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / success | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / 2026-10-19 05:33:42 +0800 | 1153.3h | ok |
| `pages-deploy.yml` | Module Factory / watchdog / manual | observe | ok | [47468294194](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47468294194) / completed | [47468294194](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47468294194) / success | [47468294194](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47468294194) / 2026-12-05 10:34:05 +0800 | 20.2h | ok |
| `workflow-failure-issue.yml` | workflow_run | observe | ok | [47468310590](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47468310590) / completed | [47468310590](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47468310590) / success | [47468310590](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47468310590) / 2026-12-05 10:34:17 +0800 | 20.2h | ok |

## Policy

- Daily maintenance workflows should have a successful completed run within 40 hours.
- The watchdog itself is allowed 48 hours because it validates the previous run while the current run is still in progress.
- Repository health is weekly and should have a successful completed run within 9 days.
- Push-triggered and workflow-run issue workflows are observed but do not block on age.
- A latest failure on an older commit is a warning, not a blocker, when a fresh successful run still exists and the current commit is newer.
- Local API/network failures do not block local development; strict mode in the watchdog blocks real stale or failed scheduled automation.
