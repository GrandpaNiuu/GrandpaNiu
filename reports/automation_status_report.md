# Automation Status Report

- Generated at: 2027-01-02 06:26:25 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Current commit: `f5a52b8d`
- Overall status: `ok`
- Blocking findings: 0
- Warnings: 0

## Workflow Status

| Workflow | Cadence | Required | State | Latest run | Latest completed | Last success | Success age | Notes |
|---|---|---:|---|---|---|---|---:|---|
| `daily-module-update.yml` | daily, Beijing 00:37 | yes | ok | [53209075546](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53209075546) / in_progress | [53046037189](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53046037189) / success | [53046037189](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53046037189) / 2027-01-01 06:09:25 +0800 | 24.3h | ok |
| `daily-audit-and-repair.yml` | daily, Beijing 00:43 | yes | ok | [53209159710](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53209159710) / in_progress | [53046404027](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53046404027) / success | [53046404027](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53046404027) / 2027-01-01 06:11:30 +0800 | 24.2h | ok |
| `daily-invalid-source-repair.yml` | daily, Beijing 00:49 | yes | ok | [53047241556](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53047241556) / completed | [53047241556](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53047241556) / success | [53047241556](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53047241556) / 2027-01-01 06:18:15 +0800 | 24.1h | ok |
| `upstream-collect.yml` | daily, Beijing 00:55 | yes | ok | [53047422037](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53047422037) / completed | [53047422037](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53047422037) / success | [53047422037](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53047422037) / 2027-01-01 06:19:35 +0800 | 24.1h | ok |
| `scheduled-module-update.yml` | daily, Beijing 01:07 | yes | ok | [53049314690](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53049314690) / completed | [53049314690](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53049314690) / success | [53049314690](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53049314690) / 2027-01-01 06:35:45 +0800 | 23.8h | ok |
| `upstream-app-module-sync.yml` | daily, Beijing 01:19 | yes | ok | [53050178162](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53050178162) / completed | [53050178162](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53050178162) / success | [53050178162](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53050178162) / 2027-01-01 06:43:42 +0800 | 23.7h | ok |
| `daily-schedule-watchdog.yml` | daily, Beijing 04:30 | yes | ok | [53069364445](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53069364445) / completed | [53069364445](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53069364445) / success | [53069364445](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53069364445) / 2027-01-01 09:30:09 +0800 | 20.9h | ok |
| `repository-health.yml` | weekly, Sunday Beijing 01:37 | yes | ok | [52174761086](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52174761086) / completed | [52174761086](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52174761086) / success | [52174761086](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52174761086) / 2026-12-28 05:34:55 +0800 | 120.9h | ok |
| `module-factory-build.yml` | push/manual | observe | ok | [53104526939](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53104526939) / completed | [53104526939](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53104526939) / success | [53104526939](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53104526939) / 2027-01-01 15:06:56 +0800 | 15.3h | ok |
| `pages-deploy.yml` | Module Factory / watchdog / manual | observe | ok | [53104702564](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53104702564) / completed | [53104702564](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53104702564) / success | [53104702564](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53104702564) / 2027-01-01 15:07:27 +0800 | 15.3h | ok |
| `workflow-failure-issue.yml` | workflow_run | observe | ok | [53104758148](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53104758148) / completed | [53104758148](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53104758148) / success | [53104758148](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53104758148) / 2027-01-01 15:07:35 +0800 | 15.3h | ok |

## Policy

- Daily maintenance workflows should have a successful completed run within 40 hours.
- The watchdog itself is allowed 48 hours, and its own status is reported as a non-blocking warning: a checker must not deadlock on its own past failures, because the current run succeeding is how it recovers.
- Repository health is weekly and should have a successful completed run within 9 days.
- Push-triggered and workflow-run issue workflows are observed but do not block on age.
- A latest failure on an older commit is a warning, not a blocker, when a fresh successful run still exists and the current commit is newer.
- Local API/network failures do not block local development; strict mode in the watchdog blocks real stale or failed scheduled automation.
