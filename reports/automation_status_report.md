# Automation Status Report

- Generated at: 2026-12-23 08:36:29 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Current commit: `28eea0a4`
- Overall status: `fail`
- Blocking findings: 4
- Warnings: 1

## Workflow Status

| Workflow | Cadence | Required | State | Latest run | Latest completed | Last success | Success age | Notes |
|---|---|---:|---|---|---|---|---:|---|
| `daily-module-update.yml` | daily, Beijing 00:37 | yes | ok | [51176653544](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51176653544) / completed | [51176653544](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51176653544) / success | [51176653544](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51176653544) / 2026-12-23 05:40:30 +0800 | 2.9h | ok |
| `daily-audit-and-repair.yml` | daily, Beijing 00:43 | yes | ok | [51176828299](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51176828299) / completed | [51176828299](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51176828299) / success | [51176828299](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51176828299) / 2026-12-23 05:40:52 +0800 | 2.9h | ok |
| `daily-invalid-source-repair.yml` | daily, Beijing 00:49 | yes | ok | [51177192526](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51177192526) / completed | [51177192526](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51177192526) / success | [51177192526](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51177192526) / 2026-12-23 05:42:31 +0800 | 2.9h | ok |
| `upstream-collect.yml` | daily, Beijing 00:55 | yes | ok | [51177260533](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51177260533) / completed | [51177260533](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51177260533) / success | [51177260533](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51177260533) / 2026-12-23 05:42:48 +0800 | 2.9h | ok |
| `scheduled-module-update.yml` | daily, Beijing 01:07 | yes | ok | [51179078525](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51179078525) / completed | [51179078525](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51179078525) / success | [51179078525](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51179078525) / 2026-12-23 05:51:52 +0800 | 2.7h | ok |
| `upstream-app-module-sync.yml` | daily, Beijing 01:19 | yes | fail | [51182651835](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51182651835) / completed | [51182651835](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51182651835) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `daily-schedule-watchdog.yml` | daily, Beijing 04:30 | yes | fail | [51209800545](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51209800545) / in_progress | [50952328819](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50952328819) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `repository-health.yml` | weekly, Sunday Beijing 01:37 | yes | ok | [50677234141](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50677234141) / completed | [50677234141](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50677234141) / success | [50677234141](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50677234141) / 2026-12-21 04:42:12 +0800 | 51.9h | ok |
| `module-factory-build.yml` | push/manual | observe | ok | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / completed | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / success | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / 2026-10-19 05:33:42 +0800 | 1563.0h | ok |
| `pages-deploy.yml` | Module Factory / watchdog / manual | observe | ok | [50952453124](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50952453124) / completed | [50952453124](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50952453124) / success | [50952453124](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50952453124) / 2026-12-22 10:17:26 +0800 | 22.3h | ok |
| `workflow-failure-issue.yml` | workflow_run | observe | ok | [51182916976](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51182916976) / completed | [51182916976](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51182916976) / success | [51182916976](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51182916976) / 2026-12-23 06:10:26 +0800 | 2.4h | ok |

## Policy

- Daily maintenance workflows should have a successful completed run within 40 hours.
- The watchdog itself is allowed 48 hours because it validates the previous run while the current run is still in progress.
- Repository health is weekly and should have a successful completed run within 9 days.
- Push-triggered and workflow-run issue workflows are observed but do not block on age.
- A latest failure on an older commit is a warning, not a blocker, when a fresh successful run still exists and the current commit is newer.
- Local API/network failures do not block local development; strict mode in the watchdog blocks real stale or failed scheduled automation.
