# My Skills

Reusable [Agent Skills](https://claude.com/claude-code) for code review and video production — built for **Claude Code**, and compatible with **Codex** and **OpenCode**.

## Skills

| Skill | Description |
|-------|-------------|
| [`code-review/`](code-review/SKILL.md) | Critical, objective code review from a diff |
| [`dotnet-backend/`](dotnet-backend/SKILL.md) | .NET backend review (Web API / Clean Architecture) against architecture and clean-code conventions |
| [`ef-core-sqlserver/`](ef-core-sqlserver/SKILL.md) | Database best practices for EF Core + SQL Server (schema, indexes, migrations, performance) |
| [`kafka-idempotency/`](kafka-idempotency/SKILL.md) | Safe idempotency for Kafka consumers/producers in .NET (BackgroundService, per-message DI scope, dedup with EF Core, offset after persist, Outbox) |
| [`openvgd-video/`](openvgd-video/SKILL.md) | Vertical game rankings with verified OpenVGD data and bilingual Voice Studio narration |

## Install

Step-by-step guides per tool:

- [**Claude Code**](install/claude-code.md) — copy the folders into `~/.claude/skills/`
- [**Codex**](install/codex.md) — copy the folders into `~/.agents/skills/` (same `SKILL.md` format)
- [**OpenCode**](install/opencode.md) — copy each `SKILL.md` into `~/.config/opencode/commands/`

Once installed, trigger a skill by describing the task, or invoke it directly: `/code-review`, `/dotnet-backend`, `/ef-core-sqlserver`, `/kafka-idempotency`, `/openvgd-video`.

## Conventions

- One skill per folder, with a `SKILL.md` in the Claude Code format
- Names in `kebab-case`
- `description` written as a trigger: it describes *when* to use the skill
- Focused on actionable output, no fluff

See [`CLAUDE.md`](CLAUDE.md) for the authoring rules of this repo.
