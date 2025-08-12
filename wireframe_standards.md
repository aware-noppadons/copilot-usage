# Wireframe Design Standards
## ASCII-Only Wireframe Guidelines

### Overview
This document establishes mandatory standards for creating wireframes in our project documentation. All wireframes must use ASCII characters only to ensure proper alignment, cross-platform compatibility, and professional appearance.

## 🚫 PROHIBITED: Emoticons and Unicode Symbols

### Never Use These Characters in Wireframes:
```
❌ BANNED EMOTICONS:
🏠 📊 📈 📉 📋 ⚙️ 🔍 📅 ✅ ❌ ⚠️ 📧 ⚡ 🔄 💬 📱 👤 🎫
🔒 🔓 📝 📄 📁 📂 💾 🖥️ 📺 🖱️ ⌨️ 🖨️ 📞 📠 💡 🔔
🔕 🔊 🔇 🎵 🎶 🎤 🎧 🎬 🎭 🎨 🎯 🎲 🎰 🃏 🎴 🀄
⭐ ⚡ ☀️ ⛅ ☁️ ⛈️ 🌙 💫 ⭕ ❌ ✅ ⚠️ ❗ ❓ ❔ ❕
```

### Problematic Unicode Characters:
```
❌ ALIGNMENT ISSUES:
• Different character widths cause misalignment
• Font rendering inconsistencies across platforms
• Screen reader compatibility problems
• Terminal display variations
• Copy-paste encoding issues
```

## ✅ APPROVED: ASCII-Safe Alternatives

### Navigation Elements
```ascii
✅ USE THESE ASCII ALTERNATIVES:

Navigation & Arrows:
← ↑ → ↓ ↕ ↔ ↗ ↘ ↙ ↖ ▲ ▼ ◄ ► ▼ ▶

Menu Items:
[Home] [Dashboard] [Analytics] [Admin] [Settings] [Help]

Buttons:
[Save] [Cancel] [Submit] [Export] [Import] [Refresh] [Search]

Status Indicators:
[+] Active    [X] Inactive    [!] Warning    [?] Unknown
[*] Featured  [-] Disabled    [~] Pending    [>] Forward
```

### Data Table Elements
```ascii
✅ TABLE FORMATTING:

Sorting Indicators:
Name ↕     Email ↓     Status ↑     Date ↕

Table Borders:
┌─────────────────────────────────────────────┐
│ Header 1      │ Header 2      │ Header 3    │
├─────────────────────────────────────────────┤
│ Data 1        │ Data 2        │ Data 3      │
│ Data 4        │ Data 5        │ Data 6      │
└─────────────────────────────────────────────┘

Simple Borders (if complex borders cause issues):
+---------------------------------------+
| Header 1      | Header 2      | Header 3    |
+---------------------------------------+
| Data 1        | Data 2        | Data 3      |
| Data 4        | Data 5        | Data 6      |
+---------------------------------------+
```

### Form Elements
```ascii
✅ FORM CONTROLS:

Input Fields:
[________________]  Text input
[Search term......]  Input with placeholder
[Select option ▼]   Dropdown menu

Checkboxes and Radio:
[ ] Unchecked      [X] Checked
( ) Unselected     (*) Selected

Buttons:
[Submit] [Cancel] [Reset] [Back] [Next >]
```

### Status and Progress Indicators
```ascii
✅ STATUS INDICATORS:

System Status:
• Online    ○ Offline    ~ Connecting    ! Alert

Progress Bars:
[████████████████████] 100%
[████████░░░░░░░░░░░░] 40%
[██░░░░░░░░░░░░░░░░░░] 10%

Loading States:
[Loading...] [Processing...] [Please wait...]
```

### Icon Replacements
```ascii
✅ TEXT-BASED ICONS:

Common Functions:
[HOME] [DASH] [MENU] [USER] [MAIL] [BELL] [GEAR]
[SAVE] [EDIT] [DEL]  [NEW]  [COPY] [CUT]  [HELP]

File Operations:
[OPEN] [SAVE] [PRINT] [EXPORT] [IMPORT] [UPLOAD]

Navigation:
[PREV] [NEXT] [UP] [DOWN] [BACK] [FWD] [TOP] [END]
```

