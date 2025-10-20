#!/bin/bash
# Demo script showing CLII in action

echo "=== CLII Demo ==="
echo ""

# Clean start
rm -rf ~/.clii

echo "1. Adding instructions..."
clii add hello "echo 'Hello from CLII!'" -d "Simple greeting"
clii add date "date '+%Y-%m-%d %H:%M:%S'" -d "Show current date and time"
clii add files "ls -lah" -d "List files with details"
echo ""

echo "2. Listing all instructions..."
clii list
echo ""

echo "3. Showing details of 'hello' instruction..."
clii show hello
echo ""

echo "4. Running 'hello' instruction..."
clii run hello --shell
echo ""

echo "5. Running 'date' instruction..."
clii run date --shell
echo ""

echo "Demo complete!"
