# Automation Status Report

- Generated at: 2026-12-25 05:28:17 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Current commit: `aef84b0d`
- Overall status: `fail`
- Blocking findings: 4
- Warnings: 0

## Workflow Status

| Workflow | Cadence | Required | State | Latest run | Latest completed | Last success | Success age | Notes |
|---|---|---:|---|---|---|---|---:|---|
| `daily-module-update.yml` | daily, Beijing 00:37 | yes | ok | [51669976835](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51669976835) / in_progress | [51442613831](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51442613831) / success | [51442613831](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51442613831) / 2026-12-24 05:31:39 +0800 | 23.9h | ok |
| `daily-audit-and-repair.yml` | daily, Beijing 00:43 | yes | ok | [51443105361](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51443105361) / completed | [51443105361](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51443105361) / success | [51443105361](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51443105361) / 2026-12-24 05:33:32 +0800 | 23.9h | ok |
| `daily-invalid-source-repair.yml` | daily, Beijing 00:49 | yes | ok | [51443968367](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51443968367) / completed | [51443968367](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51443968367) / success | [51443968367](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51443968367) / 2026-12-24 05:38:01 +0800 | 23.8h | ok |
| `upstream-collect.yml` | daily, Beijing 00:55 | yes | ok | [51444173638](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51444173638) / completed | [51444173638](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51444173638) / success | [51444173638](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51444173638) / 2026-12-24 05:39:04 +0800 | 23.8h | ok |
| `scheduled-module-update.yml` | daily, Beijing 01:07 | yes | ok | [51446699835](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51446699835) / completed | [51446699835](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51446699835) / success | [51446699835](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51446699835) / 2026-12-24 05:53:01 +0800 | 23.6h | ok |
| `upstream-app-module-sync.yml` | daily, Beijing 01:19 | yes | fail | [51447931195](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51447931195) / completed | [51447931195](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51447931195) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `daily-schedule-watchdog.yml` | daily, Beijing 04:30 | yes | fail | [51474425615](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51474425615) / completed | [51474425615](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51474425615) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `repository-health.yml` | weekly, Sunday Beijing 01:37 | yes | ok | [50677234141](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50677234141) / completed | [50677234141](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50677234141) / success | [50677234141](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50677234141) / 2026-12-21 04:42:12 +0800 | 96.8h | ok |
| `module-factory-build.yml` | push/manual | observe | ok | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / completed | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / success | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / 2026-10-19 05:33:42 +0800 | 1607.9h | ok |
| `pages-deploy.yml` | Module Factory / watchdog / manual | observe | ok | [51474547774](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51474547774) / completed | [51474547774](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51474547774) / success | [51474547774](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51474547774) / 2026-12-24 08:36:37 +0800 | 20.9h | ok |
| `workflow-failure-issue.yml` | workflow_run | observe | ok | [51474583674](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51474583674) / completed | [51474583674](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51474583674) / success | [51474583674](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51474583674) / 2026-12-24 08:37:05 +0800 | 20.9h | ok |

## Policy

- Daily maintenance workflows should have a successful completed run within 40 hours.
- The watchdog itself is allowed 48 hours because it validates the previous run while the current run is still in progress.
- Repository health is weekly and should have a successful completed run within 9 days.
- Push-triggered and workflow-run issue workflows are observed but do not block on age.
- A latest failure on an older commit is a warning, not a blocker, when a fresh successful run still exists and the current commit is newer.
- Local API/network failures do not block local development; strict mode in the watchdog blocks real stale or failed scheduled automation.
