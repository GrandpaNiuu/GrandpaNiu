# Automation Status Report

- Generated at: 2026-12-17 07:14:41 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Current commit: `1d9cf4f0`
- Overall status: `fail`
- Blocking findings: 4
- Warnings: 0

## Workflow Status

| Workflow | Cadence | Required | State | Latest run | Latest completed | Last success | Success age | Notes |
|---|---|---:|---|---|---|---|---:|---|
| `daily-module-update.yml` | daily, Beijing 00:37 | yes | ok | [49929272560](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49929272560) / in_progress | [49746651914](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49746651914) / success | [49746651914](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49746651914) / 2026-12-16 15:46:34 +0800 | 15.5h | ok |
| `daily-audit-and-repair.yml` | daily, Beijing 00:43 | yes | ok | [49929414151](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49929414151) / in_progress | [49746742378](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49746742378) / success | [49746742378](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49746742378) / 2026-12-16 15:47:00 +0800 | 15.5h | ok |
| `daily-invalid-source-repair.yml` | daily, Beijing 00:49 | yes | ok | [49746986507](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49746986507) / completed | [49746986507](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49746986507) / success | [49746986507](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49746986507) / 2026-12-16 15:48:22 +0800 | 15.4h | ok |
| `upstream-collect.yml` | daily, Beijing 00:55 | yes | ok | [49747021255](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49747021255) / completed | [49747021255](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49747021255) / success | [49747021255](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49747021255) / 2026-12-16 15:48:38 +0800 | 15.4h | ok |
| `scheduled-module-update.yml` | daily, Beijing 01:07 | yes | ok | [49748371870](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49748371870) / completed | [49748371870](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49748371870) / success | [49748371870](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49748371870) / 2026-12-16 15:57:23 +0800 | 15.3h | ok |
| `upstream-app-module-sync.yml` | daily, Beijing 01:19 | yes | fail | [49749764275](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49749764275) / completed | [49749764275](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49749764275) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `daily-schedule-watchdog.yml` | daily, Beijing 04:30 | yes | fail | [49761817922](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49761817922) / completed | [49761817922](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49761817922) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `repository-health.yml` | weekly, Sunday Beijing 01:37 | yes | ok | [49232759279](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49232759279) / completed | [49232759279](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49232759279) / success | [49232759279](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49232759279) / 2026-12-14 15:09:57 +0800 | 64.1h | ok |
| `module-factory-build.yml` | push/manual | observe | ok | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / completed | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / success | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / 2026-10-19 05:33:42 +0800 | 1417.7h | ok |
| `pages-deploy.yml` | Module Factory / watchdog / manual | observe | ok | [49762001193](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49762001193) / completed | [49762001193](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49762001193) / success | [49762001193](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49762001193) / 2026-12-16 17:16:38 +0800 | 14.0h | ok |
| `workflow-failure-issue.yml` | workflow_run | observe | ok | [49762036950](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49762036950) / completed | [49762036950](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49762036950) / success | [49762036950](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49762036950) / 2026-12-16 17:16:48 +0800 | 14.0h | ok |

## Policy

- Daily maintenance workflows should have a successful completed run within 40 hours.
- The watchdog itself is allowed 48 hours because it validates the previous run while the current run is still in progress.
- Repository health is weekly and should have a successful completed run within 9 days.
- Push-triggered and workflow-run issue workflows are observed but do not block on age.
- A latest failure on an older commit is a warning, not a blocker, when a fresh successful run still exists and the current commit is newer.
- Local API/network failures do not block local development; strict mode in the watchdog blocks real stale or failed scheduled automation.
