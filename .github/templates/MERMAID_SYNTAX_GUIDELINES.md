# Mermaid Diagram Syntax Guidelines

## Issue Resolution Summary

**Date:** August 10, 2025  
**Issue:** Parse errors in Mermaid diagrams due to improper edge label syntax  
**Context:** This guideline addresses common syntax issues found in architecture documentation

**Common problematic patterns:**
- Missing quotes in edge labels containing special characters
- Inconsistent node naming conventions  
- Improper handling of spaces in labels
- Missing proper escaping for special characters
- Complex labels without proper quoting

## Root Cause

Mermaid diagrams with multi-line edge labels containing HTML `<br/>` tags were causing parse errors when not properly quoted.

**Problematic Syntax:**
```mermaid
A -->|Uses web browser<br/>[HTTPS]| B
```

**Error:** Parse error on lines containing unquoted edge labels with `<br/>` tags.

## Solution

**Correct Syntax:**
```mermaid
A -->|"Uses web browser<br/>[HTTPS]"| B
```

**Rule:** Always wrap edge labels in double quotes when they contain:
- HTML tags (especially `<br/>`)
- Multiple lines
- Special characters
- Brackets or other Mermaid syntax elements

## Prevention Guidelines

### For Manual Documentation Creation
1. **Always Quote Edge Labels:** When creating Mermaid diagrams with descriptive edge labels, wrap them in double quotes
2. **Test Diagrams:** Validate Mermaid syntax using online tools or VS Code Mermaid preview
3. **Consistent Formatting:** Use consistent formatting for all edge labels in a diagram

### For Automated Generation
1. **Template Updates:** Ensure any templates or code generating Mermaid diagrams automatically quote edge labels
2. **Validation:** Add Mermaid syntax validation to any automated document generation processes
3. **Code Review:** Review generated Mermaid diagrams for syntax compliance

## Examples

### ✅ Correct Syntax
```mermaid
graph TB
    User -->|"HTTPS requests<br/>Authentication required"| System
    System -->|"Database queries<br/>Read/Write operations"| Database
    System -->|"API calls<br/>Rate limited"| ExternalAPI
```

### ❌ Incorrect Syntax
```mermaid
graph TB
    User -->|HTTPS requests<br/>Authentication required| System
    System -->|Database queries<br/>Read/Write operations| Database
    System -->|API calls<br/>Rate limited| ExternalAPI
```

### ✅ Simple Labels (No Quotes Needed)
```mermaid
graph TB
    User -->|"Login"| System
    System -->|"Query"| Database
    System -->|"Response"| User
```

## Fixed Files Summary

### Container Diagrams
- **container_diagram.md:** Fixed 20+ edge labels with multi-line descriptions
- **container_diagram_mvp.md:** Fixed 8 edge labels and class definition spacing

### System Context Diagrams  
- **system_context.md:** Fixed 11 edge labels with system interactions
- **system_context_mvp.md:** Fixed 3 edge labels with API descriptions

### Integration Architecture
- **integration_architecture_mvp.md:** Fixed 13 edge labels with technical details

## Testing
All fixes have been applied and files should now render correctly in:
- GitHub Markdown preview
- VS Code Mermaid extensions
- Online Mermaid editors
- Documentation sites supporting Mermaid

## Future Considerations
1. Consider creating a Mermaid diagram linting tool
2. Add Mermaid syntax validation to CI/CD pipeline
3. Create standard templates with proper quoting examples
4. Document this guideline in project documentation standards
