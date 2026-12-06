# Automation Status Report

- Generated at: 2026-12-07 06:55:08 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Current commit: `a77cef0e`
- Overall status: `fail`
- Blocking findings: 4
- Warnings: 0

## Workflow Status

| Workflow | Cadence | Required | State | Latest run | Latest completed | Last success | Success age | Notes |
|---|---|---:|---|---|---|---|---:|---|
| `daily-module-update.yml` | daily, Beijing 00:37 | yes | ok | [47712907873](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47712907873) / in_progress | [47578897059](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47578897059) / success | [47578897059](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47578897059) / 2026-12-06 06:49:11 +0800 | 24.1h | ok |
| `daily-audit-and-repair.yml` | daily, Beijing 00:43 | yes | ok | [47579012970](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47579012970) / completed | [47579012970](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47579012970) / success | [47579012970](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47579012970) / 2026-12-06 06:49:58 +0800 | 24.1h | ok |
| `daily-invalid-source-repair.yml` | daily, Beijing 00:49 | yes | ok | [47579237826](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47579237826) / completed | [47579237826](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47579237826) / success | [47579237826](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47579237826) / 2026-12-06 06:52:10 +0800 | 24.0h | ok |
| `upstream-collect.yml` | daily, Beijing 00:55 | yes | ok | [47579254558](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47579254558) / completed | [47579254558](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47579254558) / success | [47579254558](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47579254558) / 2026-12-06 06:52:19 +0800 | 24.0h | ok |
| `scheduled-module-update.yml` | daily, Beijing 01:07 | yes | ok | [47579966415](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47579966415) / completed | [47579966415](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47579966415) / success | [47579966415](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47579966415) / 2026-12-06 07:00:48 +0800 | 23.9h | ok |
| `upstream-app-module-sync.yml` | daily, Beijing 01:19 | yes | fail | [47581603998](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47581603998) / completed | [47581603998](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47581603998) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `daily-schedule-watchdog.yml` | daily, Beijing 04:30 | yes | fail | [47595000966](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47595000966) / completed | [47595000966](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47595000966) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `repository-health.yml` | weekly, Sunday Beijing 01:37 | yes | ok | [46322567394](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46322567394) / completed | [46322567394](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46322567394) / success | [46322567394](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46322567394) / 2026-11-30 07:19:38 +0800 | 167.6h | ok |
| `module-factory-build.yml` | push/manual | observe | ok | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / completed | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / success | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / 2026-10-19 05:33:42 +0800 | 1177.4h | ok |
| `pages-deploy.yml` | Module Factory / watchdog / manual | observe | ok | [47595062228](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47595062228) / completed | [47595062228](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47595062228) / success | [47595062228](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47595062228) / 2026-12-06 09:49:45 +0800 | 21.1h | ok |
| `workflow-failure-issue.yml` | workflow_run | observe | ok | [47595072832](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47595072832) / completed | [47595072832](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47595072832) / success | [47595072832](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47595072832) / 2026-12-06 09:49:58 +0800 | 21.1h | ok |

## Policy

- Daily maintenance workflows should have a successful completed run within 40 hours.
- The watchdog itself is allowed 48 hours because it validates the previous run while the current run is still in progress.
- Repository health is weekly and should have a successful completed run within 9 days.
- Push-triggered and workflow-run issue workflows are observed but do not block on age.
- A latest failure on an older commit is a warning, not a blocker, when a fresh successful run still exists and the current commit is newer.
- Local API/network failures do not block local development; strict mode in the watchdog blocks real stale or failed scheduled automation.
