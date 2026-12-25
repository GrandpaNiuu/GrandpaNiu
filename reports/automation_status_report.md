# Automation Status Report

- Generated at: 2026-12-25 08:29:15 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Current commit: `cfdeb2ef`
- Overall status: `fail`
- Blocking findings: 4
- Warnings: 1

## Workflow Status

| Workflow | Cadence | Required | State | Latest run | Latest completed | Last success | Success age | Notes |
|---|---|---:|---|---|---|---|---:|---|
| `daily-module-update.yml` | daily, Beijing 00:37 | yes | ok | [51669976835](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51669976835) / completed | [51669976835](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51669976835) / success | [51669976835](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51669976835) / 2026-12-25 05:28:36 +0800 | 3.0h | ok |
| `daily-audit-and-repair.yml` | daily, Beijing 00:43 | yes | ok | [51670287123](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51670287123) / completed | [51670287123](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51670287123) / success | [51670287123](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51670287123) / 2026-12-25 05:30:27 +0800 | 3.0h | ok |
| `daily-invalid-source-repair.yml` | daily, Beijing 00:49 | yes | ok | [51671418159](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51671418159) / completed | [51671418159](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51671418159) / success | [51671418159](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51671418159) / 2026-12-25 05:38:20 +0800 | 2.8h | ok |
| `upstream-collect.yml` | daily, Beijing 00:55 | yes | ok | [51671639646](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51671639646) / completed | [51671639646](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51671639646) / success | [51671639646](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51671639646) / 2026-12-25 05:39:46 +0800 | 2.8h | ok |
| `scheduled-module-update.yml` | daily, Beijing 01:07 | yes | ok | [51673738868](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51673738868) / completed | [51673738868](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51673738868) / success | [51673738868](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51673738868) / 2026-12-25 05:55:25 +0800 | 2.6h | ok |
| `upstream-app-module-sync.yml` | daily, Beijing 01:19 | yes | fail | [51674760742](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51674760742) / completed | [51674760742](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51674760742) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `daily-schedule-watchdog.yml` | daily, Beijing 04:30 | yes | fail | [51694121990](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51694121990) / in_progress | [51474425615](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51474425615) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `repository-health.yml` | weekly, Sunday Beijing 01:37 | yes | ok | [50677234141](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50677234141) / completed | [50677234141](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50677234141) / success | [50677234141](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50677234141) / 2026-12-21 04:42:12 +0800 | 99.8h | ok |
| `module-factory-build.yml` | push/manual | observe | ok | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / completed | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / success | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / 2026-10-19 05:33:42 +0800 | 1610.9h | ok |
| `pages-deploy.yml` | Module Factory / watchdog / manual | observe | ok | [51474547774](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51474547774) / completed | [51474547774](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51474547774) / success | [51474547774](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51474547774) / 2026-12-24 08:36:37 +0800 | 23.9h | ok |
| `workflow-failure-issue.yml` | workflow_run | observe | ok | [51674924366](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51674924366) / completed | [51674924366](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51674924366) / success | [51674924366](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51674924366) / 2026-12-25 06:03:34 +0800 | 2.4h | ok |

## Policy

- Daily maintenance workflows should have a successful completed run within 40 hours.
- The watchdog itself is allowed 48 hours because it validates the previous run while the current run is still in progress.
- Repository health is weekly and should have a successful completed run within 9 days.
- Push-triggered and workflow-run issue workflows are observed but do not block on age.
- A latest failure on an older commit is a warning, not a blocker, when a fresh successful run still exists and the current commit is newer.
- Local API/network failures do not block local development; strict mode in the watchdog blocks real stale or failed scheduled automation.
