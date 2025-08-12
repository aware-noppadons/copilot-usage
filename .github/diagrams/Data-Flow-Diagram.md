# Diagram Template: Data Flow Diagram (DFD)

## Purpose
Shows how data moves through a system, including data stores, processes, and external entities. Helps understand data processing and identify system boundaries.

## When to Use
- System analysis and understanding data flow
- Business process documentation
- Identifying data processing requirements
- Security analysis for data protection

## Template Structure

### 1. Title
**Data Flow Diagram: [System/Process Name] - Level [0/1/2]**

### 2. System Overview
Brief description of the data processing scope and level of detail.

### 3. Mermaid Diagram
```mermaid
flowchart TD
    subgraph External["External Entities"]
        E1[Customer]
        E2[Payment Gateway]
        E3[Inventory System]
    end
    
    subgraph Processes["Processes"]
        P1[1.0 Process Order]
        P2[2.0 Validate Payment]
        P3[3.0 Update Inventory]
        P4[4.0 Generate Receipt]
    end
    
    subgraph DataStores["Data Stores"]
        D1[(D1: Orders)]
        D2[(D2: Customers)]
        D3[(D3: Products)]
    end
    
    E1 -->|Order Request| P1
    P1 -->|Customer Info| D2
    P1 -->|Order Details| D1
    P1 -->|Payment Info| P2
    P2 -->|Payment Request| E2
    E2 -->|Payment Status| P2
    P2 -->|Confirmed Order| P3
    P3 -->|Inventory Update| E3
    P3 -->|Product Info| D3
    P3 -->|Order Confirmation| P4
    P4 -->|Receipt| E1
    D1 -->|Order History| P4
```

### 4. ASCII Alternative (Level 0)
```
┌──────────────────────────────────────────────────────────────────────────────────────────────────┐
│  Customer ──────┐                          ┌────── Payment Gateway                               │
│                 │                          │                                                     │
│                 ▼                          ▼                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────┐                     │
│  │                                                                         │                     │
│  │                      Order Processing System                            │                     │
│  │                                                                         │                     │
│  └─────────────────────────────────────────────────────────────────────────┘                     │
│                 │                          ▲                                                     │
│                 ▼                          │                                                     │
│  Receipt ◄──────┘                          └────── Inventory                                     │
└──────────────────────────────────────────────────────────────────────────────────────────────────┘
```

### 5. DFD Components Legend
| Symbol         | Component       | Description                                          |
| -------------- | --------------- | ---------------------------------------------------- |
| Rectangle      | External Entity | Sources/destinations of data outside system boundary |
| Circle/Oval    | Process         | Data transformation or processing activity           |
| Open Rectangle | Data Store      | Repository of data within the system                 |
| Arrow          | Data Flow       | Movement of data between components                  |

### 6. External Entities
| Entity        | Description   | Data Provided   | Data Received   |
| ------------- | ------------- | --------------- | --------------- |
| [Entity Name] | [Description] | [Input Data]    | [Output Data]   |

### 7. Processes
| Process ID   | Process Name   | Description   | Inputs       | Outputs       | Business Rules   |
| ------------ | -------------- | ------------- | ------------ | ------------- | ---------------- |
| [P.ID]       | [Name]         | [Description] | [Input Data] | [Output Data] | [Rules]          |

### 8. Data Stores
| Store ID   | Store Name   | Description   | Data Elements   | Access Type   |
| ---------- | ------------ | ------------- | --------------- | ------------- |
| [D.ID]     | [Name]       | [Description] | [Data Fields]   | [R/W/RW]      |

### 9. Data Flows
| Flow ID   | From     | To            | Data Description   | Volume    | Frequency   |
| --------- | -------- | ------------- | ------------------ | --------- | ----------- |
| [F.ID]    | [Source] | [Destination] | [Data Content]     | [Volume]  | [Frequency] |

### 10. Detailed Process Specifications
#### Process [P.ID]: [Process Name]
- **Purpose**: [What the process does]
- **Inputs**: [Required input data and sources]
- **Processing Logic**: [How the transformation occurs]
- **Outputs**: [Resulting data and destinations]
- **Business Rules**: [Constraints and validation rules]
- **Performance Requirements**: [Speed, volume, availability]

### 11. Data Dictionary
| Data Element   | Type   | Length   | Description   | Valid Values   | Source    |
| -------------- | ------ | -------- | ------------- | -------------- | --------- |
| [Element]      | [Type] | [Size]   | [Description] | [Domain]       | [Origin]  |

### 12. Balancing Rules
- **Input/Output Balance**: All data flows into a process must be accounted for in outputs
- **Level Consistency**: Child DFDs must contain all data flows shown in parent level
- **Data Store Consistency**: Data stores must be consistent across all DFD levels
- **Process Numbering**: Consistent numbering scheme across decomposition levels

### 13. Security Considerations
- **Data Classification**: Sensitive data flows and protection requirements
- **Access Controls**: Who can access what data stores and processes
- **Encryption**: Data flows requiring encryption in transit/at rest
- **Audit Requirements**: Logging and monitoring needs for data flows
