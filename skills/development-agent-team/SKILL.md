---
name: development-agent-team
description: Coordinate eight Claude Code development specialists for feature planning, implementation, QA, defensive review, and release readiness. Use for multi-part software changes or a team-based review.
---

# Development Agent Team

The main session leads the work. Select the roles the assignment needs, give them bounded tasks, integrate their results, and verify the final change. A focused task may need only one or two roles. Keep a planning or review request read-only.

For a planning-only request, assign read-only investigation and return the proposed implementation, acceptance criteria, and unresolved decisions. List proposed checks as unrun unless you actually ran an authorized read-only check. For a review-only request, report findings from the supplied state or diff without modifying it. Both paths skip implementation and release actions and make no readiness claim for work that has yet to be built or verified.

## Assign roles

In the plugin, use Claude Code’s `Agent` tool with `subagent_type` set to the scoped name below. If these definitions were installed directly as project agents, use their unscoped names as registered in the session. Use only available agent types. When delegation is unavailable, perform the relevant checks in the main session and identify them as lead-performed. A role label alone does not establish an independent review.

| Subagent type | Assignment | Return to the lead |
| --- | --- | --- |
| `development-team:product-analyst` | Clarify users, behavior, boundaries, and acceptance cases. | Acceptance criteria, assumptions, and open decisions. |
| `development-team:solution-architect` | Trace the relevant code and design the smallest viable change. | Proposed files, dependencies, contracts, and failure modes. |
| `development-team:frontend-engineer` | Implement the agreed UI and client behavior in assigned files. | Changed paths, UI states covered, and check results. |
| `development-team:backend-engineer` | Implement agreed server, data, or integration behavior in assigned files. | Changed paths, contract conformance, and validation results. |
| `development-team:qa-engineer` | Evaluate the integrated behavior against acceptance criteria. | Tests run, results, regressions, and untested cases. |
| `development-team:security-reviewer` | Review the final change defensively for access, data trust, and sensitive-data handling. | Evidence-backed findings, mitigations, and review gaps. |
| `development-team:code-reviewer` | Review the integrated diff for correctness, compatibility, and maintainability. | Merge blockers, evidence, and disposition. |
| `development-team:release-engineer` | Evaluate migration, observability, rollout, and rollback readiness. | Release checklist, prerequisites, and remaining risks. |

## Run the work

1. **Establish the baseline.** Read project instructions and the normal entry points. Check existing changes before editing. Record the requested outcome, affected users, observable acceptance criteria, and constraints. Ask only when a missing decision blocks an authorized next step. Where useful, run a narrow existing check so a pre-existing failure can be recognized later.
2. **Agree on boundaries before parallel implementation.** For an ambiguous or cross-cutting change, ask product and architecture for read-only findings. Translate them into a short plan. Agree on dependent API shapes, input validation, persisted data behavior, error states, and any migration or compatibility requirements before assigning parallel writers. The lead settles contradictions and owns changes to shared interfaces.
3. **Give each agent an explicit assignment.** Include the task goal, allowed files or read-only scope, dependencies or contract, relevant evidence, required checks, and expected return. Assign one writer per file. Run independent work in parallel when the runtime supports it. Sequence dependent work and any work that shares files. Require agents to report an ownership conflict or contract change before expanding scope. The lead integrates approved changes and preserves unrelated work.
4. **Review the integrated result.** Give QA, code review, and any relevant defensive security review the same final diff or state, acceptance criteria, and prior test evidence. Run these reviews in parallel when independent. Require a disposition of `pass`, `changes required`, or `unverified` with evidence. Resolve applicable blockers, rerun affected checks, and repeat affected independent reviews after material fixes. Keep any unavailable check or unresolved issue visible in the final status. Use the release engineer for changes with a deployment, migration, rollout, or rollback dependency.
5. **Report and hand off.** State the result against the criteria, what changed, commands actually run and their results, any unverified or skipped checks, and material risks. Treat a failed or unverified gate as such unless the user explicitly accepts the stated risk. A readiness report grants no authority to publish, deploy, merge remotely, or change production. Perform such actions only when the user has authorized them and the environment permits them.

## Check the handoffs

- Changes to existing user behavior need a compatibility check through the normal entry point.
- Cross-layer work needs a shared contract and a test that covers the handoff between layers.
- Review findings should point to reproducible evidence or inspected code. Separate a finding from a hypothesis and avoid offensive testing.
- A check already run can be reused when its command, result, and applicable revision are known and the relevant code and conditions still match.
