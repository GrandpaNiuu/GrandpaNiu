# Automation Status Report

- Generated at: 2026-12-14 14:43:50 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Current commit: `41435ae3`
- Overall status: `fail`
- Blocking findings: 4
- Warnings: 0

## Workflow Status

| Workflow | Cadence | Required | State | Latest run | Latest completed | Last success | Success age | Notes |
|---|---|---:|---|---|---|---|---:|---|
| `daily-module-update.yml` | daily, Beijing 00:37 | yes | ok | [49229216750](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49229216750) / in_progress | [49077380638](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49077380638) / success | [49077380638](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49077380638) / 2026-12-13 14:36:11 +0800 | 24.1h | ok |
| `daily-audit-and-repair.yml` | daily, Beijing 00:43 | yes | ok | [49077476773](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49077476773) / completed | [49077476773](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49077476773) / success | [49077476773](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49077476773) / 2026-12-13 14:36:43 +0800 | 24.1h | ok |
| `daily-invalid-source-repair.yml` | daily, Beijing 00:49 | yes | ok | [49077636639](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49077636639) / completed | [49077636639](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49077636639) / success | [49077636639](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49077636639) / 2026-12-13 14:38:59 +0800 | 24.1h | ok |
| `upstream-collect.yml` | daily, Beijing 00:55 | yes | ok | [49077646837](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49077646837) / completed | [49077646837](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49077646837) / success | [49077646837](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49077646837) / 2026-12-13 14:39:19 +0800 | 24.1h | ok |
| `scheduled-module-update.yml` | daily, Beijing 01:07 | yes | ok | [49078494876](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49078494876) / completed | [49078494876](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49078494876) / success | [49078494876](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49078494876) / 2026-12-13 14:49:07 +0800 | 23.9h | ok |
| `upstream-app-module-sync.yml` | daily, Beijing 01:19 | yes | fail | [49078921056](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49078921056) / completed | [49078921056](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49078921056) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `daily-schedule-watchdog.yml` | daily, Beijing 04:30 | yes | fail | [49088960964](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49088960964) / completed | [49088960964](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49088960964) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `repository-health.yml` | weekly, Sunday Beijing 01:37 | yes | ok | [47717180090](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47717180090) / completed | [47717180090](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47717180090) / success | [47717180090](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47717180090) / 2026-12-07 07:37:07 +0800 | 175.1h | ok |
| `module-factory-build.yml` | push/manual | observe | ok | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / completed | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / success | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / 2026-10-19 05:33:42 +0800 | 1353.2h | ok |
| `pages-deploy.yml` | Module Factory / watchdog / manual | observe | ok | [49089018565](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49089018565) / completed | [49089018565](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49089018565) / success | [49089018565](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49089018565) / 2026-12-13 16:47:53 +0800 | 21.9h | ok |
| `workflow-failure-issue.yml` | workflow_run | observe | ok | [49089034029](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49089034029) / completed | [49089034029](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49089034029) / success | [49089034029](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49089034029) / 2026-12-13 16:48:02 +0800 | 21.9h | ok |

## Policy

- Daily maintenance workflows should have a successful completed run within 40 hours.
- The watchdog itself is allowed 48 hours because it validates the previous run while the current run is still in progress.
- Repository health is weekly and should have a successful completed run within 9 days.
- Push-triggered and workflow-run issue workflows are observed but do not block on age.
- A latest failure on an older commit is a warning, not a blocker, when a fresh successful run still exists and the current commit is newer.
- Local API/network failures do not block local development; strict mode in the watchdog blocks real stale or failed scheduled automation.
