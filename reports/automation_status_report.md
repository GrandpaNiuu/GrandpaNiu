# Automation Status Report

- Generated at: 2026-11-30 06:52:07 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Current commit: `cccbc2a5`
- Overall status: `fail`
- Blocking findings: 4
- Warnings: 0

## Workflow Status

| Workflow | Cadence | Required | State | Latest run | Latest completed | Last success | Success age | Notes |
|---|---|---:|---|---|---|---|---:|---|
| `daily-module-update.yml` | daily, Beijing 00:37 | yes | ok | [46320065936](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46320065936) / in_progress | [46197353431](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46197353431) / success | [46197353431](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46197353431) / 2026-11-29 06:35:45 +0800 | 24.3h | ok |
| `daily-audit-and-repair.yml` | daily, Beijing 00:43 | yes | ok | [46197477366](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46197477366) / completed | [46197477366](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46197477366) / success | [46197477366](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46197477366) / 2026-11-29 06:36:38 +0800 | 24.3h | ok |
| `daily-invalid-source-repair.yml` | daily, Beijing 00:49 | yes | ok | [46197569234](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46197569234) / completed | [46197569234](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46197569234) / success | [46197569234](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46197569234) / 2026-11-29 06:37:45 +0800 | 24.2h | ok |
| `upstream-collect.yml` | daily, Beijing 00:55 | yes | ok | [46197571648](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46197571648) / completed | [46197571648](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46197571648) / success | [46197571648](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46197571648) / 2026-11-29 06:38:00 +0800 | 24.2h | ok |
| `scheduled-module-update.yml` | daily, Beijing 01:07 | yes | ok | [46198038914](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46198038914) / completed | [46198038914](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46198038914) / success | [46198038914](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46198038914) / 2026-11-29 06:43:45 +0800 | 24.1h | ok |
| `upstream-app-module-sync.yml` | daily, Beijing 01:19 | yes | fail | [46198671030](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46198671030) / completed | [46198671030](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46198671030) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `daily-schedule-watchdog.yml` | daily, Beijing 04:30 | yes | fail | [46211288743](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46211288743) / completed | [46211288743](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46211288743) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `repository-health.yml` | weekly, Sunday Beijing 01:37 | yes | ok | [45079342334](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/45079342334) / completed | [45079342334](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/45079342334) / success | [45079342334](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/45079342334) / 2026-11-23 06:45:10 +0800 | 168.1h | ok |
| `module-factory-build.yml` | push/manual | observe | ok | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / completed | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / success | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / 2026-10-19 05:33:42 +0800 | 1009.3h | ok |
| `pages-deploy.yml` | Module Factory / watchdog / manual | observe | ok | [46211335169](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46211335169) / completed | [46211335169](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46211335169) / success | [46211335169](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46211335169) / 2026-11-29 09:28:30 +0800 | 21.4h | ok |
| `workflow-failure-issue.yml` | workflow_run | observe | ok | [46211347582](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46211347582) / completed | [46211347582](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46211347582) / success | [46211347582](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46211347582) / 2026-11-29 09:28:43 +0800 | 21.4h | ok |

## Policy

- Daily maintenance workflows should have a successful completed run within 40 hours.
- The watchdog itself is allowed 48 hours because it validates the previous run while the current run is still in progress.
- Repository health is weekly and should have a successful completed run within 9 days.
- Push-triggered and workflow-run issue workflows are observed but do not block on age.
- A latest failure on an older commit is a warning, not a blocker, when a fresh successful run still exists and the current commit is newer.
- Local API/network failures do not block local development; strict mode in the watchdog blocks real stale or failed scheduled automation.
