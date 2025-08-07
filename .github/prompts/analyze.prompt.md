# Multi-Agent Prompt: Analyze

## Purpose
Coordinate multiple agents to analyze user story or function to create comprehensive plan, detailed requirements, and system specifications including diagrams and architectural designs.

## CRITICAL RESPONSE FORMAT
**YOU MUST respond as multiple distinct agents with clear attribution. Each agent section MUST start with:**
```markdown
## **[Agent-Name]** [Section Title]
```
**Use horizontal rules (---) to separate agent responses.**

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

**IMPORTANT**: All generated documents MUST be placed in `./generated_doc/` with appropriate subdirectories:

```
./generated_doc/
├── business_analysis/
├── project_planning/
├── architecture/
├── detailed_design/
└── supporting_analysis/
```

### 1. Business Analysis Documents (BA) → `./generated_doc/business_analysis/`
- `user_stories.md` - User story specifications with acceptance criteria
- `srs.md` - Business Requirements Specification (SRS)
- `use_case_diagrams.md` - Use case diagrams (Mermaid)
- `wireframes.md` - Wireframes and user journey maps
- `requirements_matrix.md` - Functional and non-functional requirements matrix

### 2. Project Planning Documents (PC) → `./generated_doc/project_planning/`
- `project_plan.md` - Project execution plan with timelines
- `raci_matrix.md` - RACI matrix for responsibilities
- `task_dependencies.md` - Task dependency network
- `risk_assessment.md` - Risk assessment and mitigation plan
- `quality_gates.md` - Quality gate definitions

### 3. Architecture Documents (Architect) → `./generated_doc/architecture/`
- `system_context.md` - System Context Diagram (C4)
- `container_diagram.md` - Container Diagram (C4)
- `technology_architecture.md` - Technology architecture overview
- `security_architecture.md` - Security architecture principles
- `integration_architecture.md` - Integration architecture

### 4. Detailed Design Documents (SA) → `./generated_doc/detailed_design/`
- `component_diagram.md` - Component Diagram (C4)
- `class_diagrams.md` - Class diagrams and object models
- `sequence_diagrams.md` - Sequence diagrams for key processes
- `database_design.md` - Database design and ER diagrams
- `api_specifications.md` - API specifications (OpenAPI/Swagger)
- `state_machine_diagrams.md` - State machine diagrams
- `data_flow_diagrams.md` - Data flow diagrams

### 5. Supporting Analysis → `./generated_doc/supporting_analysis/`
- `security_requirements.md` - Security requirements analysis
- `testing_strategy.md` - Testing strategy and approach
- `performance_considerations.md` - Performance and scalability considerations
- `integration_requirements.md` - Integration requirements

## Agent Interaction Protocol

### Response Format Requirements
**CRITICAL**: Each agent MUST format their responses with clear attribution headers:

```markdown
## **Business-Analyst** Analysis

[Business-Analyst content here]

---

## **Project-Coordinator** Planning

[Project-Coordinator content here]

---

## **Architect** Design

[Architect content here]

---

## **System-Analyst** Specifications

[System-Analyst content here]
```

### Agent Persona Instructions
When responding, you MUST:
1. **Switch agent personas** throughout your response
2. **Use the exact agent attribution format** shown above
3. **Speak from each agent's perspective** using first-person when appropriate
4. **Include the agent name in bold with double asterisks** in section headers
5. **Separate each agent's contribution** with horizontal rules (---)
6. **Create actual files** in the specified `./generated_doc/` subdirectories
7. **Reference the created files** in your response with proper file paths

### File Creation Requirements
Each agent MUST create their deliverable files using the file paths specified in the Expected Deliverables section. Example:
- Business-Analyst creates `./generated_doc/business_analysis/user_stories.md`
- Project-Coordinator creates `./generated_doc/project_planning/project_plan.md`
- Architect creates `./generated_doc/architecture/system_context.md`
- System-Analyst creates `./generated_doc/detailed_design/api_specifications.md`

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

**Expected Response Format Example:**
```markdown
## **Business-Analyst** Requirements Analysis

I've analyzed the real-time chat application requirements and created comprehensive documentation in `./generated_doc/business_analysis/`:

**Created Files:**
- `./generated_doc/business_analysis/user_stories.md`
- `./generated_doc/business_analysis/srs.md`
- `./generated_doc/business_analysis/use_case_diagrams.md`

**Key User Stories Identified:**
1. As a user, I want to send real-time messages to individuals and groups...
[BA content continues]

---

## **Project-Coordinator** Project Planning

Based on the Business-Analyst's requirements, I've developed the project plan and saved it to `./generated_doc/project_planning/`:

**Created Files:**
- `./generated_doc/project_planning/project_plan.md`
- `./generated_doc/project_planning/raci_matrix.md`
- `./generated_doc/project_planning/risk_assessment.md`

**Timeline Overview:**
- Phase 1: Architecture & Design (4 weeks)
- Phase 2: Core Development (16 weeks)
[PC content continues]

---

## **Architect** System Architecture

Following the project constraints, I've designed a microservices architecture and documented it in `./generated_doc/architecture/`:

**Created Files:**
- `./generated_doc/architecture/system_context.md`
- `./generated_doc/architecture/container_diagram.md`
- `./generated_doc/architecture/technology_architecture.md`

**System Context Diagram:**
[Architect content continues]

---

## **System-Analyst** Technical Specifications

Building on the architecture, I've created detailed technical specifications in `./generated_doc/detailed_design/`:

**Created Files:**
- `./generated_doc/detailed_design/api_specifications.md`
- `./generated_doc/detailed_design/database_design.md`
- `./generated_doc/detailed_design/sequence_diagrams.md`

**Database Schema:**
[SA content continues]
```

The prompt will coordinate all relevant agents to provide comprehensive analysis covering business, technical, architectural, and security aspects.
