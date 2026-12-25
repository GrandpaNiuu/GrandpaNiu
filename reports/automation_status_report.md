# Automation Status Report

- Generated at: 2026-12-26 05:32:51 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Current commit: `71de9c38`
- Overall status: `fail`
- Blocking findings: 4
- Warnings: 0

## Workflow Status

| Workflow | Cadence | Required | State | Latest run | Latest completed | Last success | Success age | Notes |
|---|---|---:|---|---|---|---|---:|---|
| `daily-module-update.yml` | daily, Beijing 00:37 | yes | ok | [51851013813](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51851013813) / in_progress | [51669976835](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51669976835) / success | [51669976835](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51669976835) / 2026-12-25 05:28:36 +0800 | 24.1h | ok |
| `daily-audit-and-repair.yml` | daily, Beijing 00:43 | yes | ok | [51670287123](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51670287123) / completed | [51670287123](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51670287123) / success | [51670287123](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51670287123) / 2026-12-25 05:30:27 +0800 | 24.0h | ok |
| `daily-invalid-source-repair.yml` | daily, Beijing 00:49 | yes | ok | [51671418159](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51671418159) / completed | [51671418159](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51671418159) / success | [51671418159](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51671418159) / 2026-12-25 05:38:20 +0800 | 23.9h | ok |
| `upstream-collect.yml` | daily, Beijing 00:55 | yes | ok | [51671639646](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51671639646) / completed | [51671639646](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51671639646) / success | [51671639646](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51671639646) / 2026-12-25 05:39:46 +0800 | 23.9h | ok |
| `scheduled-module-update.yml` | daily, Beijing 01:07 | yes | ok | [51673738868](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51673738868) / completed | [51673738868](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51673738868) / success | [51673738868](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51673738868) / 2026-12-25 05:55:25 +0800 | 23.6h | ok |
| `upstream-app-module-sync.yml` | daily, Beijing 01:19 | yes | fail | [51674760742](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51674760742) / completed | [51674760742](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51674760742) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `daily-schedule-watchdog.yml` | daily, Beijing 04:30 | yes | fail | [51694121990](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51694121990) / completed | [51694121990](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51694121990) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `repository-health.yml` | weekly, Sunday Beijing 01:37 | yes | ok | [50677234141](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50677234141) / completed | [50677234141](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50677234141) / success | [50677234141](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50677234141) / 2026-12-21 04:42:12 +0800 | 120.8h | ok |
| `module-factory-build.yml` | push/manual | observe | ok | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / completed | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / success | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / 2026-10-19 05:33:42 +0800 | 1632.0h | ok |
| `pages-deploy.yml` | Module Factory / watchdog / manual | observe | ok | [51694231058](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51694231058) / completed | [51694231058](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51694231058) / success | [51694231058](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51694231058) / 2026-12-25 08:29:49 +0800 | 21.1h | ok |
| `workflow-failure-issue.yml` | workflow_run | observe | ok | [51694260882](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51694260882) / completed | [51694260882](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51694260882) / success | [51694260882](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51694260882) / 2026-12-25 08:30:03 +0800 | 21.0h | ok |

## Policy

- Daily maintenance workflows should have a successful completed run within 40 hours.
- The watchdog itself is allowed 48 hours because it validates the previous run while the current run is still in progress.
- Repository health is weekly and should have a successful completed run within 9 days.
- Push-triggered and workflow-run issue workflows are observed but do not block on age.
- A latest failure on an older commit is a warning, not a blocker, when a fresh successful run still exists and the current commit is newer.
- Local API/network failures do not block local development; strict mode in the watchdog blocks real stale or failed scheduled automation.
