# Obsidian Note Agent Kit Open Source Design

## Goal

Publish the existing Obsidian note workflow as a public, project-scale repository that is installable as a Codex plugin while still supporting skill-only downloads and manual MCP/CLI integration for other agent hosts.

## Product Shape

The repository is one source of truth with three consumption paths:

1. **Codex plugin**: primary distribution path for Codex users. The plugin bundles the Agent Skills and an MCP configuration template.
2. **Skill-only pack**: host-neutral `skills/` folders that users can copy into any Agent Skills-compatible root.
3. **Toolkit runtime**: optional Python CLI and read-only MCP server for deterministic Obsidian vault checks and read-only retrieval.

The public name is `obsidian-note-agent-kit`. The initial release is intentionally local-first: the MCP server is a local stdio server and does not expose write tools.

## Users

- Obsidian users who want coding agents to curate learning notes and interview notes.
- Codex users who want a plugin they can install and inspect.
- Claude Code or third-party MCP host users who want host-neutral skills plus a manual MCP/CLI setup path.
- Maintainers who want deterministic checks before allowing an agent to claim note quality.

## Architecture

```mermaid
flowchart LR
  User["User Prompt"] --> Host["Agent Host<br/>Codex / Claude / Other"]
  Host --> Skill["Installed Agent Skill"]
  Skill --> Plan["Workflow Decision"]
  Plan --> Files["Direct Markdown Edit"]
  Plan --> CLI["note_workflow CLI"]
  Plan --> Client["Host MCP Client"]
  Client --> Server["note-vault MCP Server"]
  CLI --> Vault["Obsidian Vault"]
  Server --> Vault
  Vault --> Host
```

`skills/` contains workflow guidance, not host permissions. `cli/` contains dependency-light deterministic checks. `mcp/` exposes the same vault-oriented checks and read-only reads/search as MCP tools/resources/prompts. Each host owns tool availability, sandboxing, approval, and MCP registration.

## Repository Layout

```text
obsidian-note-agent-kit/
├─ .codex-plugin/plugin.json
├─ .mcp.json
├─ skills/
├─ cli/
├─ mcp/
├─ agents/
├─ scripts/
├─ examples/
├─ docs/
├─ tests/
├─ README.md
├─ SECURITY.md
├─ LICENSE
├─ pyproject.toml
├─ requirements.txt
└─ .gitignore
```

### Responsibilities

- `.codex-plugin/plugin.json`: Codex plugin metadata, skill path, and bundled MCP config reference.
- `.mcp.json`: portable MCP registration template that uses a Python command and an `OBSIDIAN_VAULT_ROOT` environment variable.
- `skills/`: public skills for note quality review, branch curation, concept expansion, deduplication, visual explanation, How/Why refinement, and interview-practice note building.
- `cli/`: deterministic Markdown note checks for quality, image coverage, unresolved Obsidian links, table-safe wikilink pipes, inventory, and duplicate titles.
- `mcp/`: read-only FastMCP server wrapping vault search, note reads, reports, and a reusable review prompt.
- `scripts/`: local setup/install/verification helpers for Codex, Claude Code, and skill-only users.
- `examples/`: a safe sample vault and host configuration snippets with no personal data.
- `docs/`: architecture, skill/MCP/CLI boundaries, installation guides, publishing notes, and security.
- `tests/`: CLI and MCP-facing unit/smoke tests that run against the sample vault.

## Public API and Safety Boundaries

### MCP

The MCP server remains read-only for the initial release.

- Tools: `search_notes`, `quality_report`, `branch_quality_report`, `image_coverage_report`, `link_report`, `inventory_notes`
- Resource: `note://{relative_path}`
- Prompt: `note_review_prompt`

All note paths are constrained under `OBSIDIAN_VAULT_ROOT`. Note reads only accept Markdown paths. Write tools are excluded from the first public release.

### CLI

The CLI keeps deterministic validation separate from model judgment. It emits JSON reports so hosts can consume it from shell commands or wrap it in tests.

### Skills

Skills must be host-neutral:

- No private user paths.
- No assumption that the MCP server is installed.
- No assumption that a shell or write permission is available.
- If CLI/MCP is available, skills may recommend it as an optional validation path.

## Installation Experience

README must include:

1. Plugin installation overview for Codex.
2. Skill-only copy/install instructions for Codex and generic Agent Skills-compatible hosts.
3. Manual Python setup for CLI/MCP.
4. Codex MCP and Claude Code MCP examples.
5. Third-party MCP host guidance: configure a stdio Python server, set `OBSIDIAN_VAULT_ROOT`, keep the server read-only by default.
6. Feature matrix showing what works with Skills only versus Skills + CLI + MCP.

## Documentation Scope

The README is the primary landing page. It must explain:

- What the kit solves.
- Why Skills, MCP, and CLI are separate layers.
- Each included skill and its trigger.
- Each MCP tool/resource/prompt.
- Each CLI report mode.
- Repository structure.
- Installation paths.
- Safety model.
- Development and test commands.

Supporting docs keep README scannable:

- `docs/architecture.md`
- `docs/install-codex.md`
- `docs/install-third-party-hosts.md`
- `docs/skill-mcp-cli-boundaries.md`
- `SECURITY.md`

## Testing

Tests cover:

- CLI quality/link/image/inventory behavior against a sample vault.
- MCP server path allowlisting and callable report helpers without touching user vaults.
- Manifest JSON validity and expected public paths.
- Validation commands documented in README.

The first release does not require remote HTTP transport tests.

## Publishing

The repo will be created under the authenticated GitHub user as public:

`https://github.com/jao0130/obsidian-note-agent-kit`

Initial GitHub artifacts:

- public repository
- initial commit
- README and docs
- plugin manifest
- tests and sample vault

Marketplace submission is out of scope for the first publish; the repo should be marketplace-ready.

## Non-Goals

- Remote hosted MCP transport.
- Obsidian write tools.
- Embedding/RAG index for vault semantic search.
- Plugin marketplace submission in the first pass.
- Syncing real user vault content into examples.
