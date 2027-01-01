# Workflow Health Report

- Generated at: 2027-01-02 06:26:22 +0800
- Repository: `GrandpaNiuu/GrandpaNiu`
- Workflows checked: 11

| Workflow | File | Purpose | Triggers | Latest run | Status | Conclusion | Run URL | Advice |
|---|---|---|---|---|---|---|---|---|
| Module Factory Build | `.github/workflows/module-factory-build.yml` | Build Release and sync Root | manual / push | 2027-01-01T07:05:16Z | completed | success | [open](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53104526939) | passed |
| Daily Module Update | `.github/workflows/daily-module-update.yml` | Daily module date, build, report and validation | manual / schedule | 2027-01-01T22:25:22Z | in_progress | pending | [open](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53209075546) | Run is not completed; check again after it finishes |
| Daily invalid rule audit and safe repair | `.github/workflows/daily-audit-and-repair.yml` | Report-only generated module integrity audit | manual / schedule | 2027-01-01T22:26:06Z | in_progress | pending | [open](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53209159710) | Run is not completed; check again after it finishes |
| Daily invalid source audit and repair | `.github/workflows/daily-invalid-source-repair.yml` | Daily invalid source audit and repair | manual / schedule | 2026-12-31T22:17:38Z | completed | success | [open](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53047241556) | passed |
| Scheduled Module Factory Update | `.github/workflows/scheduled-module-update.yml` | Scheduled module factory build and publish | manual / schedule | 2026-12-31T22:34:54Z | completed | success | [open](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53049314690) | passed |
| Upstream app module sync | `.github/workflows/upstream-app-module-sync.yml` | Sync upstream app modules and validate build | manual / schedule | 2026-12-31T22:42:13Z | completed | success | [open](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53050178162) | passed |
| Upstream candidate collect | `.github/workflows/upstream-collect.yml` | Collect trusted upstream candidates | manual / schedule | 2026-12-31T22:19:08Z | completed | success | [open](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53047422037) | passed |
| Daily schedule watchdog | `.github/workflows/daily-schedule-watchdog.yml` | Recover the daily module refresh if GitHub drops a scheduled run | manual / schedule | 2027-01-01T01:29:20Z | completed | success | [open](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53069364445) | passed |
| Repository Health Check | `.github/workflows/repository-health.yml` | Repository governance health check | manual / schedule | 2026-12-27T21:33:26Z | completed | success | [open](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/52174761086) | passed |
| Deploy GitHub Pages | `.github/workflows/pages-deploy.yml` | Publish the static Pages artifact with serialized deploy retries | manual / workflow_run | 2027-01-01T07:06:58Z | completed | success | [open](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53104702564) | passed |
| Workflow failure issue | `.github/workflows/workflow-failure-issue.yml` | Create or update issues for failed Actions | workflow_run | 2027-01-01T07:07:28Z | completed | success | [open](https://github.com/GrandpaNiuu/GrandpaNiu/actions/runs/53104758148) | passed |

## Notes

- Only `success` is treated as a fully passing latest run.
- `cancelled` is usually harmless when a newer Pages or maintenance run superseded an older one.
- If GitHub API access fails, this report still confirms local workflow configuration exists but cannot prove latest run state.
- iOS public entry remains the single Fusion module; legacy Stable / Stable Plus / Lite / Full outputs are not public workflow entries.
