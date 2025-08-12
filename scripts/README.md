# Wireframe Validation and Enforcement

This directory contains automated tools to enforce ASCII-only wireframe standards across the project.

## 🎯 Purpose

Ensures all wireframes use ASCII characters only to prevent:
- Alignment issues from variable-width Unicode characters
- Cross-platform compatibility problems
- Screen reader accessibility issues
- Terminal display inconsistencies

## 📁 Files

### 🔧 Scripts

1. **`validate-wireframes.sh`** - Main validation and auto-fix script (includes table alignment)
2. **`wireframe-watcher.sh`** - Monitors files for changes and validates automatically
3. **`format-tables.sh`** - Standalone markdown table formatter with alignment
4. **`fix_md_tables.py`** - Python script for advanced table formatting
5. **`start-all-mcp.sh`** - Script to start all MCP servers
6. **`wireframe_tools.py`** - Advanced Python wireframe validation and alignment tools
7. **`setup-wireframe-automation.sh`** - Setup script for wireframe automation

### 🗂️ Configuration & Hooks

8. **`git-hooks/pre-commit-wireframe-check`** - Git pre-commit hook for wireframe validation
9. **`wireframe-tasks.json`** - VS Code tasks configuration for wireframe workflows

### 📋 Standards & Documentation

10. **`wireframe_standards.md`** - Comprehensive ASCII-only wireframe guidelines
11. **`WIREFRAME_VALIDATION_IMPLEMENTATION.md`** - Complete wireframe validation system documentation
12. **`TABLE_ALIGNMENT_IMPLEMENTATION.md`** - Markdown table alignment rules and implementation

## 🚀 Quick Start

### 🛠️ Setup and Installation

```bash
# Run the setup script to install all wireframe automation
./scripts/setup-wireframe-automation.sh

# Install git hooks for automatic validation
cp scripts/git-hooks/pre-commit-wireframe-check .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit

# Make all scripts executable
chmod +x scripts/*.sh
chmod +x scripts/*.py
```

### One-Time Validation
```bash
# Check all wireframes (includes table alignment validation)
./scripts/validate-wireframes.sh

# Check and auto-fix violations (includes table formatting)
./scripts/validate-wireframes.sh --fix

# Check specific file
./scripts/validate-wireframes.sh path/to/wireframe.md
```

### Table Formatting Only
```bash
# Format tables in a file (output to stdout)
./scripts/format-tables.sh document.md

# Format tables in place with backup
./scripts/format-tables.sh -i document.md

# Format tables with custom minimum column width
./scripts/format-tables.sh -w 12 -i document.md

# Format tables from stdin
cat document.md | ./scripts/format-tables.sh
```

### Continuous Monitoring
```bash
# Monitor files and validate on changes
./scripts/wireframe-watcher.sh --daemon --auto-fix --verbose

# One-time check of all markdown files
./scripts/wireframe-watcher.sh
```

### Git Integration
```bash
# Setup pre-commit hook
./scripts/validate-wireframes.sh --setup-hooks
```

## 🔍 Validation Features

### ✅ What Gets Checked
- All markdown files in `generated_doc/` directory
- Files containing ASCII wireframes (box drawing characters)
- Files with wireframe keywords (dashboard, mobile view, etc.)
- Code blocks with wireframe content

### 🚫 Banned Characters
- Emoticons: 🏠 📊 📈 ⚙️ 🔍 📅 ✅ ❌ ⚠️ 📧 ⚡ 🔄
- Unicode symbols that cause alignment issues
- Variable-width decorative characters

### ✅ ASCII Replacements
- `🏠` → `[Home]`
- `📊` → `[Dashboard]` 
- `🔍` → `[Search]`
- `✅` → `[+]`
- `❌` → `[X]`
- `⚠️` → `[!]`

## 🛠️ Auto-Fix Capabilities

The scripts can automatically replace banned characters with ASCII alternatives:

```bash
# Before (problematic):
│ 🏠 Home │ 📊 Dashboard │ 🔍 Search │

# After (fixed):
│ [Home]  │ [Dashboard]  │ [Search]  │
```

