# Obsidian Note Agent Kit Open Source Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Publish `obsidian-note-agent-kit` as a public Codex plugin repo with skill-only downloads and optional MCP/CLI runtime support.

**Architecture:** Keep one repository source of truth. Host-neutral Agent Skills live in `skills/`, Codex plugin metadata points to those skills and `.mcp.json`, deterministic checks live in `cli/`, and a read-only FastMCP server wraps vault search/read/report operations in `mcp/`.

**Tech Stack:** Markdown Agent Skills, Codex plugin manifest JSON, Python 3.11+, FastMCP, pytest, PowerShell setup helpers, GitHub CLI.

---

## File Structure

- Create `.codex-plugin/plugin.json` and `.mcp.json` for Codex plugin discovery.
- Copy and sanitize `skills/`, `cli/`, `mcp/`, `agents/`, `scripts/`, and `requirements.txt` from the local kit.
- Create `pyproject.toml`, `.gitignore`, `LICENSE`, `SECURITY.md`, `README.md`, and supporting docs.
- Create `examples/sample-vault/` and host config examples that contain no user paths.
- Create `tests/` for CLI behavior, MCP allowlisting/report helpers, and plugin manifest validity.

### Task 1: Scaffold Public Repository Metadata

**Files:**
- Create: `.codex-plugin/plugin.json`
- Create: `.mcp.json`
- Create: `pyproject.toml`
- Create: `.gitignore`
- Create: `LICENSE`

- [ ] **Step 1: Add the plugin manifest**

Write a plugin manifest with `name`, `version`, public description, repository URLs, `skills: "./skills/"`, and `mcpServers: "./.mcp.json"`.

- [ ] **Step 2: Add portable MCP config**

Use `python` and `./mcp/note_vault_server.py` with `OBSIDIAN_VAULT_ROOT` supplied by the host/user.

- [ ] **Step 3: Add Python package/test metadata**

Set `requires-python = ">=3.11"` and pytest paths for the local CLI/MCP tests.

- [ ] **Step 4: Ignore runtime/private files**

Ignore virtualenvs, caches, env files, Obsidian workspace state, build artifacts, and local backups.

### Task 2: Import and Sanitize Runtime Components

**Files:**
- Create: `skills/**`
- Create: `cli/note_workflow_cli.py`
- Create: `mcp/note_vault_server.py`
- Create: `agents/note-curator-agent.yaml`
- Create: `scripts/install_note_workflow_tools.ps1`
- Create: `requirements.txt`

- [ ] **Step 1: Copy source components from the local kit**

Copy only text/source files; do not copy virtualenvs, `__pycache__`, or installed host copies.

- [ ] **Step 2: Remove personal paths from skills and agent YAML**

Replace absolute commands with optional CLI/MCP guidance and environment-variable examples.

- [ ] **Step 3: Make installer target public host paths**

Keep Codex user skill installation at `$HOME/.agents/skills`, Claude Code at `$HOME/.claude/skills`, and parameterize the vault root.

- [ ] **Step 4: Keep MCP server read-only**

Retain safe Markdown path validation and no write tools.

### Task 3: Add Safe Examples and Tests

**Files:**
- Create: `examples/sample-vault/**`
- Create: `examples/codex-config.toml`
- Create: `examples/claude-mcp.json`
- Create: `tests/test_cli.py`
- Create: `tests/test_mcp_server.py`
- Create: `tests/test_plugin_manifest.py`

- [ ] **Step 1: Create a tiny sample vault**

Add index, valid knowledge note, note with a broken link, and note with a table wikilink pipe issue.

- [ ] **Step 2: Write CLI tests**

Assert quality/link/image/inventory reports against the sample vault.

- [ ] **Step 3: Write MCP helper tests**

Import the server against `OBSIDIAN_VAULT_ROOT=examples/sample-vault`, verify path allowlisting, search/report behavior, and Markdown-only reads.

- [ ] **Step 4: Validate plugin JSON**

Assert public manifest paths exist and private user paths do not appear in distributable text files.

### Task 4: Write Project-Scale Documentation

**Files:**
- Create: `README.md`
- Create: `SECURITY.md`
- Create: `docs/architecture.md`
- Create: `docs/install-codex.md`
- Create: `docs/install-third-party-hosts.md`
- Create: `docs/skill-mcp-cli-boundaries.md`

- [ ] **Step 1: Write README landing page**

Include feature matrix, skill catalog, MCP catalog, CLI catalog, repo layout, quick starts, install routes, safety, development commands, and third-party host pointers.

- [ ] **Step 2: Write install docs**

Document Codex plugin/skill/manual MCP flows and Claude/other MCP host flows with portable examples.

- [ ] **Step 3: Write architecture and boundary docs**

Explain Host versus Agent versus Skill versus MCP Server versus CLI in diagrams and prose.

- [ ] **Step 4: Write security guidance**

Document read-only default, vault allowlist, secret handling, path traversal expectations, and issue reporting.

### Task 5: Verify and Publish

**Files:**
- Verify: entire repository

- [ ] **Step 1: Create a virtual environment and install dev dependencies**

Run `uv venv .venv --python <python>` then `uv pip install -e ".[dev]" --python .venv/Scripts/python.exe`.

- [ ] **Step 2: Run automated tests**

Run `.venv/Scripts/python.exe -m pytest`.

- [ ] **Step 3: Run public-path scan**

Search for private home paths, private runtime paths, and private vault paths; fix any distribution leaks.

- [ ] **Step 4: Initialize git and create public GitHub repo**

Commit the verified repository and create/push `jao0130/obsidian-note-agent-kit` as public through GitHub CLI.

- [ ] **Step 5: Report publish state**

Return repo URL, changed components, test commands, and known follow-ups such as marketplace submission.
