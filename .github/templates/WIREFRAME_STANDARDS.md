# Wireframe Standards and Best Practices

## **CRITICAL RULE: NO EMOTICONS/EMOJIS IN WIREFRAMES**

**Date Created:** August 12, 2025  
**Purpose:** Prevent wireframe alignment issues and ensure consistent ASCII art formatting

## The Emoticon Problem

**❌ NEVER USE THESE IN WIREFRAMES:**
- 🏠 🔄 📊 👥 📄 📋 📈 ✅ ❌ ☰ 📧 🐙 
- 🤔 😊 😐 😕 💪 ⚡ 📱 💭 💡 🔔 🔍 📝
- Any Unicode emoji or emoticon characters

**Why Emoticons Break Wireframes:**
1. **Variable Width:** Emoticons take 1.5-2 character spaces but appear as 1
2. **Font Dependency:** Different fonts render emoticons at different sizes
3. **Platform Issues:** Not all systems display emoticons consistently
4. **Alignment Chaos:** Causes misaligned borders and content in ASCII art

## ✅ Approved ASCII Alternatives

### Icon Mapping Standard

| Concept | ❌ Emoji | ✅ ASCII | Description |
|---------|----------|----------|-------------|
| Home | 🏠 | `[H]` | Home/Dashboard |
| Refresh | 🔄 | `[R]` | Refresh/Update |
| Statistics | 📊 | `[*]` | Charts/Analytics |
| Users | 👥 | `[U]` | Users/People |
| Document | 📄 | `[P]` | Pages/Documents |
| Info | 📋 | `[I]` | Information |
| Trends | 📈 | `[T]` | Trends/Growth |
| Active | ✅ | `[Y]` | Yes/Active/Success |
| Inactive | ❌ | `[N]` | No/Inactive/Error |
| Menu | ☰ | `[M]` | Menu/Navigation |
| Email | 📧 | `[@]` | Email address |
| GitHub | 🐙 | `[G]` | GitHub/Git |
| Search | 🔍 | `[S]` | Search functionality |
| Sort | 📋 | `[O]` | Sort/Order |
| Filter | 📊 | `[F]` | Filter/Funnel |
| Question | 🤔 | `[?]` | Question/Wonder |
| Notification | 🔔 | `[!]` | Alert/Notification |
| Action | ⚡ | `[A]` | Action/Activity |
| Thoughts | 💭 | `[T]` | Thoughts/Ideas |
| Opportunities | 💡 | `[O]` | Opportunities |

### Status Indicators

```
✅ Status Examples:
[Y] Active     [N] Inactive    [!] Warning     [?] Unknown
[●] Online     [○] Offline     [#] Processing  [~] Pending
```

## Wireframe Construction Rules

### 1. Box Drawing Characters Only
```
✅ Approved Characters:
┌ ┐ └ ┘ ├ ┤ ┬ ┴ ┼ ─ │ ═ ║ ╔ ╗ ╚ ╝

❌ Avoid mixing styles:
Don't mix: ┌─┐ with +--+
```

### 2. Consistent Spacing
```
✅ Good spacing:
│  [H] Dashboard    [R] Refresh  │
│  [*] Statistics   [U] Users    │

❌ Bad spacing:
│ [H]Dashboard  [R]Refresh │
│[*]Statistics     [U] Users│
```

### 3. Alignment Standards
```
✅ Proper alignment:
┌─────────────────────────────────┐
│ [H] Dashboard                   │
│ ┌─────────┐ ┌─────────────────┐ │
│ │247 Users│ │[Y] 198 Active   │ │
│ └─────────┘ └─────────────────┘ │
└─────────────────────────────────┘

❌ Misaligned:
┌──────────────────────┐
│ 📊 Dashboard        │
│ ┌────┐ ┌──────────┐│
│ │247 │ │✅ 198   ││
│ └────┘ └──────────┘│
└──────────────────────┘
```

## Wireframe Templates

### Desktop Dashboard Template
```
┌──────────────────────────────────────────────────────────────────────────────────────────────────┐
│  [H] Application Title                                         [R] Last Update: [timestamp]      │
├──────────────────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                                  │
│  [*] Overview Section                                                                            │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐                                 │
│  │ Metric 1    │ │ Metric 2    │ │ Metric 3    │ │ Metric 4    │                                 │
│  │    ###      │ │    ###      │ │    ##%      │ │  ## ago     │                                 │
│  └─────────────┘ └─────────────┘ └─────────────┘ └─────────────┘                                 │
│                                                                                                  │
│  [U] Data Table Section                                                                          │
│  ┌─────────────────────────────────────────────────────────────────────────────────┐             │
│  │ Column 1 ↕     │Column 2 ↕        │Column 3 ↕  │Status ↕    │Date ↕    │Value ↕ │             │
│  ├─────────────────────────────────────────────────────────────────────────────────┤             │
│  │ Sample Data    │sample@email.com  │sampleuser  │ [Y] Active │2024-12-31│ 85%    │             │
│  │ Sample Data 2  │sample2@email.com │sampleuser2 │ [Y] Active │2024-12-31│ 92%    │             │
│  │ Sample Data 3  │sample3@email.com │sampleuser3 │ [N] Expired│2024-08-15│ 12%    │             │
│  └─────────────────────────────────────────────────────────────────────────────────┘             │
│                                                                                                  │
│  [P] Pagination: 1-50 of ### items                           [<] [1][2][3]...[#] [>]             │
└──────────────────────────────────────────────────────────────────────────────────────────────────┘
```

