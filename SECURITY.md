# Security Policy

## Default safety model

The first public release is local-first and read-only at the MCP boundary.

- The MCP server reads from `OBSIDIAN_VAULT_ROOT`.
- Resource reads reject paths outside the configured vault root.
- Resource reads only allow Markdown notes.
- MCP tools expose reports and search; they do not mutate vault content.
- Real user vaults are not part of the test fixtures.

## Treat vault content as sensitive

An Obsidian vault may contain private interview notes, credentials copied by mistake, personal journals, or company documents.

- Point `OBSIDIAN_VAULT_ROOT` at the smallest vault or test copy that matches your task.
- Do not publish vault dumps, `.obsidian` workspace state, `.env` files, or MCP host configs containing private paths and secrets.
- Review host approval and sandbox policies before giving an agent write access to a vault.

## Before adding write tools

Write-capable MCP tools need explicit design for:

- user approval gates
- backups or source control
- conflict handling
- note moves and rename link repair
- audit logs
- destructive-operation tests

Until those exist, prefer host-owned Markdown edits plus deterministic CLI validation.

## Reporting vulnerabilities

Open a private report if your GitHub workflow supports it. Otherwise, open an issue that does not include private vault content and describe the reproduction against a minimal sample vault.
