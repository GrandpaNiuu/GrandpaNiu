# Automation Status Report

- Generated at: 2026-12-02 22:05:40 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Current commit: `84793f51`
- Overall status: `fail`
- Blocking findings: 4
- Warnings: 0

## Workflow Status

| Workflow | Cadence | Required | State | Latest run | Latest completed | Last success | Success age | Notes |
|---|---|---:|---|---|---|---|---:|---|
| `daily-module-update.yml` | daily, Beijing 00:37 | yes | ok | [46898448558](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46898448558) / in_progress | [46596604186](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46596604186) / success | [46596604186](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46596604186) / 2026-12-01 15:14:34 +0800 | 30.9h | ok |
| `daily-audit-and-repair.yml` | daily, Beijing 00:43 | yes | ok | [46596944482](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46596944482) / completed | [46596944482](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46596944482) / success | [46596944482](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46596944482) / 2026-12-01 15:16:27 +0800 | 30.8h | ok |
| `daily-invalid-source-repair.yml` | daily, Beijing 00:49 | yes | ok | [46597345967](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46597345967) / completed | [46597345967](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46597345967) / success | [46597345967](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46597345967) / 2026-12-01 15:19:31 +0800 | 30.8h | ok |
| `upstream-collect.yml` | daily, Beijing 00:55 | yes | ok | [46597407578](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46597407578) / completed | [46597407578](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46597407578) / success | [46597407578](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46597407578) / 2026-12-01 15:19:59 +0800 | 30.8h | ok |
| `scheduled-module-update.yml` | daily, Beijing 01:07 | yes | ok | [46599742676](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46599742676) / completed | [46599742676](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46599742676) / success | [46599742676](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46599742676) / 2026-12-01 15:37:10 +0800 | 30.5h | ok |
| `upstream-app-module-sync.yml` | daily, Beijing 01:19 | yes | fail | [46601116801](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46601116801) / completed | [46601116801](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46601116801) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `daily-schedule-watchdog.yml` | daily, Beijing 04:30 | yes | fail | [46616654853](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46616654853) / completed | [46616654853](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46616654853) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `repository-health.yml` | weekly, Sunday Beijing 01:37 | yes | ok | [46322567394](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46322567394) / completed | [46322567394](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46322567394) / success | [46322567394](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46322567394) / 2026-11-30 07:19:38 +0800 | 62.8h | ok |
| `module-factory-build.yml` | push/manual | observe | ok | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / completed | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / success | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / 2026-10-19 05:33:42 +0800 | 1072.5h | ok |
| `pages-deploy.yml` | Module Factory / watchdog / manual | observe | ok | [46616789732](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46616789732) / completed | [46616789732](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46616789732) / success | [46616789732](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46616789732) / 2026-12-01 17:28:35 +0800 | 28.6h | ok |
| `workflow-failure-issue.yml` | workflow_run | observe | ok | [46616823441](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46616823441) / completed | [46616823441](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46616823441) / success | [46616823441](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46616823441) / 2026-12-01 17:28:51 +0800 | 28.6h | ok |

## Policy

- Daily maintenance workflows should have a successful completed run within 40 hours.
- The watchdog itself is allowed 48 hours because it validates the previous run while the current run is still in progress.
- Repository health is weekly and should have a successful completed run within 9 days.
- Push-triggered and workflow-run issue workflows are observed but do not block on age.
- A latest failure on an older commit is a warning, not a blocker, when a fresh successful run still exists and the current commit is newer.
- Local API/network failures do not block local development; strict mode in the watchdog blocks real stale or failed scheduled automation.
