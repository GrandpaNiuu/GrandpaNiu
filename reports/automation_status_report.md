# Automation Status Report

- Generated at: 2026-12-08 13:24:26 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Current commit: `848e791f`
- Overall status: `fail`
- Blocking findings: 4
- Warnings: 0

## Workflow Status

| Workflow | Cadence | Required | State | Latest run | Latest completed | Last success | Success age | Notes |
|---|---|---:|---|---|---|---|---:|---|
| `daily-module-update.yml` | daily, Beijing 00:37 | yes | ok | [47993848308](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47993848308) / in_progress | [47712907873](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47712907873) / success | [47712907873](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47712907873) / 2026-12-07 06:55:24 +0800 | 30.5h | ok |
| `daily-audit-and-repair.yml` | daily, Beijing 00:43 | yes | ok | [47713057823](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47713057823) / completed | [47713057823](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47713057823) / success | [47713057823](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47713057823) / 2026-12-07 06:56:18 +0800 | 30.5h | ok |
| `daily-invalid-source-repair.yml` | daily, Beijing 00:49 | yes | ok | [47713222868](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47713222868) / completed | [47713222868](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47713222868) / success | [47713222868](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47713222868) / 2026-12-07 06:58:02 +0800 | 30.4h | ok |
| `upstream-collect.yml` | daily, Beijing 00:55 | yes | ok | [47713263787](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47713263787) / completed | [47713263787](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47713263787) / success | [47713263787](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47713263787) / 2026-12-07 06:58:20 +0800 | 30.4h | ok |
| `scheduled-module-update.yml` | daily, Beijing 01:07 | yes | ok | [47714631952](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47714631952) / completed | [47714631952](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47714631952) / success | [47714631952](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47714631952) / 2026-12-07 07:11:45 +0800 | 30.2h | ok |
| `upstream-app-module-sync.yml` | daily, Beijing 01:19 | yes | fail | [47716230165](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47716230165) / completed | [47716230165](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47716230165) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `daily-schedule-watchdog.yml` | daily, Beijing 04:30 | yes | fail | [47732331433](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47732331433) / completed | [47732331433](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47732331433) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `repository-health.yml` | weekly, Sunday Beijing 01:37 | yes | ok | [47717180090](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47717180090) / completed | [47717180090](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47717180090) / success | [47717180090](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47717180090) / 2026-12-07 07:37:07 +0800 | 29.8h | ok |
| `module-factory-build.yml` | push/manual | observe | ok | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / completed | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / success | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / 2026-10-19 05:33:42 +0800 | 1207.8h | ok |
| `pages-deploy.yml` | Module Factory / watchdog / manual | observe | ok | [47732411937](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47732411937) / completed | [47732411937](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47732411937) / success | [47732411937](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47732411937) / 2026-12-07 09:58:16 +0800 | 27.4h | ok |
| `workflow-failure-issue.yml` | workflow_run | observe | ok | [47732429416](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47732429416) / completed | [47732429416](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47732429416) / success | [47732429416](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47732429416) / 2026-12-07 09:58:26 +0800 | 27.4h | ok |

## Policy

- Daily maintenance workflows should have a successful completed run within 40 hours.
- The watchdog itself is allowed 48 hours because it validates the previous run while the current run is still in progress.
- Repository health is weekly and should have a successful completed run within 9 days.
- Push-triggered and workflow-run issue workflows are observed but do not block on age.
- A latest failure on an older commit is a warning, not a blocker, when a fresh successful run still exists and the current commit is newer.
- Local API/network failures do not block local development; strict mode in the watchdog blocks real stale or failed scheduled automation.
