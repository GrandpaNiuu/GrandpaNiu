# Automation Failure Runbook

Why this exists: from 2026-10-02 to 2026-12-31 the upstream sync failed
daily (kelee hub DSL migration) and the watchdog deadlocked on its own
failures. Notices piled up unread for three months. The layers below make
that failure mode impossible to miss and safe while it lasts.

## Layers

1. **Bad output never ships.** Sync builds and validates (module budget,
   risk gate, syntax) before committing; on failure it rolls back. The
   published Fusion module stays at the last good build.
2. **Failure evidence is preserved.** Sync, watchdog and Module Factory
   upload a `*-failure-<run>-<attempt>` artifact (reports + budget +
   summary, 30-day retention) before rollback discards them.
3. **Watchdog freshness guard.** Daily workflows must have a successful
   run within 40h (watchdog itself 48h, reported non-blocking so it can
   never deadlock on its own past failures). Stale or failed required
   workflows block strict mode.
4. **Failure issues auto-open and auto-close.** `Workflow failure issue`
   opens/updates `[Automation Failure] <workflow>` on failure and closes
   it after the next success for that workflow.
5. **Escalation.** If a failure issue is open >72h or collects 3+ failure
   updates, it gets the `automation-escalated` label and an escalation
   comment. An escalated issue means: stop, read the artifact, fix root
   cause.
6. **Human notification.** Daily Gmail infrastructure summary reports
   workflow failures every morning; README badges show sync/watchdog
   health at a glance.
7. **Supply chain.** Actions are pinned to full commit SHAs; Dependabot
   opens weekly bump PRs validated by read-only PR CI. All jobs have
   timeouts so nothing hangs silently.

## When a failure lands

1. Open the `[Automation Failure]` issue; follow the run URL.
2. Download the failure artifact from the run; read the sync/budget
   report first — it names the exact failing check.
3. Fix at the source/converter level so the next sync cannot reintroduce
   it; add a regression test. Never raise budgets or weaken gates to
   force green.
4. Verify with a manual dispatch, then confirm the next **scheduled**
   run is green before considering it recovered (manual success alone
   does not prove the schedule works).
5. The issue auto-closes on the next success; add a closing note with
   the root cause if it was escalated.
