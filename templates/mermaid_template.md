# Mermaid Diagram Template and Guidelines

## Common Issues to Avoid

### 1. Node Label Parentheses
❌ **AVOID**: Parentheses in node labels cause parse errors
```mermaid
graph TB
    DB_DEV[SQLite 3 (Development)]  # This will cause parse error
    DB_PROD[PostgreSQL 15 (Production)]  # This will cause parse error
```

✅ **CORRECT**: Use spaces or hyphens instead
```mermaid
graph TB
    DB_DEV[SQLite 3 Development]
    DB_PROD[PostgreSQL 15 Production]
    # OR
    DB_DEV[SQLite 3 - Development]
    DB_PROD[PostgreSQL 15 - Production]
```

### 2. Special Characters in Labels
❌ **AVOID**: Special characters that can break parsing
- Parentheses: `()`
- Square brackets inside labels: `[text [more] text]`
- Unescaped quotes: `"text "quoted" text"`
- Certain symbols: `<>`, `{}`, `|` in some contexts

✅ **CORRECT**: Use safe alternatives
```mermaid
graph TB
    FRONTEND[React Frontend App]
    BACKEND[Node.js API Server]
    DATABASE[PostgreSQL Database]
    CACHE[Redis Cache Store]
```

## Standard Mermaid Templates

### System Architecture Diagram
```mermaid
graph TB
    subgraph "Frontend Layer"
        UI[React Application]
        ROUTER[React Router]
        STATE[State Management]
    end
    
    subgraph "Backend Layer"
        API[Express API Server]
        AUTH[Authentication Service]
        BUSINESS[Business Logic Layer]
    end
    
    subgraph "Data Layer"
        DATABASE[PostgreSQL Database]
        CACHE[Redis Cache]
        FILES[File Storage]
    end
    
    subgraph "External Services"
        GITHUB[GitHub API]
        EMAIL[Email Service]
        MONITORING[Monitoring Service]
    end
    
    %% Connections
    UI --> API
    API --> DATABASE
    API --> CACHE
    API --> GITHUB
    AUTH --> DATABASE
    BUSINESS --> DATABASE
    
    %% Styling
    classDef frontend fill:#e3f2fd,stroke:#1976d2,stroke-width:2px
    classDef backend fill:#f3e5f5,stroke:#7b1fa2,stroke-width:2px
    classDef data fill:#e8f5e8,stroke:#388e3c,stroke-width:2px
    classDef external fill:#fff3e0,stroke:#f57c00,stroke-width:2px
    
    class UI,ROUTER,STATE frontend
    class API,AUTH,BUSINESS backend
    class DATABASE,CACHE,FILES data
    class GITHUB,EMAIL,MONITORING external
```

### Container Diagram Template
```mermaid
graph TB
    subgraph "User Devices"
        BROWSER[Web Browser]
        MOBILE[Mobile Device]
    end
    
    subgraph "Application Containers"
        FRONTEND[Frontend Container<br/>React SPA]
        BACKEND[Backend Container<br/>Node.js API]
        SYNC[Sync Container<br/>Background Service]
    end
    
    subgraph "Data Containers"
        DATABASE[Database Container<br/>PostgreSQL]
        CACHE[Cache Container<br/>Redis]
    end
    
    subgraph "External Systems"
        GITHUB_API[GitHub REST API]
        EMAIL_SERVICE[Email Service]
    end
    
    %% User interactions
    BROWSER --> FRONTEND
    MOBILE --> FRONTEND
    
    %% Internal communications
    FRONTEND --> BACKEND
    BACKEND --> DATABASE
    BACKEND --> CACHE
    SYNC --> DATABASE
    SYNC --> GITHUB_API
    BACKEND --> EMAIL_SERVICE
    
    %% Styling
    classDef user fill:#e8eaf6,stroke:#3f51b5,stroke-width:2px
    classDef app fill:#e3f2fd,stroke:#1976d2,stroke-width:2px
    classDef data fill:#e8f5e8,stroke:#388e3c,stroke-width:2px
    classDef external fill:#fff3e0,stroke:#f57c00,stroke-width:2px
    
    class BROWSER,MOBILE user
    class FRONTEND,BACKEND,SYNC app
    class DATABASE,CACHE data
    class GITHUB_API,EMAIL_SERVICE external
```

### Sequence Diagram Template
```mermaid
sequenceDiagram
    participant User as User Browser
    participant Frontend as React Frontend
    participant Backend as API Server
    participant Database as PostgreSQL
    participant External as GitHub API

    Note over User,External: Example User Login Flow
    
    User->>Frontend: Navigate to dashboard
    Frontend->>Frontend: Check local auth token
    
    alt Token exists and valid
        Frontend->>Backend: Request user data
        Backend->>Database: Query user info
        Database-->>Backend: Return user data
        Backend-->>Frontend: Send user info
        Frontend->>User: Display dashboard
    else No token or invalid
        Frontend->>User: Redirect to login
        User->>Frontend: Initiate OAuth login
        Frontend->>External: OAuth authorization request
        External-->>User: OAuth consent page
        User->>External: Grant permission
        External-->>Frontend: Authorization code
        Frontend->>Backend: Exchange code for token
        Backend->>External: Validate with GitHub
        External-->>Backend: User info and token
        Backend->>Database: Store user session
        Backend-->>Frontend: Return JWT token
        Frontend->>User: Redirect to dashboard
    end
```

