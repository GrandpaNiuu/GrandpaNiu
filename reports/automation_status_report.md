# Automation Status Report

- Generated at: 2026-12-04 02:27:29 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Current commit: `202084a2`
- Overall status: `fail`
- Blocking findings: 4
- Warnings: 0

## Workflow Status

| Workflow | Cadence | Required | State | Latest run | Latest completed | Last success | Success age | Notes |
|---|---|---:|---|---|---|---|---:|---|
| `daily-module-update.yml` | daily, Beijing 00:37 | yes | ok | [47173732301](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47173732301) / in_progress | [46898448558](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46898448558) / success | [46898448558](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46898448558) / 2026-12-02 22:05:59 +0800 | 28.4h | ok |
| `daily-audit-and-repair.yml` | daily, Beijing 00:43 | yes | ok | [47173866234](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47173866234) / in_progress | [46898885526](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46898885526) / success | [46898885526](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46898885526) / 2026-12-02 22:07:41 +0800 | 28.3h | ok |
| `daily-invalid-source-repair.yml` | daily, Beijing 00:49 | yes | ok | [46899412319](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46899412319) / completed | [46899412319](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46899412319) / success | [46899412319](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46899412319) / 2026-12-02 22:10:23 +0800 | 28.3h | ok |
| `upstream-collect.yml` | daily, Beijing 00:55 | yes | ok | [46899467215](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46899467215) / completed | [46899467215](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46899467215) / success | [46899467215](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46899467215) / 2026-12-02 22:10:36 +0800 | 28.3h | ok |
| `scheduled-module-update.yml` | daily, Beijing 01:07 | yes | ok | [46901802984](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46901802984) / completed | [46901802984](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46901802984) / success | [46901802984](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46901802984) / 2026-12-02 22:23:10 +0800 | 28.1h | ok |
| `upstream-app-module-sync.yml` | daily, Beijing 01:19 | yes | fail | [46903069985](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46903069985) / completed | [46903069985](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46903069985) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `daily-schedule-watchdog.yml` | daily, Beijing 04:30 | yes | fail | [46924189531](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46924189531) / completed | [46924189531](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46924189531) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `repository-health.yml` | weekly, Sunday Beijing 01:37 | yes | ok | [46322567394](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46322567394) / completed | [46322567394](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46322567394) / success | [46322567394](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46322567394) / 2026-11-30 07:19:38 +0800 | 91.1h | ok |
| `module-factory-build.yml` | push/manual | observe | ok | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / completed | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / success | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / 2026-10-19 05:33:42 +0800 | 1100.9h | ok |
| `pages-deploy.yml` | Module Factory / watchdog / manual | observe | ok | [46925928569](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46925928569) / completed | [46925928569](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46925928569) / success | [46925928569](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46925928569) / 2026-12-03 00:29:16 +0800 | 26.0h | ok |
| `workflow-failure-issue.yml` | workflow_run | observe | ok | [46927132236](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46927132236) / completed | [46927132236](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46927132236) / success | [46927132236](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46927132236) / 2026-12-03 00:36:54 +0800 | 25.8h | ok |

## Policy

- Daily maintenance workflows should have a successful completed run within 40 hours.
- The watchdog itself is allowed 48 hours because it validates the previous run while the current run is still in progress.
- Repository health is weekly and should have a successful completed run within 9 days.
- Push-triggered and workflow-run issue workflows are observed but do not block on age.
- A latest failure on an older commit is a warning, not a blocker, when a fresh successful run still exists and the current commit is newer.
- Local API/network failures do not block local development; strict mode in the watchdog blocks real stale or failed scheduled automation.
