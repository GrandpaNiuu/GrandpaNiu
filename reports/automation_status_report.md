# Automation Status Report

- Generated at: 2026-12-11 18:28:45 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Current commit: `d53fd1d2`
- Overall status: `fail`
- Blocking findings: 4
- Warnings: 1

## Workflow Status

| Workflow | Cadence | Required | State | Latest run | Latest completed | Last success | Success age | Notes |
|---|---|---:|---|---|---|---|---:|---|
| `daily-module-update.yml` | daily, Beijing 00:37 | yes | ok | [48742496630](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48742496630) / completed | [48742496630](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48742496630) / success | [48742496630](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48742496630) / 2026-12-11 16:12:06 +0800 | 2.3h | ok |
| `daily-audit-and-repair.yml` | daily, Beijing 00:43 | yes | ok | [48742748979](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48742748979) / completed | [48742748979](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48742748979) / success | [48742748979](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48742748979) / 2026-12-11 16:13:01 +0800 | 2.3h | ok |
| `daily-invalid-source-repair.yml` | daily, Beijing 00:49 | yes | ok | [48743024952](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48743024952) / completed | [48743024952](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48743024952) / success | [48743024952](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48743024952) / 2026-12-11 16:14:55 +0800 | 2.2h | ok |
| `upstream-collect.yml` | daily, Beijing 00:55 | yes | ok | [48743058647](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48743058647) / completed | [48743058647](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48743058647) / success | [48743058647](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48743058647) / 2026-12-11 16:15:11 +0800 | 2.2h | ok |
| `scheduled-module-update.yml` | daily, Beijing 01:07 | yes | ok | [48744598212](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48744598212) / completed | [48744598212](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48744598212) / success | [48744598212](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48744598212) / 2026-12-11 16:25:32 +0800 | 2.1h | ok |
| `upstream-app-module-sync.yml` | daily, Beijing 01:19 | yes | fail | [48745903536](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48745903536) / completed | [48745903536](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48745903536) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `daily-schedule-watchdog.yml` | daily, Beijing 04:30 | yes | fail | [48763930147](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48763930147) / in_progress | [48509452994](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48509452994) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `repository-health.yml` | weekly, Sunday Beijing 01:37 | yes | ok | [47717180090](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47717180090) / completed | [47717180090](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47717180090) / success | [47717180090](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47717180090) / 2026-12-07 07:37:07 +0800 | 106.9h | ok |
| `module-factory-build.yml` | push/manual | observe | ok | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / completed | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / success | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / 2026-10-19 05:33:42 +0800 | 1284.9h | ok |
| `pages-deploy.yml` | Module Factory / watchdog / manual | observe | ok | [48509593959](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48509593959) / completed | [48509593959](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48509593959) / success | [48509593959](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48509593959) / 2026-12-10 16:57:31 +0800 | 25.5h | ok |
| `workflow-failure-issue.yml` | workflow_run | observe | ok | [48746089231](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48746089231) / completed | [48746089231](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48746089231) / success | [48746089231](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48746089231) / 2026-12-11 16:34:54 +0800 | 1.9h | ok |

## Policy

- Daily maintenance workflows should have a successful completed run within 40 hours.
- The watchdog itself is allowed 48 hours because it validates the previous run while the current run is still in progress.
- Repository health is weekly and should have a successful completed run within 9 days.
- Push-triggered and workflow-run issue workflows are observed but do not block on age.
- A latest failure on an older commit is a warning, not a blocker, when a fresh successful run still exists and the current commit is newer.
- Local API/network failures do not block local development; strict mode in the watchdog blocks real stale or failed scheduled automation.
