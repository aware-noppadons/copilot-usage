# Multi-Agent Copilot System

A comprehensive multi-agent system leveraging GitHub Copilot and Model Context Protocol (MCP) for enhanced development workflows.

## 🚀 Quick Start

### Validation
```bash
# Verify project organization
./scripts/validate-organization.sh

# Validate wireframes and tables
./scripts/validate-wireframes.sh --fix
```

### Setup
```bash
# Install wireframe validation and automation tools
./scripts/setup-wireframe-automation.sh

# Install git hooks for automatic validation
cp scripts/git-hooks/pre-commit-wireframe-check .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```

### Usage
```bash
# Start all MCP servers
./scripts/start-all-mcp.sh

# Format markdown tables
./scripts/format-tables.sh -i document.md
```

## 📁 Project Structure

```
multi-agent-copilot/
├── scripts/                          # All executable scripts and tools
│   ├── README.md                      # Scripts documentation
│   ├── wireframe_standards.md        # Wireframe design standards
│   ├── validate-wireframes.sh        # Main validation tool
│   ├── format-tables.sh              # Table formatting tool
│   ├── wireframe_tools.py            # Advanced Python tools
│   ├── git-hooks/                    # Git automation hooks
│   └── ...                           # Other scripts and utilities
│
├── .github/                          # Documentation and templates
│   ├── README.md                     # GitHub directory documentation
│   ├── agents/                       # AI agent definitions
│   ├── diagrams/                     # System architecture diagrams
│   ├── prompts/                      # Structured AI prompts
│   ├── templates/                    # Reusable templates
│   │   ├── ASCII_TABLE_ALIGNMENT_GUIDELINES.md
│   │   ├── TABLE_ALIGNMENT_IMPLEMENTATION.md
│   │   └── WIREFRAME_VALIDATION_IMPLEMENTATION.md
│   ├── Seed.md                      # Core project documentation
│   └── copilot-usage.md             # Copilot usage guidelines
│
├── mcp_servers/                      # MCP server implementations
├── generated_doc/                    # Generated documentation
└── README.md                         # This file
```

## 🎯 Key Features

### Wireframe Validation System
- **ASCII-only wireframes** for cross-platform compatibility
- **Automatic validation** with git hooks
- **Table alignment** enforcement
- **Auto-fix capabilities** for common issues

### Multi-Agent Architecture
- **Specialized AI agents** for different development tasks
- **MCP integration** for enhanced context handling
- **Automated workflows** for code review, testing, and analysis

### Documentation Standards
- **Comprehensive templates** for consistent documentation
- **Automated validation** for quality assurance
- **Cross-platform compatibility** ensured

## 🔧 Tools and Scripts

### Main Scripts (in `scripts/`)
- **`validate-wireframes.sh`** - Comprehensive wireframe and table validation
- **`format-tables.sh`** - Standalone table formatting utility
- **`wireframe_tools.py`** - Advanced Python validation tools
- **`start-all-mcp.sh`** - MCP server management

### Documentation (in `.github/`)
- **Agent definitions** - Specialized AI assistant configurations
- **Templates** - Reusable documentation templates
- **Prompts** - Structured AI interaction patterns
- **Diagrams** - System architecture documentation

## 📖 Documentation

### Getting Started
- [`scripts/README.md`](scripts/README.md) - Complete scripts documentation
- [`scripts/wireframe_standards.md`](scripts/wireframe_standards.md) - Wireframe design standards
- [`.github/README.md`](.github/README.md) - Documentation organization guide

### Implementation Details
- [`.github/templates/WIREFRAME_VALIDATION_IMPLEMENTATION.md`](.github/templates/WIREFRAME_VALIDATION_IMPLEMENTATION.md) - Validation system architecture
- [`.github/templates/TABLE_ALIGNMENT_IMPLEMENTATION.md`](.github/templates/TABLE_ALIGNMENT_IMPLEMENTATION.md) - Table formatting implementation

### Project Documentation
- [`.github/Seed.md`](.github/Seed.md) - Core project seed documentation
- [`.github/copilot-usage.md`](.github/copilot-usage.md) - GitHub Copilot usage guidelines
- [`.github/MCP_Integration_Guide.md`](.github/MCP_Integration_Guide.md) - MCP integration guide

## 🤖 AI Agents

The system includes specialized AI agents for:
- **Code Review** - Automated code quality analysis
- **Security Review** - Security vulnerability assessment
- **System Testing** - Automated testing workflows
- **Architecture Design** - System architecture guidance
- **Business Analysis** - Requirements and business logic analysis

See [`.github/agents/`](.github/agents/) for complete agent definitions.

## 🛠️ Development Workflow

### With Validation
1. **Create/Edit** wireframes and documentation
2. **Auto-validation** runs on file save (if watcher is running)
3. **Pre-commit hooks** validate before git commit
4. **CI/CD integration** ensures quality in pipelines

### Manual Validation
```bash
# Validate specific file
./scripts/validate-wireframes.sh path/to/file.md

# Validate and auto-fix all issues
./scripts/validate-wireframes.sh --fix

# Format tables only
./scripts/format-tables.sh -i document.md
```

## 📊 Quality Standards

### Wireframes
- ✅ ASCII-only characters
- ✅ Consistent spacing and alignment
- ✅ Professional appearance
- ✅ Cross-platform compatibility

### Tables
- ✅ Minimum 8-character column width
- ✅ Proper header alignment
- ✅ Consistent spacing
- ✅ Right-aligned numbers

### Documentation
- ✅ Template-based structure
- ✅ Automated validation
- ✅ Accessibility compliance
- ✅ Professional formatting

## 🔄 Continuous Integration

The system includes:
- **Git pre-commit hooks** for validation
- **CI/CD pipeline integration** for quality gates
- **Automated monitoring** for file changes
- **Quality reporting** for compliance tracking

## 🤝 Contributing

1. Follow the wireframe standards in `scripts/wireframe_standards.md`
2. Use templates from `.github/templates/` for documentation
3. Run validation before committing: `./scripts/validate-wireframes.sh --fix`
4. Ensure all scripts remain in `scripts/` directory
5. Keep documentation in `.github/` directory

## 📝 License

This project follows organizational standards for multi-agent development systems.

---

**Quick Links:**
- [Scripts Documentation](scripts/README.md)
- [Wireframe Standards](scripts/wireframe_standards.md)
- [GitHub Documentation](.github/README.md)
- [Agent Definitions](.github/agents/)
- [Templates](.github/templates/)
