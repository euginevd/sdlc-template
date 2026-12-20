<div align="center">

# sdlc-template

**Start every project with a coding agent and a pipeline that's already safe.**<br>
Pick a prototype the agent builds and ships on its own, or a production system with a person at every gate.

[![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)](.python-version)
[![Terraform](https://img.shields.io/badge/Terraform-1.17-844FBA?logo=terraform&logoColor=white)](infra/aws/api/versions.tf)
[![Tests](https://img.shields.io/badge/tests-108%20pytest-2EA44F)](#status)
[![Agent evals](https://img.shields.io/badge/agent%20evals-6%20cases-0B6B74)](.claude/evals/cases.json)
[![Licence](https://img.shields.io/badge/licence-MIT-0B6B74)](LICENSE)

[Why](#why) · [See it work](#see-it-work) · [Start here](#start-here) · [Quick start](#quick-start) · [Two profiles](#two-profiles) · [What always runs](#what-always-runs) · [Status](#status) · [Guides](#guides)

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="guides/assets/flow-dark.png">
  <img src="guides/assets/flow.png" width="900" alt="Six stages, start to release, on two tracks. Prototype: you answer once at the start, then nothing waits for you; a reviewer agent passes each plan against your intent, the agent tests main paths at 50% coverage, merges on green checks and takes the next issue, and the pipeline applies to dev on merge; there is no prod. Production: you answer, then approve the spec, threat model and costs, then each plan; the agent tests abuse cases at 80% coverage with a review per phase; a second reviewer approves the PR, the dev apply and the prod release. Always on in both: Gitleaks and Trivy before every push, Semgrep, Checkov, CodeQL, workflow lint and tests on every PR, a full rescan and SBOM on main and weekly, pipeline-only deploys over OIDC with no stored keys, and actual cost checked the day after a deploy.">
</picture>

</div>

## Why

Coding agents write code fast. What they don't bring is the rest: a spec to build against, a place to stop and ask, security scans, a safe way into AWS, and a record of what was decided. This template is that rest. Every agent reads the same numbered rules in [AGENTS.md](AGENTS.md), keeps the docs current as it works, and leaves AWS to a pipeline that scans, plans and applies for it.

It's for one developer or a small team, on Windows with VS Code, deploying to AWS with Terraform. It works with any agent that reads `AGENTS.md`.

You'll need: a GitHub account with the `gh` CLI, Git Bash or similar, and an AWS account once you're ready to deploy. A private repo needs a paid GitHub plan (Pro or Team) for the `main` ruleset and deploy environments. `setup.sh` installs the rest (Gitleaks, Trivy, lefthook, uv and Terraform).

## See it work

The `new-project` skill asks its questions, then writes only the files your answers need with [`scripts/new-project.py`](scripts/new-project.py). The same script run three ways, and the checks in the prototype it made, straight after the skill's `uv lock` tidy step:

```text
$ python scripts/new-project.py ../my-project --name my-project --profile prototype --visibility public
Made ../my-project: prototype, public, 54 files, with the core only.

$ python scripts/new-project.py ../my-project --name my-project --profile prototype --visibility public --aws
Made ../my-project: prototype, public, 70 files, with AWS.

$ python scripts/new-project.py ../my-project --name my-project --profile production --visibility private --aws --ui
Made ../my-project: production, private, 86 files, with AWS, screens.

$ cd ../my-project && bash scripts/check.sh python
Required test coverage of 50.0% reached. Total coverage: 100.00%
Checked: python
Passed: uv sync ruff format ruff pyright pytest
All checks passed.
```

The prototype gets the 50% coverage floor and production 80%, the same rules file numbered the same way, and nothing it didn't ask for. From there the agent takes the oldest issue, and every PR gets the scans in [What always runs](#what-always-runs).

## Start here

| You are | Read first |
| --- | --- |
| Short on time | [See it work](#see-it-work), then the [flow image](guides/assets/flow.png) and [Two profiles](#two-profiles) |
| Starting a side project or MVP | [Quick start](#quick-start), then [guide 01](guides/01-using-the-template.md) section 4 for the prototype's long run |
| Bringing it into a team at work | [Two profiles](#two-profiles), [AGENTS.md](AGENTS.md) rules 4 to 6 and [guide 01](guides/01-using-the-template.md) section 5 |
| Reviewing its security | [What always runs](#what-always-runs), [guide 03](guides/03-security-trade-offs.md) for the accepted risks and [guide 04](guides/04-the-guardrails.md) for each control |
| Weighing up coding agents | [guide 06](guides/06-secure-agentic-sdlc.md) for the stages and gates, and [guide 07](guides/07-template-decisions.md) for what audits found |

Every file and why it's there: [guide 02](guides/02-the-files.md).

## Quick start

| Route | What you do | What you get |
| --- | --- | --- |
| Agent-led (recommended) | Open Claude Code in a clone of this repo on your own machine and say *"New project"* | It asks everything once, writes only the files you need, creates and protects the repo and files the backlog as issues. A prototype then builds the backlog on its own, for hours ([guide 01](guides/01-using-the-template.md) sections 2 and 4) |
| By hand | The commands below | Every file, kept or not. You then delete what you don't use and fill in the docs yourself ([guide 01](guides/01-using-the-template.md) section 2) |

```bash
gh repo create my-project --template euginevd/sdlc-template --public --clone  # --private for a work project
cd my-project
bash scripts/setup.sh         # tools and the Git hooks
bash scripts/protect-main.sh  # security features, the main ruleset, main-only deploys
```

Either way the agent then asks whether this is a prototype or production, if the spec doesn't say. A prototype keeps building and ships each PR to `dev` once its checks pass. In production it waits for your approval at each gate, and *"Commit and push"* starts the PR.

## Two profiles

You pick one at kickoff. The agent works on its own between gates and stops at the ones its profile has ([AGENTS.md](AGENTS.md) rule 5).

| | Prototype: speed first | Production: gates at key stages |
|---|---|---|
| For | No real users, customer data or payments | Anything that has them |
| You approve | Only the start's questions; checks and a fresh reviewer pass each gate | The start, and every plan |
| A second reviewer approves | Nothing | Every PR and every apply, `dev` and `prod`, enforced by GitHub |
| Environments | `dev` only | `dev`, then `prod` |
| Tests | Main paths and anything sensitive, 50% coverage | Abuse cases too, 80% coverage |
| When unsure | The agent decides, records it and says so | The agent asks |
| Commits, PRs, merges | The agent, unasked, issue after issue for hours | Only when you ask |
| Files | The slim core, about 55 | Everything its parts need |

A prototype still stops before spending past the spec's monthly limit, weakening its own floor (no direct AWS changes, secrets in output, skipped hooks or AI attribution), or taking real users, customer data or payments. Moving a prototype up: [guide 01](guides/01-using-the-template.md) section 7.

## What's inside

| | |
|---|---|
| [AGENTS.md](AGENTS.md) | The numbered rules every coding agent reads: gates per profile, the workflow, what to ask first and what never to do |
| [docs/](docs/) | What the agent reads and keeps current: spec, features, decisions, lessons by area, threat model, costs, design system and go-live checklist. Each starts with a *(to fill in)* line for what your project decides |
| [apps/api/](apps/api/), [infra/aws/api/](infra/aws/api/) | The starter: a Lambda with a `/health` route and its Terraform, proving the pipeline end to end. Keep it, build on it or replace it |
| [.github/workflows/](.github/workflows/) | `ci` for changed apps, `security` and `codeql` scans, `rules` checks, `images` for signed images, `aws` to plan, cost, apply and scan `dev`, `factory` to build labelled issues |
| [infra/aws/bootstrap/](infra/aws/bootstrap/) | One stack per AWS account, deployed by you: the GitHub sign-in, a read-only plan role, a bounded deploy role, a read-only troubleshoot role, the state bucket, budget alert and optional GuardDuty |
| [scripts/](scripts/) | `setup.sh` installs and checks a machine, `protect-main.sh` locks down the repo, `pr-findings.sh` lists what a PR still has to fix, and the agent's hooks |

## What always runs

The same in both profiles:

1. **While the agent works:** Claude Code's hooks keep it out of `.env` in production and run the quick checks as each turn ends.
2. **Before every push:** Gitleaks and Trivy scan the pushed commits, so a secret added and then removed is still caught.
3. **On every PR:** secrets (Gitleaks), vulnerable packages and misconfiguration (Trivy, Checkov), static analysis (Semgrep, and CodeQL on public repos), `terraform validate`, tflint and a required Terraform plan, lint for workflows and scripts (actionlint, zizmor, shellcheck), rule checks (kickoff finished, references, agent hooks, no AI attribution), and lint, types and tests for the apps it changes. One comment lists the findings for the agent to fix.
4. **On `main` and weekly:** the full scans again, so a newly published vulnerability still fails a run, and an SBOM.
5. **Deploys:** only the pipeline touches AWS, signing in through GitHub OIDC with no stored keys. It plans with a read-only role and applies a saved plan, `dev` on merge and `prod` by hand. ZAP then scans `dev`, passively.
6. **Supply chain:** actions pinned by commit, images by digest, packages at least a week old, and each pushed image signed with its provenance and SBOM.

What it doesn't cover is written down too: [guides/03-security-trade-offs.md](guides/03-security-trade-offs.md) lists each risk accepted for speed, with its fix.

## Status

| State | What |
| --- | --- |
| Tested on every change | 108 pytest tests over the scripts, hooks, project builder and starter API, run by `check.sh` and in CI on each PR that touches them, plus the rule checks on every PR |
| Agent evals | 6 cases that ask Claude Code, in plan mode, what it would do and check the answer still follows [AGENTS.md](AGENTS.md). The `agent-evals` workflow runs them when an agent rule changes, once the `ANTHROPIC_API_KEY` secret is set |
| Proven in projects | Rules and lessons came back from projects built with it, such as travel-claims and trading-desk ([changelog](CHANGELOG.md)), and the AWS ones are in [docs/aws/lessons.md](docs/aws/lessons.md). Each project's deploys live in that project, not here |
| Not proven here | This repo deploys nothing itself, and long unattended prototype runs leave their record in each project's PRs, not here. The risks it accepts for speed are in [guide 03](guides/03-security-trade-offs.md) |
| Open work | The [issues labelled `template`](https://github.com/euginevd/sdlc-template/issues?q=is%3Aissue+is%3Aopen+label%3Atemplate) |

The counts are generated: run `uv run python scripts/readme-counts.py --write` when tests or evals change, and a test fails while they're out of date.

## Guides

1. [Using the template](guides/01-using-the-template.md): what you say and the agent does, from empty repo to deployed app.
2. [The files](guides/02-the-files.md): what every file is and why it's there.
3. [Security trade-offs](guides/03-security-trade-offs.md): the risks the template accepts, and the fix for each.
4. [The guardrails](guides/04-the-guardrails.md): how each checklist control works, by stage.
5. [Cleaning up AWS](guides/05-aws-cleanup.md): removing a project and proving nothing is charged.
6. [The secure agentic SDLC](guides/06-secure-agentic-sdlc.md): the six stages, their controls and gates.
7. [Template decisions](guides/07-template-decisions.md): what audits found, and the decisions made.
8. [Incident runbook](guides/08-incident-runbook.md): when a package, action or token is compromised.

---

[Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Code of conduct](CODE_OF_CONDUCT.md) · [Changelog](CHANGELOG.md) · [MIT licence](LICENSE)
