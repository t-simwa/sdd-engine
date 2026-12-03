# 18. Security and trust model

| Boundary | Trust | Control |
|---|---|---|
| Vendored assets | reviewed upstream, MIT | pinned commit, NOTICE, tests |
| Third-party components | untrusted | manifest review, install-allowed catalogs |
| Hooks | untrusted prompts | surfaced, never auto-run |
| Shell steps | untrusted commands | printed, `--approve`, 300 s timeout |
| Custom steps/functions | arbitrary Python | explicit `--trust` |
| Catalogs | network input | HTTPS, size caps, host-scoped auth |
| Auto-sync | local automation | gate before commit, no push on failure |

Tokens live only in `~/.specify/auth.json` or `~/.config/kilo/sdd-engine/auth.json`. gitleaks runs in
pre-commit and CI. The engine never auto-executes hooks, never runs shell steps without approval, and
never claims a gate passed without evidence or a logged reason.
