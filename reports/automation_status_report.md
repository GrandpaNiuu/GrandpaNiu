# Automation Status Report

- Generated at: 2026-12-27 04:23:26 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Current commit: `a893c0e5`
- Overall status: `fail`
- Blocking findings: 4
- Warnings: 0

## Workflow Status

| Workflow | Cadence | Required | State | Latest run | Latest completed | Last success | Success age | Notes |
|---|---|---:|---|---|---|---|---:|---|
| `daily-module-update.yml` | daily, Beijing 00:37 | yes | ok | [52003526370](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52003526370) / in_progress | [51851013813](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51851013813) / success | [51851013813](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51851013813) / 2026-12-26 05:33:08 +0800 | 22.8h | ok |
| `daily-audit-and-repair.yml` | daily, Beijing 00:43 | yes | ok | [51851356391](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51851356391) / completed | [51851356391](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51851356391) / success | [51851356391](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51851356391) / 2026-12-26 05:35:28 +0800 | 22.8h | ok |
| `daily-invalid-source-repair.yml` | daily, Beijing 00:49 | yes | ok | [51851834929](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51851834929) / completed | [51851834929](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51851834929) / success | [51851834929](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51851834929) / 2026-12-26 05:39:38 +0800 | 22.7h | ok |
| `upstream-collect.yml` | daily, Beijing 00:55 | yes | ok | [51851930312](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51851930312) / completed | [51851930312](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51851930312) / success | [51851930312](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51851930312) / 2026-12-26 05:40:27 +0800 | 22.7h | ok |
| `scheduled-module-update.yml` | daily, Beijing 01:07 | yes | ok | [51853563691](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51853563691) / completed | [51853563691](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51853563691) / success | [51853563691](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51853563691) / 2026-12-26 05:55:01 +0800 | 22.5h | ok |
| `upstream-app-module-sync.yml` | daily, Beijing 01:19 | yes | fail | [51854064647](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51854064647) / completed | [51854064647](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51854064647) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `daily-schedule-watchdog.yml` | daily, Beijing 04:30 | yes | fail | [51870084534](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51870084534) / completed | [51870084534](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51870084534) / failure | n/a / n/a | n/a | no successful completed run found<br>latest completed run is failure |
| `repository-health.yml` | weekly, Sunday Beijing 01:37 | yes | ok | [50677234141](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50677234141) / completed | [50677234141](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50677234141) / success | [50677234141](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/50677234141) / 2026-12-21 04:42:12 +0800 | 143.7h | ok |
| `module-factory-build.yml` | push/manual | observe | ok | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / completed | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / success | [39168147515](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) / 2026-10-19 05:33:42 +0800 | 1654.8h | ok |
| `pages-deploy.yml` | Module Factory / watchdog / manual | observe | ok | [51870164659](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51870164659) / completed | [51870164659](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51870164659) / success | [51870164659](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51870164659) / 2026-12-26 08:21:54 +0800 | 20.0h | ok |
| `workflow-failure-issue.yml` | workflow_run | observe | ok | [51870186251](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51870186251) / completed | [51870186251](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51870186251) / success | [51870186251](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/51870186251) / 2026-12-26 08:22:08 +0800 | 20.0h | ok |

## Policy

- Daily maintenance workflows should have a successful completed run within 40 hours.
- The watchdog itself is allowed 48 hours because it validates the previous run while the current run is still in progress.
- Repository health is weekly and should have a successful completed run within 9 days.
- Push-triggered and workflow-run issue workflows are observed but do not block on age.
- A latest failure on an older commit is a warning, not a blocker, when a fresh successful run still exists and the current commit is newer.
- Local API/network failures do not block local development; strict mode in the watchdog blocks real stale or failed scheduled automation.
