# Automation Status Report

- Generated at: 2027-01-02 09:24:48 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Current commit: `f4d711bf`
- Overall status: `ok`
- Blocking findings: 0
- Warnings: 0

## Workflow Status

| Workflow | Cadence | Required | State | Latest run | Latest completed | Last success | Success age | Notes |
|---|---|---:|---|---|---|---|---:|---|
| `daily-module-update.yml` | daily, Beijing 00:37 | yes | ok | [53209075546](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53209075546) / completed | [53209075546](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53209075546) / success | [53209075546](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53209075546) / 2027-01-02 06:26:44 +0800 | 3.0h | ok |
| `daily-audit-and-repair.yml` | daily, Beijing 00:43 | yes | ok | [53209159710](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53209159710) / completed | [53209159710](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53209159710) / success | [53209159710](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53209159710) / 2027-01-02 06:27:01 +0800 | 3.0h | ok |
| `daily-invalid-source-repair.yml` | daily, Beijing 00:49 | yes | ok | [53209381902](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53209381902) / completed | [53209381902](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53209381902) / success | [53209381902](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53209381902) / 2027-01-02 06:28:42 +0800 | 2.9h | ok |
| `upstream-collect.yml` | daily, Beijing 00:55 | yes | ok | [53209411390](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53209411390) / completed | [53209411390](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53209411390) / success | [53209411390](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53209411390) / 2027-01-02 06:28:51 +0800 | 2.9h | ok |
| `scheduled-module-update.yml` | daily, Beijing 01:07 | yes | ok | [53210570725](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53210570725) / completed | [53210570725](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53210570725) / success | [53210570725](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53210570725) / 2027-01-02 06:38:58 +0800 | 2.8h | ok |
| `upstream-app-module-sync.yml` | daily, Beijing 01:19 | yes | ok | [53211637002](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53211637002) / completed | [53211637002](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53211637002) / success | [53211637002](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53211637002) / 2027-01-02 06:49:21 +0800 | 2.6h | ok |
| `daily-schedule-watchdog.yml` | daily, Beijing 04:30 | yes | ok | [53229137251](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53229137251) / in_progress | [53069364445](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53069364445) / success | [53069364445](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53069364445) / 2027-01-01 09:30:09 +0800 | 23.9h | ok |
| `repository-health.yml` | weekly, Sunday Beijing 01:37 | yes | ok | [52174761086](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52174761086) / completed | [52174761086](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52174761086) / success | [52174761086](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52174761086) / 2026-12-28 05:34:55 +0800 | 123.8h | ok |
| `module-factory-build.yml` | push/manual | observe | ok | [53104526939](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53104526939) / completed | [53104526939](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53104526939) / success | [53104526939](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53104526939) / 2027-01-01 15:06:56 +0800 | 18.3h | ok |
| `pages-deploy.yml` | Module Factory / watchdog / manual | observe | ok | [53104702564](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53104702564) / completed | [53104702564](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53104702564) / success | [53104702564](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53104702564) / 2027-01-01 15:07:27 +0800 | 18.3h | ok |
| `workflow-failure-issue.yml` | workflow_run | observe | ok | [53211861470](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53211861470) / completed | [53211861470](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53211861470) / success | [53211861470](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53211861470) / 2027-01-02 06:49:31 +0800 | 2.6h | ok |

## Policy

- Daily maintenance workflows should have a successful completed run within 40 hours.
- The watchdog itself is allowed 48 hours, and its own status is reported as a non-blocking warning: a checker must not deadlock on its own past failures, because the current run succeeding is how it recovers.
- Repository health is weekly and should have a successful completed run within 9 days.
- Push-triggered and workflow-run issue workflows are observed but do not block on age.
- A latest failure on an older commit is a warning, not a blocker, when a fresh successful run still exists and the current commit is newer.
- Local API/network failures do not block local development; strict mode in the watchdog blocks real stale or failed scheduled automation.