### Entity Relationship Diagram Template
```mermaid
erDiagram
    USERS {
        uuid id PK "Primary key"
        varchar username UK "Unique username"
        varchar email "Email address"
        varchar name "Display name"
        timestamp created_at "Creation timestamp"
        timestamp updated_at "Update timestamp"
    }
    
    ROLES {
        uuid id PK "Primary key"
        varchar name UK "Role name"
        text description "Role description"
        timestamp created_at "Creation timestamp"
    }
    
    USER_ROLES {
        uuid user_id FK "Foreign key to users"
        uuid role_id FK "Foreign key to roles"
        timestamp assigned_at "Assignment timestamp"
    }
    
    SESSIONS {
        uuid id PK "Primary key"
        uuid user_id FK "Foreign key to users"
        varchar token_hash "Hashed session token"
        timestamp expires_at "Expiration timestamp"
        timestamp created_at "Creation timestamp"
    }
    
    %% Relationships
    USERS ||--o{ USER_ROLES : "has roles"
    ROLES ||--o{ USER_ROLES : "assigned to users"
    USERS ||--o{ SESSIONS : "has sessions"
```

### State Machine Diagram Template
```mermaid
stateDiagram-v2
    [*] --> Idle
    
    Idle --> Processing : Start Process
    Idle --> Error : Invalid Input
    
    Processing --> Success : Process Complete
    Processing --> Retry : Transient Error
    Processing --> Failed : Fatal Error
    
    Retry --> Processing : Retry Attempt
    Retry --> Failed : Max Retries Exceeded
    
    Success --> Idle : Reset
    Failed --> Idle : Reset
    Error --> Idle : Reset
    
    state Processing {
        [*] --> Validating
        Validating --> Executing
        Executing --> Finalizing
        Finalizing --> [*]
    }
    
    note right of Processing
        Processing includes:
        - Input validation
        - Business logic execution
        - Result finalization
    end note
    
    note right of Retry
        Retry logic:
        - Exponential backoff
        - Maximum 3 attempts
        - Log each retry
    end note
```

## Best Practices

### 1. Naming Conventions
- Use UPPERCASE for node IDs: `DATABASE`, `API_SERVER`
- Use descriptive labels in square brackets: `[PostgreSQL Database]`
- Keep labels concise but clear
- Use consistent naming patterns across diagrams

### 2. Grouping and Organization
- Use subgraphs for logical grouping
- Group related components together
- Use consistent subgraph naming
- Order subgraphs logically (top to bottom, left to right)

### 3. Styling and Colors
- Define CSS classes for consistent styling
- Use color coding for different types of components
- Apply classes consistently across similar diagrams
- Keep color schemes accessible and professional

### 4. Comments and Documentation
- Add notes for complex relationships
- Document assumptions and constraints
- Include legends when using custom symbols
- Add version information for evolving diagrams

### 5. Layout and Flow
- Follow logical flow direction (top-down, left-right)
- Keep connection lines clear and minimal
- Avoid crossing lines when possible
- Group related connections

## Testing Your Diagrams

Before committing Mermaid diagrams:

1. **Validate Syntax**: Test in Mermaid Live Editor (https://mermaid.live)
2. **Check Rendering**: Ensure all elements render correctly
3. **Verify Labels**: Confirm all text is readable and properly formatted
4. **Test Responsiveness**: Check how diagrams look at different sizes
5. **Accessibility**: Ensure color choices work for colorblind users

## Common Mermaid Types for This Project

### Graph Types
- `graph TB` - Top to Bottom (recommended for architecture)
- `graph LR` - Left to Right (good for workflows)
- `flowchart TD` - Enhanced flowchart syntax

### Diagram Types
- `sequenceDiagram` - For interaction flows
- `erDiagram` - For database relationships
- `stateDiagram-v2` - For state machines
- `classDiagram` - For class relationships
- `gitgraph` - For git workflows

## Example Safe Node Patterns

```mermaid
graph TB
    %% Safe patterns for common scenarios
    
    %% Technology stacks
    REACT[React 18 Frontend]
    NODE[Node.js 18 Backend]
    POSTGRES[PostgreSQL 15 Database]
    
    %% Services with versions
    API_V1[API Service v1.0]
    AUTH_SVC[Authentication Service]
    SYNC_SVC[Data Sync Service]
    
    %% External integrations
    GITHUB_API[GitHub REST API v4]
    EMAIL_SVC[Email Service Provider]
    
    %% Infrastructure
    DOCKER_CONTAINER[Docker Container]
    KUBERNETES_POD[Kubernetes Pod]
    NGINX_PROXY[Nginx Reverse Proxy]
```

This template helps ensure consistent, error-free Mermaid diagrams across the project.
