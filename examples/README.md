# CLII Examples

This directory contains example use cases for CLII (Command Line Instruction Interface).

## Basic Examples

### Example 1: Development Workflow

```bash
# Add common development commands
clii add install "npm install" -d "Install project dependencies"
clii add dev "npm run dev" -d "Start development server"
clii add build "npm run build" -d "Build for production"
clii add test "npm test" -d "Run test suite"
clii add lint "npm run lint -- --fix" -d "Lint and fix code"

# Run them
clii run install
clii run dev
```

### Example 2: Git Workflow

```bash
# Add git shortcuts
clii add status "git status -sb" -d "Show git status in short format"
clii add sync "git pull --rebase && git push" -d "Sync with remote"
clii add cleanup "git branch --merged | grep -v '\\*' | xargs -n 1 git branch -d" -d "Delete merged branches"

# Use them
clii run status
clii run sync
```

### Example 3: Docker Operations

```bash
# Add Docker commands
clii add up "docker-compose up -d" -d "Start all services"
clii add down "docker-compose down" -d "Stop all services"
clii add logs "docker-compose logs -f" -d "View logs"
clii add clean "docker system prune -af" -d "Clean up Docker"

# Execute
clii run up
clii run logs
```

### Example 4: Kubernetes Management

```bash
# Add k8s commands
clii add pods "kubectl get pods" -d "List all pods"
clii add deploy "kubectl apply -f deployment.yaml" -d "Deploy application"
clii add rollback "kubectl rollout undo deployment/myapp" -d "Rollback deployment"
clii add logs "kubectl logs -f deployment/myapp" -d "Stream application logs"
```

### Example 5: Database Operations

```bash
# Add database commands
clii add backup "pg_dump mydb > backup-$(date +%Y%m%d).sql" -d "Backup database"
clii add restore "psql mydb < backup.sql" -d "Restore database"
clii add migrate "python manage.py migrate" -d "Run database migrations"
```

## Interactive Mode Example

```bash
$ clii interactive

==================================================
CLII - Interactive Mode
==================================================

Commands: list, add, show, run, remove, help, exit

clii> list

Name                 Description                              Command                       
------------------------------------------------------------------------------------------
build                Build the project                        npm run build                 
test                 Run tests                                npm test                      

Total: 2 instruction(s)

clii> show build

Name:        build
Command:     npm run build
Description: Build the project

clii> run build
Executing: npm run build
--------------------------------------------------
[... build output ...]

clii> exit
Goodbye!
```

## Advanced Examples

### Combining with GitHub Copilot

```bash
# Store Copilot CLI shortcuts
clii add suggest "gh copilot suggest -t shell" -d "Ask Copilot for command suggestions"
clii add explain "gh copilot explain" -d "Explain command with Copilot"

# Use with shell mode for better integration
clii run suggest --shell
```

### CI/CD Pipeline

```bash
# Add CI/CD commands
clii add deploy-staging "git push staging main" -d "Deploy to staging"
clii add deploy-prod "git push production main" -d "Deploy to production"
clii add check-ci "gh run list --limit 1" -d "Check latest CI run"
```

### System Administration

```bash
# Add system admin commands
clii add disk "df -h" -d "Check disk space"
clii add memory "free -h" -d "Check memory usage"
clii add services "systemctl list-units --type=service --state=running" -d "List running services"
clii add update "sudo apt update && sudo apt upgrade -y" -d "Update system packages"
```

## Sharing Instructions

You can share your instructions by copying the JSON file:

```bash
# Export your instructions
cp ~/.clii/instructions.json ~/my-team-instructions.json

# Share with team members
# They can import by copying to their home directory
cp my-team-instructions.json ~/.clii/instructions.json
```

## Tips

1. Use descriptive names for easy recall
2. Add descriptions to remember what each instruction does
3. Use `--dry-run` to preview before executing
4. Use `--shell` flag for commands with pipes or redirects
5. Store complex multi-line commands as scripts and use CLII to run them
