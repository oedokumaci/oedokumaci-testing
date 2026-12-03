"""Tests for the main module entry point."""

from __future__ import annotations

import subprocess
import sys
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    import pytest


def test_main_runs_successfully() -> None:
    """Test that the main module can be executed."""
    result = subprocess.run(
        [sys.executable, "-m", "oedokumaci_testing"],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0


def test_main_function_import() -> None:
    """Test that main function can be imported."""
    from oedokumaci_testing import main

    assert callable(main)


def test_public_diagnostics(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    """The bug-report command prints only the fields intended for public issues."""
    from oedokumaci_testing._internal import debug

    monkeypatch.setenv("OEDOKUMACI_TESTING_TOKEN", "private-value")
    monkeypatch.setenv("PYTHONPATH", "/private/local/path")
    monkeypatch.setattr(sys, "executable", "/private/python")
    debug._print_debug_info()
    output = capsys.readouterr().out
    assert "__Installed packages__" in output
    assert "__Python__" in output
    assert "__System__" in output
    assert "private" not in output
    assert "OEDOKUMACI_TESTING_TOKEN" not in output
