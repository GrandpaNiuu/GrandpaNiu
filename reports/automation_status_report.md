# Automation Status Report

- Generated at: 2026-12-15 20:59:45 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Current commit: `bf1c3e83`
- Overall status: `fail`
- Blocking findings: 4
- Warnings: 0

## Workflow Status

| Workflow | Cadence | Required | State | Latest run | Latest completed | Last success | Success age | Notes |
|---|---|---:|---|---|---|---|---:|---|
| `daily-module-update.yml` | daily, Beijing 00:37 | yes | ok | [49545499678](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49545499678) / in_progress | [49229216750](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49229216750) / success | [49229216750](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49229216750) / 2026-12-14 14:44:05 +0800 | 30.3h | ok |
| `daily-audit-and-repair.yml` | daily, Beijing 00:43 | yes | ok | [49229361896](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49229361896) / completed | [49229361896](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49229361896) / success | [49229361896](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49229361896) / 2026-12-14 14:44:42 +0800 | 30.3h | ok |
| `daily-invalid-source-repair.yml` | daily, Beijing 00:49 | yes | ok | [49229799045](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49229799045) / completed | [49229799045](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49229799045) / success | [49229799045](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49229799045) / 2026-12-14 14:47:56 +0800 | 30.2h | ok |
| `upstream-collect.yml` | daily, Beijing 00:55 | yes | ok | [49229878694](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49229878694) / completed | [49229878694](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49229878694) / success | [49229878694](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49229878694) / 2026-12-14 14:48:20 +0800 | 30.2h | ok |
| `scheduled-module-update.yml` | daily, Beijing 01:07 | yes | ok | [49231392254](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49231392254) / completed | [49231392254](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49231392254) / success | [49231392254](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49231392254) / 2026-12-14 15:00:01 +0800 | 30.0h | ok |
| `upstream-app-module-sync.yml` | daily, Beijing 01:19 | yes | fail | [49232108857](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49232108857) / completed | [49232108857](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49232108857) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `daily-schedule-watchdog.yml` | daily, Beijing 04:30 | yes | fail | [49249848639](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49249848639) / completed | [49249848639](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49249848639) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `repository-health.yml` | weekly, Sunday Beijing 01:37 | yes | ok | [49232759279](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49232759279) / completed | [49232759279](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49232759279) / success | [49232759279](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49232759279) / 2026-12-14 15:09:57 +0800 | 29.8h | ok |
| `module-factory-build.yml` | push/manual | observe | ok | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / completed | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / success | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / 2026-10-19 05:33:42 +0800 | 1383.4h | ok |
| `pages-deploy.yml` | Module Factory / watchdog / manual | observe | ok | [49249947504](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49249947504) / completed | [49249947504](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49249947504) / success | [49249947504](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49249947504) / 2026-12-14 17:02:14 +0800 | 28.0h | ok |
| `workflow-failure-issue.yml` | workflow_run | observe | ok | [49249976874](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49249976874) / completed | [49249976874](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49249976874) / success | [49249976874](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49249976874) / 2026-12-14 17:02:23 +0800 | 28.0h | ok |

## Policy

- Daily maintenance workflows should have a successful completed run within 40 hours.
- The watchdog itself is allowed 48 hours because it validates the previous run while the current run is still in progress.
- Repository health is weekly and should have a successful completed run within 9 days.
- Push-triggered and workflow-run issue workflows are observed but do not block on age.
- A latest failure on an older commit is a warning, not a blocker, when a fresh successful run still exists and the current commit is newer.
- Local API/network failures do not block local development; strict mode in the watchdog blocks real stale or failed scheduled automation.
