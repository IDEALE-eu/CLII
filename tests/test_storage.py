"""Tests for the InstructionStore class."""

import json
import pytest
from pathlib import Path
from clii.storage import InstructionStore


@pytest.fixture
def temp_storage(tmp_path):
    """Create a temporary storage path for testing."""
    storage_path = tmp_path / "test_instructions.json"
    return InstructionStore(storage_path)


def test_init_creates_storage(temp_storage):
    """Test that initialization creates the storage file."""
    assert temp_storage.storage_path.exists()


def test_add_instruction(temp_storage):
    """Test adding a new instruction."""
    temp_storage.add_instruction("test", "echo hello", "Test command")
    instruction = temp_storage.get_instruction("test")
    
    assert instruction is not None
    assert instruction["name"] == "test"
    assert instruction["command"] == "echo hello"
    assert instruction["description"] == "Test command"


def test_add_duplicate_instruction_updates(temp_storage):
    """Test that adding a duplicate instruction updates the existing one."""
    temp_storage.add_instruction("test", "echo hello", "First")
    temp_storage.add_instruction("test", "echo world", "Second")
    
    instructions = temp_storage.list_instructions()
    assert len(instructions) == 1
    
    instruction = temp_storage.get_instruction("test")
    assert instruction["command"] == "echo world"
    assert instruction["description"] == "Second"


def test_get_instruction_not_found(temp_storage):
    """Test getting an instruction that doesn't exist."""
    instruction = temp_storage.get_instruction("nonexistent")
    assert instruction is None


def test_list_instructions_empty(temp_storage):
    """Test listing instructions when none exist."""
    instructions = temp_storage.list_instructions()
    assert instructions == []


def test_list_instructions_multiple(temp_storage):
    """Test listing multiple instructions."""
    temp_storage.add_instruction("test1", "cmd1", "desc1")
    temp_storage.add_instruction("test2", "cmd2", "desc2")
    temp_storage.add_instruction("test3", "cmd3", "desc3")
    
    instructions = temp_storage.list_instructions()
    assert len(instructions) == 3
    
    names = [i["name"] for i in instructions]
    assert "test1" in names
    assert "test2" in names
    assert "test3" in names


def test_remove_instruction(temp_storage):
    """Test removing an instruction."""
    temp_storage.add_instruction("test", "echo hello", "Test")
    assert temp_storage.get_instruction("test") is not None
    
    result = temp_storage.remove_instruction("test")
    assert result is True
    assert temp_storage.get_instruction("test") is None


def test_remove_instruction_not_found(temp_storage):
    """Test removing an instruction that doesn't exist."""
    result = temp_storage.remove_instruction("nonexistent")
    assert result is False


def test_persistence(tmp_path):
    """Test that instructions persist across store instances."""
    storage_path = tmp_path / "test_instructions.json"
    
    # Create first store and add instruction
    store1 = InstructionStore(storage_path)
    store1.add_instruction("test", "echo hello", "Test")
    
    # Create second store and verify instruction exists
    store2 = InstructionStore(storage_path)
    instruction = store2.get_instruction("test")
    
    assert instruction is not None
    assert instruction["name"] == "test"
    assert instruction["command"] == "echo hello"


def test_add_instruction_no_description(temp_storage):
    """Test adding an instruction without a description."""
    temp_storage.add_instruction("test", "echo hello", "")
    instruction = temp_storage.get_instruction("test")
    
    assert instruction is not None
    assert instruction["description"] == ""
