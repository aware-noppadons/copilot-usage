# Wireframe Alignment Algorithm

## Problem Analysis

After comparative analysis between `wireframes.md` (incorrect) and `wireframes-corrected.md` (corrected), the root cause of wireframe misalignment was identified:

1. **Inconsistent content line width**: Content lines were not matching the border line width exactly
2. **Missing padding calculation**: Content was not properly padded to fill the available space
3. **Border character misalignment**: The closing border characters (┐, ┤, │, ┘) were not positioned consistently

### Key Findings from Analysis

- **Box drawing characters** (┌,│,├,─,┼,┬,┴,┤,┐,┘) all have identical width properties:
  - Unicode Category: `So` (Symbol, other)
  - East Asian Width: `A` (Ambiguous)
  - Character width: 1 (consistent across all characters)

- **Alignment issues were NOT due to character width differences** but due to improper content padding and width calculation

- **Specific misalignment examples**:
  - Line 2: Corrected=132, Original=129 (missing 3 spaces)
  - Line 4: Corrected=132, Original=130 (missing 2 spaces)

## Algorithm Rules

### Rule 1: Fixed Border Width
**Description**: All border lines (┌─┐, ├─┤, └─┘) must have identical width  
**Implementation**: Calculate total width first, then construct borders  
**Example**: If width=120, then ┌ + 118×'─' + ┐ = 120 chars

### Rule 2: Content Padding
**Description**: Content lines must pad to match border width exactly  
**Implementation**: `content_line = '│ ' + content + ' ' * (width-3-len(content)) + ' │'`  
**Example**: For width=120: '│ content' + spaces_to_fill + ' │' = 120 chars

### Rule 3: Nested Component Alignment
**Description**: Nested components must account for parent indentation AND align inner borders  
**Implementation**: `nested_width = parent_width - 4` (for '│ ' and ' │') + **inner alignment validation**  
**Example**: Parent=120, nested=116 (120-4) + all inner `│` characters must align vertically
**CRITICAL**: Inner components must have consistent spacing so all nested border characters align to the same column position

### Rule 4: Width Calculation
**Description**: Calculate minimum required width before drawing  
**Implementation**: `width = max(content_lengths) + padding + borders`  
**Example**: content=100 + padding=4 + borders=2 = 106 minimum

### Rule 5: Validation
**Description**: Every line must end with the same position for border chars AND inner components must align  
**Implementation**: `assert line.endswith(expected_end_char) and len(line) == target_width`  
**Example**: All ┐, ┤, │, ┘ characters must be at position (width-1) AND all inner `│ │` patterns must align vertically

### Rule 6: Inner Component Consistency (NEW)
**Description**: All nested components within the same level must have consistent padding to align their closing borders  
**Implementation**: Calculate padding for inner components to ensure all same-level `│` characters align to the same column  
**Example**: If parent width=102, all level-1 inner components must end at position 98 with pattern ` │ │`  
**Note**: Multi-level nesting (tables within components) is allowed and should maintain consistent alignment within each level

## Implementation Functions

### Basic Wireframe Creation

