---
name: optimizing-development-resources
description: Optimizes development resource usage, CI minutes, build duplication, local RAM and disk, runner isolation and execution budgets without weakening required quality or security checks. Use when asked to save CI minutes, optimize GitHub Actions, reduce resource consumption, diagnose a memory gate, avoid repeated builds, or plan a resource-aware validation strategy.
---

# Optimizing development resources

Follow [enforcing-safety-baseline](../enforcing-safety-baseline/SKILL.md). This is a cross-cutting planning and verification workflow, not permission to change billing, delete user files, provision infrastructure or skip quality gates. Preserve active work and the current task's order.

## Workflow

1. Recover the current checkpoint: branch, HEAD, dirty files, active agents, in-flight jobs, required tests and user constraints. Do not interrupt unrelated work.
2. Inventory the actual environment before heavy operations: available physical memory, committed memory where exposed, free disk on relevant volumes, Docker/VM/container state and existing resource limits. Use platform-native measurements; report unavailable metrics as unknown, not zero. Respect the project's thresholds. If none exist, propose conservative thresholds based on workload, not a universal guarantee.
3. Inventory CI from actual workflow definitions, live refs (including relevant historical branches), run/job metadata, triggers, required checks, schedules, branch protections and dependency locks. Distinguish deployment authority from runner execution eligibility; use [runner trust boundary and historical drift](references/runner-trust-boundary.md) when runner trust or branch drift is in scope. Distinguish elapsed wall time, summed job minutes and billed minutes. See [CI accounting and decision policy](references/ci-accounting.md).
4. Classify the task, critical path and its required evidence using [delivery critical path](references/delivery-critical-path.md). Consolidate identical work only after comparing inputs, environment, test scope and SHA. Preserve independent reviews and all required gates.
5. Choose execution venue: lightweight local checks; sequential heavy work only if local preflight passes; hosted CI if authorized and affordable; dedicated isolated runner only after verifying ownership, trust boundary, capacity and approval.
6. Before any push, PR creation or workflow dispatch, assess the triggers and budget. Batch coherent local commits; do not publish repeatedly to test small fixes. If budget is unknown or insufficient, preserve a checkpoint and mark remote evidence NOT_RUN.
7. Re-measure resources before each heavy stage and after starting containers. Stop heavy work if a gate fails. Continue only unrelated lightweight work that remains authorized. Never enter an unbounded cleanup/retry loop.
8. Record actual evidence and remaining gates. A proposal, static inspection or cancelled job is not a passing test.

## Decisions

- Resource pressure: serialize builds, suites and browser QA. Reuse verified artifacts only when inputs, code SHA, configuration, lockfiles and trust boundary match. Keep a separate exact-SHA final gate.
- Cleanup: inspect before acting. Do not close user applications, disable antivirus/TLS, modify system memory configuration, delete repositories, evidence, databases, volumes or backups. Deletion of files not created by this session requires confirmation under the safety baseline. Never use blanket prune or forceful process termination.
- CI quota: use confirmed billing if available; otherwise report a bounded estimate and uncertainty. Do not request broad billing credentials solely to obtain a number. Reserve capacity for final/security gates with user-approved budget. Do not increase spend automatically.
- Redundant workflows: preserve check identities and protection requirements or propose an explicit migration. Keep mandatory security, fiscal, DB, isolation and release tests. Use conservative full validation for uncertain changes, shared code, lockfiles, CI, security and migrations. Never use skip-ci or continue-on-error to conceal failures.
- Runner appears to be production, or its trust boundary is unknown: do not route any build there. Recommend an isolated dedicated/ephemeral runner; do not relabel, unregister or reconfigure an existing runner without explicit approval and dependency review.
- Active delivery: resource policy applies immediately to safe planning, batching and scheduling; structural CI changes belong in a separate scoped change at a safe checkpoint. Do not abandon or restart the active feature. Block only affected gates/unsafe execution paths; continue independent authorized work without skipping review, moving ahead of the approved roadmap or claiming release readiness.
- Model/context budget: use [model routing](../../references/model-routing.md) and the existing [orchestration budget](../../references/orchestration-budget.md). Do not downgrade mandatory critical review due to quota. Report blocked verification.

## Exit criteria

Report baseline/HEAD, measured resource values and limits, quota source and confidence, current jobs/triggers, duplicate work removed or proposed, required checks retained, actual commands and results, remaining NOT_RUN/FAIL gates, checkpoint, rollback and approvals required. State measured savings only when comparable runs exist. No claim of CI readiness without the required evidence.
