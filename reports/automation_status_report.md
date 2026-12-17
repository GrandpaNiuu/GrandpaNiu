# Automation Status Report

- Generated at: 2026-12-17 09:29:53 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Current commit: `e0d45cb0`
- Overall status: `fail`
- Blocking findings: 4
- Warnings: 1

## Workflow Status

| Workflow | Cadence | Required | State | Latest run | Latest completed | Last success | Success age | Notes |
|---|---|---:|---|---|---|---|---:|---|
| `daily-module-update.yml` | daily, Beijing 00:37 | yes | ok | [49929272560](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49929272560) / completed | [49929272560](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49929272560) / success | [49929272560](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49929272560) / 2026-12-17 07:15:00 +0800 | 2.2h | ok |
| `daily-audit-and-repair.yml` | daily, Beijing 00:43 | yes | ok | [49929414151](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49929414151) / completed | [49929414151](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49929414151) / success | [49929414151](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49929414151) / 2026-12-17 07:15:17 +0800 | 2.2h | ok |
| `daily-invalid-source-repair.yml` | daily, Beijing 00:49 | yes | ok | [49929523699](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49929523699) / completed | [49929523699](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49929523699) / success | [49929523699](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49929523699) / 2026-12-17 07:15:45 +0800 | 2.2h | ok |
| `upstream-collect.yml` | daily, Beijing 00:55 | yes | ok | [49929585252](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49929585252) / completed | [49929585252](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49929585252) / success | [49929585252](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49929585252) / 2026-12-17 07:16:07 +0800 | 2.2h | ok |
| `scheduled-module-update.yml` | daily, Beijing 01:07 | yes | ok | [49930861189](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49930861189) / completed | [49930861189](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49930861189) / success | [49930861189](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49930861189) / 2026-12-17 07:23:26 +0800 | 2.1h | ok |
| `upstream-app-module-sync.yml` | daily, Beijing 01:19 | yes | fail | [49931649457](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49931649457) / completed | [49931649457](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49931649457) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `daily-schedule-watchdog.yml` | daily, Beijing 04:30 | yes | fail | [49951021462](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49951021462) / in_progress | [49761817922](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49761817922) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `repository-health.yml` | weekly, Sunday Beijing 01:37 | yes | ok | [49232759279](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49232759279) / completed | [49232759279](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49232759279) / success | [49232759279](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49232759279) / 2026-12-14 15:09:57 +0800 | 66.3h | ok |
| `module-factory-build.yml` | push/manual | observe | ok | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / completed | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / success | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / 2026-10-19 05:33:42 +0800 | 1419.9h | ok |
| `pages-deploy.yml` | Module Factory / watchdog / manual | observe | ok | [49762001193](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49762001193) / completed | [49762001193](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49762001193) / success | [49762001193](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49762001193) / 2026-12-16 17:16:38 +0800 | 16.2h | ok |
| `workflow-failure-issue.yml` | workflow_run | observe | ok | [49931894401](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49931894401) / completed | [49931894401](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49931894401) / success | [49931894401](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49931894401) / 2026-12-17 07:29:02 +0800 | 2.0h | ok |

## Policy

- Daily maintenance workflows should have a successful completed run within 40 hours.
- The watchdog itself is allowed 48 hours because it validates the previous run while the current run is still in progress.
- Repository health is weekly and should have a successful completed run within 9 days.
- Push-triggered and workflow-run issue workflows are observed but do not block on age.
- A latest failure on an older commit is a warning, not a blocker, when a fresh successful run still exists and the current commit is newer.
- Local API/network failures do not block local development; strict mode in the watchdog blocks real stale or failed scheduled automation.
