# Automation Status Report

- Generated at: 2026-12-09 10:05:45 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Current commit: `19d7f672`
- Overall status: `fail`
- Blocking findings: 4
- Warnings: 0

## Workflow Status

| Workflow | Cadence | Required | State | Latest run | Latest completed | Last success | Success age | Notes |
|---|---|---:|---|---|---|---|---:|---|
| `daily-module-update.yml` | daily, Beijing 00:37 | yes | ok | [48210130527](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48210130527) / in_progress | [47993848308](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47993848308) / success | [47993848308](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47993848308) / 2026-12-08 13:24:47 +0800 | 20.7h | ok |
| `daily-audit-and-repair.yml` | daily, Beijing 00:43 | yes | ok | [47994087177](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47994087177) / completed | [47994087177](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47994087177) / success | [47994087177](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47994087177) / 2026-12-08 13:25:43 +0800 | 20.7h | ok |
| `daily-invalid-source-repair.yml` | daily, Beijing 00:49 | yes | ok | [47994385429](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47994385429) / completed | [47994385429](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47994385429) / success | [47994385429](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47994385429) / 2026-12-08 13:27:53 +0800 | 20.6h | ok |
| `upstream-collect.yml` | daily, Beijing 00:55 | yes | ok | [47994526102](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47994526102) / completed | [47994526102](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47994526102) / success | [47994526102](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47994526102) / 2026-12-08 13:28:59 +0800 | 20.6h | ok |
| `scheduled-module-update.yml` | daily, Beijing 01:07 | yes | ok | [47995525504](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47995525504) / completed | [47995525504](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47995525504) / success | [47995525504](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47995525504) / 2026-12-08 13:36:50 +0800 | 20.5h | ok |
| `upstream-app-module-sync.yml` | daily, Beijing 01:19 | yes | fail | [47996388118](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47996388118) / completed | [47996388118](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47996388118) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `daily-schedule-watchdog.yml` | daily, Beijing 04:30 | yes | fail | [48005270787](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48005270787) / completed | [48005270787](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48005270787) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `repository-health.yml` | weekly, Sunday Beijing 01:37 | yes | ok | [47717180090](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47717180090) / completed | [47717180090](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47717180090) / success | [47717180090](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47717180090) / 2026-12-07 07:37:07 +0800 | 50.5h | ok |
| `module-factory-build.yml` | push/manual | observe | ok | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / completed | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / success | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / 2026-10-19 05:33:42 +0800 | 1228.5h | ok |
| `pages-deploy.yml` | Module Factory / watchdog / manual | observe | ok | [48005374183](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48005374183) / completed | [48005374183](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48005374183) / success | [48005374183](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48005374183) / 2026-12-08 14:49:23 +0800 | 19.3h | ok |
| `workflow-failure-issue.yml` | workflow_run | observe | ok | [48005401439](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48005401439) / completed | [48005401439](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48005401439) / success | [48005401439](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48005401439) / 2026-12-08 14:49:33 +0800 | 19.3h | ok |

## Policy

- Daily maintenance workflows should have a successful completed run within 40 hours.
- The watchdog itself is allowed 48 hours because it validates the previous run while the current run is still in progress.
- Repository health is weekly and should have a successful completed run within 9 days.
- Push-triggered and workflow-run issue workflows are observed but do not block on age.
- A latest failure on an older commit is a warning, not a blocker, when a fresh successful run still exists and the current commit is newer.
- Local API/network failures do not block local development; strict mode in the watchdog blocks real stale or failed scheduled automation.
