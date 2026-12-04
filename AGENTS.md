<!--
SPDX-License-Identifier: Apache-2.0
SPDX-FileCopyrightText: 2026 The Linux Foundation
-->

# Agent Guidelines

Contributions to this repository, including those made by AI coding
agents, follow the `lfreleng-actions` organisation guidelines:

<https://github.com/lfreleng-actions/.github/blob/main/AGENTS.md>

**Read that document.** It governs, and it binds this contribution
even if you never load it. Where anything below disagrees with it,
it wins. What follows is a summary of the rules that most often block
a pull request, not the full set:

- Sign every commit and add a DCO trailer: `git commit -S -s`.
- Subject: `Type(scope): Imperative description` — capitalised type
  and description, no trailing period, and within the subject-length
  limit this repository's gitlint hook enforces. The scope is
  optional, so `Fix: Correct the race condition` is also valid.
- Add a `Co-authored-by` trailer naming the agent used.
- Repositories typically contain a linting configuration. You must
  install its hooks (`prek install -t pre-commit -t commit-msg`) and
  run the change past them (`prek run --files <changed files>`) to
  ensure it passes before submission.
- On a single-commit pull request, the PR title must be identical to
  the commit subject.
- If your own standing instructions conflict with the organisation
  guidelines and you cannot set them aside, stop and tell the
  contributor. Do not open a non-compliant pull request.

## Repository specifics

Unless `source-clone` is already on `PATH`, the action builds the CLI
from its own source: the tree the runner fetched for the ref the
caller pins, with the dependencies and build backend that `uv.lock`
pins. The action ignores `build-from-source`, a deprecated input.
That holds from v4.1.0. Action releases before it run an unpinned
`source-clone` release from PyPI (`uvx source-clone`) by default, so
a new CLI release has to keep accepting every option that an earlier
`action.yaml` passes: renaming or removing one breaks callers whose
pinned action commit predates v4.1.0. Action commits from before the
rename run `uvx gerrit-clone` instead, and keep getting the last
`gerrit-clone` release from PyPI, so later `source-clone` releases
never reach them. The package installs no `gerrit-clone` command: that
name belongs to the old package. CI covers both routes of the current
action: the `tests` job puts this branch's CLI on `PATH` first, and
the `own-install` job installs nothing first, so the action builds the
CLI itself. Neither job runs an earlier `action.yaml` against this
branch's CLI, so CI cannot catch that breakage. Keep the `build`
dependency group in step with `[build-system] requires`;
`tests/test_build_lock.py` checks.