## Layout Guidelines

### Consistent Spacing
```ascii
✅ PROPER ALIGNMENT:

Good Spacing:
┌─────────────┐  ┌─────────────┐  ┌─────────────┐
│   Widget 1  │  │   Widget 2  │  │   Widget 3  │
│   Content   │  │   Content   │  │   Content   │
└─────────────┘  └─────────────┘  └─────────────┘

Bad Spacing (inconsistent):
┌──────┐ ┌────────────┐   ┌─────┐
│Widget│ │  Widget 2  │   │ W3  │
└──────┘ └────────────┘   └─────┘
```

### Markdown Table Alignment Standards
```markdown
✅ PROPERLY ALIGNED MARKDOWN TABLES:

Standard Table Format:
| Column 1     | Column 2        | Column 3      | Column 4    |
|--------------|-----------------|---------------|-------------|
| Short        | Medium Length   | Another       | Data        |
| Very Long    | Brief           | Extended Text | Simple      |
| Data Point   | Information     | Details       | Summary     |

Right-Aligned Numbers:
| Product Name    | Price    | Quantity |   Total |
|-----------------|----------|----------|---------|
| Widget A        |   $12.99 |       10 |  $129.90|
| Super Widget B  |  $299.99 |        2 |  $599.98|
| Mini Widget     |    $5.50 |       25 |  $137.50|

Mixed Alignment (Left/Center/Right):
| Feature         |  Status  |    Value |
|:----------------|:--------:|---------:|
| Authentication  | ✓ Active |      98% |
| Data Sync       | ⚠ Partial|      76% |
| API Integration | ✗ Failed |       0% |

Complex Table Example:
| Component       | Version  | Status      | Dependencies    | Last Updated |
|-----------------|----------|-------------|-----------------|--------------|
| Frontend        | v2.1.4   | ✓ Stable    | React 18.x      | 2025-08-10   |
| API Gateway     | v1.8.2   | ⚠ Warning   | Node.js 20.x    | 2025-08-08   |
| Database        | v5.7.41  | ✓ Stable    | MySQL 8.0       | 2025-08-05   |
| Authentication  | v3.2.1   | ✗ Critical  | OAuth 2.0       | 2025-07-30   |

❌ POORLY ALIGNED TABLES (AVOID):

Inconsistent Column Widths:
| Col1 | Column Two That Is Very Long | C3 | Four |
|--|--|--|--|
| A | B | C | D |
| Very Long Data | Short | Medium Length Data | X |

No Proper Spacing:
|Name|Email|Status|
|---|---|---|
|Alice|alice@email.com|Active|
|Bob|bob@email.com|Inactive|

Misaligned Headers:
| Short | Very Long Column Header | Med |
|-------|---------|-------|
| Data | Information | More |
```

### Table Alignment Rules:

#### MANDATORY Requirements:
1. **Column Padding**: Always pad columns with spaces for visual alignment
2. **Header Alignment**: Headers must align with their separator lines  
3. **Consistent Width**: Each column maintains consistent character width
4. **Separator Lines**: Use proper `|---|` separators with adequate dashes
5. **Edge Padding**: Include single space after opening `|` and before closing `|`

#### Column Width Guidelines:
- **Minimum Width**: Each column minimum 8 characters wide
- **Maximum Width**: Avoid columns wider than 25 characters when possible
- **Responsive Design**: Consider how tables appear in different screen sizes
- **Content-Based**: Size columns based on their typical content length

#### Alignment Types:
```markdown
✅ USE THESE ALIGNMENT PATTERNS:

Left Align (default):     | Content |
Center Align:             |:-------:|
Right Align:              |--------:|
Mixed Example:            |:--------|:--------:|---------:|
```

#### Special Cases:
- **Numbers**: Always right-align numerical data
- **Dates**: Use consistent format (YYYY-MM-DD) and center-align
- **Status**: Use consistent symbols ([+], [X], [!]) and center-align
- **URLs/IDs**: Left-align but consider truncation for very long values

