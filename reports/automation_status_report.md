# Automation Status Report

- Generated at: 2026-12-19 07:47:38 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Current commit: `cdf49420`
- Overall status: `fail`
- Blocking findings: 4
- Warnings: 2

## Workflow Status

| Workflow | Cadence | Required | State | Latest run | Latest completed | Last success | Success age | Notes |
|---|---|---:|---|---|---|---|---:|---|
| `daily-module-update.yml` | daily, Beijing 00:37 | yes | ok | [50384962845](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50384962845) / completed | [50384962845](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50384962845) / success | [50384962845](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50384962845) / 2026-12-19 04:47:21 +0800 | 3.0h | ok |
| `daily-audit-and-repair.yml` | daily, Beijing 00:43 | yes | ok | [50385128414](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50385128414) / completed | [50385128414](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50385128414) / success | [50385128414](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50385128414) / 2026-12-19 04:47:47 +0800 | 3.0h | ok |
| `daily-invalid-source-repair.yml` | daily, Beijing 00:49 | yes | ok | [50385688632](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50385688632) / completed | [50385688632](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50385688632) / success | [50385688632](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50385688632) / 2026-12-19 04:51:08 +0800 | 2.9h | ok |
| `upstream-collect.yml` | daily, Beijing 00:55 | yes | warn | [50385752931](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50385752931) / completed | [50385752931](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50385752931) / failure | [50154489074](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50154489074) / 2026-12-18 04:50:38 +0800 | 27.0h | latest completed run is failure on older commit 0c506de4; current commit cdf49420 will be checked by the next run |
| `scheduled-module-update.yml` | daily, Beijing 01:07 | yes | ok | [50387491281](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50387491281) / completed | [50387491281](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50387491281) / success | [50387491281](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50387491281) / 2026-12-19 05:52:49 +0800 | 1.9h | ok |
| `upstream-app-module-sync.yml` | daily, Beijing 01:19 | yes | fail | [50389577811](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50389577811) / completed | [50389577811](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50389577811) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `daily-schedule-watchdog.yml` | daily, Beijing 04:30 | yes | fail | [50413021874](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50413021874) / in_progress | [50185814694](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50185814694) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `repository-health.yml` | weekly, Sunday Beijing 01:37 | yes | ok | [49232759279](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49232759279) / completed | [49232759279](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49232759279) / success | [49232759279](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49232759279) / 2026-12-14 15:09:57 +0800 | 112.6h | ok |
| `module-factory-build.yml` | push/manual | observe | ok | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / completed | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / success | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / 2026-10-19 05:33:42 +0800 | 1466.2h | ok |
| `pages-deploy.yml` | Module Factory / watchdog / manual | observe | ok | [50185949955](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50185949955) / completed | [50185949955](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50185949955) / success | [50185949955](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50185949955) / 2026-12-18 07:45:14 +0800 | 24.0h | ok |
| `workflow-failure-issue.yml` | workflow_run | observe | ok | [50396061251](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50396061251) / completed | [50396061251](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50396061251) / success | [50396061251](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50396061251) / 2026-12-19 05:53:05 +0800 | 1.9h | ok |

## Policy

- Daily maintenance workflows should have a successful completed run within 40 hours.
- The watchdog itself is allowed 48 hours because it validates the previous run while the current run is still in progress.
- Repository health is weekly and should have a successful completed run within 9 days.
- Push-triggered and workflow-run issue workflows are observed but do not block on age.
- A latest failure on an older commit is a warning, not a blocker, when a fresh successful run still exists and the current commit is newer.
- Local API/network failures do not block local development; strict mode in the watchdog blocks real stale or failed scheduled automation.
