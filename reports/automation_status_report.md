# Automation Status Report

- Generated at: 2026-12-18 07:44:27 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Current commit: `20d867e2`
- Overall status: `fail`
- Blocking findings: 4
- Warnings: 1

## Workflow Status

| Workflow | Cadence | Required | State | Latest run | Latest completed | Last success | Success age | Notes |
|---|---|---:|---|---|---|---|---:|---|
| `daily-module-update.yml` | daily, Beijing 00:37 | yes | ok | [50153368776](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50153368776) / completed | [50153368776](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50153368776) / success | [50153368776](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50153368776) / 2026-12-18 04:45:34 +0800 | 3.0h | ok |
| `daily-audit-and-repair.yml` | daily, Beijing 00:43 | yes | ok | [50153647562](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50153647562) / completed | [50153647562](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50153647562) / success | [50153647562](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50153647562) / 2026-12-18 04:46:19 +0800 | 3.0h | ok |
| `daily-invalid-source-repair.yml` | daily, Beijing 00:49 | yes | ok | [50154363819](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50154363819) / completed | [50154363819](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50154363819) / success | [50154363819](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50154363819) / 2026-12-18 04:50:13 +0800 | 2.9h | ok |
| `upstream-collect.yml` | daily, Beijing 00:55 | yes | ok | [50154489074](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50154489074) / completed | [50154489074](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50154489074) / success | [50154489074](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50154489074) / 2026-12-18 04:50:38 +0800 | 2.9h | ok |
| `scheduled-module-update.yml` | daily, Beijing 01:07 | yes | ok | [50157250262](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50157250262) / completed | [50157250262](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50157250262) / success | [50157250262](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50157250262) / 2026-12-18 05:05:28 +0800 | 2.6h | ok |
| `upstream-app-module-sync.yml` | daily, Beijing 01:19 | yes | fail | [50160175158](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50160175158) / completed | [50160175158](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50160175158) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `daily-schedule-watchdog.yml` | daily, Beijing 04:30 | yes | fail | [50185814694](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50185814694) / in_progress | [49951021462](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49951021462) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `repository-health.yml` | weekly, Sunday Beijing 01:37 | yes | ok | [49232759279](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49232759279) / completed | [49232759279](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49232759279) / success | [49232759279](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49232759279) / 2026-12-14 15:09:57 +0800 | 88.6h | ok |
| `module-factory-build.yml` | push/manual | observe | ok | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / completed | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / success | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / 2026-10-19 05:33:42 +0800 | 1442.2h | ok |
| `pages-deploy.yml` | Module Factory / watchdog / manual | observe | ok | [49951161654](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49951161654) / completed | [49951161654](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49951161654) / success | [49951161654](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49951161654) / 2026-12-17 09:30:27 +0800 | 22.2h | ok |
| `workflow-failure-issue.yml` | workflow_run | observe | ok | [50160448566](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50160448566) / completed | [50160448566](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50160448566) / success | [50160448566](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50160448566) / 2026-12-18 05:21:16 +0800 | 2.4h | ok |

## Policy

- Daily maintenance workflows should have a successful completed run within 40 hours.
- The watchdog itself is allowed 48 hours because it validates the previous run while the current run is still in progress.
- Repository health is weekly and should have a successful completed run within 9 days.
- Push-triggered and workflow-run issue workflows are observed but do not block on age.
- A latest failure on an older commit is a warning, not a blocker, when a fresh successful run still exists and the current commit is newer.
- Local API/network failures do not block local development; strict mode in the watchdog blocks real stale or failed scheduled automation.