### Text Alignment
```ascii
✅ COLUMN ALIGNMENT:

Good:
Name              Email              Status    Usage
Alice Johnson     alice@corp.com     Active    87%
Bob Smith         bob@corp.com       Active    45%
Carol Davis       carol@corp.com     Expired   23%

Bad:
Name    Email   Status Usage
Alice Johnson alice@corp.com Active 87%
Bob Smith bob@corp.com Active 45%
Carol Davis carol@corp.com Expired 23%
```

### Hierarchy and Indentation
```ascii
✅ CLEAR HIERARCHY:

Main Section
├── Subsection 1
│   ├── Item A
│   ├── Item B
│   └── Item C
├── Subsection 2
│   ├── Item D
│   └── Item E
└── Subsection 3
    └── Item F

Alternative Tree Style:
+ Main Section
  + Subsection 1
    - Item A
    - Item B
    - Item C
  + Subsection 2
    - Item D
    - Item E
```

## Mobile Wireframe Standards

### Responsive Layout
```ascii
✅ MOBILE-FIRST DESIGN:

Mobile (320px):
┌─────────────────┐
│ ≡ App Title     │
├─────────────────┤
│                 │
│ [Full Width Btn]│
│                 │
│ ┌─────────────┐ │
│ │   Content   │ │
│ │   Block 1   │ │
│ └─────────────┘ │
│                 │
│ ┌─────────────┐ │
│ │   Content   │ │
│ │   Block 2   │ │
│ └─────────────┘ │
│                 │
│ [Action] [Menu] │
└─────────────────┘

Tablet (768px):
┌─────────────────────────────────┐
│ App Title          [Nav] [Menu] │
├─────────────────────────────────┤
│ ┌─────────────┐ ┌─────────────┐ │
│ │   Content   │ │   Content   │ │
│ │   Block 1   │ │   Block 2   │ │
│ └─────────────┘ └─────────────┘ │
│ [Actions]      [Secondary Acts] │
└─────────────────────────────────┘
```

## Quality Checklist

### Before Committing Wireframes:
- [ ] No emoticons or Unicode symbols used
- [ ] All buttons use [Text] format
- [ ] Status indicators use [+] [X] [!] format
- [ ] Tables properly aligned with consistent spacing
- [ ] Markdown tables use proper column alignment and padding
- [ ] Numerical data in tables is right-aligned
- [ ] Table headers align with separator lines
- [ ] All table columns maintain consistent character width
- [ ] Navigation uses ← → ↕ ▼ ASCII arrows only
- [ ] Text fits within designated column widths
- [ ] Hierarchy clear with proper indentation
- [ ] Mobile and desktop versions provided
- [ ] All interactive elements clearly labeled

### Accessibility Requirements:
- [ ] All UI elements have descriptive text labels
- [ ] Color is not the only way to convey information
- [ ] Sufficient contrast indicated in design notes
- [ ] Keyboard navigation path is clear
- [ ] Screen reader compatibility considered

## Tools and Validation

### Recommended Tools:
1. **Text Editors:** VS Code, Sublime Text, Vim
2. **ASCII Art:** ASCIIFlow, Monodraw, PlantUML
3. **Validation:** Custom validation script (see below)

### Validation Commands:
```bash
# Run wireframe validation (includes table alignment checks)
./scripts/validate-wireframes.sh

# Auto-fix common issues (includes table formatting)
./scripts/validate-wireframes.sh --fix

# Check specific file
./scripts/validate-wireframes.sh path/to/wireframe.md

# Format tables only (standalone tool)
./scripts/format-tables.sh document.md

# Format tables in place with backup
./scripts/format-tables.sh -i document.md

# Format tables with custom column width
./scripts/format-tables.sh -w 12 document.md
```

## Examples

