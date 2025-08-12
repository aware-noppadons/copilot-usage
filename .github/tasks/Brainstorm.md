# Task: Brainstorm

## Purpose
Facilitate deeper collaboration and discussion among agents to solve complex problems, explore innovative solutions, and align on challenging decisions that require multiple perspectives and expertise.

## When to Use Brainstorming
- **Complex Problem Solving**: Multi-faceted problems requiring diverse expertise
- **Innovation Requirements**: Need for creative or novel solutions
- **Conflicting Requirements**: Trade-offs between different concerns (security vs. usability)
- **Architecture Decisions**: Major technical decisions with long-term implications
- **Risk Assessment**: Comprehensive risk analysis requiring multiple viewpoints
- **Solution Validation**: Validating proposed solutions against various criteria

## Brainstorming Process Framework

### Phase 1: Preparation and Setup (15-20 minutes)
#### 1. Problem Definition
- **Problem Statement**: Clear, specific description of the challenge
- **Context**: Background information and constraints
- **Success Criteria**: What constitutes a successful outcome
- **Scope**: Boundaries and limitations for the brainstorming session

#### 2. Participant Identification
- **Required Agents**: Which agents must participate based on expertise needed
- **Optional Agents**: Which agents could provide valuable input
- **External Stakeholders**: Any external input or constraints to consider

#### 3. Information Gathering
- **Existing Solutions**: Current approaches and their limitations
- **Constraints**: Technical, business, regulatory, and resource constraints
- **Requirements**: Functional and non-functional requirements to consider

### Phase 2: Divergent Thinking (30-45 minutes)
#### 1. Idea Generation Rules
- **No Criticism**: All ideas are valid during generation phase
- **Quantity over Quality**: Generate as many ideas as possible
- **Build on Others**: Use others' ideas as springboards
- **Think Outside the Box**: Consider unconventional approaches

#### 2. Agent Perspectives
##### Business-Analyst Perspective
- User impact and business value
- Stakeholder concerns and requirements
- Process implications and workflow changes

##### Architect Perspective
- Technical feasibility and system impact
- Scalability and performance considerations
- Integration challenges and opportunities

##### System-Analyst Perspective
- Implementation complexity and effort
- Data model and interface implications
- Detailed technical requirements

##### Security-Reviewer Perspective
- Security risks and vulnerabilities
- Compliance and regulatory considerations
- Privacy and data protection impacts

##### Testing Perspectives (ST & AT)
- Testability and test coverage implications
- Quality assurance challenges
- Automation opportunities and constraints

##### Code-Reviewer Perspective
- Code quality and maintainability impacts
- Technical debt considerations
- Development best practices alignment

#### 3. Structured Ideation Techniques
- **Mind Mapping**: Visual exploration of related concepts
- **SCAMPER Method**: Substitute, Combine, Adapt, Modify, Put to other use, Eliminate, Reverse
- **Six Thinking Hats**: Different thinking perspectives (analytical, creative, optimistic, pessimistic, emotional, process)
- **What If Analysis**: Exploring hypothetical scenarios

### Phase 3: Convergent Thinking (20-30 minutes)
#### 1. Idea Categorization
- **High Impact/Low Effort**: Quick wins and immediate implementations
- **High Impact/High Effort**: Strategic initiatives requiring significant investment
- **Low Impact/Low Effort**: Nice-to-have improvements
- **Low Impact/High Effort**: Generally avoid unless strategic reasons

#### 2. Evaluation Criteria
- **Technical Feasibility**: Can it be implemented with available resources?
- **Business Value**: Does it solve the business problem effectively?
- **Risk Level**: What are the implementation and operational risks?
- **Time to Market**: How quickly can it be delivered?
- **Maintenance Burden**: Long-term maintenance and support requirements

#### 3. Solution Validation
- **Proof of Concept**: Can we validate the approach with a small experiment?
- **Stakeholder Alignment**: Do stakeholders support the direction?
- **Resource Availability**: Do we have the necessary skills and time?
- **Integration Impact**: How does it affect existing systems and processes?

