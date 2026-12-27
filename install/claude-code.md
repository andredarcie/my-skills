# Install for Claude Code

These skills use the official Claude Code Agent Skill format: a folder with a `SKILL.md` (frontmatter `name` + `description`, plus the instructions). Claude Code discovers them automatically.

## 1. Get the repository

```bash
git clone https://github.com/andredarcie/my-skills.git
cd my-skills
```

(or download the ZIP from GitHub and extract it)

## 2. Choose the scope

- **User (global)** — available in any of your projects: `~/.claude/skills/`
- **Project** — scoped to one repo (commit it with your team): `<your-project>/.claude/skills/`

## 3. Copy the skill(s)

**Linux / macOS / Git Bash** — install all of them globally:

```bash
mkdir -p ~/.claude/skills
cp -r code-review dotnet-backend ef-core-sqlserver kafka-idempotency openvgd-video ~/.claude/skills/
```

**Windows (PowerShell):**

```powershell
New-Item -ItemType Directory -Force ~\.claude\skills | Out-Null
Copy-Item -Recurse code-review, dotnet-backend, ef-core-sqlserver, kafka-idempotency, openvgd-video ~\.claude\skills\
```

For **project** scope, change the destination to `<your-project>/.claude/skills/`. To install a single skill, copy only its folder (e.g. `cp -r code-review ~/.claude/skills/`).

## 4. Use it

Run `claude` in your project. Skills are detected automatically — type `/` to see them.

- **By trigger:** just describe the task (e.g. *"review this diff"*) — Claude loads the skill when the `description` matches.
- **Directly:** invoke by name — `/code-review`, `/dotnet-backend`, `/ef-core-sqlserver`, `/kafka-idempotency`, or `/openvgd-video` — and provide the diff or OpenVGD list URL.
