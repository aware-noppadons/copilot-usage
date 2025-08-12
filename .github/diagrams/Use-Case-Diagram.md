# Diagram Template: Use Case Diagram

## Purpose
Illustrates the functional requirements of a system by showing the interactions between users (actors) and the system's use cases. Helps identify system scope and user interactions.

## When to Use
- Requirements gathering and analysis
- System scope definition and validation
- User story development and prioritization
- Stakeholder communication and alignment

## Template Structure

### 1. Title
**Use Case Diagram: [System/Feature Name]**

### 2. System Overview
Brief description of the system functionality being modeled.

### 3. Mermaid Diagram
```mermaid
flowchart TD
    subgraph System["[System Name]"]
        UC1[Use Case 1]
        UC2[Use Case 2]
        UC3[Use Case 3]
        UC4[Use Case 4]
        UC5[Use Case 5]
    end
    
    Actor1[Primary Actor]
    Actor2[Secondary Actor]
    ExtSys[External System]
    
    Actor1 --> UC1
    Actor1 --> UC2
    Actor2 --> UC3
    UC2 --> UC4
    UC4 --> UC5
    UC5 --> ExtSys
    
    UC1 -.-> UC3
```

### 4. ASCII Alternative
```
    Primary Actor          [System Boundary]          External System
         │                                                   │
         │              ┌─────────────────┐                  │
         ├─────────────▶│   Use Case 1    │                  │
         │              └─────────────────┘                  │
         │                       │                           │
         │              ┌─────────────────┐                  │
         ├─────────────▶│   Use Case 2    │                  │
         │              └─────────────────┘                  │
         │                       │                           │
         │              ┌─────────────────┐                  │
         │         ┌───▶│   Use Case 3    │                  │
         │         │    └─────────────────┘                  │
         │         │             │                           │
    Secondary ─────┘    ┌─────────────────┐                  │
    Actor               │   Use Case 4    │──────────────────┘
                        └─────────────────┘
```

### 5. Actors
| Actor        | Type                         | Description   | Goals        |
| ------------ | ---------------------------- | ------------- | ------------ |
| [Actor Name] | [Primary/Secondary/External] | [Description] | [Main Goals] |

### 6. Use Cases
| Use Case   | Priority          | Complexity              | Description   | Preconditions   | Postconditions   |
| ---------- | ----------------- | ----------------------- | ------------- | --------------- | ---------------- |
| [UC Name]  | [High/Medium/Low] | [Simple/Medium/Complex] | [Description] | [Prerequisites] | [Results]        |

### 7. Relationships
| Type           | From             | To              | Description           |
| -------------- | ---------------- | --------------- | --------------------- |
| Association    | [Actor]          | [Use Case]      | [Interaction]         |
| Include        | [Base UC]        | [Included UC]   | [Mandatory inclusion] |
| Extend         | [Extension UC]   | [Base UC]       | [Optional extension]  |
| Generalization | [Specific Actor] | [General Actor] | [Inheritance]         |

### 8. Use Case Descriptions
#### [Use Case Name]
- **ID**: UC-001
- **Name**: [Use Case Name]
- **Actor**: [Primary Actor]
- **Description**: [Detailed description]
- **Preconditions**: [What must be true before execution]
- **Basic Flow**: 
  1. [Step 1]
  2. [Step 2]
  3. [Step 3]
- **Alternative Flows**: [Alternative scenarios]
- **Postconditions**: [System state after completion]
- **Exceptions**: [Error conditions and handling]

### 9. Business Rules
- [Rule 1]: [Description]
- [Rule 2]: [Description]
- [Rule 3]: [Description]

### 10. Assumptions and Constraints
- **Assumptions**: [What we assume to be true]
- **Constraints**: [Limitations and restrictions]
- **Dependencies**: [External dependencies]
