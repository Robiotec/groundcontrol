"""Tests for android_matrix.py."""

from __future__ import annotations

import pytest
from ci.planning.android_matrix import LINUX_JOB, build_matrix

from .._helpers import load_workflow


@pytest.mark.parametrize("is_pr", [True, False])
def test_build_matrix_ships_only_arm64_v8a(is_pr) -> None:
    assert build_matrix(is_pr) == [
        {**LINUX_JOB, "android_abis": "arm64-v8a", "artifact_abi_suffix": "arm64-v8a"}
    ]


def test_matrix_abi_identity_is_canonical_and_does_not_mutate_templates() -> None:
    release = build_matrix(is_pr=False)
    build_matrix(is_pr=True)
    assert build_matrix(is_pr=False) == release
    for leg in release:
        abis = leg["android_abis"]
        assert isinstance(abis, str)
        assert leg["artifact_abi_suffix"] == "-".join(sorted(abis.split(";")))
    assert "android_abis" not in LINUX_JOB
    assert "artifact_abi_suffix" not in LINUX_JOB


def test_workflow_upload_identity_tracks_configured_abis_without_renaming_payloads() -> None:
    workflow = load_workflow("android.yml")
    build = workflow["jobs"]["build"]
    env = build["env"]
    steps = {step["name"]: step for step in build["steps"]}
    upload = steps["Attest and Upload"]
    assert env["QT_ANDROID_ABIS"] == "${{ matrix.android_abis }}"
    assert steps["Build Setup (Android)"]["with"]["abis"] == "${{ env.QT_ANDROID_ABIS }}"
    assert (
        "-DQT_ANDROID_ABIS=${{ env.QT_ANDROID_ABIS }}" in steps["Configure"]["with"]["extra-args"]
    )
    assert upload["with"]["package-name"] == (
        "${{ format('{0}-{1}-{2}', env.PACKAGE, matrix.host, matrix.artifact_abi_suffix) }}"
    )
    assert upload["with"]["artifact-name"] == "${{ env.PACKAGE }}.apk"
    assert upload["with"]["subject-name"] == "${{ env.PACKAGE }}-${{ matrix.host }}"
    assert upload["with"]["publish"] == "false"
    assert upload["if"] == "${{ !matrix.emulator }}"
    assert steps["Deploy to Play Store"]["with"]["releaseFiles"] == (
        "${{ runner.temp }}/build/${{ env.PACKAGE }}.apk"
    )
    assert workflow["jobs"]["changes"]["with"] == {"platform": "android"}
    assert build["if"] == "needs.changes.outputs.should_build == 'true'"
    assert build["strategy"]["matrix"]["include"] == (
        "${{ fromJSON(needs.changes.outputs.matrix) }}"
    )

    (leg,) = build_matrix(is_pr=False)
    name = f"{env['PACKAGE']}-{leg['host']}-{leg['artifact_abi_suffix']}"
    assert name == "RobiotecGC-linux-arm64-v8a"


def test_legs_carry_runner_fields() -> None:
    for leg in build_matrix(is_pr=False):
        assert "runson_runner" in leg
        assert leg["fallback_runner"]
