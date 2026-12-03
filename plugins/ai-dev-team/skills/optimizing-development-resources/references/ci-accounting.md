# CI accounting and resource decisions

## Budget evidence
Use a billing dashboard or authorized billing API as the source of truth when available. A run list is not a billing statement: identify the billing period, account/organization scope, runner class, OS/multiplier, private/public eligibility, skipped/cancelled jobs, retries, other repositories and any applicable charges. Deduplicate by run ID, attempt and job ID. Sum completed/partially executed billable job durations with the provider's documented rounding; label the result an estimate until reconciled. Do not count queued time as execution. Do not assume a month starts on the first day. If only elapsed workflow duration is available, say accumulated job time is unknown. Never state exact remaining quota from an estimate.

Example (synthetic): 1,700 estimated job minutes against a reported 2,000-minute budget is 85% estimated, not an authoritative account balance. A 60-minute prospective run and a 20% final reserve imply caution; verify actual billing and obtain approval before optional remote jobs.

## CI efficiency
Compare the actual test inputs, environment, flags, dependency versions, outputs and check consumers before removing duplicate invocations. Prefer single installation per compatible job, package-manager download cache keyed by OS/runtime/lockfile, deterministic artifacts and a unified check summary. Do not share incompatible installed dependencies across worktrees. Check pull_request base-branch filters, overlapping push/PR events, polling schedules, downstream dependencies and concurrency groups. Cancel stale validation only; never cancel a deployment or unrelated PR. Prefer rerun-failed-jobs for the same SHA where sufficient. Use a full, exact-SHA validation before release or merge; an impact-based partial run cannot certify that gate.

## Runtime protection
Treat locally stated memory/disk limits as constraints, not guarantees of peak capacity. Recheck after Docker or VM startup. A failed or unknown required gate blocks heavy execution unless an authorized isolated venue can supply equivalent evidence. Read-only diagnosis and lightweight code/docs may continue. Use no production runner, credentials, data or certificates for PR validation. A runner label is not proof of isolation. Assess privileges, network access, job trust, secrets, lifecycle, cleanup, capacity and actual cost. Never automatically install a runner or increase spending.

## Report fields
BUDGET_SOURCE, BILLING_PERIOD, ESTIMATED_JOB_MINUTES, CONFIRMED_BILLED_MINUTES, RESERVE, REMAINING_CONFIDENCE, REQUIRED_GATES, DUPLICATES, LOCAL_RESOURCE_GATE, RUNNER_TRUST, CHECKPOINT_SHA, CI_STATUS, NOT_RUN, NEXT_SAFE_STEP. Unknown values stay UNKNOWN.

## Historical workflow drift and delivery scope
Use [runner trust boundary](runner-trust-boundary.md) for effective eligibility across live refs; a passing default-branch workflow is not a repository-wide runner policy. Use [delivery critical path](delivery-critical-path.md) to keep unrelated work moving without relaxing required checks. CI and separately controlled deployment are distinct.
