# Obsidian Note Agent Kit

`Obsidian Note Agent Kit` is an open-source bundle for using coding agents to curate Obsidian knowledge bases.

It ships three layers that can be used together or separately:

1. **Agent Skills** for note review, concept expansion, visual explanation, branch curation, deduplication, How/Why cleanup, and interview-practice notes.
2. **A read-only MCP server** that exposes Obsidian vault search, note reads, quality reports, link reports, image coverage, inventory, and a reusable review prompt.
3. **A deterministic CLI** for checks an LLM should not guess: Markdown structure, unresolved Obsidian links, table-safe wikilink alias pipes, image coverage, duplicate titles, and vault inventory.

The repository is shaped as a **Codex plugin** and also supports **skill-only downloads** plus **manual MCP/CLI setup** for Claude Code and third-party MCP hosts.

## Why this exists

Coding agents are good at rewriting notes, but note quality falls apart when the workflow has no guardrails:

- a broad "improve my notes" prompt creates duplicate pages
- renamed files break Obsidian wikilinks
- sections gain prose but lose examples, visuals, and dry runs
- table wikilink aliases break Markdown columns when `|` is not escaped
- agents claim a vault is healthy without running deterministic checks

This kit separates the responsibilities:

```mermaid
flowchart LR
  Prompt["User prompt"] --> Host["Agent host"]
  Host --> Skill["Installed Skill<br/>workflow guidance"]
  Skill --> Decision["Agent decision"]
  Decision --> Markdown["Direct Markdown edit"]
  Decision --> CLI["CLI check"]
  Decision --> Client["Host MCP client"]
  Client --> Server["note-vault MCP server"]
  CLI --> Vault["Obsidian vault"]
  Server --> Vault
  Vault --> Host
```

- **Skills** explain when and how to work.
- **The host** owns permissions, sandboxing, and tool availability.
- **The MCP server** exposes read-only vault capabilities through a protocol boundary.
- **The CLI** gives repeatable validation for local or CI use.

## Feature matrix

| Capability | Skill-only | Skills + CLI | Skills + MCP + CLI |
|---|---:|---:|---:|
| Review note structure and reading flow | yes | yes | yes |
| Expand concepts with examples and visuals | yes | yes | yes |
| Curate a branch in verified rounds | yes | yes | yes |
| Deterministic Markdown/link/image checks | no | yes | yes |
| Agent-callable vault search and reports | no | no | yes |
| Read-only note resource over MCP | no | no | yes |
| Obsidian write tools over MCP | no | no | no |

## Included Skills

| Skill | Use it when |
|---|---|
| `obsidian-note-quality-review` | A note needs a focused correctness, readability, visual, example, dry-run, and wikilink review. |
| `obsidian-concept-note-expander` | A concept note feels too thin, too stiff, or too hard to learn from. |
| `obsidian-visual-explanation-review` | Major sections lack diagrams, images, dry runs, tables, or arrow-based explanations. |
| `obsidian-note-deduplication-editor` | Repeated content should be merged back into the canonical note without breaking navigation. |
| `obsidian-how-why-refinement` | `How` and `Why` sections became repetitive or generic. |
| `obsidian-interview-practice-note-builder` | Interview practice, behavioral prompts, code review exercises, or job notes should become a learning record. |
| `obsidian-branch-curator` | A whole category or note branch needs inventory, issue classes, bounded edits, and verification. |

The source Skills are in [`skills/`](./skills). They are intentionally host-neutral: they do not require this MCP server, a shell, or write permission to be useful.

## MCP capabilities

The initial MCP server is **local and read-only**.

| Type | Name | Purpose |
|---|---|---|
| Tool | `search_notes` | Case-insensitive Markdown note search under the configured vault root. |
| Tool | `quality_report` | Quality summary for one Markdown note. |
| Tool | `branch_quality_report` | Deterministic quality report for a note or folder. |
| Tool | `image_coverage_report` | Check whether major headings have visuals. |
| Tool | `link_report` | Check unresolved Obsidian links and table-safe alias pipes. |
| Tool | `inventory_notes` | Count notes, folders, frontmatter files, images, and Mermaid blocks. |
| Resource | `note://{relative_path}` | Read one Markdown note under the allowlisted vault root. |
| Prompt | `note_review_prompt` | Reusable note-review prompt template. |

Implementation: [`mcp/note_vault_server.py`](./mcp/note_vault_server.py)

## CLI capabilities

```text
python cli/note_workflow_cli.py <command> <target> [--vault-root <vault-root>]
```

| Command | Purpose |
|---|---|
| `quality` | Frontmatter, H1, quick-understanding, wiki relationship, replacement character, table-pipe checks. |
| `images` | Per-heading visual coverage checks. |
| `links` | Unresolved wikilinks and Markdown table alias-pipe checks. |
| `duplicates` | Duplicate title checks. |
| `inventory` | Vault/folder inventory summary. |
| `all` | Combined report. |

