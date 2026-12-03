# Automation Status Report

- Generated at: 2026-12-04 04:37:31 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Current commit: `c2748b2d`
- Overall status: `fail`
- Blocking findings: 4
- Warnings: 1

## Workflow Status

| Workflow | Cadence | Required | State | Latest run | Latest completed | Last success | Success age | Notes |
|---|---|---:|---|---|---|---|---:|---|
| `daily-module-update.yml` | daily, Beijing 00:37 | yes | ok | [47173732301](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47173732301) / completed | [47173732301](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47173732301) / success | [47173732301](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47173732301) / 2026-12-04 02:27:48 +0800 | 2.2h | ok |
| `daily-audit-and-repair.yml` | daily, Beijing 00:43 | yes | ok | [47173866234](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47173866234) / completed | [47173866234](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47173866234) / success | [47173866234](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47173866234) / 2026-12-04 02:28:08 +0800 | 2.2h | ok |
| `daily-invalid-source-repair.yml` | daily, Beijing 00:49 | yes | ok | [47174335533](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47174335533) / completed | [47174335533](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47174335533) / success | [47174335533](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47174335533) / 2026-12-04 02:29:59 +0800 | 2.1h | ok |
| `upstream-collect.yml` | daily, Beijing 00:55 | yes | ok | [47174434129](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47174434129) / completed | [47174434129](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47174434129) / success | [47174434129](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47174434129) / 2026-12-04 02:30:24 +0800 | 2.1h | ok |
| `scheduled-module-update.yml` | daily, Beijing 01:07 | yes | ok | [47176819914](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47176819914) / completed | [47176819914](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47176819914) / success | [47176819914](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47176819914) / 2026-12-04 02:43:45 +0800 | 1.9h | ok |
| `upstream-app-module-sync.yml` | daily, Beijing 01:19 | yes | fail | [47178777418](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47178777418) / completed | [47178777418](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47178777418) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `daily-schedule-watchdog.yml` | daily, Beijing 04:30 | yes | fail | [47197843668](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47197843668) / in_progress | [46924189531](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46924189531) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `repository-health.yml` | weekly, Sunday Beijing 01:37 | yes | ok | [46322567394](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46322567394) / completed | [46322567394](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46322567394) / success | [46322567394](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46322567394) / 2026-11-30 07:19:38 +0800 | 93.3h | ok |
| `module-factory-build.yml` | push/manual | observe | ok | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / completed | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / success | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / 2026-10-19 05:33:42 +0800 | 1103.1h | ok |
| `pages-deploy.yml` | Module Factory / watchdog / manual | observe | ok | [46925928569](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46925928569) / completed | [46925928569](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46925928569) / success | [46925928569](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46925928569) / 2026-12-03 00:29:16 +0800 | 28.1h | ok |
| `workflow-failure-issue.yml` | workflow_run | observe | ok | [47179073941](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47179073941) / completed | [47179073941](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47179073941) / success | [47179073941](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47179073941) / 2026-12-04 02:54:40 +0800 | 1.7h | ok |

## Policy

- Daily maintenance workflows should have a successful completed run within 40 hours.
- The watchdog itself is allowed 48 hours because it validates the previous run while the current run is still in progress.
- Repository health is weekly and should have a successful completed run within 9 days.
- Push-triggered and workflow-run issue workflows are observed but do not block on age.
- A latest failure on an older commit is a warning, not a blocker, when a fresh successful run still exists and the current commit is newer.
- Local API/network failures do not block local development; strict mode in the watchdog blocks real stale or failed scheduled automation.
