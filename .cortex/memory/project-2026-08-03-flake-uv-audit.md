# Flake/uv bootstrap + opencode 1.18 audit (2026-08-03)

## Decisions

- flake.nix: dev-toolchain devShell (python3 3.13, uv, ruff, mypy, pyright, nodejs_22), nixpkgs pinned to nixos-26.05 rev `6d65bfc1bcef2ef39a239d38e577e92a89fb0f07`, systems x86_64-linux + aarch64-darwin. User choice: "Dev toolchain".
- uv stays canonical: `[tool.rye]` in pyproject.toml left untouched; venv via `uv sync --frozen`; interpreter is Python 3.13 (`.python-version`). User choice: "Keep as-is, uv sync".
- list_models is not part of the SDK surface (user decision, 2026-08-03): the experiment behind it is out of scope; model listing is covered by `client.v2.model.list`.

## Gotchas

- uv.lock is stale by current uv standards (marker-field migration): any bare `uv run`/`uv sync` rewrites it. Keep `--frozen` discipline until a lock migration is explicitly decided.
- nix refuses to evaluate a flake with untracked files in a git worktree: run `git add -N` (intent-to-add, unstaged) on flake.nix/flake.lock before `nix flake check`.
- mypy from the nix devShell crashes against the project venv; use `.venv/bin/mypy`.
- api.md carried CRLF line endings while gen_api_expanded.py writes LF (regen produced full-file diffs); normalized to LF, keep it LF.
- .direnv/ is gitignored; local direnv state never lands in the repo.

## 1.18 audit digest (full evidence: `.cortex/reports/2026-08-03-opencode-1.18-audit-report.md`)

- `spec/openapi-opencode.json` == anomalyco/opencode `packages/sdk/openapi.json` @ v1.18.11 (sha256 `5bbd6493...` after stripping x-codeSamples).
- 1.18 API deltas: `Config.subagent_depth` (int, minimum 0) - landed in types/config.py, config_update_params.py, and global.config.update; `interleaved` widening already tolerated by `Union[Literal[True], object]`.
- 89 of 188 spec operations unimplemented at audit time: global 6, experimental 16, tool 2, worktree 4, v2 61. v2 is upstream's investing surface (9 -> 24 -> 61 ops across 1.15 -> 1.17, stable in 1.18).
- No breaking changes for the implemented surface in 1.18.
- Upstream `openapi-translation-cleanup` may de-advertise `directory`/`workspace` query params the fork's AddressingParams work relies on - watch and test against a real 1.18 server if it lands.
