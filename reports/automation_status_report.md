# Automation Status Report

- Generated at: 2026-12-10 14:25:35 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Current commit: `d7bb3aca`
- Overall status: `fail`
- Blocking findings: 4
- Warnings: 0

## Workflow Status

| Workflow | Cadence | Required | State | Latest run | Latest completed | Last success | Success age | Notes |
|---|---|---:|---|---|---|---|---:|---|
| `daily-module-update.yml` | daily, Beijing 00:37 | yes | ok | [48487132802](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48487132802) / in_progress | [48210130527](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48210130527) / success | [48210130527](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48210130527) / 2026-12-09 10:06:01 +0800 | 28.3h | ok |
| `daily-audit-and-repair.yml` | daily, Beijing 00:43 | yes | ok | [48487182982](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48487182982) / in_progress | [48210296125](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48210296125) / success | [48210296125](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48210296125) / 2026-12-09 10:06:41 +0800 | 28.3h | ok |
| `daily-invalid-source-repair.yml` | daily, Beijing 00:49 | yes | ok | [48210810388](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48210810388) / completed | [48210810388](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48210810388) / success | [48210810388](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48210810388) / 2026-12-09 10:10:24 +0800 | 28.3h | ok |
| `upstream-collect.yml` | daily, Beijing 00:55 | yes | ok | [48210917563](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48210917563) / completed | [48210917563](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48210917563) / success | [48210917563](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48210917563) / 2026-12-09 10:11:06 +0800 | 28.2h | ok |
| `scheduled-module-update.yml` | daily, Beijing 01:07 | yes | ok | [48213017391](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48213017391) / completed | [48213017391](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48213017391) / success | [48213017391](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48213017391) / 2026-12-09 10:26:55 +0800 | 28.0h | ok |
| `upstream-app-module-sync.yml` | daily, Beijing 01:19 | yes | fail | [48215434860](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48215434860) / completed | [48215434860](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48215434860) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `daily-schedule-watchdog.yml` | daily, Beijing 04:30 | yes | fail | [48232173702](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48232173702) / completed | [48232173702](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48232173702) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `repository-health.yml` | weekly, Sunday Beijing 01:37 | yes | ok | [47717180090](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47717180090) / completed | [47717180090](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47717180090) / success | [47717180090](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47717180090) / 2026-12-07 07:37:07 +0800 | 78.8h | ok |
| `module-factory-build.yml` | push/manual | observe | ok | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / completed | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / success | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / 2026-10-19 05:33:42 +0800 | 1256.9h | ok |
| `pages-deploy.yml` | Module Factory / watchdog / manual | observe | ok | [48232262089](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48232262089) / completed | [48232262089](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48232262089) / success | [48232262089](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48232262089) / 2026-12-09 12:56:58 +0800 | 25.5h | ok |
| `workflow-failure-issue.yml` | workflow_run | observe | ok | [48232286745](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48232286745) / completed | [48232286745](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48232286745) / success | [48232286745](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48232286745) / 2026-12-09 12:57:12 +0800 | 25.5h | ok |

## Policy

- Daily maintenance workflows should have a successful completed run within 40 hours.
- The watchdog itself is allowed 48 hours because it validates the previous run while the current run is still in progress.
- Repository health is weekly and should have a successful completed run within 9 days.
- Push-triggered and workflow-run issue workflows are observed but do not block on age.
- A latest failure on an older commit is a warning, not a blocker, when a fresh successful run still exists and the current commit is newer.
- Local API/network failures do not block local development; strict mode in the watchdog blocks real stale or failed scheduled automation.
