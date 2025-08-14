# ASCII Wireframe Template and Guidelines

## ASCII Wireframe Standards

### Core Principle
ASCII wireframes must use only standard ASCII characters (code points 0-127) to ensure compatibility across all systems, terminals, and documentation formats.

### Prohibited Characters
❌ **NEVER USE**: Unicode characters, emoticons, or special symbols
- Emoticons: 🟢 🟡 🔴 ❌ ✅ ⚠️ 📱 💻 🔗 📄 👤 ⚙️
- Unicode symbols: ◆ ◇ ● ○ ■ □ ▲ △ ► ◄ ↑ ↓ ← →
- Extended ASCII: ░ ▒ ▓ █ ╔ ╗ ╚ ╝ ║ ═

### Required ASCII Symbol Set

#### Status Indicators
```
[*] = Active/Success/Good (replaces 🟢)
[!] = Warning/Caution/Attention (replaces 🟡)
[X] = Error/Problem/Bad (replaces 🔴 or ❌)
[+] = Add/New/Create (replaces ➕)
[-] = Remove/Delete (replaces ➖)
[?] = Unknown/Help/Question (replaces ❓)
[i] = Information/Note (replaces ℹ️)
```

#### Interactive Elements
```
[ ] = Checkbox unchecked
[x] = Checkbox checked
( ) = Radio button unselected
(*) = Radio button selected
[Button] = Clickable button
<Input> = Text input field
{Dropdown} = Dropdown menu
[Link] = Hyperlink
```

#### Navigation Elements
```
^ = Up/Previous (replaces ↑)
v = Down/Next (replaces ↓)
< = Left/Back (replaces ←)
> = Right/Forward (replaces →)
+ = Expand (replaces ►)
- = Collapse (replaces ▼)
```

#### Content Types
```
[D] = Document/File (replaces 📄)
[U] = User/Person (replaces 👤)
[S] = Settings/Config (replaces ⚙️)
[M] = Mobile/Phone (replaces 📱)
[C] = Computer/Desktop (replaces 💻)
[L] = Link/Connection (replaces 🔗)
[H] = Home/House (replaces 🏠)
[E] = Email/Message (replaces 📧)
```

## Standard Wireframe Templates

### Basic Page Layout Template
```
+================================================================+
|  [L] Logo              Navigation Menu              [U] User  |
+================================================================+
|                                                                |
|  # Page Title                                         [H] Home |
|                                                       [S] Set  |
|  +----------------------------------------------------------+  |
|  | Breadcrumb: Home > Section > Current Page           |  |  |
|  +----------------------------------------------------------+  |
|                                                                |
|  +-------------------------+  +-----------------------------+  |
|  | Left Sidebar            |  | Main Content Area           |  |
|  |                         |  |                             |  |
|  | [*] Active Item         |  | ## Section Header           |  |
|  | [ ] Inactive Item       |  |                             |  |
|  | [ ] Another Item        |  | Content goes here...        |  |
|  |                         |  |                             |  |
|  | ## Category             |  | [Button] Action             |  |
|  | - Sub Item 1            |  | [Button] Secondary          |  |
|  | - Sub Item 2            |  |                             |  |
|  |                         |  | +-------------------------+ |  |
|  +-------------------------+  | | Data Table              | |  |
|                                | | +-----+-------+-------+ | |  |
|                                | | | ID  | Name  | Status| | |  |
|                                | | +-----+-------+-------+ | |  |
|                                | | | 1   | Item1 | [*]   | | |  |
|                                | | | 2   | Item2 | [!]   | | |  |
|                                | | | 3   | Item3 | [X]   | | |  |
|                                | | +-----+-------+-------+ | |  |
|                                | +-------------------------+ |  |
|                                +-----------------------------+  |
|                                                                |
+================================================================+
| Footer: Copyright 2024 | [L] Privacy | [L] Terms | [L] Help  |
+================================================================+
```

