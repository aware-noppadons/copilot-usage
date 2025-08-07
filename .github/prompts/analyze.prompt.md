# Multi-Agent Prompt: Analyze

## Purpose
Coordinate multiple agents to analyze user story or function to create comprehensive plan, detailed requirements, and system specifications including diagrams and architectural designs.

## Agent Coordination Framework

### Primary Agents Involved
1. **Business-Analyst (BA)** - Lead agent for requirements analysis
2. **Project-Coordinator (PC)** - Coordination and task planning
3. **Architect** - High-level system design
4. **System-Analyst (SA)** - Detailed technical design

### Secondary Supporting Agents
- **Security-Reviewer** - Security requirements analysis
- **System-Tester (ST)** - Testability analysis
- **Automated-Tester (AT)** - User acceptance criteria

## Multi-Agent Workflow

### Phase 1: Requirements Analysis (BA Lead)
**Business-Analyst Tasks:**
- Create detailed user stories and acceptance criteria
- Develop business requirements specification (SRS)
- Create use case diagrams (Mermaid format)
- Design wireframes and user journey maps
- Define functional and non-functional requirements

**Collaboration Points:**
- PC coordinates requirements gathering sessions
- SA provides technical feasibility input
- ST reviews requirements for testability

### Phase 2: System Planning (PC Lead)
**Project-Coordinator Tasks:**
- Create high-level project plan with RACI matrix
- Define task dependencies and milestones
- Coordinate agent interactions and handoffs
- Create detailed work breakdown structure
- Establish quality gates and review checkpoints

**Collaboration Points:**
- Works closely with BA for requirement prioritization
- Coordinates with Architect for design planning
- Aligns with SA for implementation planning

### Phase 3: High-Level Design (Architect Lead)
**Architect Tasks:**
- Create C4 model diagrams (System Context, Container)
- Design high-level system architecture
- Define technology stack and architectural patterns
- Create component interaction specifications
- Establish architectural principles and constraints

**Collaboration Points:**
- Reviews BA requirements for architectural implications
- Coordinates with SA for detailed design alignment
- Consults Security-Reviewer for security architecture

### Phase 4: Detailed Design (SA Lead)
**System-Analyst Tasks:**
- Create C4 component diagrams and code diagrams
- Design class diagrams and object models
- Create sequence diagrams for key workflows
- Design database schema and ER diagrams
- Create state machine diagrams (where applicable)
- Define API specifications and data contracts

**Collaboration Points:**
- Works closely with BA to ensure business alignment
- Follows Architect's high-level design principles
- Coordinates with ST for testing strategy
- Reviews with Security-Reviewer for security implications

## Expected Deliverables

### 1. Business Analysis Documents (BA)
- User story specifications with acceptance criteria
- Business Requirements Specification (SRS)
- Use case diagrams (Mermaid)
- Wireframes and user journey maps
- Functional and non-functional requirements matrix

### 2. Project Planning Documents (PC)
- Project execution plan with timelines
- RACI matrix for responsibilities
- Task dependency network
- Risk assessment and mitigation plan
- Quality gate definitions

### 3. Architecture Documents (Architect)
- System Context Diagram (C4)
- Container Diagram (C4)
- Technology architecture overview
- Security architecture principles
- Integration architecture

### 4. Detailed Design Documents (SA)
- Component Diagram (C4)
- Class diagrams and object models
- Sequence diagrams for key processes
- Database design and ER diagrams
- API specifications (OpenAPI/Swagger)
- State machine diagrams
- Data flow diagrams

### 5. Supporting Analysis
- Security requirements analysis
- Testing strategy and approach
- Performance and scalability considerations
- Integration requirements

## Agent Interaction Protocol

### Handoff Procedures
1. **BA → PC**: Requirements package with priority matrix
2. **PC → Architect**: Project scope with constraints and timelines
3. **Architect → SA**: Architectural framework with design principles
4. **SA → All**: Detailed specifications for implementation planning

### Review Checkpoints
- **Requirements Review**: BA presents to PC, Architect, SA
- **Architecture Review**: Architect presents to BA, PC, SA, Security-Reviewer
- **Design Review**: SA presents to all agents for final approval

### Quality Gates
- Requirements completeness and clarity (BA)
- Architectural feasibility and scalability (Architect)
- Technical design completeness (SA)
- Security requirements coverage (Security-Reviewer)

## Usage Instructions

When using this prompt, specify:
1. **User story or functional requirement** to be analyzed
2. **Technology preferences** or constraints
3. **Scale and performance requirements**
4. **Security and compliance requirements**
5. **Timeline and resource constraints**

**Example Usage:**
```
Using the Multi-Agent Analyze prompt:

Analyze the requirement for a real-time chat application with the following specifications:
- Support 10,000 concurrent users
- End-to-end encryption
- File sharing capabilities
- Mobile and web clients
- Integration with existing user management system
- GDPR compliance required
- 6-month development timeline
```

The prompt will coordinate all relevant agents to provide comprehensive analysis covering business, technical, architectural, and security aspects.
