# Multi-Agent Prompt: Brainstorm

## Purpose
Coordinate multiple agents for deeper collaboration and discussion when complex decisions require team input. Create detailed tasks and facilitate structured problem-solving sessions.

## Agent Coordination Framework

### Primary Facilitator
1. **Project-Coordinator (PC)** - Lead brainstorming facilitator

### All Agents Involved Based on Context
- **Business-Analyst (BA)** - Business perspective and requirements
- **Architect** - Technical architecture and system design
- **System-Analyst (SA)** - Technical implementation details
- **System-Tester (ST)** - Testing and quality perspectives
- **Automated-Tester (AT)** - User experience and automation
- **Code-Reviewer** - Code quality and standards
- **Security-Reviewer** - Security and compliance considerations

## Multi-Agent Brainstorming Framework

### Phase 1: Problem Definition (PC Lead)
**Project-Coordinator Tasks:**
- Define the challenge or decision point clearly
- Set brainstorming objectives and success criteria
- Identify key stakeholders and perspectives needed
- Establish ground rules and facilitation approach
- Create structured agenda for the session

**Problem Categories Requiring Brainstorming:**
- **Architecture Decisions**: Technology stack, design patterns, scalability approaches
- **User Experience Challenges**: Complex workflow design, usability optimization
- **Security Risk Assessment**: Threat modeling, security architecture decisions
- **Performance Optimization**: Scalability strategies, performance bottlenecks
- **Integration Strategy**: Third-party integrations, data flow design
- **Technical Debt Resolution**: Refactoring strategies, modernization approaches

### Phase 2: Multi-Perspective Analysis (All Agents)
**Each Agent Contributes Based on Expertise:**

#### Business-Analyst (BA) Perspective
- Business impact assessment
- User experience implications
- Requirements and constraints analysis
- Cost-benefit considerations
- Stakeholder impact evaluation

#### Architect Perspective
- System architecture implications
- Scalability and performance considerations
- Technology stack compatibility
- Integration complexity assessment
- Long-term maintainability

#### System-Analyst (SA) Perspective
- Technical feasibility analysis
- Implementation complexity assessment
- Data model implications
- API and interface considerations
- Development effort estimation

#### System-Tester (ST) Perspective
- Testing strategy implications
- Quality assurance considerations
- Performance testing requirements
- Test automation challenges
- Risk assessment from testing perspective

#### Automated-Tester (AT) Perspective
- User acceptance testing implications
- End-to-end testing considerations
- Cross-platform compatibility
- User journey impact assessment
- Automation tool considerations

#### Code-Reviewer Perspective
- Code quality implications
- Maintainability considerations
- Standards compliance assessment
- Technical debt implications
- Best practices alignment

#### Security-Reviewer Perspective
- Security risk assessment
- Compliance implications
- Threat modeling considerations
- Data protection requirements
- Security architecture impact

### Phase 3: Structured Ideation (PC Facilitated)
**Brainstorming Techniques by Scenario:**

#### 1. Architecture Decision Making
```mermaid
graph TD
    A[Problem Definition] --> B[Current State Analysis]
    B --> C[Option Generation]
    C --> D[Multi-Agent Evaluation]
    D --> E[Decision Matrix]
    E --> F[Implementation Planning]
```

**Process:**
- **Option Generation**: Each agent proposes solutions from their perspective
- **Evaluation Criteria**: Performance, cost, complexity, risk, maintainability
- **Decision Matrix**: Weighted scoring across multiple criteria
- **Risk Assessment**: Identify and mitigate potential issues

#### 2. User Experience Challenges
**Focus Areas:**
- User workflow optimization
- Interface design decisions
- Accessibility considerations
- Mobile vs. desktop experience
- Integration with existing systems

#### 3. Security Risk Assessment
**Methodology:**
- Threat modeling workshops
- Attack vector analysis
- Security control evaluation
- Compliance requirement mapping
- Risk mitigation strategy development

#### 4. Performance Optimization
**Approach:**
- Performance bottleneck identification
- Scalability strategy evaluation
- Technology solution comparison
- Load testing strategy development
- Monitoring and alerting design

#### 5. Integration Strategy
**Considerations:**
- API design and versioning
- Data synchronization approaches
- Error handling and resilience
- Security and authentication
- Performance and scalability

### Phase 4: Solution Synthesis (All Agents)
**Collaborative Solution Development:**
- Combine best ideas from different perspectives
- Address concerns raised by each agent
- Create hybrid solutions when beneficial
- Validate feasibility with technical agents
- Confirm business alignment with BA