### ✅ GOOD EXAMPLE:
```ascii
┌─────────────────────────────────────────────────────────────┐
│                    GitHub Copilot Dashboard                 │
├─────────────────────────────────────────────────────────────┤
│ [Home] [Dashboard] [Analytics] [Admin]   Last Update: Today │
├─────────────────────────────────────────────────────────────┤
│ Overview                                   Auto-refresh: ON │
│ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐             │
│ │ Total Seats │ │ Active Users│ │ Avg Usage % │             │
│ │     127     │ │   89 (70%)  │ │     64%     │             │
│ └─────────────┘ └─────────────┘ └─────────────┘             │
│                                                             │
│ Search: [________________] Filter: [Last 30 days ▼]         │
│                                                             │
│ Users Table:                                                │
│ ┌─────────────────────────────────────────────────────────┐ │
│ │ Name ↕      │ Email ↕        │ Status ↕ │ Usage % ↕     │ │
│ ├─────────────────────────────────────────────────────────┤ │
│ │ Alice       │ alice@corp.com │ [+]      │ 87%           │ │
│ │ Bob         │ bob@corp.com   │ [+]      │ 45%           │ │
│ │ Carol       │ carol@corp.com │ [X]      │ 23%           │ │
│ └─────────────────────────────────────────────────────────┘ │
│                                                             │
│ [< Prev] Page 1 of 13 [Next >]           [Export] [Refresh] │
└─────────────────────────────────────────────────────────────┘
```

### ❌ BAD EXAMPLE:
```ascii
┌─────────────────────────────────────────────────────────────┐
│                  🏠 GitHub Copilot Dashboard 📊             │
├─────────────────────────────────────────────────────────────┤
│ 🏠 🎮 📊 ⚙️                            Last Update: Today   │ 
├─────────────────────────────────────────────────────────────┤
│ 📈 Overview                              🔄 Auto-refresh: ON│
│ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐           │
│ │📊Total Seats│ │👥Active User│ │📈Avg Usage %│           │
│ │     127     │ │   89 (70%)  │ │     64%     │           │
│ └─────────────┘ └─────────────┘ └─────────────┘           │
│                                                             │
│🔍Search: [______] 📅Filter: [Last 30 days ▼]              │
│                                                             │
│ Users Table:                                                │
│ ┌─────────────────────────────────────────────────────────┐ │
│ │Name ↕      │Email ↕        │Status ↕ │Usage % ↕        │ │
│ ├─────────────────────────────────────────────────────────┤ │
│ │Alice       │alice@corp.com │✅       │87%              │ │
│ │Bob         │bob@corp.com   │✅       │45%              │ │
│ │Carol       │carol@corp.com │❌       │23%              │ │
│ └─────────────────────────────────────────────────────────┘ │
│                                                             │
│📥[Export] 🔄[Refresh]                                      │
└─────────────────────────────────────────────────────────────┘
```

## Enforcement

### Automatic Validation:
- Git pre-commit hooks will run wireframe validation
- CI/CD pipeline includes wireframe standards check
- Pull requests automatically flagged for wireframe violations

### Manual Review:
- Code reviews must verify wireframe compliance
- Documentation updates require wireframe standards check
- Design reviews include ASCII character validation

## Updates and Maintenance

### Version History:
- v1.0.0 (2025-08-12): Initial ASCII-only wireframe standards
- Future versions will expand character set as needed

### Feedback and Improvements:
- Submit issues for new ASCII character needs
- Propose additions to approved character set
- Request validation script enhancements

## Support and Resources

### Getting Help:
1. Check this document for approved alternatives
2. Use validation script for automatic checking
3. Consult team for complex wireframe challenges
4. Submit documentation issues for unclear guidelines

### Additional Resources:
- ASCII Art Generators: https://asciiflow.com
- Unicode Character Database: https://unicode.org
- Wireframe Best Practices: Internal team wiki
- Accessibility Guidelines: WCAG 2.1 documentation

### Implementation Documentation:
- [`scripts/WIREFRAME_VALIDATION_IMPLEMENTATION.md`](scripts/WIREFRAME_VALIDATION_IMPLEMENTATION.md) - Complete validation system guide
- [`scripts/TABLE_ALIGNMENT_IMPLEMENTATION.md`](scripts/TABLE_ALIGNMENT_IMPLEMENTATION.md) - Table formatting implementation details
- [`scripts/README.md`](scripts/README.md) - Quick start guide and usage examples
