# ASCII Table Alignment Guidelines

## Issue Resolution Summary

**Date:** August 10, 2025 (Updated)  
**Issue:** Misaligned ASCII tables in wireframe documentation causing poor readability  
**Context:** This guideline addresses common ASCII table alignment issues found in documentation

**Common issues addressed:**
- Inconsistent column widths and spacing in wireframe tables
- Misaligned table borders and separators
- Improper padding in table cells causing readability problems
- Variable width columns without proper justification
- `.github/templates/User-Story.md` - Enhanced with proper table examples

**Latest Updates:**
- Standardized data table column proportions for UI layouts
- Improved pagination alignment and spacing guidelines
- Enhanced wireframe-specific guidelines with UI standards
- Added realistic data examples and status icon consistency rules

## Root Cause

ASCII art tables in wireframe mockups had inconsistent column widths between header rows and data rows, making them difficult to read and unprofessional-looking. **Critical Issue:** Emoji characters (🟢🟡🔴○● 📊 🏠 ✅ ❌ 👥 etc.) have different visual widths than regular ASCII characters, causing significant misalignment.

**CRITICAL RULE: NO EMOTICONS/EMOJIS IN WIREFRAMES**

**❌ Prohibited:** 🏠 🔄 📊 👥 📄 📋 📈 ✅ ❌ ☰ 📧 🐙 🤔 😊 😐 🔔 🔍 📝 💭 ⚡ 📱 💡
**✅ Use Instead:** [H] [R] [*] [U] [P] [I] [T] [Y] [N] [M] [@] [G] [?] [E] [!] [S] [D] [A] [O]

