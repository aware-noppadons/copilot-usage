# GitHub Documentation and Templates

This directory contains project documentation, agent definitions, templates, and GitHub-specific configuration.

## Implementation Documents

This directory contains implementation guides and templates:

- **copilot-usage.md** - GitHub Copilot usage guidelines and best practices
- **copilot-usage-additional.md** - Extended Copilot usage scenarios
- **Seed.md** - Project initialization and setup documentation

### templates/

Implementation guides and technical documentation:

- **ASCII_TABLE_ALIGNMENT_GUIDELINES.md** - Markdown table formatting standards
- **TABLE_ALIGNMENT_IMPLEMENTATION.md** - Technical implementation of table alignment rules
- **WIREFRAME_VALIDATION_IMPLEMENTATION.md** - Wireframe validation system documentation
- **`MCP_Integration_Guide.md`** - Model Context Protocol integration guide
- **`MCP_Enhancement_Summary.md`** - Summary of MCP enhancements

### 🤖 Agents
The `agents/` directory contains definitions for specialized AI agents:
- **`System-Tester.md`** - Automated testing agent
- **`Code-Reviewer.md`** - Code review agent
- **`System-Analyst.md`** - System analysis agent
- **`Security-Reviewer.md`** - Security review agent
- **`Architect.md`** - Architecture design agent
- **`Project-Coordinator.md`** - Project coordination agent
- **`Business-Analyst.md`** - Business analysis agent
- **`Automated-Tester.md`** - Automated testing workflows

### 📊 Diagrams
The `diagrams/` directory contains system architecture diagrams:
- **`Deployment-Diagram.md`** - System deployment architecture
- **`Sequence-Diagram.md`** - Process sequence flows
- **`ER-Diagram.md`** - Entity relationship diagrams
- **`Use-Case-Diagram.md`** - System use cases
- **`Context-Diagram.md`** - System context and boundaries
- **`Class-Diagram.md`** - Object-oriented design diagrams
- **`State-Machine-Diagram.md`** - State transition diagrams
- **`Container-Diagram.md`** - Container architecture
- **`Component-Diagram.md`** - Component relationships
- **`Data-Flow-Diagram.md`** - Data flow processes
- **`Network-Architecture-Diagram.md`** - Network topology

### 🎯 Prompts
The `prompts/` directory contains structured prompts for AI interactions:
- **`brainstorm.prompt.md`** - Brainstorming sessions
- **`analyze.prompt.md`** - Analysis workflows
- **`implement.prompt.md`** - Implementation guidance
- **`test.prompt.md`** - Testing procedures
- **`review.prompt.md`** - Review processes

### 📋 Templates
The `templates/` directory contains reusable templates:

#### Documentation Templates
- **`High-Level-Architecture.md`** - Architecture documentation template
- **`Analysis-and-Design.md`** - Analysis and design template
- **`Software-Requirements-Specification.md`** - Requirements specification template
- **`User-Story.md`** - User story template
- **`Task-Planning.md`** - Task planning template

#### Review Templates
- **`Security-Review-Report.md`** - Security review template
- **`Code-Review-Report.md`** - Code review template

#### Testing Templates
- **`Test-Case.md`** - Test case template
- **`Traceability-Matrix.md`** - Requirements traceability template

#### Wireframe Templates (Legacy - moved to scripts/)
- **`WIREFRAME_STANDARDS.md`** - Template version of wireframe standards
- **`WIREFRAME_ALIGNMENT_ALGORITHM.md`** - Wireframe alignment algorithms
- **`WIREFRAME_INTEGRATION_COMPLETE.md`** - Integration completion template
- **`WIREFRAME_AUTOMATION_README.md`** - Automation setup template

#### Guidelines
- **`ASCII_TABLE_ALIGNMENT_GUIDELINES.md`** - Table formatting guidelines
- **`MERMAID_SYNTAX_GUIDELINES.md`** - Mermaid diagram syntax guide

### 📝 Tasks
The `tasks/` directory contains project management:
- **`Brainstorm.md`** - Brainstorming tasks and outcomes

## 🔄 Organization Principles

### Location Guidelines
- **Scripts and Tools**: All executable files (`.sh`, `.py`) belong in `../scripts/`
- **Documentation**: Project-wide documentation belongs in `.github/`
- **Templates**: Reusable templates and examples belong in `.github/templates/`
- **Configuration**: Git hooks and automation config belongs in `../scripts/`

### Cross-References
- Active wireframe validation tools are in `../scripts/`
- Current wireframe standards are at `../scripts/wireframe_standards.md`
- Implementation documentation is in `../scripts/`

## 🎯 Usage

### For Team Members
1. Use templates from `templates/` for creating new documentation
2. Reference agents in `agents/` for specialized AI assistance
3. Follow prompts in `prompts/` for structured AI interactions
4. Refer to diagrams in `diagrams/` for system understanding

### For Development
1. Use `../scripts/` for all automation and validation
2. Reference templates for consistent documentation
3. Follow the organization principles for new files

### For Project Management
1. Use task templates for planning
2. Reference agent definitions for role assignments
3. Use review templates for quality assurance

---

**Note**: This directory structure ensures clean separation between:
- **Executable tools** (in `../scripts/`)
- **Documentation and templates** (in `.github/`)
- **Project code** (in project root and subdirectories)

For wireframe validation and automation, see `../scripts/README.md`.
