# Automation Status Report

- Generated at: 2026-12-31 06:26:17 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Current commit: `d6fbec14`
- Overall status: `fail`
- Blocking findings: 4
- Warnings: 0

## Workflow Status

| Workflow | Cadence | Required | State | Latest run | Latest completed | Last success | Success age | Notes |
|---|---|---:|---|---|---|---|---:|---|
| `daily-module-update.yml` | daily, Beijing 00:37 | yes | ok | [52852640357](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52852640357) / in_progress | [52626540577](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52626540577) / success | [52626540577](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52626540577) / 2026-12-30 06:23:27 +0800 | 24.0h | ok |
| `daily-audit-and-repair.yml` | daily, Beijing 00:43 | yes | ok | [52626810471](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52626810471) / completed | [52626810471](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52626810471) / success | [52626810471](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52626810471) / 2026-12-30 06:24:33 +0800 | 24.0h | ok |
| `daily-invalid-source-repair.yml` | daily, Beijing 00:49 | yes | ok | [52627344510](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52627344510) / completed | [52627344510](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52627344510) / success | [52627344510](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52627344510) / 2026-12-30 06:27:37 +0800 | 24.0h | ok |
| `upstream-collect.yml` | daily, Beijing 00:55 | yes | ok | [52627436568](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52627436568) / completed | [52627436568](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52627436568) / success | [52627436568](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52627436568) / 2026-12-30 06:28:14 +0800 | 24.0h | ok |
| `scheduled-module-update.yml` | daily, Beijing 01:07 | yes | ok | [52629223752](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52629223752) / completed | [52629223752](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52629223752) / success | [52629223752](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52629223752) / 2026-12-30 06:39:41 +0800 | 23.8h | ok |
| `upstream-app-module-sync.yml` | daily, Beijing 01:19 | yes | fail | [52630066129](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52630066129) / completed | [52630066129](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52630066129) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `daily-schedule-watchdog.yml` | daily, Beijing 04:30 | yes | fail | [52654369469](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52654369469) / completed | [52654369469](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52654369469) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `repository-health.yml` | weekly, Sunday Beijing 01:37 | yes | ok | [52174761086](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52174761086) / completed | [52174761086](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52174761086) / success | [52174761086](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52174761086) / 2026-12-28 05:34:55 +0800 | 72.9h | ok |
| `module-factory-build.yml` | push/manual | observe | ok | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / completed | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / success | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / 2026-10-19 05:33:42 +0800 | 1752.9h | ok |
| `pages-deploy.yml` | Module Factory / watchdog / manual | observe | ok | [52654475448](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52654475448) / completed | [52654475448](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52654475448) / success | [52654475448](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52654475448) / 2026-12-30 09:26:38 +0800 | 21.0h | ok |
| `workflow-failure-issue.yml` | workflow_run | observe | ok | [52654544855](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52654544855) / completed | [52654544855](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52654544855) / success | [52654544855](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52654544855) / 2026-12-30 09:26:51 +0800 | 21.0h | ok |

## Policy

- Daily maintenance workflows should have a successful completed run within 40 hours.
- The watchdog itself is allowed 48 hours because it validates the previous run while the current run is still in progress.
- Repository health is weekly and should have a successful completed run within 9 days.
- Push-triggered and workflow-run issue workflows are observed but do not block on age.
- A latest failure on an older commit is a warning, not a blocker, when a fresh successful run still exists and the current commit is newer.
- Local API/network failures do not block local development; strict mode in the watchdog blocks real stale or failed scheduled automation.
