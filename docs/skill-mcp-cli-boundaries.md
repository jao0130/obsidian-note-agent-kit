# Skill, MCP, and CLI Boundaries

## Short version

```text
Skill = workflow guidance
CLI = deterministic local command
MCP server = protocol-facing capability provider
Host = permissions and tool router
```

## How a run flows

```mermaid
flowchart LR
  User["Prompt"] --> Agent["Host agent"]
  Agent --> Skill["Skill"]
  Skill --> Agent
  Agent --> Builtin["Host tools"]
  Agent --> Shell["Shell -> CLI"]
  Agent --> MCPClient["MCP client"]
  MCPClient --> MCPServer["note-vault server"]
  Builtin --> Agent
  Shell --> Agent
  MCPServer --> Agent
```

## Common misconceptions

### "The Skill contains the MCP tools"

No. A Skill can mention a preferred tool or dependency, but the host still decides what is available and allowed.

### "The MCP server is the agent"

No. This repo's MCP server provides vault capabilities. It does not decide the task plan or own note-edit permissions.

### "CLI and MCP must be separate repos"

Not when they serve the same domain and share checks. They should be separate directories with clear boundaries. A single kit can distribute both.

## Design rule for new features

- Put a quality rule in a Skill when it requires judgment.
- Put a check in the CLI when it can be deterministic.
- Expose it through MCP when agent hosts need structured access to it.
- Keep destructive operations out of MCP until safety and review gates are explicit.
