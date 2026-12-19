# Automation Status Report

- Generated at: 2026-12-20 07:15:08 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Current commit: `3ee1942c`
- Overall status: `fail`
- Blocking findings: 4
- Warnings: 1

## Workflow Status

| Workflow | Cadence | Required | State | Latest run | Latest completed | Last success | Success age | Notes |
|---|---|---:|---|---|---|---|---:|---|
| `daily-module-update.yml` | daily, Beijing 00:37 | yes | ok | [50532678570](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50532678570) / completed | [50532678570](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50532678570) / success | [50532678570](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50532678570) / 2026-12-20 03:57:44 +0800 | 3.3h | ok |
| `daily-audit-and-repair.yml` | daily, Beijing 00:43 | yes | ok | [50532725477](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50532725477) / completed | [50532725477](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50532725477) / success | [50532725477](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50532725477) / 2026-12-20 03:58:02 +0800 | 3.3h | ok |
| `daily-invalid-source-repair.yml` | daily, Beijing 00:49 | yes | ok | [50532819426](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50532819426) / completed | [50532819426](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50532819426) / success | [50532819426](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50532819426) / 2026-12-20 03:58:36 +0800 | 3.3h | ok |
| `upstream-collect.yml` | daily, Beijing 00:55 | yes | ok | [50532836825](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50532836825) / completed | [50532836825](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50532836825) / success | [50532836825](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50532836825) / 2026-12-20 03:58:56 +0800 | 3.3h | ok |
| `scheduled-module-update.yml` | daily, Beijing 01:07 | yes | ok | [50534057680](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50534057680) / completed | [50534057680](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50534057680) / success | [50534057680](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50534057680) / 2026-12-20 04:11:00 +0800 | 3.1h | ok |
| `upstream-app-module-sync.yml` | daily, Beijing 01:19 | yes | fail | [50535062190](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50535062190) / completed | [50535062190](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50535062190) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `daily-schedule-watchdog.yml` | daily, Beijing 04:30 | yes | fail | [50552491574](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50552491574) / in_progress | [50413021874](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50413021874) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `repository-health.yml` | weekly, Sunday Beijing 01:37 | yes | ok | [49232759279](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49232759279) / completed | [49232759279](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49232759279) / success | [49232759279](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49232759279) / 2026-12-14 15:09:57 +0800 | 136.1h | ok |
| `module-factory-build.yml` | push/manual | observe | ok | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / completed | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / success | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / 2026-10-19 05:33:42 +0800 | 1489.7h | ok |
| `pages-deploy.yml` | Module Factory / watchdog / manual | observe | ok | [50413115015](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50413115015) / completed | [50413115015](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50413115015) / success | [50413115015](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50413115015) / 2026-12-19 07:48:15 +0800 | 23.4h | ok |
| `workflow-failure-issue.yml` | workflow_run | observe | ok | [50535228434](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50535228434) / completed | [50535228434](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50535228434) / success | [50535228434](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50535228434) / 2026-12-20 04:21:34 +0800 | 2.9h | ok |

## Policy

- Daily maintenance workflows should have a successful completed run within 40 hours.
- The watchdog itself is allowed 48 hours because it validates the previous run while the current run is still in progress.
- Repository health is weekly and should have a successful completed run within 9 days.
- Push-triggered and workflow-run issue workflows are observed but do not block on age.
- A latest failure on an older commit is a warning, not a blocker, when a fresh successful run still exists and the current commit is newer.
- Local API/network failures do not block local development; strict mode in the watchdog blocks real stale or failed scheduled automation.
