# Automation Status Report

- Generated at: 2026-12-19 04:47:04 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Current commit: `b08aecf8`
- Overall status: `fail`
- Blocking findings: 4
- Warnings: 0

## Workflow Status

| Workflow | Cadence | Required | State | Latest run | Latest completed | Last success | Success age | Notes |
|---|---|---:|---|---|---|---|---:|---|
| `daily-module-update.yml` | daily, Beijing 00:37 | yes | ok | [50384962845](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50384962845) / in_progress | [50153368776](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50153368776) / success | [50153368776](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50153368776) / 2026-12-18 04:45:34 +0800 | 24.0h | ok |
| `daily-audit-and-repair.yml` | daily, Beijing 00:43 | yes | ok | [50153647562](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50153647562) / completed | [50153647562](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50153647562) / success | [50153647562](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50153647562) / 2026-12-18 04:46:19 +0800 | 24.0h | ok |
| `daily-invalid-source-repair.yml` | daily, Beijing 00:49 | yes | ok | [50154363819](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50154363819) / completed | [50154363819](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50154363819) / success | [50154363819](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50154363819) / 2026-12-18 04:50:13 +0800 | 23.9h | ok |
| `upstream-collect.yml` | daily, Beijing 00:55 | yes | ok | [50154489074](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50154489074) / completed | [50154489074](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50154489074) / success | [50154489074](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50154489074) / 2026-12-18 04:50:38 +0800 | 23.9h | ok |
| `scheduled-module-update.yml` | daily, Beijing 01:07 | yes | ok | [50157250262](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50157250262) / completed | [50157250262](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50157250262) / success | [50157250262](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50157250262) / 2026-12-18 05:05:28 +0800 | 23.7h | ok |
| `upstream-app-module-sync.yml` | daily, Beijing 01:19 | yes | fail | [50160175158](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50160175158) / completed | [50160175158](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50160175158) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `daily-schedule-watchdog.yml` | daily, Beijing 04:30 | yes | fail | [50185814694](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50185814694) / completed | [50185814694](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50185814694) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `repository-health.yml` | weekly, Sunday Beijing 01:37 | yes | ok | [49232759279](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49232759279) / completed | [49232759279](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49232759279) / success | [49232759279](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49232759279) / 2026-12-14 15:09:57 +0800 | 109.6h | ok |
| `module-factory-build.yml` | push/manual | observe | ok | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / completed | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / success | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / 2026-10-19 05:33:42 +0800 | 1463.2h | ok |
| `pages-deploy.yml` | Module Factory / watchdog / manual | observe | ok | [50185949955](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50185949955) / completed | [50185949955](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50185949955) / success | [50185949955](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50185949955) / 2026-12-18 07:45:14 +0800 | 21.0h | ok |
| `workflow-failure-issue.yml` | workflow_run | observe | ok | [50186025471](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50186025471) / completed | [50186025471](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50186025471) / success | [50186025471](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50186025471) / 2026-12-18 07:45:29 +0800 | 21.0h | ok |

## Policy

- Daily maintenance workflows should have a successful completed run within 40 hours.
- The watchdog itself is allowed 48 hours because it validates the previous run while the current run is still in progress.
- Repository health is weekly and should have a successful completed run within 9 days.
- Push-triggered and workflow-run issue workflows are observed but do not block on age.
- A latest failure on an older commit is a warning, not a blocker, when a fresh successful run still exists and the current commit is newer.
- Local API/network failures do not block local development; strict mode in the watchdog blocks real stale or failed scheduled automation.
