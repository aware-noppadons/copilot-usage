# Diagram Template: Container Diagram (C4 Level 2)

## Purpose
Shows the major technical building blocks of the system, including applications, databases, and microservices. Each container is a separately deployable unit that executes code or stores data.

## When to Use
- Architectural planning and technology selection
- DevOps and deployment planning
- Understanding system structure for development teams
- Communication between architects and development teams

## Template Structure

### 1. Title
**Container Diagram: [System Name]**

### 2. System Overview
Brief description of the system's architecture and container strategy.

### 3. Mermaid Diagram
```mermaid
C4Container
    title Container Diagram for [System Name]
    
    Person(user, "User", "System user")
    
    Container_Boundary(system, "[System Name]") {
        Container(web, "Web Application", "React, TypeScript", "Provides UI and handles user interactions")
        Container(api, "API Gateway", "Node.js, Express", "Handles API routing and authentication")
        Container(service1, "Business Service", "Java, Spring Boot", "Handles business logic")
        Container(service2, "Data Service", "Python, FastAPI", "Manages data operations")
        ContainerDb(db, "Database", "PostgreSQL", "Stores application data")
        ContainerDb(cache, "Cache", "Redis", "Caches frequently accessed data")
    }
    
    System_Ext(external, "External API", "Third-party service")
    
    Rel(user, web, "Uses", "HTTPS")
    Rel(web, api, "Makes API calls", "REST/HTTPS")
    Rel(api, service1, "Routes requests", "HTTP")
    Rel(service1, service2, "Requests data", "HTTP")
    Rel(service2, db, "Reads/Writes", "SQL")
    Rel(service2, cache, "Caches data", "Redis Protocol")
    Rel(service1, external, "Gets data", "REST/HTTPS")
    
    UpdateLayoutConfig($c4ShapeInRow="3", $c4BoundaryInRow="1")
```

### 4. ASCII Alternative
```
┌─────────────────────────────────────────────────────────────┐
│                    [System Name]                            │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐  │
│  │Web App      │  │API Gateway  │  │Business Service     │  │
│  │React/TS     │─▶│Node.js      │─▶│Java/Spring          │  │
│  └─────────────┘  └─────────────┘  └─────────────────────┘  │
│                            │               │                │
│                            ▼               ▼                │
│                   ┌─────────────┐  ┌─────────────────────┐  │
│                   │Data Service │  │Database             │  │
│                   │Python/FastAPI│─▶│PostgreSQL           │  │
│                   └─────────────┘  └─────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

### 5. Container Inventory
| Container | Technology | Purpose | Scaling Strategy | Dependencies |
|-----------|------------|---------|------------------|--------------|
| [Container Name] | [Tech Stack] | [Purpose] | [Strategy] | [Dependencies] |

### 6. Technology Decisions
| Decision | Rationale | Alternatives Considered | Trade-offs |
|----------|-----------|------------------------|------------|
| [Technology Choice] | [Why chosen] | [Other options] | [Pros/Cons] |

### 7. Container Relationships
| From Container | To Container | Relationship Type | Protocol | Purpose |
|----------------|--------------|-------------------|----------|---------|
| [Source] | [Target] | [Type] | [Protocol] | [Purpose] |

### 8. Deployment Considerations
- **Containerization**: Docker containers, Kubernetes orchestration
- **Scaling**: Horizontal/vertical scaling strategies for each container
- **Data Persistence**: Volume mounting and data backup strategies
- **Service Discovery**: How containers find and communicate with each other
- **Load Balancing**: Distribution strategies for high availability

### 9. Security Boundaries
- Network segmentation between containers
- Authentication and authorization flows
- Data encryption in transit and at rest
- Container security and vulnerability scanning

### 10. Monitoring & Observability
- Logging aggregation across containers
- Metrics collection and monitoring
- Distributed tracing for request flows
- Health checks and alerting strategies
