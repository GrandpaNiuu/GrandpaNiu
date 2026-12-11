# Automation Status Report

- Generated at: 2026-12-11 16:11:45 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Current commit: `a40528eb`
- Overall status: `fail`
- Blocking findings: 4
- Warnings: 0

## Workflow Status

| Workflow | Cadence | Required | State | Latest run | Latest completed | Last success | Success age | Notes |
|---|---|---:|---|---|---|---|---:|---|
| `daily-module-update.yml` | daily, Beijing 00:37 | yes | ok | [48742496630](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48742496630) / in_progress | [48487132802](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48487132802) / success | [48487132802](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48487132802) / 2026-12-10 14:25:50 +0800 | 25.8h | ok |
| `daily-audit-and-repair.yml` | daily, Beijing 00:43 | yes | ok | [48487182982](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48487182982) / completed | [48487182982](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48487182982) / success | [48487182982](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48487182982) / 2026-12-10 14:26:09 +0800 | 25.8h | ok |
| `daily-invalid-source-repair.yml` | daily, Beijing 00:49 | yes | ok | [48487436795](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48487436795) / completed | [48487436795](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48487436795) / success | [48487436795](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48487436795) / 2026-12-10 14:27:49 +0800 | 25.7h | ok |
| `upstream-collect.yml` | daily, Beijing 00:55 | yes | ok | [48487441054](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48487441054) / completed | [48487441054](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48487441054) / success | [48487441054](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48487441054) / 2026-12-10 14:28:06 +0800 | 25.7h | ok |
| `scheduled-module-update.yml` | daily, Beijing 01:07 | yes | ok | [48489564037](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48489564037) / completed | [48489564037](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48489564037) / success | [48489564037](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48489564037) / 2026-12-10 14:43:29 +0800 | 25.5h | ok |
| `upstream-app-module-sync.yml` | daily, Beijing 01:19 | yes | fail | [48491461189](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48491461189) / completed | [48491461189](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48491461189) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `daily-schedule-watchdog.yml` | daily, Beijing 04:30 | yes | fail | [48509452994](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48509452994) / completed | [48509452994](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48509452994) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `repository-health.yml` | weekly, Sunday Beijing 01:37 | yes | ok | [47717180090](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47717180090) / completed | [47717180090](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47717180090) / success | [47717180090](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47717180090) / 2026-12-07 07:37:07 +0800 | 104.6h | ok |
| `module-factory-build.yml` | push/manual | observe | ok | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / completed | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / success | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / 2026-10-19 05:33:42 +0800 | 1282.6h | ok |
| `pages-deploy.yml` | Module Factory / watchdog / manual | observe | ok | [48509593959](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48509593959) / completed | [48509593959](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48509593959) / success | [48509593959](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48509593959) / 2026-12-10 16:57:31 +0800 | 23.2h | ok |
| `workflow-failure-issue.yml` | workflow_run | observe | ok | [48509625123](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48509625123) / completed | [48509625123](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48509625123) / success | [48509625123](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48509625123) / 2026-12-10 16:57:44 +0800 | 23.2h | ok |

## Policy

- Daily maintenance workflows should have a successful completed run within 40 hours.
- The watchdog itself is allowed 48 hours because it validates the previous run while the current run is still in progress.
- Repository health is weekly and should have a successful completed run within 9 days.
- Push-triggered and workflow-run issue workflows are observed but do not block on age.
- A latest failure on an older commit is a warning, not a blocker, when a fresh successful run still exists and the current commit is newer.
- Local API/network failures do not block local development; strict mode in the watchdog blocks real stale or failed scheduled automation.
