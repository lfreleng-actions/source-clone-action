# SPDX-License-Identifier: Apache-2.0
# SPDX-FileCopyrightText: 2026 The Linux Foundation

"""The ``build`` dependency group locks the build backend.

The composite action builds the CLI without build isolation, against
the backend this group installs from ``uv.lock``. The group has to
name what ``[build-system] requires`` names, and the lock has to hold
it, or the action would build with something else.
"""

from __future__ import annotations

import tomllib
from pathlib import Path

ROOT = Path(__file__).parent.parent


def _load(name: str) -> dict[str, object]:
    with (ROOT / name).open("rb") as handle:
        return tomllib.load(handle)


def test_build_group_mirrors_build_system_requires() -> None:
    pyproject = _load("pyproject.toml")
    build_system = pyproject["build-system"]
    groups = pyproject["dependency-groups"]
    assert isinstance(build_system, dict)
    assert isinstance(groups, dict)
    assert set(groups["build"]) == set(build_system["requires"])


def test_lock_holds_the_build_backend() -> None:
    packages = _load("uv.lock")["package"]
    assert isinstance(packages, list)
    names = {package["name"] for package in packages}
    assert {"hatchling", "hatch-vcs"} <= names
