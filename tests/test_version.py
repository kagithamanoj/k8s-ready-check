"""The package version and changelog stay in step with the release."""

import pathlib

import k8s_ready_check


def test_version_is_0_2_0():
    assert k8s_ready_check.__version__ == "0.2.0"


def test_changelog_documents_0_2_0():
    changelog = pathlib.Path(__file__).resolve().parents[1] / "CHANGELOG.md"
    assert "## [0.2.0] - 2026-12-17" in changelog.read_text()
