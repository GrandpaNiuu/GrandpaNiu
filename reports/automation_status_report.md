# Automation Status Report

- Generated at: 2026-12-28 04:58:39 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Current commit: `2ef7589d`
- Overall status: `fail`
- Blocking findings: 4
- Warnings: 0

## Workflow Status

| Workflow | Cadence | Required | State | Latest run | Latest completed | Last success | Success age | Notes |
|---|---|---:|---|---|---|---|---:|---|
| `daily-module-update.yml` | daily, Beijing 00:37 | yes | ok | [52170427246](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52170427246) / in_progress | [52003526370](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52003526370) / success | [52003526370](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52003526370) / 2026-12-27 04:23:41 +0800 | 24.6h | ok |
| `daily-audit-and-repair.yml` | daily, Beijing 00:43 | yes | ok | [52003991896](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52003991896) / completed | [52003991896](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52003991896) / success | [52003991896](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52003991896) / 2026-12-27 04:27:12 +0800 | 24.5h | ok |
| `daily-invalid-source-repair.yml` | daily, Beijing 00:49 | yes | ok | [52004387638](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52004387638) / completed | [52004387638](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52004387638) / success | [52004387638](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52004387638) / 2026-12-27 04:30:36 +0800 | 24.5h | ok |
| `upstream-collect.yml` | daily, Beijing 00:55 | yes | ok | [52004478116](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52004478116) / completed | [52004478116](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52004478116) / success | [52004478116](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52004478116) / 2026-12-27 04:30:57 +0800 | 24.5h | ok |
| `scheduled-module-update.yml` | daily, Beijing 01:07 | yes | ok | [52006098623](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52006098623) / completed | [52006098623](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52006098623) / success | [52006098623](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52006098623) / 2026-12-27 04:45:10 +0800 | 24.2h | ok |
| `upstream-app-module-sync.yml` | daily, Beijing 01:19 | yes | fail | [52007677700](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52007677700) / completed | [52007677700](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52007677700) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `daily-schedule-watchdog.yml` | daily, Beijing 04:30 | yes | fail | [52027495017](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52027495017) / completed | [52027495017](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52027495017) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `repository-health.yml` | weekly, Sunday Beijing 01:37 | yes | ok | [50677234141](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50677234141) / completed | [50677234141](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50677234141) / success | [50677234141](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50677234141) / 2026-12-21 04:42:12 +0800 | 168.3h | ok |
| `module-factory-build.yml` | push/manual | observe | ok | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / completed | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / success | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / 2026-10-19 05:33:42 +0800 | 1679.4h | ok |
| `pages-deploy.yml` | Module Factory / watchdog / manual | observe | ok | [52027574220](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52027574220) / completed | [52027574220](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52027574220) / success | [52027574220](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52027574220) / 2026-12-27 07:52:13 +0800 | 21.1h | ok |
| `workflow-failure-issue.yml` | workflow_run | observe | ok | [52027616340](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52027616340) / completed | [52027616340](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52027616340) / success | [52027616340](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52027616340) / 2026-12-27 07:52:24 +0800 | 21.1h | ok |

## Policy

- Daily maintenance workflows should have a successful completed run within 40 hours.
- The watchdog itself is allowed 48 hours because it validates the previous run while the current run is still in progress.
- Repository health is weekly and should have a successful completed run within 9 days.
- Push-triggered and workflow-run issue workflows are observed but do not block on age.
- A latest failure on an older commit is a warning, not a blocker, when a fresh successful run still exists and the current commit is newer.
- Local API/network failures do not block local development; strict mode in the watchdog blocks real stale or failed scheduled automation.
