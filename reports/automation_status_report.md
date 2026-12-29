# Automation Status Report

- Generated at: 2026-12-30 06:23:10 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Current commit: `f0eefc60`
- Overall status: `fail`
- Blocking findings: 4
- Warnings: 0

## Workflow Status

| Workflow | Cadence | Required | State | Latest run | Latest completed | Last success | Success age | Notes |
|---|---|---:|---|---|---|---|---:|---|
| `daily-module-update.yml` | daily, Beijing 00:37 | yes | ok | [52626540577](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52626540577) / in_progress | [52419594438](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52419594438) / success | [52419594438](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52419594438) / 2026-12-29 08:47:47 +0800 | 21.6h | ok |
| `daily-audit-and-repair.yml` | daily, Beijing 00:43 | yes | ok | [52419711445](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52419711445) / completed | [52419711445](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52419711445) / success | [52419711445](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52419711445) / 2026-12-29 08:48:14 +0800 | 21.6h | ok |
| `daily-invalid-source-repair.yml` | daily, Beijing 00:49 | yes | ok | [52419830446](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52419830446) / completed | [52419830446](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52419830446) / success | [52419830446](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52419830446) / 2026-12-29 08:48:47 +0800 | 21.6h | ok |
| `upstream-collect.yml` | daily, Beijing 00:55 | yes | ok | [52419857349](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52419857349) / completed | [52419857349](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52419857349) / success | [52419857349](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52419857349) / 2026-12-29 08:49:05 +0800 | 21.6h | ok |
| `scheduled-module-update.yml` | daily, Beijing 01:07 | yes | ok | [52420802127](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52420802127) / completed | [52420802127](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52420802127) / success | [52420802127](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52420802127) / 2026-12-29 08:56:07 +0800 | 21.5h | ok |
| `upstream-app-module-sync.yml` | daily, Beijing 01:19 | yes | fail | [52422675847](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52422675847) / completed | [52422675847](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52422675847) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `daily-schedule-watchdog.yml` | daily, Beijing 04:30 | yes | fail | [52438257466](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52438257466) / completed | [52438257466](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52438257466) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `repository-health.yml` | weekly, Sunday Beijing 01:37 | yes | ok | [52174761086](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52174761086) / completed | [52174761086](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52174761086) / success | [52174761086](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52174761086) / 2026-12-28 05:34:55 +0800 | 48.8h | ok |
| `module-factory-build.yml` | push/manual | observe | ok | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / completed | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / success | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / 2026-10-19 05:33:42 +0800 | 1728.8h | ok |
| `pages-deploy.yml` | Module Factory / watchdog / manual | observe | ok | [52438359206](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52438359206) / completed | [52438359206](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52438359206) / success | [52438359206](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52438359206) / 2026-12-29 11:06:53 +0800 | 19.3h | ok |
| `workflow-failure-issue.yml` | workflow_run | observe | ok | [52438385396](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52438385396) / completed | [52438385396](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52438385396) / success | [52438385396](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52438385396) / 2026-12-29 11:07:20 +0800 | 19.3h | ok |

## Policy

- Daily maintenance workflows should have a successful completed run within 40 hours.
- The watchdog itself is allowed 48 hours because it validates the previous run while the current run is still in progress.
- Repository health is weekly and should have a successful completed run within 9 days.
- Push-triggered and workflow-run issue workflows are observed but do not block on age.
- A latest failure on an older commit is a warning, not a blocker, when a fresh successful run still exists and the current commit is newer.
- Local API/network failures do not block local development; strict mode in the watchdog blocks real stale or failed scheduled automation.