## 📊 Usage Examples

### Validate Single File
```bash
./scripts/validate-wireframes.sh generated_doc/business_analysis/wireframes.md
```

### Fix All Wireframes
```bash
./scripts/validate-wireframes.sh --fix --verbose
```

### Monitor in Real-Time
```bash
# Start daemon monitoring
./scripts/wireframe-watcher.sh --daemon --auto-fix

# Monitor with polling (if fswatch not available)
./scripts/wireframe-watcher.sh --daemon --interval 10
```

### Check Before Commit
```bash
# Manual pre-commit check
./scripts/validate-wireframes.sh && git commit -m "Updated wireframes"

# Or setup automatic hook
./scripts/validate-wireframes.sh --setup-hooks
```

## 🔧 Configuration Options

### Validation Script Options
```bash
-f, --fix           Auto-fix violations
-v, --verbose       Detailed output
-a, --all           Check all markdown files
--setup-hooks       Install git pre-commit hook
```

### Watcher Script Options
```bash
-f, --auto-fix      Enable automatic fixing
-d, --daemon        Continuous monitoring mode
-i, --interval SEC  Polling interval (default: 5)
-v, --verbose       Detailed output
```

## 📝 Logs and Output

### Log Files
- `wireframe_validation.log` - Validation results and fixes
- `wireframe_watch.log` - File monitoring activity

### Exit Codes
- `0` - Success (no violations)
- `1` - Validation errors found
- `2` - Script execution error
- `3` - Invalid arguments

## 🔄 Integration Workflows

### Development Workflow
1. Create/edit wireframes in markdown files
2. Watcher automatically detects changes
3. Validation runs and fixes violations
4. Clean ASCII wireframes maintained

### CI/CD Integration
```yaml
# GitHub Actions example
- name: Validate Wireframes
  run: ./scripts/validate-wireframes.sh --verbose
```

### Pre-commit Hook
```bash
# Automatically installed with --setup-hooks
# Validates wireframes before each commit
# Prevents commits with wireframe violations
```

## 🎯 Benefits

### ✅ Improved Quality
- Consistent wireframe appearance
- Professional documentation
- Cross-platform compatibility

### ✅ Automated Enforcement
- No manual checking required
- Prevents regression to emoticons
- Immediate feedback on violations

### ✅ Developer Experience
- Auto-fix capabilities reduce manual work
- Clear error messages and guidance
- Comprehensive standards documentation

## 🔍 Troubleshooting

### Common Issues

**Script Permission Denied:**
```bash
chmod +x scripts/*.sh
```

**fswatch Not Found:**
```bash
# macOS with Homebrew
brew install fswatch

# Or use polling mode
./scripts/wireframe-watcher.sh --daemon --interval 5
```

**Validation False Positives:**
- Check if file actually contains wireframes
- Review `wireframe_standards.md` for approved characters
- Use `--verbose` flag for detailed output

### Support
- Check `wireframe_standards.md` for complete guidelines
- Review log files for detailed error information
- Use verbose mode for debugging
- Submit issues for new ASCII character needs

## 📚 Related Documentation

- [`wireframe_standards.md`](wireframe_standards.md) - Complete ASCII wireframe standards
- [`WIREFRAME_VALIDATION_IMPLEMENTATION.md`](WIREFRAME_VALIDATION_IMPLEMENTATION.md) - Detailed implementation guide for wireframe validation system
- [`TABLE_ALIGNMENT_IMPLEMENTATION.md`](TABLE_ALIGNMENT_IMPLEMENTATION.md) - Complete table alignment rules and usage guide
- [`../generated_doc/business_analysis/wireframes.md`](../generated_doc/business_analysis/wireframes.md) - Example compliant wireframes

## 🎯 Implementation Details

For comprehensive information about the validation system architecture, advanced usage patterns, and troubleshooting, see:

- **Wireframe Validation**: See `WIREFRAME_VALIDATION_IMPLEMENTATION.md` for complete system overview
- **Table Alignment**: See `TABLE_ALIGNMENT_IMPLEMENTATION.md` for table formatting rules and tools
- Project README for overall documentation guidelines
