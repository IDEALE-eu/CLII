"""Main CLI application for CLII."""

import sys
import subprocess
import click
from typing import Optional

from clii.storage import InstructionStore


@click.group()
@click.version_option(version="0.1.0")
@click.pass_context
def cli(ctx):
    """CLII - Command Line Instruction Interface for copilot.
    
    A tool for managing and executing command-line instructions.
    Store frequently used commands, share them with your team, or use them
    with AI assistants like GitHub Copilot.
    """
    ctx.ensure_object(dict)
    ctx.obj["store"] = InstructionStore()


@cli.command()
@click.argument("name")
@click.argument("command")
@click.option("--description", "-d", default="", help="Description of the instruction")
@click.pass_context
def add(ctx, name: str, command: str, description: str):
    """Add a new instruction.
    
    NAME: Unique identifier for the instruction
    COMMAND: The command to execute
    """
    store: InstructionStore = ctx.obj["store"]
    store.add_instruction(name, command, description)
    click.echo(f"✓ Instruction '{name}' added successfully.")


@cli.command()
@click.pass_context
def list(ctx):
    """List all stored instructions."""
    store: InstructionStore = ctx.obj["store"]
    instructions = store.list_instructions()
    
    if not instructions:
        click.echo("No instructions found. Add one with 'clii add <name> <command>'")
        return
    
    click.echo(f"\n{'Name':<20} {'Description':<40} {'Command':<30}")
    click.echo("-" * 90)
    
    for instr in instructions:
        name = instr.get("name", "")[:20]
        desc = instr.get("description", "")[:40]
        cmd = instr.get("command", "")[:30]
        click.echo(f"{name:<20} {desc:<40} {cmd:<30}")
    
    click.echo(f"\nTotal: {len(instructions)} instruction(s)")


@cli.command()
@click.argument("name")
@click.pass_context
def show(ctx, name: str):
    """Show details of a specific instruction.
    
    NAME: Name of the instruction to display
    """
    store: InstructionStore = ctx.obj["store"]
    instruction = store.get_instruction(name)
    
    if not instruction:
        click.echo(f"Error: Instruction '{name}' not found.", err=True)
        sys.exit(1)
    
    click.echo(f"\nName:        {instruction.get('name')}")
    click.echo(f"Command:     {instruction.get('command')}")
    click.echo(f"Description: {instruction.get('description', '')}\n")


@cli.command()
@click.argument("name")
@click.option("--dry-run", is_flag=True, help="Show the command without executing it")
@click.option("--shell", is_flag=True, help="Execute in shell mode")
@click.pass_context
def run(ctx, name: str, dry_run: bool, shell: bool):
    """Execute an instruction.
    
    NAME: Name of the instruction to execute
    """
    store: InstructionStore = ctx.obj["store"]
    instruction = store.get_instruction(name)
    
    if not instruction:
        click.echo(f"Error: Instruction '{name}' not found.", err=True)
        sys.exit(1)
    
    command = instruction.get("command", "")
    
    if dry_run:
        click.echo(f"Would execute: {command}")
        return
    
    click.echo(f"Executing: {command}")
    click.echo("-" * 50)
    
    try:
        if shell:
            result = subprocess.run(command, shell=True, check=False)
            sys.exit(result.returncode)
        else:
            result = subprocess.run(command.split(), check=False)
            sys.exit(result.returncode)
    except Exception as e:
        click.echo(f"Error executing command: {e}", err=True)
        sys.exit(1)


@cli.command()
@click.argument("name")
@click.confirmation_option(prompt="Are you sure you want to remove this instruction?")
@click.pass_context
def remove(ctx, name: str):
    """Remove an instruction.
    
    NAME: Name of the instruction to remove
    """
    store: InstructionStore = ctx.obj["store"]
    
    if store.remove_instruction(name):
        click.echo(f"✓ Instruction '{name}' removed successfully.")
    else:
        click.echo(f"Error: Instruction '{name}' not found.", err=True)
        sys.exit(1)


@cli.command()
@click.pass_context
def interactive(ctx):
    """Start interactive mode for managing instructions."""
    store: InstructionStore = ctx.obj["store"]
    
    click.echo("\n" + "=" * 50)
    click.echo("CLII - Interactive Mode")
    click.echo("=" * 50)
    click.echo("\nCommands: list, add, show, run, remove, help, exit")
    click.echo()
    
    while True:
        try:
            user_input = click.prompt("\nclii", type=str, default="").strip()
            
            if not user_input or user_input == "exit":
                click.echo("Goodbye!")
                break
            
            parts = user_input.split(maxsplit=1)
            command = parts[0].lower()
            
            if command == "help":
                click.echo("\nAvailable commands:")
                click.echo("  list              - List all instructions")
                click.echo("  add <name> <cmd>  - Add a new instruction")
                click.echo("  show <name>       - Show instruction details")
                click.echo("  run <name>        - Execute an instruction")
                click.echo("  remove <name>     - Remove an instruction")
                click.echo("  exit              - Exit interactive mode")
            
            elif command == "list":
                ctx.invoke(list)
            
            elif command == "show" and len(parts) > 1:
                ctx.invoke(show, name=parts[1])
            
            elif command == "run" and len(parts) > 1:
                ctx.invoke(run, name=parts[1], dry_run=False, shell=True)
            
            elif command == "remove" and len(parts) > 1:
                if click.confirm(f"Remove instruction '{parts[1]}'?"):
                    if store.remove_instruction(parts[1]):
                        click.echo(f"✓ Instruction '{parts[1]}' removed.")
                    else:
                        click.echo(f"Error: Instruction '{parts[1]}' not found.")
            
            elif command == "add":
                name = click.prompt("Instruction name", type=str)
                command_text = click.prompt("Command", type=str)
                description = click.prompt("Description (optional)", type=str, default="")
                store.add_instruction(name, command_text, description)
                click.echo(f"✓ Instruction '{name}' added.")
            
            else:
                click.echo(f"Unknown command: {command}. Type 'help' for available commands.")
        
        except (KeyboardInterrupt, EOFError):
            click.echo("\nGoodbye!")
            break
        except Exception as e:
            click.echo(f"Error: {e}", err=True)


def main():
    """Entry point for the CLI application."""
    cli(obj={})


if __name__ == "__main__":
    main()
