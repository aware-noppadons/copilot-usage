# Diagram Template: Network Architecture Diagram

## Purpose
Shows the network infrastructure, components, and connections that support the software system. Includes servers, databases, load balancers, firewalls, and network segments.

## When to Use
- Infrastructure planning and design
- Security architecture and network segmentation
- Deployment planning and environment setup
- Network troubleshooting and optimization

## Template Structure

### 1. Title
**Network Architecture Diagram: [System/Environment Name]**

### 2. Architecture Overview
Brief description of the network architecture and environment scope.

### 3. Mermaid Diagram
```mermaid
flowchart TD
    subgraph Internet["Internet"]
        User[Users]
    end
    
    subgraph DMZ["DMZ Zone"]
        LB[Load Balancer<br/>HAProxy]
        WAF[Web Application<br/>Firewall]
    end
    
    subgraph PublicSubnet["Public Subnet - 10.0.1.0/24"]
        Web1[Web Server 1<br/>10.0.1.10]
        Web2[Web Server 2<br/>10.0.1.11]
    end
    
    subgraph PrivateSubnet["Private Subnet - 10.0.2.0/24"]
        App1[App Server 1<br/>10.0.2.10]
        App2[App Server 2<br/>10.0.2.11]
        Cache[Redis Cache<br/>10.0.2.20]
    end
    
    subgraph DatabaseSubnet["Database Subnet - 10.0.3.0/24"]
        DB1[Primary DB<br/>10.0.3.10]
        DB2[Replica DB<br/>10.0.3.11]
        Backup[Backup Storage<br/>10.0.3.20]
    end
    
    subgraph Management["Management Network - 10.0.4.0/24"]
        Monitor[Monitoring<br/>10.0.4.10]
        Log[Log Server<br/>10.0.4.11]
        Jump[Jump Server<br/>10.0.4.12]
    end
    
    User --> WAF
    WAF --> LB
    LB --> Web1
    LB --> Web2
    Web1 --> App1
    Web2 --> App2
    App1 --> Cache
    App2 --> Cache
    App1 --> DB1
    App2 --> DB1
    DB1 --> DB2
    DB1 --> Backup
    
    Monitor -.-> Web1
    Monitor -.-> App1
    Monitor -.-> DB1
    Log -.-> Web1
    Log -.-> App1
```

### 4. ASCII Alternative
```
Internet
│                                                          │
┌──────────────────────────────────────────────────────────┐
│   WAF  │───▶│Load Balance                                │
└──────────────────────────────────────────────────────────┘
│                                                          │
┌──────────────────────────────────────────────────────────┐
│             │Public Zon                                  │
│             │Web Server                                  │
└──────────────────────────────────────────────────────────┘
│                                                          │
┌──────────────────────────────────────────────────────────┐
│             │Private Zon                                 │
│             │App Servers                                 │
└──────────────────────────────────────────────────────────┘
│                                                          │
┌──────────────────────────────────────────────────────────┐
│             │DB Subnet                                   │
│             │Database                                    │
└──────────────────────────────────────────────────────────┘
```

### 5. Network Zones
| Zone        | CIDR       | Purpose   | Security Level   | Access Rules   |
| ----------- | ---------- | --------- | ---------------- | -------------- |
| [Zone Name] | [IP Range] | [Purpose] | [Level]          | [Access Rules] |

### 6. Network Components
| Component   | Type   | Location   | IP Address   | Purpose   | Specifications   |
| ----------- | ------ | ---------- | ------------ | --------- | ---------------- |
| [Component] | [Type] | [Zone]     | [IP]         | [Purpose] | [Specs]          |

### 7. Network Connectivity
| From     | To       | Protocol   | Port   | Purpose   | Security   |
| -------- | -------- | ---------: | ------ | --------- | ---------- |
| [Source] | [Target] | [Protocol] | [Port] | [Purpose] | [Security] |

### 8. Security Architecture
#### Firewalls and Security Groups
| Rule        | Direction   | Source   | Destination   | Protocol   | Port   | Action       |
| ----------- | ----------- | -------- | ------------- | ---------- | ------ | ------------ |
| [Rule Name] | [In/Out]    | [Source] | [Destination] | [Protocol] | [Port] | [Allow/Deny] |

#### Network Segmentation
- **DMZ Zone**: Public-facing components with restricted access
- **Application Zone**: Internal application servers with controlled access
- **Database Zone**: Data storage with strict access controls
- **Management Zone**: Administrative and monitoring tools

### 9. Load Balancing Strategy
| Load Balancer   | Type   | Algorithm   | Health Checks   | Backend Servers   |
| --------------- | ------ | ----------- | --------------- | ----------------- |
| [LB Name]       | [Type] | [Algorithm] | [Health Check]  | [Servers]         |

### 10. High Availability & Disaster Recovery
#### Redundancy
- **Web Tier**: Multiple web servers with load balancing
- **Application Tier**: Clustered application servers
- **Database Tier**: Primary-replica configuration with failover
- **Network**: Redundant network paths and equipment

#### Backup Strategy
- **Database Backups**: Automated daily backups with point-in-time recovery
- **Configuration Backups**: Network device and server configurations
- **Network Monitoring**: Continuous monitoring with alerting

### 11. Monitoring & Logging
| Component   | Monitoring Tool   | Metrics Collected   | Log Destination   |
| ----------- | ----------------- | ------------------- | ----------------- |
| [Component] | [Tool]            | [Metrics]           | [Log Server]      |

### 12. Network Performance
#### Bandwidth Requirements
| Connection   | Bandwidth   | Latency   | Throughput   |
| ------------ | ----------- | --------- | ------------ |
| [Connection] | [Bandwidth] | [Latency] | [Throughput] |

#### Capacity Planning
- **Current Usage**: [Current metrics]
- **Growth Projections**: [Expected growth]
- **Scaling Strategy**: [How to scale]

### 13. Compliance & Standards
- **Network Standards**: [Standards followed]
- **Security Compliance**: [Compliance requirements]
- **Documentation Requirements**: [Required documentation]
- **Change Management**: [Network change procedures]
