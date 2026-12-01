# Development MCP

Always included, local stdio, FastMCP 4.2.6, separate from the optional application MCP at /mcp/. It is a development dependency and is excluded from the application wheel. Use `uv sync --locked --no-dev` for production.

Dev MCP is a local agent interface, not a service that must be started alongside the application. Its verification tools call allowlisted Go Task commands; inspection tools read project metadata and local development state directly.

After `task setup`, run `task mcp:dev:inspect` to discover tool schemas and `task mcp:dev:check` for focused tests. Configure the MCP client to launch `task mcp:dev` from the generated project root (stdio; no port). The task invokes `uv run --locked python -m tools.dev_mcp`.

Example client entry (place it in the client's MCP configuration):

```json
{
  "mcpServers": {
    "dev": { "command": "task", "args": ["mcp:dev"] }
  }
}
```

The client starts the process; do not start a separate server in a terminal. First call `project_context()` and `doctor()`. If registration is unavailable, use `task doctor`, `task --list-all`, and focused Task commands directly. No application MCP option is required.

## Ownership boundary

Dev MCP is template-maintained developer infrastructure, not application code. Consume it through the MCP client or its Task commands. Its presence in a generated repository is for local operation, not an invitation to edit it.

During application work, do not modify `tools/dev_mcp/`, `tests/test_dev_mcp.py`, `frontend/scripts/dev-inspect.mjs`, or the `mcp:dev*` tasks unless the user explicitly requests Dev MCP maintenance. Do not add application features to Dev MCP, weaken its verification, or modify it to make a failing application check pass. Fix the application or its own tests instead. If a development tool is broken or incomplete, report the limitation and use Task or direct inspection as appropriate.

Application features belong in `app/` and `frontend/src/`. The optional application MCP in `app/mcp.py` is a separate application feature and may be changed when the requested application work requires it. Reusable Dev MCP improvements should be made in the Copier template repository and propagated through a deliberate template update.

## Context recovery

Generated projects include `.codex/hooks.json` and `.claude/settings.json`, using SessionStart with the compact matcher. Review and trust the hooks in your client; Codex uses the Git root and Claude Code uses CLAUDE_PROJECT_DIR. The hook reads only the Essential development context section of AGENTS.md, runs offline with an installed Python via uv, and emits JSON context. It does not install dependencies, query Gitea, start MCP, or read session history. For unsupported agents, reread that section manually. The hook is intended for generated Git repositories. See [Codex hooks](https://developers.openai.com/codex/hooks) and [Claude Code hooks](https://code.claude.com/docs/en/hooks).

## Tools

| Category | Tools |
| --- | --- |
| Project | project_context, list_pages, list_components, git_status |
| Environment | doctor, service_status, dependency_status |
| API | list_endpoints, inspect_endpoint, check_api_contract |
| Database | database_status, database_schema |
| Verification | run_checks, run_tests, test_results |

Browser inspection is intentionally not provided: use the agent's browser integration. Playwright remains the project test and showcase screenshot runner.

Project context discovers manifest versions, actual Task inventory and existing paths. Page metadata reads the navigation registry; component metadata uses the Svelte and TypeScript parsers. API inspection obtains a fresh OpenAPI snapshot, with source locations and candidate frontend/test references. Database tools use read-only workspace-local SQLite access; counts and integrity checks are opt-in. Verification uses allowlisted project tasks and JUnit reports, not arbitrary shell commands. Outputs can contain development paths and test text; do not run against production data.

## Examples

- `list_components(search="dropdown", category="ui")` — prop declarations and static import candidates.
- `check_api_contract()` — compares fresh generated TypeScript signatures without replacing existing files.
- `database_status(count_rows=true, integrity="quick")` — optional scans; `database_schema(table="notes")` includes indexes, foreign keys and DDL.
- `run_checks(scope="ruff")`, `run_checks(scope="svelte")`, `run_checks(scope="contract")` — focused checks.
- `run_tests(scope="backend", files=["tests/test_dev_mcp.py"], match="contract")` or `run_tests(scope="browser", match="settings")`; `failed_only=true` uses native last-failure selection. Browser tests require built assets and available ports.
- `test_results()` reports latest JUnit artifacts, failure details, durations and source-mtime freshness (not a commit-level guarantee).

Service configuration discovers the template's literal Vite/Caddy settings and Pydantic database/Redis settings when installed; computed custom Vite/Caddy configuration and OS-restricted process ownership may require manual inspection. Dependency status compares direct manifest/lock/install data and delegates full lock validation to uv and pnpm. Static reference matches are candidates, not a complete call graph. No new Copier options.

The server exposes exactly 15 project-specific tools. Reported process ownership depends on OS permissions. Component import references are static candidates; namespace imports identify a component family, not proof that every primitive is rendered. Report freshness is based on source modification times.
