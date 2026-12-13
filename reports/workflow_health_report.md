# Workflow Health Report

- Generated at: 2026-12-13 14:35:55 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Workflows checked: 11

| Workflow | File | Purpose | Triggers | Latest run | Status | Conclusion | Run URL | Advice |
|---|---|---|---|---|---|---|---|---|
| Module Factory Build | `.github/workflows/module-factory-build.yml` | Build Release and sync Root | manual / push | 2026-10-18T21:30:34Z | completed | success | [open](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) | passed |
| Daily Module Update | `.github/workflows/daily-module-update.yml` | Daily module date, build, report and validation | manual / schedule | 2026-12-13T06:35:03Z | in_progress | pending | [open](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/49077380638) | Run is not completed; check again after it finishes |
| Daily invalid rule audit and safe repair | `.github/workflows/daily-audit-and-repair.yml` | Report-only generated module integrity audit | manual / schedule | 2026-12-12T08:25:13Z | completed | success | [open](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48952122844) | passed |
| Daily invalid source audit and repair | `.github/workflows/daily-invalid-source-repair.yml` | Daily invalid source audit and repair | manual / schedule | 2026-12-12T08:27:27Z | completed | success | [open](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48952320932) | passed |
| Scheduled Module Factory Update | `.github/workflows/scheduled-module-update.yml` | Scheduled module factory build and publish | manual / schedule | 2026-12-12T08:40:00Z | completed | success | [open](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48953456939) | passed |
| Upstream app module sync | `.github/workflows/upstream-app-module-sync.yml` | Sync upstream app modules and validate build | manual / schedule | 2026-12-12T08:49:47Z | completed | failure | [open](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48954346406) | open the run log and fix the failed step |
| Upstream candidate collect | `.github/workflows/upstream-collect.yml` | Collect trusted upstream candidates | manual / schedule | 2026-12-12T08:27:53Z | completed | success | [open](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48952360483) | passed |
| Daily schedule watchdog | `.github/workflows/daily-schedule-watchdog.yml` | Recover the daily module refresh if GitHub drops a scheduled run | manual / schedule | 2026-12-12T10:39:14Z | completed | failure | [open](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48964298828) | open the run log and fix the failed step |
| Repository Health Check | `.github/workflows/repository-health.yml` | Repository governance health check | manual / schedule | 2026-12-06T23:36:03Z | completed | success | [open](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/47717180090) | passed |
| Deploy GitHub Pages | `.github/workflows/pages-deploy.yml` | Publish the static Pages artifact with serialized deploy retries | manual / workflow_run | 2026-12-12T10:39:55Z | completed | success | [open](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48964357302) | passed |
| Workflow failure issue | `.github/workflows/workflow-failure-issue.yml` | Create or update issues for failed Actions | workflow_run | 2026-12-12T10:40:06Z | completed | success | [open](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/48964373177) | passed |

## Notes

- Only `success` is treated as a fully passing latest run.
- `cancelled` is usually harmless when a newer Pages or maintenance run superseded an older one.
- If GitHub API access fails, this report still confirms local workflow configuration exists but cannot prove latest run state.
- iOS public entry remains the single Fusion module; legacy Stable / Stable Plus / Lite / Full outputs are not public workflow entries.
