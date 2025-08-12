# Wireframe Automation System

Comprehensive tooling for creating, validating, and maintaining perfectly aligned ASCII wireframes.

## 🎯 Overview

This system ensures 100% consistent wireframe alignment by:
- **Preventing** manual alignment errors through automation
- **Detecting** misalignment issues automatically  
- **Fixing** alignment problems with one command
- **Enforcing** standards through Git hooks and VS Code integration
- **⚠️ CRITICAL:** Detecting and preventing emoji/emoticon usage that breaks alignment

## 🚀 Quick Setup

**One-command installation:**
```bash
.github/templates/setup-wireframe-automation.sh
```

This installs:
- ✅ Git pre-commit hook for automatic validation
- ✅ VS Code tasks for wireframe operations
- ✅ Command-line tools for validation and fixing

## 🔧 Tools

### Command Line Interface

```bash
# Validate wireframes in a file
python3 .github/templates/wireframe_tools.py validate wireframes.md

# Fix alignment issues automatically
python3 .github/templates/wireframe_tools.py fix wireframes.md

# Check all wireframes in workspace
python3 .github/templates/wireframe_tools.py check-all
```

### VS Code Integration

Access via Command Palette (`Ctrl+Shift+P` / `Cmd+Shift+P`):
- **Tasks: Run Task** → **Validate Wireframes** - Check current file
- **Tasks: Run Task** → **Fix Wireframes** - Auto-fix current file  
- **Tasks: Run Task** → **Check All Wireframes** - Scan entire workspace
- **Tasks: Run Task** → **Create Aligned Wireframe** - Interactive creation

### Git Integration

**Automatic pre-commit validation:**
- ✅ Validates all staged `.md` files with wireframes
- ❌ Blocks commits with misaligned wireframes
- 🔧 Provides fix commands when issues found
- ⚡ Skip with `git commit --no-verify` (not recommended)

## 📏 Algorithm Rules

### 6-Rule Alignment System

1. **Fixed Border Width**: All border lines identical width
2. **Content Padding**: Content padded to match border width exactly
3. **Nested Component Alignment**: Inner width = parent_width - 4
4. **Width Calculation**: Calculate minimum required width first
5. **Validation**: All border chars (┐, ┤, │, ┘) at same position
6. **Inner Component Consistency**: Nested borders align vertically within same level

### Width Standards

| Width   | Use Case              | Example                    |
| ------- | --------------------- | -------------------------- |
| 60      | Simple forms, dialogs | Login forms, alerts        |
| 80      | Standard content      | Settings panels, profiles  |
| 100     | Complex layouts       | Multi-column forms         |
| 120     | Wide tables           | Data grids with 6+ columns |
| 132     | Extra-wide dashboards | Analytics, admin panels    |

## 🛠️ API Reference

### WireframeValidator Class

```python
from wireframe_tools import WireframeValidator

validator = WireframeValidator()

# Create aligned wireframe
content = ["Dashboard Header", "Navigation Menu", "Content Area"]
wireframe = validator.create_aligned_wireframe(content, target_width=80)

# Validate existing wireframe
analysis = validator.analyze_wireframe(wireframe_lines)
print(f"Valid: {analysis['is_valid']}")
print(f"Issues: {analysis['issues']}")

# Fix alignment issues
fixed_wireframe = validator.fix_wireframe_alignment(wireframe_lines)

# Process entire file
result = validator.validate_file("wireframes.md")
fix_result = validator.fix_file("wireframes.md")
```

### Core Functions

```python
def create_aligned_wireframe(content_lines: List[str], target_width: Optional[int] = None) -> List[str]:
    """Create properly aligned wireframe following the 6-rule algorithm"""

def fix_wireframe_alignment(wireframe_lines: List[str]) -> List[str]:
    """Fix alignment issues in existing wireframe"""

def analyze_wireframe(wireframe_lines: List[str]) -> Dict:
    """Analyze wireframe for alignment issues"""

def detect_wireframes(content: str) -> List[Tuple[int, int, List[str]]]:
    """Detect wireframe blocks in markdown content"""
```

## 🎨 Examples

### Simple Form (60 chars)
```
┌──────────────────────────────────────────────────────────┐
│ User Login                                               │
├──────────────────────────────────────────────────────────┤
│ Username: [____________________]                         │
│ Password: [____________________]                         │
│                                                          │
│                    [Login] [Cancel]                      │
└──────────────────────────────────────────────────────────┘
```

