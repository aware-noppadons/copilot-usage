#!/usr/bin/env bash
#
# Wireframe Automation Setup Script
# Installs Git hooks and VS Code tasks for automatic wireframe validation
#

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"

echo "🔧 Setting up wireframe automation tools..."
echo "Repository: $REPO_ROOT"

# Create .git/hooks directory if it doesn't exist
HOOKS_DIR="$REPO_ROOT/.git/hooks"
if [[ ! -d "$HOOKS_DIR" ]]; then
    echo "❌ Git hooks directory not found. Are you in a Git repository?"
    exit 1
fi

# Install pre-commit hook
PRE_COMMIT_HOOK="$HOOKS_DIR/pre-commit"
if [[ -f "$PRE_COMMIT_HOOK" ]]; then
    echo "⚠️  Pre-commit hook already exists. Creating backup..."
    cp "$PRE_COMMIT_HOOK" "$PRE_COMMIT_HOOK.backup.$(date +%Y%m%d_%H%M%S)"
fi

echo "📋 Installing Git pre-commit hook..."
cp "$SCRIPT_DIR/pre-commit-wireframe-check" "$PRE_COMMIT_HOOK"
chmod +x "$PRE_COMMIT_HOOK"
echo "✅ Git pre-commit hook installed"

# Create .vscode directory if it doesn't exist
VSCODE_DIR="$REPO_ROOT/.vscode"
mkdir -p "$VSCODE_DIR"

# Install VS Code tasks
TASKS_FILE="$VSCODE_DIR/tasks.json"
if [[ -f "$TASKS_FILE" ]]; then
    echo "⚠️  VS Code tasks.json already exists. Merging wireframe tasks..."
    
    # Create backup
    cp "$TASKS_FILE" "$TASKS_FILE.backup.$(date +%Y%m%d_%H%M%S)"
    
    # Merge tasks (simple approach - append to existing tasks array)
    python3 -c "
import json
import sys

# Read existing tasks
with open('$TASKS_FILE', 'r') as f:
    existing = json.load(f)

# Read wireframe tasks
with open('$SCRIPT_DIR/wireframe-tasks.json', 'r') as f:
    wireframe_tasks = json.load(f)

# Merge tasks
if 'tasks' not in existing:
    existing['tasks'] = []

# Remove any existing wireframe tasks to avoid duplicates
existing['tasks'] = [task for task in existing['tasks'] 
                    if not any(label in task.get('label', '') 
                             for label in ['Wireframe', 'wireframe'])]

# Add wireframe tasks
existing['tasks'].extend(wireframe_tasks['tasks'])

# Update version if needed
if 'version' not in existing:
    existing['version'] = wireframe_tasks['version']

# Write merged tasks
with open('$TASKS_FILE', 'w') as f:
    json.dump(existing, f, indent=4)

print('VS Code tasks merged successfully')
"
else
    echo "📋 Installing VS Code tasks..."
    cp "$SCRIPT_DIR/wireframe-tasks.json" "$TASKS_FILE"
fi
echo "✅ VS Code tasks installed"

# Make wireframe tools executable
echo "🔧 Setting up wireframe tools..."
chmod +x "$SCRIPT_DIR/wireframe_tools.py"
echo "✅ Wireframe tools configured"

# Test the installation
echo ""
echo "🧪 Testing installation..."

# Test wireframe tools (just check if they run, don't fail on finding issues)
if python3 "$SCRIPT_DIR/wireframe_tools.py" --help > /dev/null 2>&1; then
    echo "✅ Wireframe tools working correctly"
else
    echo "❌ Wireframe tools test failed"
    exit 1
fi

# Test Git hook (dry run)
if [[ -x "$PRE_COMMIT_HOOK" ]]; then
    echo "✅ Git pre-commit hook is executable"
else
    echo "❌ Git pre-commit hook is not executable"
    exit 1
fi

echo ""
echo "🎉 Wireframe automation setup complete!"
echo ""
echo "Available commands:"
echo "  📊 Validate current file:    python3 .github/templates/wireframe_tools.py validate <file>"
echo "  🔧 Fix current file:        python3 .github/templates/wireframe_tools.py fix <file>"
echo "  🔍 Check all wireframes:    python3 .github/templates/wireframe_tools.py check-all"
echo ""
echo "VS Code Integration:"
echo "  📝 Command Palette → 'Tasks: Run Task' → 'Validate/Fix Wireframes'"
echo ""
echo "Git Integration:"
echo "  🔒 Pre-commit validation is now active"
echo "  🚫 Commits with misaligned wireframes will be blocked"
echo "  ⚡ Use 'git commit --no-verify' to skip (not recommended)"
echo ""
echo "🏗️  When creating wireframes:"
echo "  1. Use the algorithm functions in wireframe_tools.py"
echo "  2. Follow the 6-rule alignment system"
echo "  3. Validate before committing"
echo "  4. Let automation handle the precision!"
