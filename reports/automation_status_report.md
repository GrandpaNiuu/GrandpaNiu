# Automation Status Report

- Generated at: 2026-12-21 04:17:08 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Current commit: `a1549de3`
- Overall status: `fail`
- Blocking findings: 4
- Warnings: 0

## Workflow Status

| Workflow | Cadence | Required | State | Latest run | Latest completed | Last success | Success age | Notes |
|---|---|---:|---|---|---|---|---:|---|
| `daily-module-update.yml` | daily, Beijing 00:37 | yes | ok | [50674641568](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50674641568) / in_progress | [50532678570](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50532678570) / success | [50532678570](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50532678570) / 2026-12-20 03:57:44 +0800 | 24.3h | ok |
| `daily-audit-and-repair.yml` | daily, Beijing 00:43 | yes | ok | [50674731555](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50674731555) / in_progress | [50532725477](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50532725477) / success | [50532725477](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50532725477) / 2026-12-20 03:58:02 +0800 | 24.3h | ok |
| `daily-invalid-source-repair.yml` | daily, Beijing 00:49 | yes | ok | [50532819426](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50532819426) / completed | [50532819426](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50532819426) / success | [50532819426](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50532819426) / 2026-12-20 03:58:36 +0800 | 24.3h | ok |
| `upstream-collect.yml` | daily, Beijing 00:55 | yes | ok | [50532836825](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50532836825) / completed | [50532836825](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50532836825) / success | [50532836825](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50532836825) / 2026-12-20 03:58:56 +0800 | 24.3h | ok |
| `scheduled-module-update.yml` | daily, Beijing 01:07 | yes | ok | [50534057680](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50534057680) / completed | [50534057680](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50534057680) / success | [50534057680](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50534057680) / 2026-12-20 04:11:00 +0800 | 24.1h | ok |
| `upstream-app-module-sync.yml` | daily, Beijing 01:19 | yes | fail | [50535062190](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50535062190) / completed | [50535062190](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50535062190) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `daily-schedule-watchdog.yml` | daily, Beijing 04:30 | yes | fail | [50552491574](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50552491574) / completed | [50552491574](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50552491574) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `repository-health.yml` | weekly, Sunday Beijing 01:37 | yes | ok | [49232759279](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49232759279) / completed | [49232759279](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49232759279) / success | [49232759279](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49232759279) / 2026-12-14 15:09:57 +0800 | 157.1h | ok |
| `module-factory-build.yml` | push/manual | observe | ok | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / completed | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / success | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / 2026-10-19 05:33:42 +0800 | 1510.7h | ok |
| `pages-deploy.yml` | Module Factory / watchdog / manual | observe | ok | [50552575956](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50552575956) / completed | [50552575956](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50552575956) / success | [50552575956](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50552575956) / 2026-12-20 07:15:43 +0800 | 21.0h | ok |
| `workflow-failure-issue.yml` | workflow_run | observe | ok | [50552601526](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50552601526) / completed | [50552601526](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50552601526) / success | [50552601526](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50552601526) / 2026-12-20 07:15:55 +0800 | 21.0h | ok |

## Policy

- Daily maintenance workflows should have a successful completed run within 40 hours.
- The watchdog itself is allowed 48 hours because it validates the previous run while the current run is still in progress.
- Repository health is weekly and should have a successful completed run within 9 days.
- Push-triggered and workflow-run issue workflows are observed but do not block on age.
- A latest failure on an older commit is a warning, not a blocker, when a fresh successful run still exists and the current commit is newer.
- Local API/network failures do not block local development; strict mode in the watchdog blocks real stale or failed scheduled automation.
