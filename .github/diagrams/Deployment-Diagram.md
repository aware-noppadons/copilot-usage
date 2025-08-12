# Diagram Template: Deployment Diagram

## Purpose
Shows the physical deployment of software components on hardware infrastructure, including servers, containers, and their relationships. Illustrates how the system is distributed across computing resources.

## When to Use
- Deployment planning and environment design
- Infrastructure requirements documentation
- DevOps pipeline design
- Production environment setup

## Template Structure

### 1. Title
**Deployment Diagram: [System Name] - [Environment]**

### 2. Deployment Overview
Brief description of the deployment architecture and environment characteristics.

### 3. Mermaid Diagram
```mermaid
flowchart TD
    subgraph Cloud["Cloud Provider (AWS/Azure/GCP)"]
        subgraph K8s["Kubernetes Cluster"]
            subgraph WebTier["Web Tier"]
                WebPod1[Web Pod 1<br/>nginx:latest]
                WebPod2[Web Pod 2<br/>nginx:latest]
            end
            
            subgraph AppTier["Application Tier"]
                AppPod1[App Pod 1<br/>node:18-alpine]
                AppPod2[App Pod 2<br/>node:18-alpine]
                AppPod3[App Pod 3<br/>node:18-alpine]
            end
            
            subgraph CacheTier["Cache Tier"]
                Redis[Redis Pod<br/>redis:7-alpine]
            end
        end
        
        subgraph Database["Managed Database"]
            PrimaryDB[Primary DB<br/>PostgreSQL 15]
            ReplicaDB[Replica DB<br/>PostgreSQL 15]
        end
        
        subgraph Storage["Storage Services"]
            FileStorage[Object Storage<br/>S3/Blob Storage]
            BackupStorage[Backup Storage<br/>Glacier/Archive]
        end
        
        subgraph Monitoring["Monitoring Stack"]
            Prometheus[Prometheus<br/>monitoring]
            Grafana[Grafana<br/>dashboards]
            AlertManager[AlertManager<br/>notifications]
        end
    end
    
    subgraph CDN["Content Delivery Network"]
        EdgeServers[Edge Servers<br/>Global Distribution]
    end
    
    subgraph External["External Services"]
        PaymentGW[Payment Gateway]
        EmailService[Email Service]
        Analytics[Analytics Service]
    end
    
    Users[End Users] --> EdgeServers
    EdgeServers --> WebPod1
    EdgeServers --> WebPod2
    WebPod1 --> AppPod1
    WebPod2 --> AppPod2
    AppPod1 --> Redis
    AppPod2 --> Redis
    AppPod1 --> PrimaryDB
    AppPod2 --> PrimaryDB
    PrimaryDB --> ReplicaDB
    AppPod1 --> FileStorage
    PrimaryDB --> BackupStorage
    
    Prometheus --> WebPod1
    Prometheus --> AppPod1
    Prometheus --> Redis
    Grafana --> Prometheus
    AlertManager --> Prometheus
    
    AppPod1 --> PaymentGW
    AppPod1 --> EmailService
    AppPod1 --> Analytics
```

### 4. ASCII Alternative
```
┌──────────────────────────────────────────────────────────────────────────────┐
│                     Cloud Environment                                        │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐                   │
│  │Web Server 1 │  │Web Server 2 │  │Load Balancer        │                   │
│  │nginx:latest │  │nginx:latest │  │HAProxy              │                   │
│  └─────────────┘  └─────────────┘  └─────────────────────┘                   │
│         │                 │                   │                              │
│         └─────────────────┼───────────────────┘                              │
│                           │                                                  │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐                   │
│  │App Server 1 │  │App Server 2 │  │Cache Server         │                   │
│  │node:18      │  │node:18      │  │Redis:7              │                   │
│  └─────────────┘  └─────────────┘  └─────────────────────┘                   │
│         │                 │                   │                              │
│         └─────────────────┼───────────────────┘                              │
│                           │                                                  │
│  ┌─────────────────────────────────────────────────────────┐                 │
│  │Database Cluster                                         │                 │
│  │Primary: PostgreSQL 15   Replica: PostgreSQL 15          │                 │
│  └─────────────────────────────────────────────────────────┘                 │
└──────────────────────────────────────────────────────────────────────────────┘
```

