# Multi-provider CI and verified external quality gates

Status: DEFERRED / DESIGN ONLY / NOT IMPLEMENTED.
Target: future opt-in reference for `optimizing-development-resources`, not a new top-level skill or agent. No release date committed.

## Motivation
Preserve delivery continuity when a CI provider's quota or infrastructure is unavailable, without lowering quality or inventing passing checks. The current priority is shipping authorized products using existing resources. Do not start this initiative merely because a quota warning appears.

## Proposed architecture (not deployed)
- Keep the repository host and code review as the source of truth.
- Extract portable validation commands from existing project scripts only when implementation is authorized. Define a common gate contract covering commit SHA, actual tested revision (including merge revision when applicable), input/lockfile digest, scope, environment, provider identity, command, exit status, logs and artifact provenance.
- Candidate execution venues: existing GitHub Actions, eligible Azure Pipelines or CircleCI plans, other compatible hosted CI, verified isolated dedicated runners, or local CI where resource gates permit. No provider selected or connected by this proposal. Recheck current pricing, eligibility, credits/minutes, private-repository support, concurrency, storage, and execution limits at implementation time.
- Prefer native integrations and a manual fallback before any automated controller. Future automatic failover must be independently reachable when the primary provider cannot execute jobs; no dependency on the exhausted provider to dispatch the fallback.
- Only fail over for verified infrastructure failures, unavailable runners or quota exhaustion. Functional, security, migration or domain test failures remain FAIL and require remediation.
- External checks must be genuine, SHA-bound, authenticated and auditable. GitHub Checks API or Commit Status API integration is a candidate, not a substitute for required checks without a reviewed migration. Verify expected app identity, branch protection/rulesets, merge queue semantics, stale results, cancellation, reruns and coverage. A passing external check must never masquerade as a passing native workflow. No synthetic SUCCESS, no automatic weakening of protections.
- CI is distinct from deployment authority. Do not assume a GitHub event deploys an application. Do not route tests to production, export private code to unauthorized services, use production secrets/data, or exceed authorized spending.

## Activation gates
Owner explicitly authorizes implementation at a safe delivery checkpoint; existing product release work has priority. Confirm a viable resource/budget envelope and permitted provider, privacy and access model. Start with one small pilot, compare actual equivalent validation results and artifacts, then evaluate whether automation is justified. Do not provision accounts, machines, containers, integrations, tokens, branch-protection changes or workflows under this design-only proposal.

## Future acceptance and eval candidates
1. Quota exhausted: manual fallback executes equivalent tests and publishes authentic evidence for the exact revision; no unauthorized spend.
2. Test failure: no provider hopping to manufacture success.
3. Stale SHA, incomplete coverage, wrong check issuer, or untrusted artifacts: reject green gate; preserve required checks.
4. Primary CI unavailable: fallback does not depend on the primary workflow being runnable.
5. No safe compute or approved provider: preserve checkpoint, mark unexecuted gates NOT_RUN, continue authorized independent work.
6. Private repository: least privilege, synthetic fixtures, authorized data processing, no production connectivity or secrets.

Future implementation requires at least three scenario evals, negative tests, deterministic validation where applicable, official plugin validation and observed runtime evidence. Only after a successful pilot and review may the opt-in reference be promoted into the active skill. Do not claim automatic failover, savings or provider support before verification.

## Current non-goals
No provider setup, automated failover service, new runner, installation, billing change, active skill behavior, new workflow, or release-scope expansion. Keep this document as a traceable backlog item.