### Complex Dashboard (120 chars)
```
┌──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ Analytics Dashboard                                                                                                              │
├──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│ ┌──────────────────────────────────────────────────────┐ ┌─────────────────────────────────────────────────────────┐             │
│ │ Usage Metrics                                        │ │ Performance Stats                                       │             │
│ │ Total Users: 1,247                                   │ │ Avg Response: 150ms                                     │             │
│ │ Active Now:    156                                   │ │ Success Rate: 99.8%                                     │             │
│ └──────────────────────────────────────────────────────┘ └─────────────────────────────────────────────────────────┘             │
└──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘
```

## 🚨 Common Issues & Solutions

### ⚠️ CRITICAL ISSUE: Emojis/Emoticons Break Alignment
**Cause**: Unicode emojis have variable display widths but appear as single characters  
**Symptoms**: Wireframes appear misaligned despite looking correct in code  
**Examples**: 🏠 📊 ✅ ❌ 👥 📄 🔄 take 1.5-2 character spaces  

**Solution**: Replace ALL emojis with ASCII alternatives:
```
❌ │ 🏠 Dashboard   📊 Stats    │  ← BREAKS ALIGNMENT  
✅ │ [H] Dashboard  [*] Stats   │  ← PERFECT ALIGNMENT  
```

**Approved Alternatives:**
- 🏠 → `[H]` (Home)  
- 📊 → `[*]` (Stats)  
- ✅ → `[Y]` (Yes/Active)  
- ❌ → `[N]` (No/Error)  
- 👥 → `[U]` (Users)  

**See:** `.github/templates/WIREFRAME_STANDARDS.md` for complete mapping

### Issue: "Line width mismatch"
**Cause**: Manual character counting errors  
**Solution**: Use `fix` command or `create_aligned_wireframe()` function

### Issue: "Misaligned borders"
**Cause**: Inconsistent padding between lines  
**Solution**: Run `python3 wireframe_tools.py fix <file>`

### Issue: "Bracket mismatch"
**Cause**: Missing `]` in button/link elements  
**Solution**: Check content for `[button` vs `[button]` patterns

### Issue: "Inner component misalignment"
**Cause**: Nested components not following Rule 6  
**Solution**: Use algorithm's nested wireframe functions

## 📋 Validation Checklist

Before committing wireframes:

- [ ] ✅ Run `wireframe_tools.py validate` on file
- [ ] ✅ All lines have identical character count
- [ ] ✅ All border characters align vertically
- [ ] ✅ Brackets are properly matched `[` with `]`
- [ ] ✅ Inner components align within same level
- [ ] ✅ Cross-platform compatibility verified
- [ ] ✅ Algorithm functions used (not manual creation)

## 🔄 Workflow Integration

### Template Usage
When using templates with wireframe sections:
1. **Use algorithm functions** from `wireframe_tools.py`
2. **Validate immediately** after creation
3. **Fix automatically** if issues found
4. **Commit with confidence** - hooks will catch remaining issues

### Continuous Integration
Add to CI/CD pipeline:
```yaml
- name: Validate Wireframes
  run: python3 .github/templates/wireframe_tools.py check-all
```

### Code Reviews
Reviewers can focus on content and design rather than alignment precision.

## 🎓 Best Practices

1. **Always use the tools** - Don't count characters manually
2. **Validate early and often** - Check alignment as you create
3. **Trust the automation** - Let tools handle precision
4. **Fix promptly** - Address validation failures immediately
5. **Standard widths** - Use 60/80/100/120/132 character templates
6. **Test cross-platform** - Verify in terminal, VS Code, and GitHub

## 🔗 Related Documentation

- `WIREFRAME_ALIGNMENT_ALGORITHM.md` - Detailed algorithm specification
- `ASCII_TABLE_ALIGNMENT_GUIDELINES.md` - Table-specific guidelines  
- `User-Story.md` template - Wireframe creation guidelines
- `wireframes.md` - Reference examples with perfect alignment

## 📞 Support

If wireframe validation fails:
1. **Check the error message** - Usually provides specific fix instructions
2. **Use the fix command** - `python3 wireframe_tools.py fix <file>`
3. **Validate the result** - Ensure fix resolved all issues
4. **Report persistent issues** - May indicate algorithm edge cases

---

**Remember**: Perfect wireframe alignment is guaranteed when using these tools. Manual character counting is no longer necessary! 🎯
