# Architecture

## Layers

`Obsidian Note Agent Kit` is deliberately split into workflow, capability, and host layers.

```mermaid
flowchart TB
  subgraph Source["Repository source"]
    Skills["skills/<skill>/SKILL.md"]
    CLI["cli/note_workflow_cli.py"]
    MCP["mcp/note_vault_server.py"]
    Config[".codex-plugin/plugin.json + .mcp.json"]
  end
  subgraph Host["Host runtime"]
    Codex["Codex or another host"]
    ToolSet["Host-visible tools and permissions"]
    Client["MCP client"]
  end
  Vault["Obsidian vault<br/>OBSIDIAN_VAULT_ROOT"]
  Skills --> Codex
  Config --> Codex
  Codex --> ToolSet
  ToolSet --> CLI
  ToolSet --> Client
  Client --> MCP
  CLI --> Vault
  MCP --> Vault
```

## Responsibilities

| Layer | Owns |
|---|---|
| Skill | Workflow decisions, guardrails, quality bar, optional validation suggestions. |
| Host | Agent loop, sandbox, approval policy, tool visibility, MCP registration. |
| CLI | Deterministic Markdown and Obsidian syntax reports. |
| MCP server | Protocol-facing tools/resources/prompts over an allowlisted vault root. |
| Vault | User content and Obsidian link graph. |

## Why both CLI and MCP?

The CLI is easy to run from a terminal, CI job, shell tool, or human review loop. The MCP server exposes compatible reports to agent hosts that prefer structured protocol calls.

The MCP server imports the CLI helpers instead of duplicating the note checks. That keeps deterministic behavior in one place.

## Why read-only MCP first?

The first safe integration problem is retrieval and validation. Write tools require stronger review gates, backups, conflict behavior, and host-specific approval semantics. Skills can still guide direct Markdown edits inside a host that already owns those permissions.
