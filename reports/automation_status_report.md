# Automation Status Report

- Generated at: 2026-12-22 07:14:37 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Current commit: `a9a4c5cb`
- Overall status: `fail`
- Blocking findings: 4
- Warnings: 0

## Workflow Status

| Workflow | Cadence | Required | State | Latest run | Latest completed | Last success | Success age | Notes |
|---|---|---:|---|---|---|---|---:|---|
| `daily-module-update.yml` | daily, Beijing 00:37 | yes | ok | [50922688871](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50922688871) / in_progress | [50674641568](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50674641568) / success | [50674641568](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50674641568) / 2026-12-21 04:17:27 +0800 | 27.0h | ok |
| `daily-audit-and-repair.yml` | daily, Beijing 00:43 | yes | ok | [50922899255](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50922899255) / queued | [50674731555](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50674731555) / success | [50674731555](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50674731555) / 2026-12-21 04:17:40 +0800 | 26.9h | ok |
| `daily-invalid-source-repair.yml` | daily, Beijing 00:49 | yes | ok | [50674969261](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50674969261) / completed | [50674969261](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50674969261) / success | [50674969261](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50674969261) / 2026-12-21 04:19:41 +0800 | 26.9h | ok |
| `upstream-collect.yml` | daily, Beijing 00:55 | yes | ok | [50675123315](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50675123315) / completed | [50675123315](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50675123315) / success | [50675123315](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50675123315) / 2026-12-21 04:20:54 +0800 | 26.9h | ok |
| `scheduled-module-update.yml` | daily, Beijing 01:07 | yes | ok | [50676227231](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50676227231) / completed | [50676227231](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50676227231) / success | [50676227231](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50676227231) / 2026-12-21 04:31:44 +0800 | 26.7h | ok |
| `upstream-app-module-sync.yml` | daily, Beijing 01:19 | yes | fail | [50676745677](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50676745677) / completed | [50676745677](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50676745677) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `daily-schedule-watchdog.yml` | daily, Beijing 04:30 | yes | fail | [50696401778](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50696401778) / completed | [50696401778](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50696401778) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `repository-health.yml` | weekly, Sunday Beijing 01:37 | yes | ok | [50677234141](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50677234141) / completed | [50677234141](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50677234141) / success | [50677234141](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50677234141) / 2026-12-21 04:42:12 +0800 | 26.5h | ok |
| `module-factory-build.yml` | push/manual | observe | ok | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / completed | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / success | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / 2026-10-19 05:33:42 +0800 | 1537.7h | ok |
| `pages-deploy.yml` | Module Factory / watchdog / manual | observe | ok | [50696481452](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50696481452) / completed | [50696481452](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50696481452) / success | [50696481452](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50696481452) / 2026-12-21 07:45:13 +0800 | 23.5h | ok |
| `workflow-failure-issue.yml` | workflow_run | observe | ok | [50696507945](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50696507945) / completed | [50696507945](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50696507945) / success | [50696507945](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50696507945) / 2026-12-21 07:45:27 +0800 | 23.5h | ok |

## Policy

- Daily maintenance workflows should have a successful completed run within 40 hours.
- The watchdog itself is allowed 48 hours because it validates the previous run while the current run is still in progress.
- Repository health is weekly and should have a successful completed run within 9 days.
- Push-triggered and workflow-run issue workflows are observed but do not block on age.
- A latest failure on an older commit is a warning, not a blocker, when a fresh successful run still exists and the current commit is newer.
- Local API/network failures do not block local development; strict mode in the watchdog blocks real stale or failed scheduled automation.