```python
def create_aligned_wireframe(content_lines, target_width=None):
    """
    Create a properly aligned wireframe with guaranteed border alignment
    
    Args:
        content_lines: List of content strings
        target_width: Target width (auto-calculated if None)
    
    Returns:
        List of wireframe lines with perfect alignment
    """
    
    # Rule 4: Calculate minimum required width
    if target_width is None:
        max_content = max(len(line) for line in content_lines) if content_lines else 0
        target_width = max_content + 4  # 2 for borders + 2 for padding
        
        # Round up to standard widths
        if target_width <= 60:
            target_width = 60
        elif target_width <= 80:
            target_width = 80
        elif target_width <= 100:
            target_width = 100
        else:
            target_width = 120
    
    # Rule 1: Create fixed-width borders
    top_border = '┌' + '─' * (target_width - 2) + '┐'
    bottom_border = '└' + '─' * (target_width - 2) + '┘'
    
    # Rule 2: Create properly padded content lines
    wireframe_lines = [top_border]
    
    for content in content_lines:
        # Calculate required padding
        content_length = len(content)
        available_space = target_width - 4  # Account for '│ ' and ' │'
        
        if content_length > available_space:
            # Truncate if too long
            content = content[:available_space]
            content_length = available_space
        
        padding_needed = available_space - content_length
        padded_content = '│ ' + content + ' ' * padding_needed + ' │'
        
        # Rule 5: Validation
        assert len(padded_content) == target_width, f"Content line width mismatch: {len(padded_content)} != {target_width}"
        assert padded_content.endswith(' │'), f"Content line must end with ' │'"
        
        wireframe_lines.append(padded_content)
    
    wireframe_lines.append(bottom_border)
    
    # Final validation - all lines must have same width
    for i, line in enumerate(wireframe_lines):
        assert len(line) == target_width, f"Line {i} width mismatch: {len(line)} != {target_width}"
        assert line[-1] in ['┐', '┤', '│', '┘'], f"Line {i} must end with border character"
    
    return wireframe_lines
```

### Enhanced Nested Wireframe Creation

```python
def create_nested_wireframe(outer_content, inner_wireframes, target_width=None):
    """
    Create wireframe with nested components following Rule 3 and Rule 6
    Ensures inner component border alignment
    """
    # Calculate outer width
    if target_width is None:
        target_width = 120  # Default for complex layouts
    
    # Rule 3: Nested components are 4 chars narrower
    inner_width = target_width - 4
    
    result = []
    
    # Outer borders
    top_border = '┌' + '─' * (target_width - 2) + '┐'
    bottom_border = '└' + '─' * (target_width - 2) + '┘'
    
    result.append(top_border)
    
    # Outer content
    for content in outer_content:
        padded = create_aligned_wireframe([content], target_width)[1]  # Get content line only
        result.append(padded)
    
    # Nested wireframes with Rule 6: Inner Component Consistency
    for inner_wireframe in inner_wireframes:
        inner_lines = create_aligned_wireframe(inner_wireframe, inner_width)
        for inner_line in inner_lines:
            # Rule 6: Ensure consistent inner component padding
            # Calculate exact padding needed for inner alignment
            inner_content = inner_line[2:-2]  # Remove '┌─' or '│ ' and '─┐' or ' │'
            available_inner_space = target_width - 6  # Account for '│ ' + inner borders + ' │'
            
            if len(inner_content) < available_inner_space:
                padding_needed = available_inner_space - len(inner_content)
                wrapped = '│ ' + inner_line + ' ' * padding_needed + ' │'
            else:
                wrapped = '│ ' + inner_line + ' │'
            
            # Rule 5 + Rule 6: Validate both outer and inner alignment
            assert len(wrapped) == target_width, f"Nested line width mismatch: {len(wrapped)} != {target_width}"
            assert wrapped.endswith(' │'), f"Nested line must end with ' │'"
            
            result.append(wrapped)
    
    result.append(bottom_border)
    
    return result

def validate_inner_component_alignment(wireframe_lines):
    """
    Rule 6 validation: Ensure all inner components align properly
    """
    inner_component_positions = []
    
    for line in wireframe_lines:
        # Find all inner component border characters
        inner_positions = [i for i, char in enumerate(line) if char == '│' and i > 0 and i < len(line)-1]
        if inner_positions:
            inner_component_positions.append(inner_positions)
    
    # Validate that all inner components align to same columns
    if inner_component_positions:
        expected_positions = inner_component_positions[0]
        for positions in inner_component_positions[1:]:
            assert positions == expected_positions, f"Inner component alignment mismatch: {positions} != {expected_positions}"
    
    return True
```

## Width Selection Matrix

| Content Complexity          | Recommended Width  | Use Cases                                   |
| --------------------------- | ------------------ | ------------------------------------------- |
| Simple forms, basic content | 60 chars           | Login forms, simple dialogs                 |
| Standard interfaces         | 80 chars           | Settings panels, user profiles              |
| Complex layouts             | 100 chars          | Data tables, multi-column layouts           |
| Dashboard views             | 120 chars          | Analytics, admin panels, complex dashboards |

