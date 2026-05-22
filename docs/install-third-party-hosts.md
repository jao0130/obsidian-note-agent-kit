# Install for Claude Code and Third-Party Hosts

## Core requirements

Your host needs:

1. an Agent Skills folder if you want the workflow layer,
2. local Python execution if you want the CLI or MCP server,
3. stdio MCP configuration if you want agent-callable vault tools,
4. a vault path set through `OBSIDIAN_VAULT_ROOT`.

## Claude Code Skills

```powershell
git clone https://github.com/jao0130/obsidian-note-agent-kit.git
Copy-Item .\obsidian-note-agent-kit\skills\obsidian-* $HOME\.claude\skills\ -Recurse -Force
```

## Python runtime

```powershell
cd obsidian-note-agent-kit
.\scripts\setup_runtime.ps1
```

## Claude Code MCP example

Use [`examples/claude-mcp.json`](../examples/claude-mcp.json) as a portable shape:

```json
{
  "mcpServers": {
    "note-vault": {
      "type": "stdio",
      "command": "python",
      "args": ["C:/path/to/obsidian-note-agent-kit/mcp/note_vault_server.py"],
      "env": {
        "OBSIDIAN_VAULT_ROOT": "C:/path/to/your/vault",
        "PYTHONIOENCODING": "utf-8",
        "NOTE_VAULT_MCP_TRANSPORT": "stdio"
      }
    }
  }
}
```

Adapt the file location to the Claude Code MCP configuration scope you use.

## Generic stdio MCP host

Configure the host to launch:

```text
command: python
args: <repo-root>/mcp/note_vault_server.py
env:
  OBSIDIAN_VAULT_ROOT: <vault-root>
  PYTHONIOENCODING: utf-8
  NOTE_VAULT_MCP_TRANSPORT: stdio
```

Then verify that the host can list:

- tools: `search_notes`, `quality_report`, `branch_quality_report`, `image_coverage_report`, `link_report`, `inventory_notes`
- resource template: `note://{relative_path}`
- prompt: `note_review_prompt`

## Skill-only fallback

If a host cannot run MCP or shell commands, the Skills still provide workflow guardrails. The agent can inspect notes through whatever read/write capabilities that host already offers and must report deterministic checks it could not run.
