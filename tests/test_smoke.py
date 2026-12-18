"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import certyard


def test_version_is_set() -> None:
    assert certyard.__version__