### Form Layout Template
```
+================================================================+
|                          Form Title                            |
+================================================================+
|                                                                |
|  ## User Information                                           |
|  +----------------------------------------------------------+  |
|  | Name: <________________________>               [!] Req  |  |
|  +----------------------------------------------------------+  |
|  +----------------------------------------------------------+  |
|  | Email: <_______________________>               [!] Req  |  |
|  +----------------------------------------------------------+  |
|                                                                |
|  ## Preferences                                                |
|  +----------------------------------------------------------+  |
|  | Role:  {Select Role.....................v}             |  |
|  +----------------------------------------------------------+  |
|                                                                |
|  [ ] Enable notifications                                      |
|  [x] Subscribe to newsletter                                   |
|  [ ] Allow data sharing                                        |
|                                                                |
|  Subscription Type:                                            |
|  (*) Free                                                      |
|  ( ) Premium                                                   |
|  ( ) Enterprise                                                |
|                                                                |
|  +----------------------------------------------------------+  |
|  | Comments: <Multi-line text area                         |  |
|  |           for longer input...                           |  |
|  |           >                                             |  |
|  +----------------------------------------------------------+  |
|                                                                |
|  [Submit] [Cancel] [Reset]                                     |
|                                                                |
+================================================================+
```

### Dashboard Layout Template
```
+================================================================+
|  Dashboard                                           [U] Admin |
+================================================================+
|                                                                |
|  +-------------+ +-------------+ +-------------+ +----------+  |
|  | Total Users | | Active Sess | | Revenue     | | Alerts   |  |
|  |     1,234   | |     456     | |   $12,345   | |   [!] 3  |  |
|  |     [*]     | |     [*]     | |     [*]     | |          |  |
|  +-------------+ +-------------+ +-------------+ +----------+  |
|                                                                |
|  +-------------------------+  +-----------------------------+  |
|  | Recent Activity         |  | Quick Actions               |  |
|  |                         |  |                             |  |
|  | [U] User logged in      |  | [+] Add User                |  |
|  | [D] Report generated    |  | [D] Generate Report         |  |
|  | [!] System warning      |  | [S] System Settings         |  |
|  | [X] Error occurred      |  | [E] Send Notification       |  |
|  |                         |  |                             |  |
|  | [Link] View All         |  | [Link] More Actions         |  |
|  +-------------------------+  +-----------------------------+  |
|                                                                |
|  +----------------------------------------------------------+  |
|  | Performance Chart                                        |  |
|  |                                                          |  |
|  |   100% |*                                                |  |
|  |    75% |  *                                              |  |
|  |    50% |    *   *                                        |  |
|  |    25% |      *   *                                      |  |
|  |     0% +--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+-- |  |
|  |        Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec   |  |
|  +----------------------------------------------------------+  |
|                                                                |
+================================================================+
```

### Mobile Responsive Template
```
Mobile View (< 768px)
+=======================+
| [=] App Name    [?]   |
+=======================+
|                       |
|  ## Main Content      |
|                       |
|  +------------------+ |
|  | Card Title       | |
|  |                  | |
|  | Content here...  | |
|  |                  | |
|  | [Action] [More]  | |
|  +------------------+ |
|                       |
|  +------------------+ |
|  | Another Card     | |
|  |                  | |
|  | [*] Status: Good | |
|  | [Button]         | |
|  +------------------+ |
|                       |
|  Navigation:          |
|  [H] [D] [U] [S]      |
|                       |
+=======================+

Tablet View (768px - 1024px)
+=========================================+
| [=] App Name            [?] [U] Profile |
+=========================================+
|                                         |
|  +----------------+ +----------------+  |
|  | Card 1         | | Card 2         |  |
|  |                | |                |  |
|  | Content...     | | Content...     |  |
|  |                | |                |  |
|  | [Action]       | | [Action]       |  |
|  +----------------+ +----------------+  |
|                                         |
|  +----------------------------------+  |
|  | Full Width Section               |  |
|  | Details and extended content...  |  |
|  +----------------------------------+  |
|                                         |
+=========================================+
```

### Data Table Template
```
+================================================================+
|  Data Management                          [+] Add   [S] Filter |
+================================================================+
|                                                                |
| Search: <_________________> [Search] [Clear]                   |
|                                                                |
| +----+--------+-------------+----------+--------+----------+  |
| |[ ]| ID     | Name        | Status   | Date   | Actions  |  |
| +----+--------+-------------+----------+--------+----------+  |
| |[x]| 001    | John Doe    | [*] Act  | 01/15  | [E] [X]  |  |
| |[ ]| 002    | Jane Smith  | [!] Pend | 01/14  | [E] [X]  |  |
| |[ ]| 003    | Bob Wilson  | [X] Inac | 01/13  | [E] [X]  |  |
| |[ ]| 004    | Alice Brown | [*] Act  | 01/12  | [E] [X]  |  |
| +----+--------+-------------+----------+--------+----------+  |
|                                                                |
| Showing 1-4 of 247 items                                      |
| [<] [1] [2] [3] ... [62] [>]                                  |
|                                                                |
| Selected: 1 item(s)                                           |
| [Bulk Edit] [Delete Selected] [Export]                        |
|                                                                |
+================================================================+
```

