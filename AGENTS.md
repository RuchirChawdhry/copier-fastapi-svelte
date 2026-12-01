# Agent instructions — Copier template

Copier generates projects from Git-versioned templates using answers in `copier.yml` and files under `template/`. It is not a package manager. Read https://copier.readthedocs.io/en/stable/generating/ and https://copier.readthedocs.io/en/stable/updating/.

## Generate a project

Use the latest published tag by default; use `--vcs-ref=main` only for an intentional unreleased copy. For agents without an interactive terminal, supply the requested answers explicitly and use `--defaults` for remaining defaults. Do not silently choose unspecified optional features.

```sh
uvx --from copier==9.14.1 copier copy --defaults -d project_name="My Application" -d project_slug=my-application gh:RuchirChawdhry/copier-fastapi-svelte my-application
cd my-application
task doctor
task setup
```

Read the generated `AGENTS.md` before implementing features. Preserve `.copier-answers.yml` and both dependency locks. For an existing generated project use Copier update, not another copy; commit local changes first.

## Work on the template itself

Edit `template/`, not an already generated example. Use `task --list-all` to discover template validation commands. Read the root README and generated agent instructions in `template/AGENTS.md`. The Dev MCP is a generated-project development server; run its tasks inside a rendered project after setup.

Maintain Dev MCP in this template only when the requested work explicitly concerns developer tooling. In generated applications, consume Dev MCP without modifying it; application features belong in application code.

For a Gitea destination at git.local, check `git remote -v` and consult http://git.local/api/swagger (use the actual configured scheme/port) and https://docs.gitea.com/api/; do not assume GitHub API compatibility.
