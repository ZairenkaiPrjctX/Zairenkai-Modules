# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 ZairenkaiPrjctX contributors
"""The module workflow only produces a candidate; the central Release repository publishes it."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class ReleaseWorkflowTests(unittest.TestCase):
    def setUp(self):
        self.text = (ROOT / ".github/workflows/release.yml").read_text(encoding="utf-8")

    def test_candidate_workflow_never_creates_a_release(self):
        self.assertNotIn("gh release create", self.text)
        self.assertNotIn("gh release view", self.text)
        self.assertNotIn("draft_release", self.text)
        self.assertNotIn("GH_REPO: ${{ github.repository }}", self.text)

    def test_candidate_manifest_names_the_central_release(self):
        self.assertIn("release_repository = lock['module']['release_repository']", self.text)
        self.assertIn("release_tag = f'module-v{version}'", self.text)
        self.assertIn("'release_repository': release_repository", self.text)
        self.assertIn("'release_tag': release_tag", self.text)
        self.assertIn("update.json does not point at the central module-v release", self.text)

    def test_the_manifest_asset_is_still_uploaded(self):
        self.assertIn("dist/artifact-manifest.json", self.text)


if __name__ == "__main__":
    unittest.main()
