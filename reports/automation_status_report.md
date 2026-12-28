# Automation Status Report

- Generated at: 2026-12-28 08:05:35 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Current commit: `b4164d7e`
- Overall status: `fail`
- Blocking findings: 4
- Warnings: 1

## Workflow Status

| Workflow | Cadence | Required | State | Latest run | Latest completed | Last success | Success age | Notes |
|---|---|---:|---|---|---|---|---:|---|
| `daily-module-update.yml` | daily, Beijing 00:37 | yes | ok | [52170427246](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52170427246) / completed | [52170427246](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52170427246) / success | [52170427246](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52170427246) / 2026-12-28 04:58:56 +0800 | 3.1h | ok |
| `daily-audit-and-repair.yml` | daily, Beijing 00:43 | yes | ok | [52170574543](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52170574543) / completed | [52170574543](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52170574543) / success | [52170574543](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52170574543) / 2026-12-28 04:59:38 +0800 | 3.1h | ok |
| `daily-invalid-source-repair.yml` | daily, Beijing 00:49 | yes | ok | [52171438713](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52171438713) / completed | [52171438713](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52171438713) / success | [52171438713](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52171438713) / 2026-12-28 05:06:19 +0800 | 3.0h | ok |
| `upstream-collect.yml` | daily, Beijing 00:55 | yes | ok | [52171542603](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52171542603) / completed | [52171542603](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52171542603) / success | [52171542603](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52171542603) / 2026-12-28 05:07:16 +0800 | 3.0h | ok |
| `scheduled-module-update.yml` | daily, Beijing 01:07 | yes | ok | [52173182183](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52173182183) / completed | [52173182183](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52173182183) / success | [52173182183](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52173182183) / 2026-12-28 05:21:04 +0800 | 2.7h | ok |
| `upstream-app-module-sync.yml` | daily, Beijing 01:19 | yes | fail | [52174184635](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52174184635) / completed | [52174184635](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52174184635) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `daily-schedule-watchdog.yml` | daily, Beijing 04:30 | yes | fail | [52192278914](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52192278914) / in_progress | [52027495017](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52027495017) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `repository-health.yml` | weekly, Sunday Beijing 01:37 | yes | ok | [52174761086](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52174761086) / completed | [52174761086](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52174761086) / success | [52174761086](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52174761086) / 2026-12-28 05:34:55 +0800 | 2.5h | ok |
| `module-factory-build.yml` | push/manual | observe | ok | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / completed | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / success | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / 2026-10-19 05:33:42 +0800 | 1682.5h | ok |
| `pages-deploy.yml` | Module Factory / watchdog / manual | observe | ok | [52027574220](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52027574220) / completed | [52027574220](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52027574220) / success | [52027574220](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52027574220) / 2026-12-27 07:52:13 +0800 | 24.2h | ok |
| `workflow-failure-issue.yml` | workflow_run | observe | ok | [52174939111](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52174939111) / completed | [52174939111](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52174939111) / success | [52174939111](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52174939111) / 2026-12-28 05:35:08 +0800 | 2.5h | ok |

## Policy

- Daily maintenance workflows should have a successful completed run within 40 hours.
- The watchdog itself is allowed 48 hours because it validates the previous run while the current run is still in progress.
- Repository health is weekly and should have a successful completed run within 9 days.
- Push-triggered and workflow-run issue workflows are observed but do not block on age.
- A latest failure on an older commit is a warning, not a blocker, when a fresh successful run still exists and the current commit is newer.
- Local API/network failures do not block local development; strict mode in the watchdog blocks real stale or failed scheduled automation.
