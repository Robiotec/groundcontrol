"""The Android workflow's build legs, for plan_platform.py.

Robiotec ships a single arm64-v8a APK, built on the linux host.

Runner selection stays in the workflow: each leg carries `runson_runner`
(RunsOn runner name, empty for GitHub-hosted-only legs) and `fallback_runner`,
combined by the job's `runs-on` expression.
"""

from __future__ import annotations

Leg = dict[str, str | bool]

LINUX_JOB: Leg = {
    "host": "linux",
    "arch": "linux_gcc_64",
    "shell": "bash",
    "primary": True,
    "emulator": False,
    "runson_runner": "linux-x64-builder",
    "fallback_runner": "ubuntu-latest",
}


def build_matrix(is_pr: bool) -> list[Leg]:
    """Return the matrix include-list for the given event type."""
    legs = [LINUX_JOB]
    matrix = []
    for leg in legs:
        abis = ["arm64-v8a"]
        matrix.append(
            {
                **leg,
                "android_abis": ";".join(abis),
                "artifact_abi_suffix": "-".join(sorted(abis)),
            }
        )
    return matrix
