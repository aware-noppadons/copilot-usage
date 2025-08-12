# Diagram Template: System Context Diagram (C4 Level 1)

## Purpose
Shows the high-level view of the software system, its users, and external systems it interacts with. This is the highest level of abstraction and shows the system as a single box surrounded by its users and external systems.

## When to Use
- Initial system analysis and stakeholder alignment
- Communicating system scope to non-technical stakeholders
- Identifying system boundaries and external dependencies
- Project kickoff and requirements gathering

## Template Structure

### 1. Title
**System Context Diagram: [System Name]**

### 2. System Description
Brief description of the system's purpose and main functionality.

### 3. Mermaid Diagram
```mermaid
flowchart LR
    User[User<br/>Primary system user]
    Admin[Administrator<br/>System administrator]
    
    subgraph SystemBoundary[System Name]
        System[System Name<br/>Core system functionality]
    end
    
    External1[External System 1<br/>Description of external system]
    System_Ext(external2, "External System 2", "Description of external system")
    
    Rel(user, system, "Uses", "HTTPS")
    Rel(admin, system, "Administers", "HTTPS")
    Rel(system, external1, "Gets data from", "REST API")
    Rel(system, external2, "Sends data to", "Message Queue")
    
    UpdateLayoutConfig($c4ShapeInRow="2", $c4BoundaryInRow="1")
```

### 4. ASCII Alternative (for simple systems)
```
┌──────────────────────────────────────────────────────────────────────────────┐
│   │    User     │──────▶│   [System]      │──────▶│ External                 │
│   │             │       │                 │       │ System                   │
└──────────────────────────────────────────────────────────────────────────────┘
│                                                                              │
┌──────────────────────────────────────────────────────────────────────────────┐
│                         │ Another Externa                                    │
│                         │ System                                             │
└──────────────────────────────────────────────────────────────────────────────┘
```

### 5. System Boundary
- **Internal to System**: Components and services within our control
- **External Dependencies**: Third-party systems, APIs, and services
- **Users**: Different types of users and their access patterns

### 6. External Entities
| Entity        | Type          | Description   | Interface        |
| ------------- | ------------- | ------------- | ---------------- |
| [Entity Name] | [User/System] | [Description] | [Interface Type] |

### 7. Relationships & Data Flow
| From     | To       | Relationship   | Protocol/Method   | Data Exchanged     |
| -------- | -------- | -------------- | ----------------- | ------------------ |
| [Source] | [Target] | [Description]  | [Protocol]        | [Data Description] |

### 8. Key Assumptions
- List any assumptions made about external systems
- Integration assumptions and constraints
- User access patterns and volumes

### 9. Notes
- Any special considerations or constraints
- Future expansion plans
- Risk factors or dependencies
