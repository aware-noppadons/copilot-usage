# Templates Directory

This directory contains templates and guidelines to ensure consistent, high-quality documentation across the multi-agent copilot project.

## Template Files

### 1. Mermaid Diagram Template (`mermaid_template.md`)
- **Purpose**: Provides safe, error-free Mermaid diagram patterns
- **Key Features**:
  - Prevents parse errors by avoiding problematic syntax
  - Standard templates for common diagram types
  - Best practices for node naming and styling
  - Examples of system architecture, container diagrams, sequence diagrams, ERDs, and state machines

### 2. ASCII Wireframe Template (`ascii_wireframe_template.md`)
- **Purpose**: Ensures ASCII-only wireframes for maximum compatibility
- **Key Features**:
  - Comprehensive ASCII symbol library
  - Replaces Unicode emoticons with ASCII equivalents
  - Standard layouts for forms, dashboards, mobile views
  - Component library for reusable UI elements

### 3. Documentation Quality Guidelines (`documentation_quality_guidelines.md`)
- **Purpose**: Comprehensive quality assurance framework
- **Key Features**:
  - Quality checklists for validation
  - Common issues and solutions
  - Automated validation scripts
  - CI/CD integration guidelines

## Quick Reference

### ASCII Symbol Set (Replaces Emoticons)
```
Status Indicators:
[*] = Success/Active (replaces 🟢)
[!] = Warning/Attention (replaces 🟡)
[X] = Error/Problem (replaces 🔴)

Interactive Elements:
[ ] = Unchecked checkbox
[x] = Checked checkbox
( ) = Unselected radio
(*) = Selected radio
[Button] = Clickable button
<Input> = Text input field

Content Types:
[D] = Document (replaces 📄)
[U] = User (replaces 👤)
[S] = Settings (replaces ⚙️)
[L] = Link (replaces 🔗)
```

### Mermaid Safe Patterns
```mermaid
graph TB
    %% Safe node naming (no parentheses)
    DATABASE[PostgreSQL Database]  ✅
    API_SERVER[Express API Server]  ✅
    
    %% Avoid these patterns
    %% DATABASE[PostgreSQL (Database)]  ❌ Parse error
    %% API_SERVER[Express (API) Server]  ❌ Parse error
```

## Usage Guidelines

### For New Documentation
1. Start with the appropriate template
2. Follow the symbol conventions
3. Validate before committing
4. Include symbol legend when needed

### For Existing Documentation
1. Review against quality guidelines
2. Fix any violations found
3. Update to use standard symbols
4. Test rendering across systems

### Quality Validation
```bash
# Check for Unicode violations
grep -E "🟢|🟡|🔴|❌|✅|⚠️|📱|💻|🔗|📄|👤|⚙️" *.md

# Validate Mermaid syntax
mmdc -i diagram.mmd -o /dev/null --dry-run

# Check ASCII compliance
grep -P "[^\x00-\x7F]" wireframe.md
```

## Integration with Development Workflow

### Pre-Commit Hooks
- Validate Mermaid diagram syntax
- Check for Unicode violations in wireframes
- Ensure ASCII compliance in documentation

### CI/CD Pipeline
- Automated quality checks
- Documentation rendering tests
- Cross-platform compatibility validation

### Code Review Process
- Check adherence to templates
- Validate symbol usage
- Ensure quality guidelines followed

## Benefits

### Consistency
- Standardized symbols across all documentation
- Consistent diagram styling and structure
- Unified approach to wireframe creation

### Compatibility
- ASCII-only wireframes work everywhere
- Mermaid diagrams render without parse errors
- Documentation accessible across all systems

### Maintainability
- Clear guidelines for future updates
- Automated validation prevents regressions
- Templates evolve with project needs

### Quality Assurance
- Proactive prevention of common issues
- Comprehensive validation framework
- Continuous improvement process

## Version History

- **v1.0** (Initial): Created after fixing Mermaid parse errors and Unicode emoticon issues
- Templates created to prevent recurrence of documentation quality issues
- Comprehensive symbol replacement system established
- Quality assurance framework implemented

## Contributing

When updating templates:
1. Test changes thoroughly across different systems
2. Update all related documentation
3. Validate with existing projects
4. Update this README with changes

For questions or suggestions about these templates, please refer to the project documentation or contact the development team.
