# Adaptive model routing (Claude Code)

This is a preferred operating policy, not a runtime model switch, billing guarantee or restriction override. Keep the existing role definitions, permission scopes, safety baseline, task bands and one-executor-per-stage rules. Other providers and user/organization settings retain authority.

## Preferred routing
| Work | Preferred family | Boundary |
|---|---|---|
| Main conversation / orchestrator | Sonnet | Planning, coding, normal reviews, tests, coordination and consolidation |
| Bounded exploration | Haiku | Read-only file lookup, inventory, routine log extraction, mechanical documentation with verification; no critical approval |
| Standard specialist | Sonnet | Implementation, debugging, normal code review, QA, database work within verified safety level |
| Critical specialist | Opus | Complex architecture, cryptography, auth/tenant boundaries, payment/fiscal correctness, concurrency, supply-chain/security review and unresolved complex failures |

Apply risk before cost. A mandatory independent critical review must not be downgraded to Haiku or treated as approved after interruption. An existing project may set stricter requirements. If the preferred model is unavailable, report the constraint; perform safe preparatory work, obtain an explicitly appropriate alternative for critical review, or leave the gate NOT_RUN. Never bypass provider limits or buy extra capacity automatically.

## Native Claude Code controls
- The main model is selected by the user/session, e.g. `/model sonnet` or `claude --model sonnet`. A skill cannot guarantee changing the main model. Do not overwrite project/global settings or restart an active session automatically.
- Inspect the Agent tool schema in the running version. When supported, pass the per-invocation model alias (`sonnet`, `haiku`, `opus`) to the existing namespaced specialist. Existing agent definitions use `model: inherit` as a compatibility fallback; do not silently claim the preferred alias was applied when the host did not accept it.
- Respect model allowlists, provider configuration and overrides. Verify the actual model using the available runtime/task metadata (e.g. `/tasks` where supported). Requested and observed model are separate fields. Resuming a delegated agent may retain its model; do not restart work merely to switch.
- Prefer synchronous delegation for a stage's sole specialist. Do not fan out to all agents, duplicate a review or paste the entire conversation. Include goal, scope, relevant paths, expected artifact, risk, resource limits and stop conditions in each packet.
- Model routing reduces potential context/model cost; it does not directly free local RAM or prove separate quota pools.

Reference: [Claude Code subagents](https://code.claude.com/docs/en/sub-agents) and [model configuration](https://code.claude.com/docs/en/model-config). Check the installed CLI's capabilities before relying on newer options.

## Reporting
Record MAIN_MODEL_REQUESTED / MAIN_MODEL_OBSERVED, agent role, risk, requested/observed model, reason, result (PASS/FAIL/NOT_RUN), and any quota interruption. No exact token savings claim without measured runtime usage. Preserve the current checkpoint and active agents when adding this policy mid-task.