### Phase 4: Decision Making and Planning (15-20 minutes)
#### 1. Solution Selection
- **Consensus Building**: Achieve agreement among agents
- **Risk Assessment**: Identify and plan for key risks
- **Trade-off Decisions**: Document decisions about competing priorities

#### 2. Implementation Planning
- **Task Breakdown**: Divide solution into actionable tasks
- **Agent Assignments**: Who will be responsible for what
- **Dependencies**: Identify task dependencies and prerequisites
- **Timeline**: Realistic timeline with milestones

#### 3. Success Metrics
- **Measurable Outcomes**: How will we know if the solution works?
- **Acceptance Criteria**: What must be true for the solution to be accepted?
- **Review Points**: When will we reassess progress and direction?

## Brainstorming Templates

### Problem Analysis Template
```markdown
## Problem Statement
**Core Issue**: [Clear description of the problem]
**Impact**: [Who/what is affected and how]
**Urgency**: [Timeline constraints and urgency level]
**Current State**: [How things work now]
**Desired State**: [How things should work]

## Constraints
- **Technical**: [Technology limitations]
- **Business**: [Budget, timeline, resource constraints]
- **Regulatory**: [Compliance requirements]
- **Strategic**: [Alignment with business strategy]

## Success Criteria
- [ ] [Specific measurable outcome 1]
- [ ] [Specific measurable outcome 2]
- [ ] [Specific measurable outcome 3]
```

### Idea Evaluation Matrix
| Idea     | Business Value   | Technical Feasibility  | Implementation Effort  | Risk Level     | Priority       |
| -------- | ---------------- | ---------------------- | ---------------------- | -------------- | -------------- |
| [Idea 1] | [High/Med/Low]   | [High/Med/Low]         | [High/Med/Low]         | [High/Med/Low] | [High/Med/Low] |

### Decision Record Template
```markdown
## Decision: [Title]
**Date**: [Date]
**Participants**: [List of agents involved]
**Context**: [Background and problem description]

**Decision**: [What was decided]
**Rationale**: [Why this decision was made]
**Alternatives Considered**: [Other options evaluated]
**Consequences**: [Expected positive and negative outcomes]

**Implementation Plan**:
1. [Step 1 - Owner - Timeline]
2. [Step 2 - Owner - Timeline]
3. [Step 3 - Owner - Timeline]

**Review Date**: [When to reassess this decision]
```

## Common Brainstorming Scenarios

### 1. Architecture Decision Making
**Participants**: Architect, System-Analyst, Security-Reviewer, Code-Reviewer
**Focus**: Technical trade-offs, scalability, maintainability
**Output**: Architecture decision record with implementation plan

### 2. User Experience Challenges
**Participants**: Business-Analyst, System-Analyst, Automated-Tester
**Focus**: User needs, usability, functional requirements
**Output**: Enhanced user stories and acceptance criteria

### 3. Security Risk Assessment
**Participants**: Security-Reviewer, Architect, System-Analyst, Code-Reviewer
**Focus**: Threat identification, risk mitigation, compliance
**Output**: Security requirements and implementation guidelines

### 4. Performance Optimization
**Participants**: Architect, System-Analyst, System-Tester, Code-Reviewer
**Focus**: Performance bottlenecks, optimization strategies
**Output**: Performance improvement plan and success metrics

### 5. Integration Strategy
**Participants**: Architect, System-Analyst, Business-Analyst, Security-Reviewer
**Focus**: System integration approaches, data flows, interfaces
**Output**: Integration architecture and implementation roadmap

## Post-Brainstorming Actions

### 1. Documentation
- **Session Summary**: Key decisions and outcomes
- **Action Items**: Specific tasks with owners and deadlines
- **Decision Records**: Formal documentation of major decisions
- **Updated Requirements**: Any changes to existing requirements

### 2. Communication
- **Stakeholder Updates**: Communicate decisions to relevant stakeholders
- **Team Briefings**: Share outcomes with development teams
- **Documentation Updates**: Update project documentation as needed

### 3. Follow-up Planning
- **Progress Reviews**: Schedule regular check-ins on action items
- **Risk Monitoring**: Track identified risks and mitigation progress
- **Success Measurement**: Plan for measuring outcomes against success criteria
- **Retrospective**: Plan session retrospective to improve future brainstorming
