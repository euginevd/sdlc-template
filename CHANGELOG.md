# Changelog

Changes to the template itself, newest first. Each project made from it keeps its own history. Every change is a merged [pull request](https://github.com/euginevd/sdlc-template/pulls?q=is%3Apr+is%3Amerged); this lists the ones that change what you get.

## Unreleased

- README: a "See it work" block with real `new-project.py` and `check.sh` output, a Start here table by role, one Quick start table for both routes, a Status table and badges with counts that `scripts/readme-counts.py` generates and a test keeps current.
- A code of conduct and this changelog. Neither is copied into new projects.

## 1.0 (2026-11-24)

- One `new-project` start that asks everything once and writes only the files the answers need, a slim prototype that builds its backlog on its own, and an upgrade path to production (#216).
- The factory, the agent's own GitHub identity, agent evals and monitoring, each off until turned on (#214).
- Signed image attestations and passive DAST on `dev` (#212).
- Hooks that enforce AGENTS.md, plus workflow and incident improvements (#210).
- Six SDLC stages, GitHub issues as the work queue, `intent.md`, docs by module and procedures as skills (#209).
- TFLint, and checks for numbered references and AI attribution (#176).

## Before 1.0 (2026-11-08 to 2026-11-16)

- Prototype and production profiles (#150), Playwright browser tests (#173), lessons and rules from travel-claims and trading-desk (#158, #167, #170), CI that runs only what a PR changes with full scans on `main` (#136), a cost comment on PRs (#142) and a hardened `protect-main.sh` (#123).
