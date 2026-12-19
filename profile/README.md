<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/banner-light.png">
  <img alt="Dark Operating System: prose spec in, tested reviewable branch out" src="assets/banner-dark.png" width="100%">
</picture>

<p align="center">
  <a href="https://github.com/darkoperatingsystem/darkos"><b>darkos</b></a> ·
  <a href="https://darkoperatingsystem.github.io/darkos/">Site</a> ·
  <a href="https://github.com/darkoperatingsystem/darkos/tree/main/docs/manual">User manual</a> ·
  <a href="https://github.com/darkoperatingsystem/darkos/blob/main/ROADMAP.md">Roadmap</a> ·
  <a href="https://github.com/darkoperatingsystem/darkos/blob/main/SECURITY.md">Security</a>
</p>

### A software factory you can audit

**DarkOS** is a command-line software factory. You describe a program in prose. DarkOS drafts and seals a structured intent, writes the acceptance tests first, and has a coding agent build the program in isolated git worktrees until those tests pass. Every run has token, time and call budgets, runs agents in an offline sandbox by default, and ends on a `factory/*` branch that **only a human merges**.

The name is the goal: "dark" as in a lights-out factory. Autonomy is earned per domain, on evidence. Until a domain is promoted, a person keeps the charter, the thresholds, the halt switch and the merge button.

```bash
git clone https://github.com/darkoperatingsystem/darkos.git && cd darkos && uv sync
uv run darkos doctor
uv run darkos make "A CLI that counts words in a text file and prints the top ten" \
    --mock --plan-only --into ./demo-wordcount
```

### What's inside

| | | | |
|:-:|:--|:-:|:--|
| <img src="assets/icon-core.svg" width="40" alt=""> | **Spec to ship.** Spec gate, sealed intent anchor, SHA-256 test lock, worktree swarm and merger. | <img src="assets/icon-plan.svg" width="40" alt=""> | **Plans that adapt.** Dependency-aware task graphs with amendment, splitting and critical-path checks. |
| <img src="assets/icon-steer.svg" width="40" alt=""> | **Live steering.** `darkos steer --req` adds REQ-traced constraints between waves; `darkos watch --plan` shows the graph. | <img src="assets/icon-budget.svg" width="40" alt=""> | **Run budgets.** One deadline and one token and call ceiling per run; overruns stop cleanly with a partial report. |
| <img src="assets/icon-sandbox.svg" width="40" alt=""> | **Sandboxed agents.** Coding agents run in a container on your own subscription login; isolation fails closed. | <img src="assets/icon-verify.svg" width="40" alt=""> | **Gates agents can't weaken.** An immutable gate set and signed CI receipts before anything merges. |
| <img src="assets/icon-ship.svg" width="40" alt=""> | **Human-merged branches.** Every run ends on a `factory/*` branch; `darkos approve` is the merge step. | <img src="assets/icon-supply.svg" width="40" alt=""> | **Supply chain.** A release packager with an SBOM, a license inventory and signing. |
| <img src="assets/icon-darklang.svg" width="40" alt=""> | **DarkLang.** Logical invariants checked alongside the tests. | <img src="assets/icon-mesh.svg" width="40" alt=""> | **Fleet and mesh.** Workspace, fleet and signed message-bus tooling for many repositories. |

### Principles

- **Evidence over intent.** Each capability is graded by evidence: built and tested, or exercised on real work with a record.
- **Fail closed.** No sandbox means no run. Agents never fall back to running on the host.
- **Humans govern.** Budgets, gates and the merge button belong to people.

### Get involved

Read [CONTRIBUTING](https://github.com/darkoperatingsystem/darkos/blob/main/CONTRIBUTING.md) and the [code of conduct](https://github.com/darkoperatingsystem/darkos/blob/main/CODE_OF_CONDUCT.md). Report vulnerabilities privately through [GitHub security advisories](https://github.com/darkoperatingsystem/darkos/security/advisories/new) or <bil@bilism.org>. DarkOS is licensed under Apache-2.0.
