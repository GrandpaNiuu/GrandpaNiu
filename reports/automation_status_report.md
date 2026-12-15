# Automation Status Report

- Generated at: 2026-12-15 23:01:07 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Current commit: `a4b23c91`
- Overall status: `fail`
- Blocking findings: 4
- Warnings: 1

## Workflow Status

| Workflow | Cadence | Required | State | Latest run | Latest completed | Last success | Success age | Notes |
|---|---|---:|---|---|---|---|---:|---|
| `daily-module-update.yml` | daily, Beijing 00:37 | yes | ok | [49545499678](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49545499678) / completed | [49545499678](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49545499678) / success | [49545499678](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49545499678) / 2026-12-15 21:00:07 +0800 | 2.0h | ok |
| `daily-audit-and-repair.yml` | daily, Beijing 00:43 | yes | ok | [49545713867](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49545713867) / completed | [49545713867](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49545713867) / success | [49545713867](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49545713867) / 2026-12-15 21:00:22 +0800 | 2.0h | ok |
| `daily-invalid-source-repair.yml` | daily, Beijing 00:49 | yes | ok | [49546091264](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49546091264) / completed | [49546091264](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49546091264) / success | [49546091264](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49546091264) / 2026-12-15 21:02:30 +0800 | 2.0h | ok |
| `upstream-collect.yml` | daily, Beijing 00:55 | yes | ok | [49546367569](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49546367569) / completed | [49546367569](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49546367569) / success | [49546367569](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49546367569) / 2026-12-15 21:03:50 +0800 | 2.0h | ok |
| `scheduled-module-update.yml` | daily, Beijing 01:07 | yes | ok | [49548466673](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49548466673) / completed | [49548466673](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49548466673) / success | [49548466673](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49548466673) / 2026-12-15 21:15:06 +0800 | 1.8h | ok |
| `upstream-app-module-sync.yml` | daily, Beijing 01:19 | yes | fail | [49549583994](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49549583994) / completed | [49549583994](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49549583994) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `daily-schedule-watchdog.yml` | daily, Beijing 04:30 | yes | fail | [49570151006](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49570151006) / in_progress | [49249848639](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49249848639) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `repository-health.yml` | weekly, Sunday Beijing 01:37 | yes | ok | [49232759279](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49232759279) / completed | [49232759279](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49232759279) / success | [49232759279](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49232759279) / 2026-12-14 15:09:57 +0800 | 31.9h | ok |
| `module-factory-build.yml` | push/manual | observe | ok | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / completed | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / success | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / 2026-10-19 05:33:42 +0800 | 1385.5h | ok |
| `pages-deploy.yml` | Module Factory / watchdog / manual | observe | ok | [49249947504](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49249947504) / completed | [49249947504](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49249947504) / success | [49249947504](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49249947504) / 2026-12-14 17:02:14 +0800 | 30.0h | ok |
| `workflow-failure-issue.yml` | workflow_run | observe | ok | [49549824621](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49549824621) / completed | [49549824621](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49549824621) / success | [49549824621](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49549824621) / 2026-12-15 21:21:36 +0800 | 1.7h | ok |

## Policy

- Daily maintenance workflows should have a successful completed run within 40 hours.
- The watchdog itself is allowed 48 hours because it validates the previous run while the current run is still in progress.
- Repository health is weekly and should have a successful completed run within 9 days.
- Push-triggered and workflow-run issue workflows are observed but do not block on age.
- A latest failure on an older commit is a warning, not a blocker, when a fresh successful run still exists and the current commit is newer.
- Local API/network failures do not block local development; strict mode in the watchdog blocks real stale or failed scheduled automation.