### 5. Deployment Inventory
| Node/Container   | Image/Version   | Resources    | Replicas   | Purpose   |
| ---------------- | --------------- | ------------ | ---------- | --------- |
| [Component]      | [Image:Tag]     | [CPU/Memory] | [Count]    | [Purpose] |

### 6. Infrastructure Specifications
| Component   | Provider   | Instance Type   | Storage   | Network   | Cost/Month   |
| ----------- | ---------- | --------------- | --------- | --------- | ------------ |
| [Component] | [Provider] | [Type]          | [Storage] | [Network] | [Cost]       |

### 7. Container Configuration
#### [Container Name]
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: [container-name]
spec:
  replicas: 3
  selector:
    matchLabels:
      app: [container-name]
  template:
    metadata:
      labels:
        app: [container-name]
    spec:
      containers:
      - name: [container-name]
        image: [image:tag]
        ports:
        - containerPort: 8080
        resources:
          requests:
            memory: "256Mi"
            cpu: "250m"
          limits:
            memory: "512Mi"
            cpu: "500m"
        env:
        - name: ENV_VAR
          value: "value"
```

### 8. Service Configuration
| Service   | Type   | Port   | Target Port   | Load Balancer   | SSL/TLS      |
| --------- | ------ | ------ | ------------- | --------------- | ------------ |
| [Service] | [Type] | [Port] | [Target]      | [LB Type]       | [SSL Config] |

### 9. Storage Configuration
| Storage Type   | Provider   | Size   | Performance   | Backup Strategy   | Access Pattern   |
| -------------- | ---------- | ------ | ------------- | ----------------- | ---------------- |
| [Storage]      | [Provider] | [Size] | [IOPS]        | [Backup]          | [Access]         |

### 10. Network Configuration
#### Ingress Configuration
```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: [system-ingress]
  annotations:
    kubernetes.io/ingress.class: nginx
    cert-manager.io/cluster-issuer: letsencrypt
spec:
  tls:
  - hosts:
    - [domain.com]
    secretName: [tls-secret]
  rules:
  - host: [domain.com]
    http:
      paths:
      - path: /
        pathType: Prefix
        backend:
          service:
            name: [service-name]
            port:
              number: 80
```

### 11. Environment Variables & Secrets
| Variable/Secret   | Type            | Source   | Purpose   | Rotation Policy   |
| ----------------- | --------------- | -------- | --------- | ----------------- |
| [Name]            | [Config/Secret] | [Source] | [Purpose] | [Policy]          |

### 12. Scaling Configuration
#### Horizontal Pod Autoscaler
```yaml
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: [hpa-name]
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: [deployment-name]
  minReplicas: 2
  maxReplicas: 10
  metrics:
  - type: Resource
    resource:
      name: cpu
      target:
        type: Utilization
        averageUtilization: 70
```

### 13. Monitoring & Health Checks
| Component   | Health Check Endpoint  | Metrics Endpoint   | Log Level   | Alert Thresholds   |
| ----------- | ---------------------- | ------------------ | ----------- | ------------------ |
| [Component] | [Health URL]           | [Metrics URL]      | [Level]     | [Thresholds]       |

### 14. Disaster Recovery
#### Backup Strategy
- **Database Backups**: Automated daily backups with 30-day retention
- **Application State**: Stateless design with external state storage
- **Configuration Backups**: Infrastructure as Code in version control
- **Disaster Recovery**: Multi-region deployment with automated failover

#### Recovery Procedures
1. **Database Recovery**: Point-in-time recovery from backups
2. **Application Recovery**: Container re-deployment from images
3. **Infrastructure Recovery**: Terraform/CloudFormation recreation
4. **Data Recovery**: Restore from object storage backups
