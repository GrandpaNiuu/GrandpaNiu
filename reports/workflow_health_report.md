# Workflow Health Report

- Generated at: 2026-12-02 22:05:36 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Workflows checked: 11

| Workflow | File | Purpose | Triggers | Latest run | Status | Conclusion | Run URL | Advice |
|---|---|---|---|---|---|---|---|---|
| Module Factory Build | `.github/workflows/module-factory-build.yml` | Build Release and sync Root | manual / push | 2026-10-18T21:30:34Z | completed | success | [open](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/39168147515) | passed |
| Daily Module Update | `.github/workflows/daily-module-update.yml` | Daily module date, build, report and validation | manual / schedule | 2026-12-02T14:04:38Z | in_progress | pending | [open](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46898448558) | Run is not completed; check again after it finishes |
| Daily invalid rule audit and safe repair | `.github/workflows/daily-audit-and-repair.yml` | Report-only generated module integrity audit | manual / schedule | 2026-12-01T07:15:56Z | completed | success | [open](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46596944482) | passed |
| Daily invalid source audit and repair | `.github/workflows/daily-invalid-source-repair.yml` | Daily invalid source audit and repair | manual / schedule | 2026-12-01T07:18:59Z | completed | success | [open](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46597345967) | passed |
| Scheduled Module Factory Update | `.github/workflows/scheduled-module-update.yml` | Scheduled module factory build and publish | manual / schedule | 2026-12-01T07:36:27Z | completed | success | [open](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46599742676) | passed |
| Upstream app module sync | `.github/workflows/upstream-app-module-sync.yml` | Sync upstream app modules and validate build | manual / schedule | 2026-12-01T07:46:20Z | completed | failure | [open](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46601116801) | open the run log and fix the failed step |
| Upstream candidate collect | `.github/workflows/upstream-collect.yml` | Collect trusted upstream candidates | manual / schedule | 2026-12-01T07:19:27Z | completed | success | [open](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46597407578) | passed |
| Daily schedule watchdog | `.github/workflows/daily-schedule-watchdog.yml` | Recover the daily module refresh if GitHub drops a scheduled run | manual / schedule | 2026-12-01T09:27:38Z | completed | failure | [open](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46616654853) | open the run log and fix the failed step |
| Repository Health Check | `.github/workflows/repository-health.yml` | Repository governance health check | manual / schedule | 2026-11-29T23:18:12Z | completed | success | [open](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46322567394) | passed |
| Deploy GitHub Pages | `.github/workflows/pages-deploy.yml` | Publish the static Pages artifact with serialized deploy retries | manual / workflow_run | 2026-12-01T09:28:26Z | completed | success | [open](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46616789732) | passed |
| Workflow failure issue | `.github/workflows/workflow-failure-issue.yml` | Create or update issues for failed Actions | workflow_run | 2026-12-01T09:28:38Z | completed | success | [open](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/46616823441) | passed |

## Notes

- Only `success` is treated as a fully passing latest run.
- `cancelled` is usually harmless when a newer Pages or maintenance run superseded an older one.
- If GitHub API access fails, this report still confirms local workflow configuration exists but cannot prove latest run state.
- iOS public entry remains the single Fusion module; legacy Stable / Stable Plus / Lite / Full outputs are not public workflow entries.