Example:

```powershell
python cli/note_workflow_cli.py all examples/sample-vault/OBS --vault-root examples/sample-vault
```

## Repository layout

```text
.
├─ .codex-plugin/plugin.json       # Codex plugin manifest
├─ .mcp.json                       # Bundled MCP config template
├─ skills/                         # Skill-only distribution
├─ mcp/                            # Read-only note-vault MCP server
├─ cli/                            # Deterministic local checks
├─ agents/                         # Workflow example, not host permissions
├─ scripts/                        # Setup, install, and verification helpers
├─ examples/                       # Sample vault and host configs
├─ docs/                           # Architecture and install guides
└─ tests/                          # Public regression tests
```

## Quick start options

### Option A: Skill-only

Use this when you want the workflow guidance and do not need Python tooling yet.

For Codex user Skills:

```powershell
git clone https://github.com/jao0130/obsidian-note-agent-kit.git
Copy-Item .\obsidian-note-agent-kit\skills\obsidian-* $HOME\.agents\skills\ -Recurse -Force
```

For Claude Code user Skills:

```powershell
Copy-Item .\obsidian-note-agent-kit\skills\obsidian-* $HOME\.claude\skills\ -Recurse -Force
```

For another Agent Skills-compatible host, copy each desired skill folder from `skills/` into that host's Skill root.

### Option B: Codex plugin

This repo already contains the required plugin manifest at [`.codex-plugin/plugin.json`](./.codex-plugin/plugin.json). The manifest points Codex to the public `skills/` folder and the bundled [`.mcp.json`](./.mcp.json).

Use the plugin path when you want Codex to treat the repo as one installable package. Until the plugin is published to a marketplace, use the local-repo or local-marketplace workflow in [docs/install-codex.md](./docs/install-codex.md).

The Skills still work if you skip Python. To enable MCP tools, complete the runtime setup and set `OBSIDIAN_VAULT_ROOT`.

### Option C: Full local toolkit

Prerequisites:

- Python `3.11+`
- `uv` or another Python environment manager
- an Obsidian vault path you are willing to expose read-only to the local MCP server

PowerShell setup:

```powershell
git clone https://github.com/jao0130/obsidian-note-agent-kit.git
cd obsidian-note-agent-kit
.\scripts\setup_runtime.ps1
$env:OBSIDIAN_VAULT_ROOT = "C:\path\to\your\vault"
python cli\note_workflow_cli.py inventory "$env:OBSIDIAN_VAULT_ROOT" --vault-root "$env:OBSIDIAN_VAULT_ROOT"
```

Install Skills and write the Codex MCP block:

```powershell
.\scripts\install_note_workflow_tools.ps1 `
  -ObsidianRoot "$env:OBSIDIAN_VAULT_ROOT" `
  -UpdateGlobalCodexConfig
```

See [docs/install-codex.md](./docs/install-codex.md) for Codex and [docs/install-third-party-hosts.md](./docs/install-third-party-hosts.md) for Claude Code or other MCP hosts.

## Third-party host model

The portable mental model is:

```text
Host -> its MCP client -> this stdio MCP server -> allowlisted Obsidian vault
```

If a host can:

1. install or read Agent Skills,
2. run a local Python stdio MCP server, and
3. set `OBSIDIAN_VAULT_ROOT`,

then it can use the toolkit. Host-specific configuration examples live in [`examples/`](./examples).

## Safety

- MCP tools are read-only in the first release.
- `note://` resources only accept Markdown notes under `OBSIDIAN_VAULT_ROOT`.
- Path traversal outside the configured vault root is rejected.
- No real vault is copied into this repo; tests run against [`examples/sample-vault`](./examples/sample-vault).
- Skills should ask before destructive note moves, deletes, or renames.

Read [SECURITY.md](./SECURITY.md) before adding write tools or remote transports.

## Development

Set up a dev environment:

```powershell
.\scripts\setup_runtime.ps1 -InstallDev
```

Run tests:

```powershell
.\scripts\verify_public_repo.ps1
```

Manual test examples:

```powershell
python cli\note_workflow_cli.py links examples\sample-vault\OBS --vault-root examples\sample-vault
python cli\note_workflow_cli.py all examples\sample-vault\OBS --vault-root examples\sample-vault --require-image
```

## Documentation

- [Architecture](./docs/architecture.md)
- [Codex installation](./docs/install-codex.md)
- [Claude Code and third-party hosts](./docs/install-third-party-hosts.md)
- [Skill vs MCP vs CLI boundaries](./docs/skill-mcp-cli-boundaries.md)
- [Security](./SECURITY.md)

## License

MIT. See [LICENSE](./LICENSE).