### Modal/Dialog Template
```
Background Page (dimmed)
+================================================================+
| Main page content behind modal...                             |
|                                                                |
|     +--------------------------------------------+             |
|     |                   Modal Title             [X]             |
|     +--------------------------------------------+             |
|     |                                            |             |
|     | ## Dialog Content                          |             |
|     |                                            |             |
|     | This is important information that         |             |
|     | requires user attention.                   |             |
|     |                                            |             |
|     | [!] Warning: This action cannot be undone  |             |
|     |                                            |             |
|     | Do you want to continue?                   |             |
|     |                                            |             |
|     | [ ] Don't show this again                  |             |
|     |                                            |             |
|     |                     [Cancel] [Confirm]    |             |
|     +--------------------------------------------+             |
|                                                                |
+================================================================+
```

## Wireframe Component Library

### Navigation Components
```
Top Navigation:
+================================================================+
| [L] Brand      [Home] [About] [Contact]           [U] Login   |
+================================================================+

Breadcrumb:
+================================================================+
| [H] Home > [L] Category > [L] Subcategory > Current Page      |
+================================================================+

Sidebar Navigation:
+----------------------+
| ## Main Menu         |
| [*] Dashboard        |
| [ ] Users            |
| [ ] Reports          |
| [ ] Settings         |
|                      |
| ## Tools             |
| [ ] Import           |
| [ ] Export           |
| [ ] Backup           |
+----------------------+

Tab Navigation:
+----------------------------------------------------------------+
| [*Active*] [Inactive] [Inactive] [Inactive]                   |
+----------------------------------------------------------------+
| Tab content area...                                            |
+----------------------------------------------------------------+
```

### Form Components
```
Text Input:
Name: <____________________________>

Required Field:
Email: <___________________________> [!] Required

Dropdown:
Country: {United States................v}

Radio Buttons:
Size: (*) Small ( ) Medium ( ) Large

Checkboxes:
Options: [x] Option A [ ] Option B [x] Option C

Text Area:
Comments: +---------------------------+
          | Multi-line text input     |
          | area for longer content   |
          | goes here...              |
          +---------------------------+

File Upload:
Attachment: [Choose File] filename.pdf [X]
```

### Content Components
```
Card:
+---------------------------+
| ## Card Title        [i]  |
+---------------------------+
| Card content goes here    |
| with relevant info...     |
|                           |
| [Primary] [Secondary]     |
+---------------------------+

Alert/Notice:
+---------------------------+
| [!] Warning Message       |
| Important information     |
| that needs attention.     |
+---------------------------+

Progress Bar:
Progress: [########....] 60%

Loading State:
[...] Loading content...

Empty State:
+---------------------------+
| [?] No items found        |
| Try adjusting your        |
| search criteria.          |
|                           |
| [Refresh] [Clear Filter]  |
+---------------------------+
```

## Best Practices

### 1. Layout Principles
- Use consistent spacing and alignment
- Group related elements together
- Maintain clear visual hierarchy
- Keep layouts simple and scannable

### 2. ASCII Character Usage
- Test all characters in different systems
- Stick to basic ASCII (0-127) characters only
- Use the standard symbol set consistently
- Document any custom symbols used

### 3. Responsive Considerations
- Show different layouts for different screen sizes
- Indicate how content reflows on smaller screens
- Mark which elements are hidden/shown at different breakpoints
- Consider touch targets for mobile interfaces

### 4. Accessibility Notes
- Use clear labels and descriptions
- Indicate required fields with [!]
- Show error states with [X]
- Provide alternative text descriptions for complex layouts

### 5. Documentation Standards
- Include component legends
- Label interactive elements clearly
- Show different states (normal, hover, active, disabled)
- Add annotations for complex interactions

## Symbol Legend Reference

Copy this legend into your wireframes for clarity:

```
ASCII Symbol Legend:
Status: [*] Success [!] Warning [X] Error [?] Help [i] Info
Forms: [ ] Unchecked [x] Checked ( ) Unselected (*) Selected
Navigation: ^ Up v Down < Back > Forward + Expand - Collapse
Content: [D] Document [U] User [S] Settings [L] Link [E] Email
Devices: [M] Mobile [C] Computer [H] Home
Actions: [+] Add [-] Remove [Button] Action <Input> Field {Menu}
```

This template ensures consistent, compatible ASCII wireframes across all documentation.
