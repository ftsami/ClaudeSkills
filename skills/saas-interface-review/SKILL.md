---
name: saas-interface-review
description: Review SaaS screens and flows for responsive layout, keyboard access, and state handling. Use with an app URL, local project, or screenshots to produce reproducible, prioritized QA findings.
---

# SaaS Interface Review

Review a SaaS screen or task flow and deliver findings an engineer can reproduce, fix, and retest. Begin with the outcome a user is trying to complete. Make code changes only when the user asks for them.

## Choose the evidence

Use the product requirements and supported browsers, breakpoints, and roles supplied by the user. When scope is open, pick one core task and state the assumptions. For a live app, record the test route or build, browser, viewport in CSS pixels, user role, and starting state. Use authorized test accounts and fixtures for actions that change data. Stop before a production submission or other live mutation unless the user has authorized that action.

| Input | What you can establish |
| --- | --- |
| Running local app, preview, or approved URL | Reproduce interaction, keyboard movement, viewport changes, and available states with the tools you can actually use. |
| Source files without a running app | Trace the relevant component or state logic and point to the source. Mark the rendered behavior as unverified. |
| Screenshots or design frames | Inspect visible layout, text, obstructions, and the presented state. Mark keyboard behavior, accessible names, and off-screen or dynamic behavior as untested. |

## Review the flow

1. Walk the normal path first. Find the primary action, complete the task in the test environment when permitted, and verify the confirmation or resulting state. Test on the smallest relevant mobile width and one desktop width when supported. When no viewport guidance is available, start at 390 and 1440 CSS pixels and record both widths. Add another width only where a layout change or defect justifies it.
2. Check the states that can change the outcome. Use existing fixtures or local preview controls for empty, loading, validation error, and request failure states. Check that errors are understandable and that retry or correction is available. Include permission-limited or partial-data states when the product makes them relevant. Record inaccessible states as untested.
3. Follow the task by keyboard on the live surface. Observe `Tab` and `Shift+Tab` order, visible focus, expected activation, access to field errors, and whether an overlay trap or sticky region blocks the task. In a modal, check that focus enters the dialog, stays within it while it is active, and returns to a logical place when it closes. Where inspection tools are available, check accessible names, roles, and status announcements relevant to the flow.
4. Check measurable layout and accessibility issues. Look for horizontal overflow, clipping, ordering changes, and controls obscured by overlays. Use 320 CSS pixels as a targeted WCAG reflow check for applicable horizontal writing layouts and account for the two-dimensional-content exception. Measure contrast from reliable foreground and background values for the tested state. Cite a WCAG criterion only when you have enough evidence to apply it. Treat automated scan results as evidence for the specific checks they cover. [WCAG 2.2](https://www.w3.org/TR/WCAG22/)

## Report what to fix

List the coverage first, including what was tested and what remains untested. Group findings that share a cause and order them by user impact.

| Priority | Use when |
| --- | --- |
| Blocker | A supported user cannot complete a core task and has no reasonable workaround. |
| High | A supported user can finish only through a substantial workaround or risks a consequential mistake. |
| Medium | The issue introduces confusion or friction, and a practical path remains available. |
| Low | The issue is localized and has little effect on task completion. |

For each finding, include the route and test conditions, exact steps, what happened, what should happen, the affected user or task, an evidence reference, and a concrete fix with a retest condition. Cite code locations only after inspecting them. Mark a screenshot-based concern as needing verification when its impact depends on interaction. If the review produced no reproducible issue, state the tested scope and remaining unchecked conditions.

### Illustrative finding

**Blocker — Invite Member dialog’s Send button is skipped by keyboard**

- **Conditions.** Local Members fixture, desktop at 1440 CSS pixels, admin role.
- **Reproduce.** Open Invite Member with `Enter`, fill Email, then `Tab` forward from Role.
- **Observed and expected.** Focus moves from Role to Cancel and returns to Email. The active Send button should be reachable and usable by keyboard.
- **Impact and evidence.** A keyboard-only admin cannot send the invitation. Record the observed focus order and, if available, the inspected control’s role and focusability.
- **Fix and retest.** Use a focusable native button for Send and preserve the dialog’s focus behavior. Verify that `Tab` reaches Send, `Enter` activates it in the test fixture, and closing the dialog restores focus appropriately.
