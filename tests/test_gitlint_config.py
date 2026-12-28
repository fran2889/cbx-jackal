# Copyright (C) 2026 Fran
# SPDX-License-Identifier: GPL-3.0-only
"""The checked-in gitlint configuration is enforced, not merely documented."""

import importlib.util
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG = os.path.join(ROOT, ".gitlint")


@unittest.skipUnless(importlib.util.find_spec("gitlint"), "gitlint is not installed")
class GitlintConfigBehaviour(unittest.TestCase):
    """The gitlint config accepts conforming subjects and rejects the rest."""

    def _check(self, message):
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as handle:
            handle.write(message)
            path = handle.name
        try:
            return subprocess.run(
                [
                    sys.executable,
                    "-m",
                    "gitlint.cli",
                    "--config",
                    CONFIG,
                    "--msg-filename",
                    path,
                ],
                capture_output=True,
                text=True,
            )
        finally:
            os.unlink(path)

    def assertAccepted(self, message):
        result = self._check(message)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def assertRejected(self, message):
        result = self._check(message)
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_accepts_a_conforming_subject(self):
        self.assertAccepted(
            "fix: treat output-name collisions the way readers resolve them\n"
        )

    def test_accepts_a_scope(self):
        self.assertAccepted("feat(cli): add --dry-run\n")

    def test_accepts_every_canonical_type(self):
        for kind in (
            "build",
            "chore",
            "ci",
            "docs",
            "feat",
            "fix",
            "perf",
            "refactor",
            "revert",
            "style",
            "test",
        ):
            with self.subTest(kind=kind):
                self.assertAccepted("%s: change something\n" % kind)

    def test_accepts_the_types_bmad_build_emits(self):
        for kind in ("feature", "bugfix"):
            with self.subTest(kind=kind):
                self.assertAccepted("%s: change something\n" % kind)

    def test_rejects_a_missing_type_prefix(self):
        self.assertRejected("Add cbx-jackal\n")

    def test_rejects_a_capitalised_subject(self):
        self.assertRejected("fix: Treat output-name collisions\n")

    def test_rejects_an_unknown_type(self):
        self.assertRejected("wip: something in progress\n")

    def test_rejects_an_empty_subject(self):
        self.assertRejected("fix:\n")

    def test_exempts_merge_commits(self):
        self.assertAccepted("Merge branch 'feat/x' into main\n")

    def test_exempts_reverts_and_autosquash(self):
        for prefix in ('Revert "feat: x"', "fixup! feat: x", "squash! feat: x"):
            with self.subTest(prefix=prefix):
                self.assertAccepted(prefix + "\n")

    def test_rejection_explains_itself(self):
        result = self._check("Not conventional\n")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("ConventionalCommits", result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