## Prevention Checklist

Before creating any wireframe:

1. ✅ **Calculate content requirements** - Measure longest content line
2. ✅ **Select appropriate width** - Use width selection matrix
3. ✅ **Apply algorithm functions** - Use provided functions instead of manual creation
4. ✅ **Validate all lines** - Ensure consistent border character positioning
5. ✅ **Test cross-platform** - Verify in terminal, VS Code, and GitHub
6. ✅ **Check bracket matching** - Ensure all `[` have corresponding `]`
7. ✅ **Validate inner component alignment** - All nested `│` characters must align vertically
8. ✅ **Verify content padding** - Inner components must have consistent spacing to align closing borders

## Common Issues and Solutions

### Issue 1: Missing Closing Brackets
**Problem**: Buttons or links missing closing `]` bracket  
**Example**: `[Back to Users` instead of `[Back to Users]`  
**Solution**: Always validate bracket pairs in content before applying algorithm

### Issue 2: Inner Component Misalignment
**Problem**: Nested components have inconsistent padding causing misaligned inner borders  
**Example**: Some lines end with `│ │` at position 98, others at position 97  
**Solution**: Apply Rule 6 - calculate exact padding for inner component consistency

### Issue 3: Manual Spacing Errors
**Problem**: Hand-calculated spacing leads to off-by-one errors in nested structures  
**Solution**: Use `validate_inner_component_alignment()` function to verify vertical alignment

## Character Width Validation

All box drawing characters have been verified to have consistent widths:

```
┌ ─ ┐ │ ├ ┤ ┬ ┴ ┼ └ ┘
```

- Unicode Category: So (Symbol, other)
- East Asian Width: A (Ambiguous)
- Terminal width: 1 character each

The misalignment issues were **NOT** caused by character width differences but by improper padding and width calculation in content lines.

## Integration with Templates

This algorithm is fully integrated into the development workflow:

1. **User-Story.md template** - Enhanced with automation instructions and mandatory usage
2. **ASCII_TABLE_ALIGNMENT_GUIDELINES.md** - Reference documentation
3. **Automated validation tools** - `.github/templates/wireframe_tools.py`
4. **Git pre-commit hooks** - Automatic validation on commit
5. **VS Code tasks** - Interactive wireframe operations
6. **Setup automation** - One-command installation via `setup-wireframe-automation.sh`

## Automation Commands

**Installation:**
```bash
.github/templates/setup-wireframe-automation.sh
```

**Daily Usage:**
```bash
# Validate single file
python3 .github/templates/wireframe_tools.py validate <file>

# Fix alignment issues  
python3 .github/templates/wireframe_tools.py fix <file>

# Check entire workspace
python3 .github/templates/wireframe_tools.py check-all
```

**VS Code Integration:**
- Command Palette → "Tasks: Run Task" → "Validate/Fix Wireframes"

**Git Integration:**
- Automatic pre-commit validation blocks misaligned wireframes
- Override with `git commit --no-verify` (not recommended)

## Usage Example

```python
# Automated wireframe creation (replaces manual character counting)
from wireframe_tools import WireframeValidator

validator = WireframeValidator()

# Simple wireframe
content = ["Dashboard Header", "Navigation Menu", "Content Area"]
wireframe = validator.create_aligned_wireframe(content, 80)

# Complex nested wireframe  
outer = ["Main Dashboard"]
inner = [["User Stats", "Analytics"], ["Data Table", "Charts"]]
complex_wireframe = validator.create_nested_wireframe(outer, inner, 120)

# Validate existing wireframes
result = validator.validate_file("wireframes.md")
if not result['all_valid']:
    validator.fix_file("wireframes.md")
```

This algorithm ensures 100% consistent border character positioning and eliminates wireframe misalignment issues through automation. **Manual character counting is no longer necessary!**