### Mobile View Template
```
┌──────────────────────────────────────────────────────────┐
│ [M] App Title          [R]                               │
├──────────────────────────────────────────────────────────┤
│                                                          │
│ [*] Quick Stats                                          │
│ ┌─────────┐ ┌─────────────┐                              │
│ │### Items│ │### Active   │                              │
│ └─────────┘ └─────────────┘                              │
│ ┌─────────┐ ┌─────────────┐                              │
│ │##% Avg  │ │## ago       │                              │
│ └─────────┘ └─────────────┘                              │
│                                                          │
│ [U] Items List                                           │
│ ┌─────────────────────────┐                              │
│ │ Item Name               │                              │
│ │ item@example.com        │                              │
│ │ [Y] Status | ##% | Date │                              │
│ └─────────────────────────┘                              │
│                                                          │
│ Load More... (### more)                                  │
│                                                          │
│ [S] Search  [O] Sort  [F] Filter                         │
└──────────────────────────────────────────────────────────┘
```

## User Journey Map Template
```
[U] Persona: [Role/Title]
[G] Goal: [Primary objective]

Journey Stages:
┌─────────────┐   ┌─────────────┐   ┌─────────────┐   ┌─────────────┐   ┌─────────────┐
│   Stage 1   │ → │   Stage 2   │ → │   Stage 3   │ → │   Stage 4   │ → │   Stage 5   │
└─────────────┘   └─────────────┘   └─────────────┘   └─────────────┘   └─────────────┘

[A] Action 1        [A] Action 2       [A] Action 3       [A] Action 4       [A] Action 5
    Description         Description        Description        Description        Description

[T] Thoughts:        [T] Thoughts:       [T] Thoughts:       [T] Thoughts:       [T] Thoughts:
"Quote here"        "Quote here"       "Quote here"       "Quote here"       "Quote here"

[E] Emotions:        [E] Emotions:       [E] Emotions:       [E] Emotions:       [E] Emotions:
Emotion             Emotion            Emotion            Emotion            Emotion

[P] Touchpoints:     [P] Touchpoints:    [P] Touchpoints:    [P] Touchpoints:    [P] Touchpoints:
Interface           Interface          Interface          Interface          Interface

[O] Opportunities:   [O] Opportunities:  [O] Opportunities:  [O] Opportunities:  [O] Opportunities:
Improvement         Improvement        Improvement        Improvement        Improvement
```

## Validation Checklist

Before submitting wireframes, verify:

- [ ] **No emoticons or emojis used anywhere**
- [ ] **All icons use bracket notation [X]**
- [ ] **Box drawing characters are consistent**
- [ ] **Borders align properly at all corners**
- [ ] **Column widths match between header and data**
- [ ] **Spacing is consistent throughout**
- [ ] **Status indicators use approved ASCII alternatives**
- [ ] **Text fits within designated boundaries**

## Automated Validation

Use the wireframe validation tool:
```bash
python3 .github/templates/wireframe_tools.py validate [filename]
python3 .github/templates/wireframe_tools.py fix [filename]
```

## Common Mistakes to Avoid

### ❌ Don't Do This:
```
│ 📊 Dashboard 🔄 │  ← Emojis break alignment
│ ✅Active ❌Expired │  ← Inconsistent spacing
│ ┌─┐ +--+ │         ← Mixed box styles
```

### ✅ Do This Instead:
```
│ [*] Dashboard [R] │  ← ASCII alternatives
│ [Y] Active [N] Expired │  ← Consistent spacing  
│ ┌─┐ ┌──┐ │         ← Consistent box style
```

## Emergency Fixes

If you find emoticons in wireframes:

1. **Immediate:** Replace with ASCII alternatives using the mapping table
2. **Run:** `wireframe_tools.py fix` to auto-correct alignment
3. **Validate:** `wireframe_tools.py validate` to confirm fixes
4. **Document:** Update this guide if new patterns are found

## Questions?

Contact the documentation team or refer to:
- ASCII_TABLE_ALIGNMENT_GUIDELINES.md
- WIREFRAME_AUTOMATION_README.md
