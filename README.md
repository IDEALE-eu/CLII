# CLII - Command Line Instruction Interface

A powerful command-line tool for managing and executing instructions. Store frequently used commands, share them with your team, or integrate them with AI assistants like GitHub Copilot.

## Features

- 🚀 **Quick Command Execution** - Store and run complex commands with simple aliases
- 📝 **Instruction Management** - Add, list, show, and remove instructions easily
- 🔄 **Interactive Mode** - Work with instructions through an interactive shell
- 💾 **Persistent Storage** - Instructions are saved locally for future use
- 🎯 **Simple Interface** - Clean and intuitive command-line interface

## Installation

### From Source

```bash
git clone https://github.com/IDEALE-eu/CLII.git
cd CLII
pip install -e .
```

### From PyPI (when published)

```bash
pip install clii
```

## Quick Start

### Add an Instruction

```bash
clii add hello "echo 'Hello, World!'" -d "Print a greeting"
```

### List All Instructions

```bash
clii list
```

### Run an Instruction

```bash
clii run hello
```

### Interactive Mode

```bash
clii interactive
```

## Usage

### Basic Commands

#### Add a New Instruction

```bash
clii add <name> <command> [--description <desc>]
```

Example:
```bash
clii add deploy "git push origin main && ssh server 'cd app && git pull'" -d "Deploy to production"
```

#### List All Instructions

```bash
clii list
```

#### Show Instruction Details

```bash
clii show <name>
```

Example:
```bash
clii show deploy
```

#### Execute an Instruction

```bash
clii run <name> [--dry-run] [--shell]
```

Options:
- `--dry-run`: Display the command without executing it
- `--shell`: Execute the command in shell mode (useful for pipes and redirects)

Example:
```bash
clii run deploy --dry-run
clii run deploy --shell
```

#### Remove an Instruction

```bash
clii remove <name>
```

Example:
```bash
clii remove deploy
```

### Interactive Mode

Start interactive mode for a more conversational experience:

```bash
clii interactive
```

In interactive mode, you can use:
- `list` - List all instructions
- `add` - Add a new instruction (will prompt for details)
- `show <name>` - Show instruction details
- `run <name>` - Execute an instruction
- `remove <name>` - Remove an instruction
- `help` - Show available commands
- `exit` - Exit interactive mode

## Use Cases

### For Developers

Store complex build, test, and deployment commands:

```bash
clii add build "npm install && npm run build" -d "Build the project"
clii add test "npm test -- --coverage" -d "Run tests with coverage"
clii add lint "eslint . --fix && prettier --write ." -d "Lint and format code"
```

### For DevOps

Manage infrastructure commands:

```bash
clii add backup "tar -czf backup-$(date +%Y%m%d).tar.gz /var/www" -d "Backup web directory"
clii add deploy "kubectl apply -f deployment.yaml" -d "Deploy to Kubernetes"
clii add logs "kubectl logs -f deployment/myapp" -d "Stream application logs"
```

### For Copilot Integration

Use CLII with GitHub Copilot to manage AI-assisted workflows:

```bash
clii add ask-copilot "gh copilot suggest -t shell" -d "Ask Copilot for shell command suggestions"
clii add explain "gh copilot explain" -d "Explain a command using Copilot"
```

## Storage

Instructions are stored in JSON format at `~/.clii/instructions.json`. You can back up this file or share it with your team.

## Development

### Running Tests

```bash
pip install pytest
pytest tests/
```

### Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

MIT License - see LICENSE file for details

## Support

For issues and questions, please open an issue on [GitHub](https://github.com/IDEALE-eu/CLII/issues).
