# Automation Status Report

- Generated at: 2026-12-20 03:57:28 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Current commit: `deb975f0`
- Overall status: `fail`
- Blocking findings: 6
- Warnings: 0

## Workflow Status

| Workflow | Cadence | Required | State | Latest run | Latest completed | Last success | Success age | Notes |
|---|---|---:|---|---|---|---|---:|---|
| `daily-module-update.yml` | daily, Beijing 00:37 | yes | ok | [50532678570](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50532678570) / in_progress | [50384962845](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50384962845) / success | [50384962845](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50384962845) / 2026-12-19 04:47:21 +0800 | 23.2h | ok |
| `daily-audit-and-repair.yml` | daily, Beijing 00:43 | yes | ok | [50532725477](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50532725477) / in_progress | [50385128414](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50385128414) / success | [50385128414](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50385128414) / 2026-12-19 04:47:47 +0800 | 23.2h | ok |
| `daily-invalid-source-repair.yml` | daily, Beijing 00:49 | yes | ok | [50385688632](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50385688632) / completed | [50385688632](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50385688632) / success | [50385688632](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50385688632) / 2026-12-19 04:51:08 +0800 | 23.1h | ok |
| `upstream-collect.yml` | daily, Beijing 00:55 | yes | fail | [50385752931](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50385752931) / completed | [50385752931](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50385752931) / failure | [50154489074](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50154489074) / 2026-12-18 04:50:38 +0800 | 47.1h | last success is stale (47.1h > 40h)<br>latest completed run is failure |
| `scheduled-module-update.yml` | daily, Beijing 01:07 | yes | ok | [50387491281](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50387491281) / completed | [50387491281](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50387491281) / success | [50387491281](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50387491281) / 2026-12-19 05:52:49 +0800 | 22.1h | ok |
| `upstream-app-module-sync.yml` | daily, Beijing 01:19 | yes | fail | [50389577811](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50389577811) / completed | [50389577811](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50389577811) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `daily-schedule-watchdog.yml` | daily, Beijing 04:30 | yes | fail | [50413021874](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50413021874) / completed | [50413021874](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50413021874) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `repository-health.yml` | weekly, Sunday Beijing 01:37 | yes | ok | [49232759279](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49232759279) / completed | [49232759279](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49232759279) / success | [49232759279](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49232759279) / 2026-12-14 15:09:57 +0800 | 132.8h | ok |
| `module-factory-build.yml` | push/manual | observe | ok | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / completed | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / success | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / 2026-10-19 05:33:42 +0800 | 1486.4h | ok |
| `pages-deploy.yml` | Module Factory / watchdog / manual | observe | ok | [50413115015](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50413115015) / completed | [50413115015](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50413115015) / success | [50413115015](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50413115015) / 2026-12-19 07:48:15 +0800 | 20.2h | ok |
| `workflow-failure-issue.yml` | workflow_run | observe | ok | [50413160834](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50413160834) / completed | [50413160834](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50413160834) / success | [50413160834](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50413160834) / 2026-12-19 07:48:29 +0800 | 20.1h | ok |

## Policy

- Daily maintenance workflows should have a successful completed run within 40 hours.
- The watchdog itself is allowed 48 hours because it validates the previous run while the current run is still in progress.
- Repository health is weekly and should have a successful completed run within 9 days.
- Push-triggered and workflow-run issue workflows are observed but do not block on age.
- A latest failure on an older commit is a warning, not a blocker, when a fresh successful run still exists and the current commit is newer.
- Local API/network failures do not block local development; strict mode in the watchdog blocks real stale or failed scheduled automation.
