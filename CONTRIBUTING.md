# Contributing to cbx-jackal

Thank you for your interest in contributing to cbx-jackal! This is the primary
contributor guide.

## Issue and PR titles and bodies

Every issue and pull request template under [`.github/`](.github/) follows these
rules. Issue templates for [bugs](.github/ISSUE_TEMPLATE/bug-report.yml) and
[enhancements](.github/ISSUE_TEMPLATE/enhancement.md) live in
`.github/ISSUE_TEMPLATE/`; choose the template that matches the report and fill
in the requested details.

- Reference related issues and pull requests by number, for example `#123`.
  Write `Resolves #123` so the issue closes when the pull request merges. Do not
  point at "previous work" or "remaining changes", and give the context in the
  body instead of naming another document.
- Keep the body short. Stay under roughly 1500 characters for an issue and 1000
  for a pull request; write at length only when the problem is genuinely
  complex. Pasted diagnostics, headings, and the bug form's fixed fields do not
  count.
- In a Markdown template, omit a section that does not apply instead of leaving
  it empty.
- Issue titles start with a capital letter, are imperative and descriptive, and
  carry no Conventional Commits type prefix or trailing period. Example:
  `Add dependency review as a required check`.
- Pull request titles are Conventional Commits; see
  [Pull request process](#pull-request-process).
- Issue templates apply `bug` and `enhancement`; add other labels deliberately.
- Issues state acceptance criteria as plain `-` bullets: what must be true, not
  which file changes. Do not use "CI passes" as an acceptance criterion; the
  required checks are the gate. Do not add Markdown checkbox items (`- [ ]`) to
  an issue body; they belong to a pull request Test Plan, where each box records
  a check that was run.

## Pull request process

1. **Create a feature branch:** Name branches `type/kebab-case-slug`, 2 to 4
   words, where `type` is a Conventional Commits type (for example `feat`,
   `fix`, `docs`, or `test`). Match the branch prefix to the type in your PR
   title.

   ```bash
   git checkout -b fix/output-name-collision
   ```

2. **Conventional Commits:** We follow the
   [Conventional Commits](https://www.conventionalcommits.org/) specification;
   see [Commit messages](README.md#commit-messages) for the repository rule.
   Commit subjects are checked by `gitlint` through the local pre-commit hooks.
   Write the PR title as a Conventional Commit using the canonical types
   (`feat`, `fix`, and so on) so release-please recognizes it. The local
   `gitlint` hook enforces the same type list.

3. **Write tests and update docs:** Add or update tests for behavior changes.
   Update [`README.md`](README.md) when the change affects usage, exit codes, or
   requirements.

4. **Run the checks:**

   ```bash
   uv sync --all-extras --locked
   make check
   ```

   `make lint` enforces Ruff's `D` docstring rules, and `make docstring-check`
   enforces 100% docstring coverage. `make format` reflows docstrings with
   docformatter at 88 columns and formats code. docformatter 1.7.8 can split an
   inline literal or corrupt a two-sentence summary followed by a description;
   read the diff and reword rather than lowering the gate.

   `cjxl` and `djxl` must be on `PATH` for the full suite; without them the
   round-trip tests skip. `make check-full` runs the full local CI gate. On
   Linux arm64, install `taplo` separately and run `TAPLO=taplo make check`; see
   [Tests](README.md#tests).

5. **Submit your PR:** Push your branch and open a Pull Request against the
   `main` branch. Follow the [body template](.github/PULL_REQUEST_TEMPLATE.md)
   and its inline guidance.

## Git hooks

`make hooks` installs the [`pre-commit`](https://pre-commit.com) hooks declared
in `.pre-commit-config.yaml`:

- `pre-commit` runs `ruff check --fix`, `docformatter` (on staged files under
  `cbx_jackal/`), and `ruff format` on staged Python files. A hook that rewrites
  a file aborts the commit; re-stage and commit again.
- `commit-msg` runs `gitlint` with the checked-in `.gitlint` configuration. See
  [Commit messages](README.md#commit-messages) for the subject rules.
- `pre-push` runs `make type-check test check-docs docstring-check`.

`pre-commit` refuses to install while a `core.hooksPath` is set. A checkout that
used the previous custom `.githooks` hook has a local one pointing at the
deleted directory; clear it once with
`git config --local --unset-all core.hooksPath` before installing. The hooks do
not change your global Git configuration. The pre-push hook runs its tools
through `make`, which uses the locked environment without activating it. The
per-file hooks call their console scripts through uv directly.
`SKIP=ruff-check git commit` skips one hook.

## PyPI publishing

PyPI publishing is a separate manual deployment from the GitHub release. See
[docs/PYPI_PUBLISHING.md](docs/PYPI_PUBLISHING.md) for the release flow, the tag
check, the failed-build recovery procedure, and how to publish the released
artifacts.

## License

By contributing to cbx-jackal, you agree that your contributions will be
licensed under GPL-3.0-only.
