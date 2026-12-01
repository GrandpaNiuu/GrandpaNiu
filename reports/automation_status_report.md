# Automation Status Report

- Generated at: 2026-12-01 15:14:19 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Current commit: `441e35fa`
- Overall status: `fail`
- Blocking findings: 4
- Warnings: 0

## Workflow Status

| Workflow | Cadence | Required | State | Latest run | Latest completed | Last success | Success age | Notes |
|---|---|---:|---|---|---|---|---:|---|
| `daily-module-update.yml` | daily, Beijing 00:37 | yes | ok | [46596604186](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46596604186) / in_progress | [46320065936](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46320065936) / success | [46320065936](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46320065936) / 2026-11-30 06:52:23 +0800 | 32.4h | ok |
| `daily-audit-and-repair.yml` | daily, Beijing 00:43 | yes | ok | [46320208797](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46320208797) / completed | [46320208797](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46320208797) / success | [46320208797](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46320208797) / 2026-11-30 06:53:17 +0800 | 32.4h | ok |
| `daily-invalid-source-repair.yml` | daily, Beijing 00:49 | yes | ok | [46320363787](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46320363787) / completed | [46320363787](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46320363787) / success | [46320363787](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46320363787) / 2026-11-30 06:55:10 +0800 | 32.3h | ok |
| `upstream-collect.yml` | daily, Beijing 00:55 | yes | ok | [46320405492](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46320405492) / completed | [46320405492](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46320405492) / success | [46320405492](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46320405492) / 2026-11-30 06:55:35 +0800 | 32.3h | ok |
| `scheduled-module-update.yml` | daily, Beijing 01:07 | yes | ok | [46321102502](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46321102502) / completed | [46321102502](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46321102502) / success | [46321102502](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46321102502) / 2026-11-30 07:03:36 +0800 | 32.2h | ok |
| `upstream-app-module-sync.yml` | daily, Beijing 01:19 | yes | fail | [46321901175](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46321901175) / completed | [46321901175](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46321901175) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `daily-schedule-watchdog.yml` | daily, Beijing 04:30 | yes | fail | [46338600385](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46338600385) / completed | [46338600385](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46338600385) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `repository-health.yml` | weekly, Sunday Beijing 01:37 | yes | ok | [46322567394](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46322567394) / completed | [46322567394](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46322567394) / success | [46322567394](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46322567394) / 2026-11-30 07:19:38 +0800 | 31.9h | ok |
| `module-factory-build.yml` | push/manual | observe | ok | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / completed | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / success | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / 2026-10-19 05:33:42 +0800 | 1041.7h | ok |
| `pages-deploy.yml` | Module Factory / watchdog / manual | observe | ok | [46338671792](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46338671792) / completed | [46338671792](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46338671792) / success | [46338671792](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46338671792) / 2026-11-30 10:05:17 +0800 | 29.2h | ok |
| `workflow-failure-issue.yml` | workflow_run | observe | ok | [46338690963](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46338690963) / completed | [46338690963](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46338690963) / success | [46338690963](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46338690963) / 2026-11-30 10:05:27 +0800 | 29.1h | ok |

## Policy

- Daily maintenance workflows should have a successful completed run within 40 hours.
- The watchdog itself is allowed 48 hours because it validates the previous run while the current run is still in progress.
- Repository health is weekly and should have a successful completed run within 9 days.
- Push-triggered and workflow-run issue workflows are observed but do not block on age.
- A latest failure on an older commit is a warning, not a blocker, when a fresh successful run still exists and the current commit is newer.
- Local API/network failures do not block local development; strict mode in the watchdog blocks real stale or failed scheduled automation.
