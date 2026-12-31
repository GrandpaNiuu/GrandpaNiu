# Workflow Health Report

- Generated at: 2026-12-31 22:58:58 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Workflows checked: 11

| Workflow | File | Purpose | Triggers | Latest run | Status | Conclusion | Run URL | Advice |
|---|---|---|---|---|---|---|---|---|
| Module Factory Build | `.github/workflows/module-factory-build.yml` | Build Release and sync Root | manual / push | 2026-12-31T14:57:36Z | in_progress | pending | [open](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52986078009) | Run is not completed; check again after it finishes |
| Daily Module Update | `.github/workflows/daily-module-update.yml` | Daily module date, build, report and validation | manual / schedule | 2026-12-30T22:25:13Z | completed | success | [open](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52852640357) | passed |
| Daily invalid rule audit and safe repair | `.github/workflows/daily-audit-and-repair.yml` | Report-only generated module integrity audit | manual / schedule | 2026-12-30T22:27:30Z | completed | success | [open](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52852987710) | passed |
| Daily invalid source audit and repair | `.github/workflows/daily-invalid-source-repair.yml` | Daily invalid source audit and repair | manual / schedule | 2026-12-30T22:31:35Z | completed | success | [open](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52853630208) | passed |
| Scheduled Module Factory Update | `.github/workflows/scheduled-module-update.yml` | Scheduled module factory build and publish | manual / schedule | 2026-12-30T22:43:24Z | completed | success | [open](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52855414231) | passed |
| Upstream app module sync | `.github/workflows/upstream-app-module-sync.yml` | Sync upstream app modules and validate build | manual / schedule | 2026-12-30T22:48:18Z | completed | failure | [open](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52856160223) | open the run log and fix the failed step |
| Upstream candidate collect | `.github/workflows/upstream-collect.yml` | Collect trusted upstream candidates | manual / schedule | 2026-12-30T22:32:08Z | completed | success | [open](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52853714668) | passed |
| Daily schedule watchdog | `.github/workflows/daily-schedule-watchdog.yml` | Recover the daily module refresh if GitHub drops a scheduled run | manual / schedule | 2026-12-31T01:11:09Z | completed | failure | [open](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52876530056) | open the run log and fix the failed step |
| Repository Health Check | `.github/workflows/repository-health.yml` | Repository governance health check | manual / schedule | 2026-12-27T21:33:26Z | completed | success | [open](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52174761086) | passed |
| Deploy GitHub Pages | `.github/workflows/pages-deploy.yml` | Publish the static Pages artifact with serialized deploy retries | manual / workflow_run | 2026-12-31T14:48:22Z | completed | success | [open](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52984754108) | passed |
| Workflow failure issue | `.github/workflows/workflow-failure-issue.yml` | Create or update issues for failed Actions | workflow_run | 2026-12-31T14:49:02Z | completed | success | [open](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52984848280) | passed |

## Notes

- Only `success` is treated as a fully passing latest run.
- `cancelled` is usually harmless when a newer Pages or maintenance run superseded an older one.
- If GitHub API access fails, this report still confirms local workflow configuration exists but cannot prove latest run state.
- iOS public entry remains the single Fusion module; legacy Stable / Stable Plus / Lite / Full outputs are not public workflow entries.
