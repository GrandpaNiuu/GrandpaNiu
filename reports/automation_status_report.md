# Automation Status Report

- Generated at: 2026-12-22 10:16:43 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Current commit: `d99372a3`
- Overall status: `fail`
- Blocking findings: 4
- Warnings: 1

## Workflow Status

| Workflow | Cadence | Required | State | Latest run | Latest completed | Last success | Success age | Notes |
|---|---|---:|---|---|---|---|---:|---|
| `daily-module-update.yml` | daily, Beijing 00:37 | yes | ok | [50922688871](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50922688871) / completed | [50922688871](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50922688871) / success | [50922688871](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50922688871) / 2026-12-22 07:14:56 +0800 | 3.0h | ok |
| `daily-audit-and-repair.yml` | daily, Beijing 00:43 | yes | ok | [50922899255](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50922899255) / completed | [50922899255](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50922899255) / success | [50922899255](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50922899255) / 2026-12-22 07:15:06 +0800 | 3.0h | ok |
| `daily-invalid-source-repair.yml` | daily, Beijing 00:49 | yes | ok | [50923228054](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50923228054) / completed | [50923228054](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50923228054) / success | [50923228054](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50923228054) / 2026-12-22 07:17:07 +0800 | 3.0h | ok |
| `upstream-collect.yml` | daily, Beijing 00:55 | yes | ok | [50923288442](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50923288442) / completed | [50923288442](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50923288442) / success | [50923288442](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50923288442) / 2026-12-22 07:17:14 +0800 | 3.0h | ok |
| `scheduled-module-update.yml` | daily, Beijing 01:07 | yes | ok | [50925559888](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50925559888) / completed | [50925559888](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50925559888) / success | [50925559888](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50925559888) / 2026-12-22 07:30:44 +0800 | 2.8h | ok |
| `upstream-app-module-sync.yml` | daily, Beijing 01:19 | yes | fail | [50927115246](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50927115246) / completed | [50927115246](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50927115246) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `daily-schedule-watchdog.yml` | daily, Beijing 04:30 | yes | fail | [50952328819](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50952328819) / in_progress | [50696401778](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50696401778) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `repository-health.yml` | weekly, Sunday Beijing 01:37 | yes | ok | [50677234141](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50677234141) / completed | [50677234141](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50677234141) / success | [50677234141](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50677234141) / 2026-12-21 04:42:12 +0800 | 29.6h | ok |
| `module-factory-build.yml` | push/manual | observe | ok | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / completed | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / success | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / 2026-10-19 05:33:42 +0800 | 1540.7h | ok |
| `pages-deploy.yml` | Module Factory / watchdog / manual | observe | ok | [50696481452](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50696481452) / completed | [50696481452](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50696481452) / success | [50696481452](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50696481452) / 2026-12-21 07:45:13 +0800 | 26.5h | ok |
| `workflow-failure-issue.yml` | workflow_run | observe | ok | [50927309804](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50927309804) / completed | [50927309804](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50927309804) / success | [50927309804](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50927309804) / 2026-12-22 07:40:17 +0800 | 2.6h | ok |

## Policy

- Daily maintenance workflows should have a successful completed run within 40 hours.
- The watchdog itself is allowed 48 hours because it validates the previous run while the current run is still in progress.
- Repository health is weekly and should have a successful completed run within 9 days.
- Push-triggered and workflow-run issue workflows are observed but do not block on age.
- A latest failure on an older commit is a warning, not a blocker, when a fresh successful run still exists and the current commit is newer.
- Local API/network failures do not block local development; strict mode in the watchdog blocks real stale or failed scheduled automation.
