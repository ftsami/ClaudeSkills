# ClaudeSkills

Practical agent skills by [Sami Ullah](https://github.com/ftsami) for SaaS development and product quality.

| Skill | When to use it | Open the instructions |
| --- | --- | --- |
| Development Agent Team | Plan a feature, assign ownership, test edge cases and review release readiness. | [Claude Code](skills/development-agent-team/SKILL.md) · [Codex](codex/skills/development-agent-team/SKILL.md) |
| SaaS Interface Review | Check mobile layouts, keyboard access and error states. Get reproducible findings and retest steps. | [SKILL.md](skills/saas-interface-review/SKILL.md) |

## Development Agent Team

[Download the skill package](https://github.com/ftsami/ClaudeSkills/releases/tag/development-team-v1.0.0) · [Try the eight team invite prompts](examples/Team%20Invites.txt)

Choose **Development-Team.zip** under Assets. Extract it and follow the included README for setup. The prompts also work on their own.

Start with a small review. For example, ask what happens if a customer accepts an invite, loses the connection and tries again. Ask for the code path, a test for the retry and any checks that remain unverified.

### Eight roles, two runtimes

| Role | Claude Code | Codex |
| --- | --- | --- |
| Backend engineer | [Instructions](agents/backend-engineer.md) | [Configuration](codex/agents/backend-engineer.toml) |
| Code reviewer | [Instructions](agents/code-reviewer.md) | [Configuration](codex/agents/code-reviewer.toml) |
| Frontend engineer | [Instructions](agents/frontend-engineer.md) | [Configuration](codex/agents/frontend-engineer.toml) |
| Product analyst | [Instructions](agents/product-analyst.md) | [Configuration](codex/agents/product-analyst.toml) |
| QA engineer | [Instructions](agents/qa-engineer.md) | [Configuration](codex/agents/qa-engineer.toml) |
| Release engineer | [Instructions](agents/release-engineer.md) | [Configuration](codex/agents/release-engineer.toml) |
| Security reviewer | [Instructions](agents/security-reviewer.md) | [Configuration](codex/agents/security-reviewer.toml) |
| Solution architect | [Instructions](agents/solution-architect.md) | [Configuration](codex/agents/solution-architect.toml) |

## SaaS Interface Review

[Read the workflow](skills/saas-interface-review/SKILL.md) or copy its folder into your project's skills directory. The [previous path](skills/saas-ui-qa/SKILL.md) remains available for existing links. Install only one version.
