# Automation Status Report

- Generated at: 2026-12-09 12:56:24 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Current commit: `3c201de2`
- Overall status: `fail`
- Blocking findings: 4
- Warnings: 1

## Workflow Status

| Workflow | Cadence | Required | State | Latest run | Latest completed | Last success | Success age | Notes |
|---|---|---:|---|---|---|---|---:|---|
| `daily-module-update.yml` | daily, Beijing 00:37 | yes | ok | [48210130527](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48210130527) / completed | [48210130527](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48210130527) / success | [48210130527](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48210130527) / 2026-12-09 10:06:01 +0800 | 2.8h | ok |
| `daily-audit-and-repair.yml` | daily, Beijing 00:43 | yes | ok | [48210296125](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48210296125) / completed | [48210296125](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48210296125) / success | [48210296125](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48210296125) / 2026-12-09 10:06:41 +0800 | 2.8h | ok |
| `daily-invalid-source-repair.yml` | daily, Beijing 00:49 | yes | ok | [48210810388](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48210810388) / completed | [48210810388](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48210810388) / success | [48210810388](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48210810388) / 2026-12-09 10:10:24 +0800 | 2.8h | ok |
| `upstream-collect.yml` | daily, Beijing 00:55 | yes | ok | [48210917563](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48210917563) / completed | [48210917563](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48210917563) / success | [48210917563](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48210917563) / 2026-12-09 10:11:06 +0800 | 2.8h | ok |
| `scheduled-module-update.yml` | daily, Beijing 01:07 | yes | ok | [48213017391](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48213017391) / completed | [48213017391](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48213017391) / success | [48213017391](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48213017391) / 2026-12-09 10:26:55 +0800 | 2.5h | ok |
| `upstream-app-module-sync.yml` | daily, Beijing 01:19 | yes | fail | [48215434860](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48215434860) / completed | [48215434860](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48215434860) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `daily-schedule-watchdog.yml` | daily, Beijing 04:30 | yes | fail | [48232173702](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48232173702) / in_progress | [48005270787](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48005270787) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `repository-health.yml` | weekly, Sunday Beijing 01:37 | yes | ok | [47717180090](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47717180090) / completed | [47717180090](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47717180090) / success | [47717180090](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47717180090) / 2026-12-07 07:37:07 +0800 | 53.3h | ok |
| `module-factory-build.yml` | push/manual | observe | ok | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / completed | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / success | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / 2026-10-19 05:33:42 +0800 | 1231.4h | ok |
| `pages-deploy.yml` | Module Factory / watchdog / manual | observe | ok | [48005374183](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48005374183) / completed | [48005374183](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48005374183) / success | [48005374183](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48005374183) / 2026-12-08 14:49:23 +0800 | 22.1h | ok |
| `workflow-failure-issue.yml` | workflow_run | observe | ok | [48215596523](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48215596523) / completed | [48215596523](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48215596523) / success | [48215596523](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48215596523) / 2026-12-09 10:45:28 +0800 | 2.2h | ok |

## Policy

- Daily maintenance workflows should have a successful completed run within 40 hours.
- The watchdog itself is allowed 48 hours because it validates the previous run while the current run is still in progress.
- Repository health is weekly and should have a successful completed run within 9 days.
- Push-triggered and workflow-run issue workflows are observed but do not block on age.
- A latest failure on an older commit is a warning, not a blocker, when a fresh successful run still exists and the current commit is newer.
- Local API/network failures do not block local development; strict mode in the watchdog blocks real stale or failed scheduled automation.
