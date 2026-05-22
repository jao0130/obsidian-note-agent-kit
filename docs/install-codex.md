# Install for Codex

## Choose an install path

| Path | Use it when |
|---|---|
| Skill-only | You want workflow guidance immediately. |
| Plugin | You want Codex metadata, bundled Skills, and an MCP config template in one package. |
| Manual Skills + MCP | You want explicit control over Python runtime and vault path. |

## Skill-only install

Codex user Skills live under `$HOME/.agents/skills`.

```powershell
git clone https://github.com/jao0130/obsidian-note-agent-kit.git
Copy-Item .\obsidian-note-agent-kit\skills\obsidian-* $HOME\.agents\skills\ -Recurse -Force
```

Restart or refresh the Codex session before expecting a newly installed Skill to appear.

## Codex plugin files

The repo root already contains:

- `.codex-plugin/plugin.json`
- `.mcp.json`
- `skills/`

The plugin manifest points to `./skills/` and `./.mcp.json`.

For a local marketplace experiment, create a marketplace that points at this repo path using the marketplace shape Codex expects:

```json
{
  "name": "local-productivity",
  "interface": {
    "displayName": "Local Productivity"
  },
  "plugins": [
    {
      "name": "obsidian-note-agent-kit",
      "source": {
        "source": "local",
        "path": "C:/path/to/obsidian-note-agent-kit"
      },
      "policy": {
        "installation": "AVAILABLE",
        "authentication": "ON_INSTALL"
      },
      "category": "Productivity"
    }
  ]
}
```

If your Codex build installs local plugins through another UI or marketplace workflow, use this repo as the plugin root.

## Manual MCP setup

### 1. Prepare Python

```powershell
cd obsidian-note-agent-kit
.\scripts\setup_runtime.ps1
```

### 2. Set your vault root

```powershell
$env:OBSIDIAN_VAULT_ROOT = "C:\path\to\your\vault"
```

### 3. Install Skills and update Codex config

```powershell
.\scripts\install_note_workflow_tools.ps1 `
  -ObsidianRoot "$env:OBSIDIAN_VAULT_ROOT" `
  -UpdateGlobalCodexConfig
```

The installer copies `obsidian-*` Skills into `$HOME/.agents/skills` and writes a managed `note-vault` MCP block into `$HOME/.codex/config.toml`.

## What to verify

```powershell
codex mcp list
python cli\note_workflow_cli.py inventory "$env:OBSIDIAN_VAULT_ROOT" --vault-root "$env:OBSIDIAN_VAULT_ROOT"
```

You should see `note-vault` in Codex MCP output and a JSON inventory report from the CLI.
