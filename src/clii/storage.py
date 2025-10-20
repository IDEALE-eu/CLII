"""Storage module for managing instructions."""

import json
import os
from pathlib import Path
from typing import List, Dict, Optional


class InstructionStore:
    """Manages storage and retrieval of instructions."""

    def __init__(self, storage_path: Optional[Path] = None):
        """Initialize the instruction store.
        
        Args:
            storage_path: Path to store instructions. Defaults to ~/.clii/instructions.json
        """
        if storage_path is None:
            home = Path.home()
            storage_path = home / ".clii" / "instructions.json"
        
        self.storage_path = storage_path
        self.storage_path.parent.mkdir(parents=True, exist_ok=True)
        
        if not self.storage_path.exists():
            self._save_instructions([])
    
    def _load_instructions(self) -> List[Dict[str, str]]:
        """Load instructions from storage."""
        try:
            with open(self.storage_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return []
    
    def _save_instructions(self, instructions: List[Dict[str, str]]) -> None:
        """Save instructions to storage."""
        with open(self.storage_path, "w", encoding="utf-8") as f:
            json.dump(instructions, f, indent=2, ensure_ascii=False)
    
    def add_instruction(self, name: str, command: str, description: str = "") -> None:
        """Add a new instruction.
        
        Args:
            name: Name/identifier for the instruction
            command: The command to execute
            description: Optional description of what the instruction does
        """
        instructions = self._load_instructions()
        
        # Check if instruction with this name already exists
        for idx, instr in enumerate(instructions):
            if instr.get("name") == name:
                instructions[idx] = {
                    "name": name,
                    "command": command,
                    "description": description
                }
                self._save_instructions(instructions)
                return
        
        # Add new instruction
        instructions.append({
            "name": name,
            "command": command,
            "description": description
        })
        self._save_instructions(instructions)
    
    def get_instruction(self, name: str) -> Optional[Dict[str, str]]:
        """Get an instruction by name.
        
        Args:
            name: Name of the instruction to retrieve
            
        Returns:
            Dictionary containing instruction details or None if not found
        """
        instructions = self._load_instructions()
        for instr in instructions:
            if instr.get("name") == name:
                return instr
        return None
    
    def list_instructions(self) -> List[Dict[str, str]]:
        """List all stored instructions.
        
        Returns:
            List of instruction dictionaries
        """
        return self._load_instructions()
    
    def remove_instruction(self, name: str) -> bool:
        """Remove an instruction by name.
        
        Args:
            name: Name of the instruction to remove
            
        Returns:
            True if instruction was removed, False if not found
        """
        instructions = self._load_instructions()
        initial_length = len(instructions)
        instructions = [instr for instr in instructions if instr.get("name") != name]
        
        if len(instructions) < initial_length:
            self._save_instructions(instructions)
            return True
        return False
