# Automation Status Report

- Generated at: 2026-12-08 14:48:53 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Current commit: `161bb6d3`
- Overall status: `fail`
- Blocking findings: 4
- Warnings: 1

## Workflow Status

| Workflow | Cadence | Required | State | Latest run | Latest completed | Last success | Success age | Notes |
|---|---|---:|---|---|---|---|---:|---|
| `daily-module-update.yml` | daily, Beijing 00:37 | yes | ok | [47993848308](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47993848308) / completed | [47993848308](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47993848308) / success | [47993848308](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47993848308) / 2026-12-08 13:24:47 +0800 | 1.4h | ok |
| `daily-audit-and-repair.yml` | daily, Beijing 00:43 | yes | ok | [47994087177](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47994087177) / completed | [47994087177](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47994087177) / success | [47994087177](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47994087177) / 2026-12-08 13:25:43 +0800 | 1.4h | ok |
| `daily-invalid-source-repair.yml` | daily, Beijing 00:49 | yes | ok | [47994385429](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47994385429) / completed | [47994385429](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47994385429) / success | [47994385429](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47994385429) / 2026-12-08 13:27:53 +0800 | 1.4h | ok |
| `upstream-collect.yml` | daily, Beijing 00:55 | yes | ok | [47994526102](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47994526102) / completed | [47994526102](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47994526102) / success | [47994526102](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47994526102) / 2026-12-08 13:28:59 +0800 | 1.3h | ok |
| `scheduled-module-update.yml` | daily, Beijing 01:07 | yes | ok | [47995525504](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47995525504) / completed | [47995525504](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47995525504) / success | [47995525504](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47995525504) / 2026-12-08 13:36:50 +0800 | 1.2h | ok |
| `upstream-app-module-sync.yml` | daily, Beijing 01:19 | yes | fail | [47996388118](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47996388118) / completed | [47996388118](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47996388118) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `daily-schedule-watchdog.yml` | daily, Beijing 04:30 | yes | fail | [48005270787](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48005270787) / in_progress | [47732331433](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47732331433) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `repository-health.yml` | weekly, Sunday Beijing 01:37 | yes | ok | [47717180090](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47717180090) / completed | [47717180090](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47717180090) / success | [47717180090](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47717180090) / 2026-12-07 07:37:07 +0800 | 31.2h | ok |
| `module-factory-build.yml` | push/manual | observe | ok | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / completed | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / success | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / 2026-10-19 05:33:42 +0800 | 1209.3h | ok |
| `pages-deploy.yml` | Module Factory / watchdog / manual | observe | ok | [47732411937](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47732411937) / completed | [47732411937](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47732411937) / success | [47732411937](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47732411937) / 2026-12-07 09:58:16 +0800 | 28.8h | ok |
| `workflow-failure-issue.yml` | workflow_run | observe | ok | [47996524244](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47996524244) / completed | [47996524244](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47996524244) / success | [47996524244](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47996524244) / 2026-12-08 13:43:57 +0800 | 1.1h | ok |

## Policy

- Daily maintenance workflows should have a successful completed run within 40 hours.
- The watchdog itself is allowed 48 hours because it validates the previous run while the current run is still in progress.
- Repository health is weekly and should have a successful completed run within 9 days.
- Push-triggered and workflow-run issue workflows are observed but do not block on age.
- A latest failure on an older commit is a warning, not a blocker, when a fresh successful run still exists and the current commit is newer.
- Local API/network failures do not block local development; strict mode in the watchdog blocks real stale or failed scheduled automation.
