"""Tests for the CLI application."""

import pytest
from click.testing import CliRunner
from pathlib import Path
from clii.cli import cli


@pytest.fixture
def runner(tmp_path, monkeypatch):
    """Create a CLI runner with temporary storage."""
    storage_path = tmp_path / "test_instructions.json"
    
    # Create a custom home directory for tests
    test_home = tmp_path / "home"
    test_home.mkdir()
    
    # Patch Path.home() to return the test home directory
    monkeypatch.setattr(Path, "home", lambda: test_home)
    
    class ContextRunner:
        def __init__(self):
            self.runner = CliRunner()
            self.storage_path = storage_path
        
        def invoke(self, *args, **kwargs):
            return self.runner.invoke(*args, **kwargs)
    
    return ContextRunner()


def test_cli_version(runner):
    """Test the version option."""
    result = runner.invoke(cli, ["--version"])
    assert result.exit_code == 0
    assert "0.1.0" in result.output


def test_cli_help(runner):
    """Test the help option."""
    result = runner.invoke(cli, ["--help"])
    assert result.exit_code == 0
    assert "Command Line Instruction Interface" in result.output


def test_add_command(runner):
    """Test adding an instruction."""
    result = runner.invoke(cli, ["add", "test", "echo hello", "-d", "Test command"])
    assert result.exit_code == 0
    assert "added successfully" in result.output


def test_list_command_empty(runner):
    """Test listing when no instructions exist."""
    result = runner.invoke(cli, ["list"])
    assert result.exit_code == 0
    assert "No instructions found" in result.output


def test_list_command_with_instructions(runner):
    """Test listing instructions."""
    runner.invoke(cli, ["add", "test1", "cmd1", "-d", "desc1"])
    runner.invoke(cli, ["add", "test2", "cmd2", "-d", "desc2"])
    
    result = runner.invoke(cli, ["list"])
    assert result.exit_code == 0
    assert "test1" in result.output
    assert "test2" in result.output
    assert "Total: 2 instruction(s)" in result.output


def test_show_command(runner):
    """Test showing an instruction."""
    runner.invoke(cli, ["add", "test", "echo hello", "-d", "Test command"])
    
    result = runner.invoke(cli, ["show", "test"])
    assert result.exit_code == 0
    assert "test" in result.output
    assert "echo hello" in result.output
    assert "Test command" in result.output


def test_show_command_not_found(runner):
    """Test showing a non-existent instruction."""
    result = runner.invoke(cli, ["show", "nonexistent"])
    assert result.exit_code == 1
    assert "not found" in result.output


def test_run_command_dry_run(runner):
    """Test running an instruction in dry-run mode."""
    runner.invoke(cli, ["add", "test", "echo hello", "-d", "Test"])
    
    result = runner.invoke(cli, ["run", "test", "--dry-run"])
    assert result.exit_code == 0
    assert "Would execute: echo hello" in result.output


def test_run_command_not_found(runner):
    """Test running a non-existent instruction."""
    result = runner.invoke(cli, ["run", "nonexistent"])
    assert result.exit_code == 1
    assert "not found" in result.output


def test_remove_command(runner):
    """Test removing an instruction."""
    runner.invoke(cli, ["add", "test", "echo hello"])
    
    result = runner.invoke(cli, ["remove", "test"], input="y\n")
    assert result.exit_code == 0
    assert "removed successfully" in result.output


def test_remove_command_not_found(runner):
    """Test removing a non-existent instruction."""
    result = runner.invoke(cli, ["remove", "nonexistent"], input="y\n")
    assert result.exit_code == 1
    assert "not found" in result.output