**Solution Implemented:** Replaced all emoji with text-based indicators in brackets [●][!][○][X][#] for consistent single-character width alignment.

**Problematic Example:**
```
│ │ ┌────┬──────────────┬─────────────────┬─────────────┬────────┬─────────┐ │ │
│ │ │Name│Email         │GitHub Username  │Seat Status  │Usage % │Expires │ │ │
│ │ ├────┼──────────────┼─────────────────┼─────────────┼────────┼─────────┤ │ │
│ │ │John│john@comp.com │john_dev         │[●] Active       │ 85.2%  │Dec 2025│ │ │
```

**Issues:**
- Column widths don't match between header and data
- Text-based status indicators [●] provide perfect alignment
- Status column appears properly sized with bracket notation

**New Solution (Text-Based Indicators):**
```
│ ┌───────────────────┬─────────────────────┬───────────────────┬───────────────┬─────────┬─────────┐ │
│ │Name               │Email                │GitHub Username    │Seat Status    │Usage %  │Expires  │ │
│ │ ▲▼                │ ▲▼                  │ ▲▼                │ ▲▼            │ ▲▼      │ ▲▼      │ │
│ ├───────────────────┼─────────────────────┼───────────────────┼───────────────┼─────────┼─────────┤ │
│ │John Doe           │john@comp.com        │john_dev           │[●] Active     │  85.2%  │Dec 2025 │ │
│ │Mary Smith         │mary@comp.com        │mary_design        │[●] Active     │  92.1%  │Dec 2025 │ │
│ │Bob Johnson        │bob@comp.com         │bob_backend        │[!] Expiring   │  45.3%  │Nov 2025 │ │
│ └───────────────────┴─────────────────────┴───────────────────┴───────────────┴─────────┴─────────┘ │
│                                                                   [< Prev] [1] [2] [3] [Next >]     │
```

**Improvements:**
- **Text-Based Indicators**: Consistent [●][!][○] characters for perfect alignment
- **Consistent Spacing**: All columns properly aligned between header and data
- **Professional Layout**: Clean, structured presentation matching real UI
- **Cross-Platform Compatible**: Renders consistently across terminal, GitHub, VS Code

## ASCII Table Best Practices

### 1. Column Width Consistency
**Rule:** Ensure all rows in a table use the same column widths.

### 2. Status Indicator Standards
**Rule:** Use text-based indicators in brackets for consistent alignment.

**Standard Indicators:**
- `[●]` - Active/Success/Healthy  
- `[!]` - Warning/Attention/Expiring
- `[○]` - Inactive/Disabled
- `[X]` - Error/Failed/Blocked
- `[#]` - Processing/Pending/Unknown

### 3. Nested Wireframe Layout
**Rule:** Ensure nested components have proper spacing and alignment.

**Wide Layout Pattern (For Complex Dashboards with Large Data Tables):**
```
┌──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ Main Container (Wide Format - 105+ chars)                                                                            │
├──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                                                      │
│ ┌─────────────────────────────────────────────────────────────────────────┐                                          │
│ │ Nested Component 1 (75% width)                                          │                                          │
│ └─────────────────────────────────────────────────────────────────────────┘                                          │
│                                                                                                                      │
│ ┌─────────────────────────────────────────────────────────────────────────────────────────────────────┐              │
│ │ Full-width Data Table Component (needed for 6+ columns)                                             │              │
│ └─────────────────────────────────────────────────────────────────────────────────────────────────────┘              │
│                                                                                                                      │
└──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘
```

## Width Selection Guidelines

**CRITICAL: Calculate optimal width before creating wireframes**

Choose the appropriate format based on content complexity:

### Width Standards:
- **60 characters**: Simple dialogs, basic forms, confirmation boxes
- **80 characters**: Standard content, moderate data tables (2-4 columns)
- **100 characters**: Complex layouts, side-by-side components, charts
- **120 characters**: Wide data tables with 6+ columns, detailed dashboards

### Content Analysis Examples:

**60-char Example (Simple Dialog):**
```
┌──────────────────────────────────────────────────────────┐
│ Confirm Delete                                           │
├──────────────────────────────────────────────────────────┤
│                                                          │
│ Are you sure you want to delete this user?               │
│                                                          │
│                  [Cancel] [Delete]                       │
└──────────────────────────────────────────────────────────┘
```

**80-char Example (Standard Layout):**
```
┌──────────────────────────────────────────────────────────────────────────────────────────────────┐
│ User Settings                                                    [Save] [Cancel]                 │
├──────────────────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                                  │
│ ┌──────────────────────────────────────────────────────────────────────────────┐                 │
│ │ Profile Information                                                          │                 │
│ │ Name: [John Doe                    ] Email: [john@company.com           ]    │                 │
│ │ Role: [Developer ▼                 ] Dept:  [Engineering ▼              ]    │                 │
│ └──────────────────────────────────────────────────────────────────────────────┘                 │
│                                                                                                  │
└──────────────────────────────────────────────────────────────────────────────────────────────────┘
```

**100-char Example (Complex Layout):**
```
┌──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ Analytics Dashboard                                                                             [Export] [Settings]  │
├──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                                                      │
│ ┌───────────────────────────────────────┐ ┌─────────────────────────────────────────────────────┐                    │
│ │ Usage Chart                           │ │ Department Statistics                               │                    │
│ │   100% ┌────────────────────────────┐ │ │ Engineering: ████████████████████ 78%               │                    │
│ │    80% │        ████████████████    │ │ │ Design:      ████████████ 65%                       │                    │
│ │    60% │    ████            ████    │ │ │ Product:     ████████ 52%                           │                    │
│ │    40% │████                    ████│ │ │ QA:          ████ 41%                               │                    │
│ │        └────────────────────────────┘ │ │                                                     │                    │
│ └───────────────────────────────────────┘ └─────────────────────────────────────────────────────┘                    │
│                                                                                                                      │
└──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘
```

**120-char Example (Wide Data Table):**
```
┌──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ User Management - Full Details View                                                                                     [Export]     │
├──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│ ┌────────────────┬─────────────────────────┬──────────────────┬─────────────────┬───────────┬───────────┬──────────────────────────┐ │
│ │ Name           │ Email                   │ GitHub Username  │ Seat Status     │ Usage %   │ Expires   │ Actions                  │ │
│ ├────────────────┼─────────────────────────┼──────────────────┼─────────────────┼───────────┼───────────┼──────────────────────────┤ │
│ │ John Doe       │ john@company.com        │ john_dev         │ [●] Active      │   85.2%   │ Dec 2025  │ [View][Edit][Deactivate] │ │
│ │ Mary Smith     │ mary@company.com        │ mary_design      │ [●] Active      │   92.1%   │ Dec 2025  │ [View][Edit][Deactivate] │ │
│ │ Bob Johnson    │ bob@company.com         │ bob_backend      │ [!] Expiring    │   45.3%   │ Nov 2025  │ [View][Edit][Extend]     │ │
│ └────────────────┴─────────────────────────┴──────────────────┴─────────────────┴───────────┴───────────┴──────────────────────────┘ │
└──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘
```

**CRITICAL RULE:** All nested components within the same wireframe MUST use consistent width patterns. Mixing wide and narrow components causes misalignment.

## Common Misalignment Issues and Prevention

### Issue 1: Mixed Component Widths
**Problem:** Some components use wide format (105+ chars) while others use narrow format (75 chars) in same wireframe
**Example of WRONG approach:**
```
│ ┌─────────────────────────────────────────────────────────────────────────────────────────────────────┐ │
│ │ Wide Component                                                                                      │ │
│ └─────────────────────────────────────────────────────────────────────────────────────────────────────┘ │
│ ┌─────────────────────────────────────────────────┐                             │
│ │ Narrow Component                                │                             │
│ └─────────────────────────────────────────────────┘                             │
```

**Solution:** Use consistent width for ALL components:
```
│ ┌─────────────────────────────────────────────────────────────────────────────────────────────────────┐ │
│ │ Wide Component                                                                                      │ │
│ └─────────────────────────────────────────────────────────────────────────────────────────────────────┘ │
│ ┌─────────────────────────────────────────────────────────────────────────────────────────────────────┐ │
│ │ Also Wide Component                                                                                 │ │
│ └─────────────────────────────────────────────────────────────────────────────────────────────────────┘ │
```

### Issue 2: Inconsistent Right Margin
**Problem:** Components have different right margins due to inconsistent spacing
**Solution:** Always maintain exactly the same character count for the right margin space

### Issue 3: Manual Character Counting Errors
**Problem:** Manually counting characters leads to off-by-one errors
**Solution:** Use algorithmic approach from WIREFRAME_ALIGNMENT_ALGORITHM.md

## Wireframe Alignment Algorithm

**CRITICAL**: Always use the algorithmic approach to prevent misalignment:

### Algorithm Rules (from WIREFRAME_ALIGNMENT_ALGORITHM.md)

1. **Fixed Border Width**: All border lines must have identical width
2. **Content Padding**: Content lines must pad to match border width exactly  
3. **Nested Alignment**: Nested components = parent_width - 4
4. **Width Calculation**: Calculate minimum required width before drawing
5. **Validation**: Every line must end with same position for border chars (┐, ┤, │, ┘)

### Implementation Functions

```python
def create_aligned_wireframe(content_lines, target_width=None):
    # Auto-calculate width based on content
    if target_width is None:
        max_content = max(len(line) for line in content_lines) if content_lines else 0
        target_width = max_content + 4
        # Round to standard: 60, 80, 100, or 120
        
    # Create borders: '┌' + '─' * (width-2) + '┐'
    # Pad content: '│ ' + content + spaces + ' │'
    # Validate: assert len(line) == target_width
```

**Root Cause Analysis**: Misalignment was NOT due to character width differences (all box drawing characters have width=1) but due to improper content padding and width calculation.

### 4. Content Alignment
**Rule:** Align content consistently within columns.

**Standards:**
- **Text columns:** Left-aligned with right padding
- **Numeric columns:** Right-aligned with left padding  
- **Status columns:** Center-aligned when possible
- **Headers:** Match data alignment or center

### 3. Table Structure
**Components:**
```
┌─────────────┬─────────────┬─────────────┐  ← Top border                       
│ Header 1    │ Header 2    │ Header 3    │  ← Header row                       
├─────────────┼─────────────┼─────────────┤  ← Header separator                 
│ Data 1      │ Data 2      │ Data 3      │  ← Data rows                        
│ Data 4      │ Data 5      │ Data 6      │  ← Data rows                        
└─────────────┴─────────────┴─────────────┘  ← Bottom border                    
```

### 4. Character Usage
**Border Characters:**
- `┌┬┐` - Top border (corners and T-junctions)
- `├┼┤` - Middle separators
- `└┴┘` - Bottom border
- `│` - Vertical separators
- `─` - Horizontal lines

**Alternative Simple Style:**
- `+` - All corners and junctions
- `|` - Vertical separators  
- `-` - Horizontal lines

### 5. Text-Based Status Guidelines

**Preferred Approach:** Use ASCII text indicators instead of emoji for consistent alignment.

**Text-Based Status Template:**
```
┌──────────────────────────────────────────────────────────────────────────────┐
│ ame             │Email                │Status           │                    │
├──────────────────────────────────────────────────────────────────────────────┤
│ ohn Doe         │john@company.com     │[●] Active                            │
│ ane Smith       │jane@company.com     │[○] Inactive                          │
│ ob Johnson      │bob@company.com      │[!] Warning                           │
└──────────────────────────────────────────────────────────────────────────────┘
```

**Benefits:**
- Consistent single-character width
- Universal platform compatibility  
- No visual width compensation needed
- Clear, professional appearance

**Emoji Alternative (Use Only When Necessary):**
If emoji must be used, follow these compensation rules:

**Emoji Width Guidelines:**
```
[●] [!] [○] - Text-based indicators (1 character width each)
▲ ▼         - Arrow symbols (1 character width)
```

**Solutions:**
1. **Use Text-Based Indicators**: Replace emoji with bracket notation [●][!][○]
2. **Test Across Platforms**: Verify in terminal, GitHub, VS Code, documentation sites
3. **Consistent Patterns**: Use standardized text indicators throughout wireframes
4. **Professional Appearance**: Bracket notation looks more technical/professional

## Testing Requirements

**ALGORITHM-FIRST APPROACH**: Before creating any wireframe:

1. **Use Algorithm Functions**: Always use `create_aligned_wireframe()` and `create_nested_wireframe()` functions
2. **Validate Border Characters**: Ensure all ┐, ┤, │, ┘ characters align to the same position
3. **Width Consistency**: All border lines must have identical character count
4. **Cross-Platform Testing**: Verify in terminal, VS Code, and GitHub
5. **Alignment Validation**: Use algorithm validation assertions

**Multi-Platform Testing:**
- Test in terminal (monospace font)
- Test in GitHub markdown preview  
- Test in VS Code markdown preview
- Test in documentation sites
- **NEW**: Validate using algorithm functions before manual creation

### 5. Spacing Guidelines
**Column Padding:**
- Minimum: 1 space on each side of content
- Recommended: 2 spaces for readability
- Maximum data length + 4 spaces total width

**Example Calculation:**
```
Column content: "Alice Johnson" (13 chars)
Recommended width: 13 + 4 = 17 chars
Display: "│ Alice Johnson    │" (17 chars between pipes)
```

## Implementation Guide

### For Manual Table Creation

# ASCII Table Alignment Guidelines

## Overview
This document provides standards for creating properly aligned ASCII tables in documentation, ensuring consistent appearance across different platforms and preventing misalignment issues caused by variable character widths.

## Root Cause of Misalignment
The primary cause of ASCII table misalignment is **inconsistent character widths**, particularly with emoji and Unicode symbols:
- **Text-based indicators** ([●][!][○]) provide consistent single-character alignment
- **ASCII characters** have consistent 1-character width across all platforms
- **Solution**: Use text-based indicators in brackets instead of emoji

## Key Alignment Principles

### 1. Text-Based Status Indicators (Recommended)
Use consistent ASCII characters in brackets for status indicators:
```
[●] Active    - Filled circle for active states
[○] Inactive  - Empty circle for inactive states  
[!] Warning   - Exclamation for warning/pending states
[X] Error     - X for error/failed states
[?] Unknown   - Question mark for unknown states
```

### 2. Column Width Standards
```
Name: max 16 chars → 19 width
Email: max 20 chars → 22 width  
Status with brackets: max 12 chars → 15 width
Status text-only: max 10 chars → 12 width
```

2. **Create Template:**
   ```
   ┌──────────────────┬──────────────────────┬────────────┐
   │ Header           │ Header               │ Header     │
   ├──────────────────┼──────────────────────┼────────────┤
   │                  │                      │            │
   └──────────────────┴──────────────────────┴────────────┘
   ```

3. **Fill Content with Padding:**
   ```
   │ Alice Johnson    │ alice@company.com    │ Active     │
   ```

### For Automated Generation

1. **Measure Content:**
   ```python
   def calculate_column_widths(data):
       widths = []
       for col_index in range(len(data[0])):
           max_width = max(len(str(row[col_index])) for row in data)
           widths.append(max_width + 4)  # Add padding
       return widths
   ```

2. **Generate Table:**
   ```python
   def create_ascii_table(headers, data):
       widths = calculate_column_widths([headers] + data)
       # Generate table with consistent widths
   ```

## Quality Checklist

Before finalizing any ASCII table, verify:

- [ ] **Column Alignment:** All rows use identical column widths
- [ ] **Content Padding:** Appropriate spacing around content
- [ ] **Border Consistency:** All border characters align properly
- [ ] **Readability:** Table is easy to scan and understand
- [ ] **Professional Appearance:** Clean, structured presentation

## Fixed Tables Summary

### MVP Wireframes (`wireframes_mvp.md`)

**Table 1: Dashboard Summary**
- **Location:** Lines 72-80
- **Fix:** Aligned Name, Email, Username, Status, Util% columns
- **Improvement:** 16/16/12/10/6 character widths with proper padding

**Table 2: Detailed Data View**  
- **Location:** Lines 100-109
- **Fix:** Standardized column widths for Name, Email, Username, Status, Expiry, Util%
- **Improvement:** 18/22/13/11/12/7 character widths with consistent spacing

### Business Analysis Wireframes (`wireframes.md`)

**Table 1: User Data Table**
- **Location:** Lines 74-81  
- **Fix:** Expanded column widths to accommodate full content
- **Improvement:** 18/18/17/13/8/9 character widths, changed "John" to "John Doe" for realistic data

## Testing and Validation

### Visual Validation
All fixed tables should display correctly in:
- Plain text editors (VS Code, Sublime, Vim)
- Markdown preview (GitHub, GitLab)
- Terminal displays (cat, less, more)
- Documentation sites (GitBook, Confluence)

### Automated Testing
Consider implementing:
- ASCII table linting tools
- Column width validation scripts  
- Visual regression testing for documentation
- Style guides compliance checking

## Future Prevention

### Documentation Standards
1. **Include ASCII table guidelines in project style guide**
2. **Provide templates for common table structures**
3. **Create helper tools or scripts for table generation**
4. **Review tables during documentation review process**

### Template Updates
- Update wireframe templates with proper table examples
- Include alignment guidelines in template comments
- Provide both simple and complex table examples

### Training
- Train team members on ASCII table best practices
- Include table formatting in documentation training
- Share examples of good vs. poor table formatting

## Wireframe-Specific Table Guidelines

### Interface Mockup Tables
When creating wireframes that represent actual user interfaces:

1. **Match Real Proportions**: Table column widths should reflect realistic data lengths
2. **Responsive Considerations**: Show how tables adapt across different screen sizes
3. **Interactive Elements**: Include sorting indicators (▲▼) and pagination controls
4. **Status Indicators**: Use consistent symbols (🟢●○🟡) for different states
5. **Spacing for Readability**: Ensure adequate padding between columns

### Column Width Standards for UI Tables
```
Name Column:        17-20 characters (accommodates full names)
Email Column:       20-25 characters (accommodates email addresses)  
Username Column:    12-15 characters (GitHub usernames)
Status Column:      10-12 characters (status text + icon)
Percentage Column:   8-10 characters (includes % symbol and padding)
Date Column:        10-12 characters (MMM YYYY or YYYY-MM-DD format)
```

### Pagination Alignment
```
Correct:
│                                               [< Prev] [1] [2] [3] [Next >]       │

Incorrect:
│                                                    [< Prev] [1][2][3] │
```

### Status Icon Consistency
**DEPRECATED:** Emoji icons cause alignment issues across platforms
```
🟢 Active     - AVOID: Green circle causes width problems
🟡 Warning    - AVOID: Yellow circle causes width problems  
🔴 Error      - AVOID: Red circle causes width problems
○ Inactive    - AVOID: Unicode circles inconsistent width
● Active      - AVOID: Unicode circles inconsistent width
```

**RECOMMENDED:** Text-based indicators ensure perfect alignment
```
[●] Active    - Use for active/healthy states
[○] Inactive  - Use for inactive/disabled states
[!] Warning   - Use for warnings/expiring states
[X] Error     - Use for error/failed states
[#] Pending   - Use for pending/processing states
```

## Standard State Wireframe Examples

All state wireframes (loading, error, empty) MUST use the 100-character standard format:

### Loading State
```
┌──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ Loading Data...                                                                                                      │
│                                                                                                                      │
│ ████████████████████████████████████████████████████████████████████████░░░░░░░░░░░░░░░░░░░░ 75%                     │
│                                                                                                                      │
│ Please wait while we fetch your information.                                                                         │
└──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘
```

### Error State
```
┌──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ [!] Connection Error                                                                                                 │
│                                                                                                                      │
│ Unable to reach the server. Please check your connection and try again.                                              │
│                                                                                                                      │
│                                    [Retry] [Go Back]                                                                 │
└──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘
```

### Empty State
```
┌──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ [○] No Results Found                                                                                                 │
│                                                                                                                      │
│ Your search didn't match any records. Try different keywords or filters.                                             │
│                                                                                                                      │
│                                    [Clear Search] [Reset]                                                            │
└──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘
```

### CRITICAL CONSISTENCY RULES
1. **Width Calculation**: Always calculate optimal width first based on content requirements
2. **Available Widths**: Choose from 60, 80, 100, or 120 characters only
3. **No Format Mixing**: Never mix different width formats in the same document  
4. **Text Indicators Only**: Use [●][○][!][X][#] instead of emoji for cross-platform compatibility
5. **Platform Testing**: Test in terminal, GitHub, and VS Code before committing

### Width Decision Matrix:
| Content Type   | Columns   | Complexity   | Recommended Width   |
| -------------- | --------- | ------------ | ------------------- |
| Dialog/Alert   | N/A       | Simple       | 60 chars            |
| Form/Settings  | 2-3       | Standard     | 80 chars            |
| Dashboard      | 4-5       | Complex      | 100 chars           |
| Data Table     | 6+        | Very Complex | 120 chars           |

### Testing Requirements:
1. Test rendering in terminal (`cat filename.md`)
2. Test in GitHub web interface
3. Test in VS Code markdown preview
4. Verify all text-based indicators display correctly
5. Ensure no horizontal scrolling in target platforms

### Wireframe Table Best Practices

1. **Realistic Data**: Use realistic names, emails, and values instead of placeholder text
2. **Consistent Spacing**: Maintain uniform padding within each column
3. **Visual Hierarchy**: Use proper indentation and borders for nested structures
4. **Responsive Design**: Show how tables stack or adapt on smaller screens
5. **Interactive States**: Include hover, selected, and focus states where relevant

This ensures all future ASCII tables in documentation maintain professional appearance and optimal readability.
