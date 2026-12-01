# Agent instructions

## Essential development context

- Copier renders a versioned project template; it is not the application runtime. Keep and commit `.copier-answers.yml`. Use `copier copy` for new projects and `copier update` for existing projects; commit local changes first. Docs: https://copier.readthedocs.io/en/stable/generating/ and https://copier.readthedocs.io/en/stable/updating/.
- Go Task is the project command interface: `task doctor`, `task setup` (initial setup), `task --list-all` (discovery), `task dev`, `task check`, `task test`. Docs: https://taskfile.dev/docs/guide.
- Dev MCP is always included, local stdio, and independent of the optional HTTP application MCP. After setup, connect a client from the project root using command `task`, args `["mcp:dev"]`; inspect with `task mcp:dev:inspect`. Start with `project_context()` and `doctor()`; use focused checks and tests. If no MCP client is connected, use Task directly. Read [docs/development-mcp.md](docs/development-mcp.md).
- Dev MCP is template-maintained developer infrastructure, not application code. Do not modify `tools/dev_mcp/`, `tests/test_dev_mcp.py`, `frontend/scripts/dev-inspect.mjs`, or `mcp:dev*` tasks during application work unless explicitly asked to maintain Dev MCP. If a tool fails or is missing, use Task/direct inspection and report the limitation; do not rewrite the tool, weaken its tests, or add application features to it.
- Check `git remote -v` before forge operations. If the target is the local Gitea instance at git.local, use Gitea's API, not GitHub's. Local Swagger: http://git.local/api/swagger (use the remote's actual scheme/port); API base: `/api/v1`. Docs: https://docs.gitea.com/ and https://docs.gitea.com/api/. If unreachable, report it; do not silently create a GitHub remote. Never log or commit credentials.
- After compaction, reread this section and recover the current task from the conversation and working tree; use `git status --short`. The hook restores only stable guidance, not task history.

## Implementation rules

- Use Task exclusively for project installation, building, testing, formatting, code generation, dependency changes and development operations. Add new tasks rather than inventing ad hoc command sequences.
- Python lives in app; Svelte 5 lives in frontend/src. Use runes and the vendored shadcn-svelte components. Add components through task ui:add.
- Use shared theme tokens, not component-specific colors. Keep Script → Markup → Style.
- Prefer maintained libraries and straightforward implementation. No gratuitous abstraction.
- Use typed FastAPI responses, parameterized SQL, shared Database and cached Settings.
- If MCP is enabled, REST and MCP share application services. Keep MCP tools read-only unless intentionally authorized.
- Add focused tests for meaningful changes; strict test-first sequencing is not required.
- Never expose ttyd, API or MCP publicly without appropriate access controls.
- Run checks and verify behavior before reporting completion.

- Reuse NoteForm, NotesTable and PaneForge rather than inventing form, table or resize behavior. Use TanStack Form with Zod for client validation and Pydantic for authoritative server validation.
- Use standalone Svelte 5 + Vite; do not add a second application backend.
- Diagnostics use psutil. Keep optional SSE and Taskiq dependencies/files conditional in Copier.
- Run task screenshots to capture showcase visuals using browser-level fixture responses, not a database.

- After changing Python models or routes, run task api:generate. Use the generated components and paths through openapi-fetch; never duplicate API contracts or edit generated declarations.
- Run task fix and task check before committing. ESLint handles Svelte/TypeScript; Prettier owns formatting. Do not disable lint rules to pass CI.

- Add left-aligned semantic icons to command and context menu items, preserving visible labels and keyboard navigation. Use accessible switches with persistent settings. Keep SJSF conditional in Copier.

- Use TanStack Query for server state; define reusable query options in src/lib/queries.ts, invalidate relevant keys after mutations, and update the same cache from SSE. Keep local state for UI only.

- If RSS is enabled, publish only explicitly curated announcements using task rss:publish (or app.rss.publish inside application code); never automatically expose private application records. Use feedgenerator for XML generation and /feed.rss for discovery.

- Use the vendored shadcn-svelte Vega Sidebar, Dropdown Menu, Item, Kbd, Marker, Select, Separator, Switch and Tooltip components for consistent UI. Preserve accessible names, keyboard navigation, collapsed icon tooltips and mobile navigation.

- Reuse Navigation Menu, Pagination, Popover, Range Calendar and Scroll Area. Keep paging connected to TanStack Table; use real UTC creation dates for note filtering, preserving unknown dates in migrated records.

- Use typed operation-specific ApiError messages; do not expose server exception details to users. SSE sends revisions only; invalidate the notes query on reconnect and change. If ntfy is enabled, send only deliberate messages to the configured topic; never publish private records automatically.

- Keep App.svelte as composition only. Pages belong in frontend/src/pages; shell navigation, header and command palette in lib/shell; settings sections in lib/settings; domain UI and query coordination in lib/features. Add page metadata in lib/shell/navigation.ts and reuse PageNavigation and CommandPalette. Preserve conditional Copier features when moving files.

- Use locked installs; do not regenerate lockfiles to fix unrelated failures. Run task deps:check, and use task deps:lock only for deliberate dependency changes. Commit both uv.lock and frontend/pnpm-lock.yaml.

- Use exact Playwright role/name, text and placeholder selectors; scope repeated elements to their owning component instead of using first()/nth() to conceal ambiguity. Regex selectors are reserved for genuinely dynamic text. Keep screenshots independently runnable with one named test per image and browser-level showcase fixtures. Use task screenshots -- --grep <scenario> for targeted captures.

- Never mount development tools in FastAPI. Use the agent’s native browser tools for interactive UI inspection; retain Playwright for tests and repository showcases.

- Target the current supported dependency versions and protocols in new template code. Do not add historical compatibility shims, migration paths or redundant legacy test cases without an explicit requirement.

- Keep application page registry component paths up to date so Dev MCP can discover them. Use focused verification and do not change lockfiles as a side effect of unrelated fixes.
