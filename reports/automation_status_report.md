# Automation Status Report

- Generated at: 2026-12-13 14:35:56 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Current commit: `d0b61249`
- Overall status: `fail`
- Blocking findings: 4
- Warnings: 0

## Workflow Status

| Workflow | Cadence | Required | State | Latest run | Latest completed | Last success | Success age | Notes |
|---|---|---:|---|---|---|---|---:|---|
| `daily-module-update.yml` | daily, Beijing 00:37 | yes | ok | [49077380638](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49077380638) / in_progress | [48951962936](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48951962936) / success | [48951962936](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48951962936) / 2026-12-12 16:24:28 +0800 | 22.2h | ok |
| `daily-audit-and-repair.yml` | daily, Beijing 00:43 | yes | ok | [48952122844](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48952122844) / completed | [48952122844](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48952122844) / success | [48952122844](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48952122844) / 2026-12-12 16:25:53 +0800 | 22.2h | ok |
| `daily-invalid-source-repair.yml` | daily, Beijing 00:49 | yes | ok | [48952320932](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48952320932) / completed | [48952320932](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48952320932) / success | [48952320932](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48952320932) / 2026-12-12 16:28:11 +0800 | 22.1h | ok |
| `upstream-collect.yml` | daily, Beijing 00:55 | yes | ok | [48952360483](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48952360483) / completed | [48952360483](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48952360483) / success | [48952360483](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48952360483) / 2026-12-12 16:28:19 +0800 | 22.1h | ok |
| `scheduled-module-update.yml` | daily, Beijing 01:07 | yes | ok | [48953456939](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48953456939) / completed | [48953456939](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48953456939) / success | [48953456939](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48953456939) / 2026-12-12 16:40:52 +0800 | 21.9h | ok |
| `upstream-app-module-sync.yml` | daily, Beijing 01:19 | yes | fail | [48954346406](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48954346406) / completed | [48954346406](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48954346406) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `daily-schedule-watchdog.yml` | daily, Beijing 04:30 | yes | fail | [48964298828](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48964298828) / completed | [48964298828](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48964298828) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `repository-health.yml` | weekly, Sunday Beijing 01:37 | yes | ok | [47717180090](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47717180090) / completed | [47717180090](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47717180090) / success | [47717180090](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47717180090) / 2026-12-07 07:37:07 +0800 | 151.0h | ok |
| `module-factory-build.yml` | push/manual | observe | ok | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / completed | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / success | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / 2026-10-19 05:33:42 +0800 | 1329.0h | ok |
| `pages-deploy.yml` | Module Factory / watchdog / manual | observe | ok | [48964357302](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48964357302) / completed | [48964357302](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48964357302) / success | [48964357302](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48964357302) / 2026-12-12 18:40:04 +0800 | 19.9h | ok |
| `workflow-failure-issue.yml` | workflow_run | observe | ok | [48964373177](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48964373177) / completed | [48964373177](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48964373177) / success | [48964373177](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48964373177) / 2026-12-12 18:40:17 +0800 | 19.9h | ok |

## Policy

- Daily maintenance workflows should have a successful completed run within 40 hours.
- The watchdog itself is allowed 48 hours because it validates the previous run while the current run is still in progress.
- Repository health is weekly and should have a successful completed run within 9 days.
- Push-triggered and workflow-run issue workflows are observed but do not block on age.
- A latest failure on an older commit is a warning, not a blocker, when a fresh successful run still exists and the current commit is newer.
- Local API/network failures do not block local development; strict mode in the watchdog blocks real stale or failed scheduled automation.
