# Dev MCP maintenance boundary

This directory is template-maintained developer infrastructure, not application code.

- Use the tools through the MCP client or Task. Do not modify this directory during application work unless the user explicitly requests Dev MCP maintenance.
- Do not add application features, change tool schemas to fit one application, or weaken verification to make application checks pass.
- Report failures or missing capabilities; fall back to Task or direct inspection. Fix application defects in the application.
- Make reusable improvements in the upstream Copier template when explicitly requested. See ../../docs/development-mcp.md.
