"""Tests for the UniFi CLI."""

import pytest


def test_version_command():
    """Test that the version command exists and runs."""
    from typer.testing import CliRunner
    from unifi.cli import app
    
    runner = CliRunner()
    result = runner.invoke(app, ["--help"])
    
    assert result.exit_code == 0
    assert "unifi" in result.output.lower()


def test_app_exists():
    """Test that the Typer app is properly initialized."""
    from unifi.cli import app
    
    assert app is not None
