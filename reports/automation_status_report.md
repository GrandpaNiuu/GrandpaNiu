# Automation Status Report

- Generated at: 2027-01-01 13:37:24 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Current commit: `f4914264`
- Overall status: `warn`
- Blocking findings: 0
- Warnings: 1

## Workflow Status

| Workflow | Cadence | Required | State | Latest run | Latest completed | Last success | Success age | Notes |
|---|---|---:|---|---|---|---|---:|---|
| `daily-module-update.yml` | daily, Beijing 00:37 | yes | ok | [53046037189](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53046037189) / completed | [53046037189](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53046037189) / success | [53046037189](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53046037189) / 2027-01-01 06:09:25 +0800 | 7.5h | ok |
| `daily-audit-and-repair.yml` | daily, Beijing 00:43 | yes | ok | [53046404027](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53046404027) / completed | [53046404027](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53046404027) / success | [53046404027](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53046404027) / 2027-01-01 06:11:30 +0800 | 7.4h | ok |
| `daily-invalid-source-repair.yml` | daily, Beijing 00:49 | yes | ok | [53047241556](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53047241556) / completed | [53047241556](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53047241556) / success | [53047241556](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53047241556) / 2027-01-01 06:18:15 +0800 | 7.3h | ok |
| `upstream-collect.yml` | daily, Beijing 00:55 | yes | ok | [53047422037](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53047422037) / completed | [53047422037](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53047422037) / success | [53047422037](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53047422037) / 2027-01-01 06:19:35 +0800 | 7.3h | ok |
| `scheduled-module-update.yml` | daily, Beijing 01:07 | yes | ok | [53049314690](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53049314690) / completed | [53049314690](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53049314690) / success | [53049314690](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53049314690) / 2027-01-01 06:35:45 +0800 | 7.0h | ok |
| `upstream-app-module-sync.yml` | daily, Beijing 01:19 | yes | ok | [53050178162](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53050178162) / completed | [53050178162](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53050178162) / success | [53050178162](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53050178162) / 2027-01-01 06:43:42 +0800 | 6.9h | ok |
| `daily-schedule-watchdog.yml` | daily, Beijing 04:30 | yes | ok | [53069364445](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53069364445) / completed | [53069364445](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53069364445) / success | [53069364445](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53069364445) / 2027-01-01 09:30:09 +0800 | 4.1h | ok |
| `repository-health.yml` | weekly, Sunday Beijing 01:37 | yes | ok | [52174761086](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52174761086) / completed | [52174761086](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52174761086) / success | [52174761086](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52174761086) / 2026-12-28 05:34:55 +0800 | 104.0h | ok |
| `module-factory-build.yml` | push/manual | observe | warn | [53095287384](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53095287384) / in_progress | [53095241693](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53095241693) / cancelled | [53095174827](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53095174827) / 2027-01-01 13:35:57 +0800 | 1m | latest completed run is cancelled |
| `pages-deploy.yml` | Module Factory / watchdog / manual | observe | ok | [53095351859](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53095351859) / completed | [53095351859](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53095351859) / success | [53095351859](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53095351859) / 2027-01-01 13:36:30 +0800 | 1m | ok |
| `workflow-failure-issue.yml` | workflow_run | observe | ok | [53095407547](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53095407547) / completed | [53095407547](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53095407547) / success | [53095407547](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53095407547) / 2027-01-01 13:36:41 +0800 | 1m | ok |

## Policy

- Daily maintenance workflows should have a successful completed run within 40 hours.
- The watchdog itself is allowed 48 hours, and its own status is reported as a non-blocking warning: a checker must not deadlock on its own past failures, because the current run succeeding is how it recovers.
- Repository health is weekly and should have a successful completed run within 9 days.
- Push-triggered and workflow-run issue workflows are observed but do not block on age.
- A latest failure on an older commit is a warning, not a blocker, when a fresh successful run still exists and the current commit is newer.
- Local API/network failures do not block local development; strict mode in the watchdog blocks real stale or failed scheduled automation.