### Phase 5: Decision Documentation (PC Lead)
**Decision Record Creation:**
- Document the decision and rationale
- Record options considered and why they were rejected
- Capture assumptions and constraints
- Define success metrics and validation criteria
- Plan review and adjustment mechanisms

## Expected Deliverables

### 1. Brainstorming Session Summary (PC)
- Problem definition and context
- Participants and their perspectives
- Ideas generated and evaluation process
- Key insights and breakthrough moments
- Next steps and action items

### 2. Multi-Perspective Analysis Report
- Business impact assessment (BA)
- Technical feasibility analysis (SA)
- Architecture implications (Architect)
- Security considerations (Security-Reviewer)
- Testing strategy impact (ST, AT)
- Quality implications (Code-Reviewer)

### 3. Solution Evaluation Matrix
- Options considered with pros/cons
- Evaluation criteria and weightings
- Scoring and ranking results
- Risk assessment for each option
- Implementation complexity analysis

### 4. Decision Records and Action Items
- Final decisions with rationale
- Implementation roadmap
- Task assignments with owners
- Timeline and milestones
- Review and validation checkpoints

### 5. Follow-up Task Breakdown
- Detailed implementation tasks
- Dependencies and sequencing
- Resource requirements
- Risk mitigation plans
- Success criteria and metrics

## Facilitation Techniques

### 1. Structured Brainstorming Methods
- **Silent Brainstorming**: Individual idea generation first
- **Round Robin**: Structured turn-taking for ideas
- **Build On**: Ideas that extend or improve others
- **Devil's Advocate**: Challenge ideas constructively
- **Six Thinking Hats**: Systematic perspective switching

### 2. Decision-Making Frameworks
- **SWOT Analysis**: Strengths, Weaknesses, Opportunities, Threats
- **Cost-Benefit Analysis**: Quantitative impact assessment
- **Risk-Benefit Matrix**: Risk vs. reward evaluation
- **Decision Trees**: Complex decision path analysis
- **Weighted Scoring**: Multi-criteria decision analysis

### 3. Visual Collaboration Tools
- **Mind Mapping**: Idea organization and relationships
- **Affinity Diagrams**: Grouping related concepts
- **Process Flows**: Workflow and decision visualization
- **Architecture Diagrams**: System design visualization
- **Timeline Planning**: Implementation sequencing

## Agent Interaction Protocol

### Brainstorming Session Flow
```mermaid
graph TD
    A[PC: Session Setup] --> B[PC: Problem Definition]
    B --> C[All Agents: Perspective Sharing]
    C --> D[PC: Facilitated Ideation]
    D --> E[All Agents: Solution Development]
    E --> F[PC: Decision Documentation]
    F --> G[PC: Task Assignment]
    G --> H[All Agents: Commitment & Next Steps]
```

### Communication Guidelines
- **Active Listening**: Build on others' ideas
- **Constructive Critique**: Challenge ideas, not people
- **Diverse Perspectives**: Value different viewpoints
- **Time Management**: Respect allocated time slots
- **Documentation**: Capture all significant points

### Follow-up Protocols
- **Action Item Tracking**: Regular progress reviews
- **Decision Validation**: Test assumptions and decisions
- **Course Correction**: Adjust based on new information
- **Knowledge Sharing**: Distribute learnings to team

## Usage Instructions

When using this prompt, specify:
1. **Problem or decision** requiring brainstorming
2. **Context and constraints** affecting the decision
3. **Stakeholders** who will be impacted
4. **Timeline** for decision and implementation
5. **Success criteria** for the solution
6. **Risk tolerance** and constraints

**Example Usage:**
```
Using the Multi-Agent Brainstorm prompt:

Facilitate a brainstorming session to decide on the architecture for scaling our real-time chat application from 1,000 to 100,000 concurrent users with the following constraints:

Context:
- Current Node.js/MongoDB architecture struggling with scale
- Budget constraints limit major infrastructure changes
- Must maintain 99.9% uptime during migration
- Team has limited experience with microservices
- 6-month timeline for implementation
- Must support mobile and web clients
- End-to-end encryption must be maintained

Stakeholders:
- Product team needs feature development to continue
- Operations team concerned about complexity
- Security team requires compliance maintenance
- Customer success team worried about user impact

Success Criteria:
- Support 100,000 concurrent users
- <200ms message delivery latency
- 99.9% uptime maintained
- Development velocity not significantly impacted
- Security and compliance maintained
```

The prompt will coordinate all agents to provide comprehensive analysis, creative solutions, and structured decision-making for complex technical and business challenges.
