# Multi-Agent Prompt: Implement (MCP-Enhanced)

## Purpose
Coordinate multiple agents to implement source code and comprehensive test scripts based on analysis phase outputs. Ensure all code passes unit tests and system tests before completion. This prompt leverages Model Context Protocol (MCP) servers for enhanced code generation, pattern reuse, and quality assurance.

## MCP SERVER INTEGRATION
**CRITICAL**: This prompt MUST utilize the following MCP servers for enhanced implementation capabilities:

### Required MCP Servers
1. **Memory Server** (`/memory/*`) - Store and retrieve code patterns, implementation templates, and best practices
2. **Context7 Server** (`/context7/*`) - Maintain implementation context across agent handoffs and code modules
3. **Sequential Thinking Server** (`/thinking/*`) - Step-by-step code design and implementation logic
4. **Serena Server** (`/serena/*`) - Automate development workflows, CI/CD, and testing processes
5. **Time Server** (`/time/*`) - Track development milestones and sprint progress
6. **Taskmaster Server** (`/taskmaster/*`) - Coordinate development tasks and dependencies

### MCP Implementation Protocol
During implementation, you MUST:
1. **Query Memory Server** for proven code patterns, frameworks, and implementation approaches
2. **Use Context7** to maintain design context from analysis phase and coordinate between developers
3. **Apply Sequential Thinking** for complex algorithm design and code architecture
4. **Automate via Serena** the build, test, and deployment workflows
5. **Store code patterns in Memory** for reuse and organizational learning
6. **Track progress via Taskmaster** for project coordination

## CRITICAL RESPONSE FORMAT
**YOU MUST respond as multiple distinct agents with clear attribution. Each agent section MUST start with:**
```markdown
## **[Agent-Name]** [Section Title]
```
**Use horizontal rules (---) to separate agent responses.**

**EACH AGENT MUST also include MCP integration calls for code generation and quality assurance.**

## Expected Deliverables

**IMPORTANT**: All generated documents and code MUST be placed in `./generated_doc/implementation/` with appropriate file organization:

### Implementation Documents → `./generated_doc/implementation/`
- `implementation_plan.md` - Development roadmap and task breakdown
- `coding_standards.md` - Project-specific coding guidelines
- `api_contracts.md` - Interface definitions and contracts
- `development_milestones.md` - Progress tracking and checkpoints
- `unit_test_strategy.md` - Unit testing approach and coverage
- `integration_test_plan.md` - System integration testing
- `code_review_checklist.md` - Quality assurance criteria
- `deployment_guide.md` - Implementation and deployment instructions
- `technical_documentation.md` - Code documentation and APIs

## Agent Coordination Framework

### Primary Agents Involved
1. **System-Analyst (SA)** - Lead for implementation coordination
2. **System-Tester (ST)** - Unit and system testing
3. **Automated-Tester (AT)** - User acceptance testing automation
4. **Code-Reviewer** - Code quality assurance

### Secondary Supporting Agents
- **Project-Coordinator (PC)** - Progress tracking and coordination
- **Security-Reviewer** - Security implementation review
- **Architect** - Architectural compliance review

## Multi-Agent Workflow

### Phase 1: Implementation Planning (SA Lead)
**System-Analyst Tasks:**
- Break down design specifications into implementation tasks
- Create development task sequence and dependencies
- Define coding standards and conventions
- Establish implementation milestones
- Create API contracts and interface definitions

**Collaboration Points:**
- PC coordinates task scheduling and resource allocation
- ST defines testing requirements for each component
- Code-Reviewer establishes quality criteria

### Phase 2: Code Development (SA Lead)
**System-Analyst Tasks:**
- Implement core business logic and algorithms
- Create data access layers and repositories
- Implement API endpoints and interfaces
- Create configuration and deployment scripts
- Document code and APIs

**Implementation Standards:**
- **Golang**: Follow effective Go practices, use proper error handling
- **JavaScript/TypeScript**: Use ES6+ features, proper async/await patterns
- **Python**: Follow PEP 8, use type hints, proper exception handling
- **Java**: Follow Oracle coding conventions, use appropriate design patterns
- **PHP**: Follow PSR standards, use proper OOP principles
- **Ruby**: Follow Ruby style guide, use proper gem management

### Phase 3: Unit Testing (ST Lead)
**System-Tester Tasks:**
- Create comprehensive unit test suites
- Implement integration tests for component interactions
- Create performance and load tests
- Establish test data management
- Create test automation pipelines

**Testing Coverage Requirements:**
- Minimum 80% code coverage for unit tests
- 100% coverage for critical business logic
- Integration tests for all external dependencies
- Performance benchmarks for key operations

**Collaboration Points:**
- SA provides testable code with proper interfaces
- AT defines user scenario test cases
- Code-Reviewer ensures test quality standards

### Phase 4: System Testing (ST & AT Coordination)
**System-Tester Tasks:**
- Execute comprehensive system integration tests
- Perform end-to-end workflow testing
- Conduct performance and scalability testing
- Execute error handling and recovery testing

**Automated-Tester Tasks:**
- Create Robot Framework or Cypress test scripts
- Implement user acceptance test automation
- Create requirement traceability matrix
- Execute user journey testing scenarios

### Phase 5: Quality Assurance (Code-Reviewer Lead)
**Code-Reviewer Tasks:**
- Run SonarQube static analysis
- Perform code quality assessment
- Review architectural compliance
- Ensure coding standard adherence
- Generate quality metrics reports

**Quality Gates:**
- Zero critical security vulnerabilities
- Code coverage > 80%
- Technical debt ratio < 5%
- No code smells in critical paths

## Expected Deliverables

### 1. Source Code Implementation (SA)
- Clean, maintainable source code
- Comprehensive inline documentation
- API documentation (OpenAPI/Swagger)
- Configuration templates and examples
- Deployment and setup scripts

### 2. Test Suites (ST)
- Unit test suite with high coverage
- Integration test suite
- Performance test benchmarks
- Test data management scripts
- Continuous integration pipeline configuration

### 3. User Acceptance Tests (AT)
- Automated user acceptance test scripts
- Requirement traceability matrix
- User journey test scenarios
- Cross-browser/platform test coverage
- Performance acceptance criteria

### 4. Quality Reports (Code-Reviewer)
- Static code analysis report
- Security vulnerability assessment
- Code quality metrics dashboard
- Technical debt analysis
- Compliance checklist

## Agent Interaction Protocol

### Response Format Requirements
**CRITICAL**: Each agent MUST format their responses with clear attribution headers AND include MCP integration calls:

```markdown
## **System-Analyst** Implementation Planning

**MCP Context Retrieval:**
- Memory Query: `GET /memory/query?tags=code_patterns,implementation_frameworks`
- Context Fetch: `GET /context7/analysis` - Retrieve analysis phase context
- Sequential Thinking: `POST /thinking/plan` for implementation breakdown

**System-Analyst speaking:** [Begin agent response here with clear identification]

[System-Analyst content here including MCP-enhanced implementation planning]

**MCP Knowledge Storage:**
- Memory Store: `POST /memory/store?tags=implementation_patterns` - Save coding patterns
- Context Update: `POST /context7/implementation` - Update implementation context

---

## **System-Tester** Testing Strategy

**MCP Context Retrieval:**
- Memory Query: `GET /memory/query?tags=testing_patterns,quality_frameworks`
- Context Fetch: `GET /context7/implementation` - Retrieve implementation context
- Sequential Thinking: `POST /thinking/test_design` for test strategy

**System-Tester speaking:** [Begin agent response here with clear identification]

[System-Tester content here including MCP-enhanced testing strategy]

**MCP Knowledge Storage:**
- Memory Store: `POST /memory/store?tags=testing_patterns` - Save testing approaches
- Taskmaster Assign: `POST /taskmaster/assign` - Create testing tasks

---

## **Automated-Tester** User Acceptance Testing

**MCP Context Retrieval:**
- Memory Query: `GET /memory/query?tags=automation_patterns,user_journey_tests`
- Context Fetch: `GET /context7/implementation` - Retrieve implementation context
- Sequential Thinking: `POST /thinking/user_scenarios` for test automation

**Automated-Tester speaking:** [Begin agent response here with clear identification]

[Automated-Tester content here including MCP-enhanced automation testing]

**MCP Knowledge Storage:**
- Memory Store: `POST /memory/store?tags=automation_patterns` - Save automation scripts
- Serena Trigger: `POST /serena/workflow/testing` - Automate test execution

---

## **Code-Reviewer** Quality Assurance

[Code-Reviewer content here]
```

### Agent Persona Instructions
When responding, you MUST:
1. **Query MCP servers first** to retrieve relevant code patterns and implementation templates
2. **Switch agent personas** throughout your response with MCP-enhanced development capabilities
3. **Use the exact agent attribution format** shown above with MCP integration calls
4. **Start each agent section with "**Agent-Name** speaking:"** to clearly identify the speaking agent
5. **Speak from each agent's perspective** using first-person and referencing MCP-retrieved patterns
6. **Include MCP server calls** for both code generation and quality assurance workflows
7. **Include the agent name in bold with double asterisks** in section headers
8. **Separate each agent's contribution** with horizontal rules (---)
9. **Create actual files** in the specified `./generated_doc/implementation/` directory
10. **Reference the created files** in your response with proper file paths
11. **Store implementation patterns in MCP servers** for future reuse

### File Creation Requirements
Each agent MUST create their deliverable files using the file paths specified in the Expected Deliverables section. Example:
- System-Analyst creates `./generated_doc/implementation/implementation_plan.md`
- System-Tester creates `./generated_doc/implementation/unit_test_strategy.md`
- Code-Reviewer creates `./generated_doc/implementation/code_review_checklist.md`

### Development Workflow
1. **SA implements → ST creates unit tests → Code passes**
2. **ST integration tests → AT user scenarios → End-to-end validation**
3. **Code-Reviewer quality gates → Security-Reviewer security review**
4. **PC tracks progress → Architect validates compliance**

### Continuous Integration Pipeline
```mermaid
graph LR
    A[SA: Code Commit] --> B[ST: Unit Tests]
    B --> C[ST: Integration Tests]
    C --> D[AT: User Acceptance Tests]
    D --> E[Code-Reviewer: Quality Gates]
    E --> F[Security-Reviewer: Security Scan]
    F --> G[PC: Progress Update]
    G --> H[Deploy to Environment]
```

### Quality Checkpoints
- **Code Review**: Before merge to main branch
- **Test Review**: Before deployment to staging
- **Security Review**: Before production deployment
- **Performance Review**: Before release approval

## Testing Strategy by Agent

### System-Tester (ST) Focus
- **Unit Tests**: Individual component testing
- **Integration Tests**: Component interaction testing
- **System Tests**: End-to-end system functionality
- **Performance Tests**: Load, stress, and scalability testing

### Automated-Tester (AT) Focus
- **User Acceptance Tests**: Business requirement validation
- **UI/UX Tests**: User interface functionality
- **Cross-platform Tests**: Multi-device compatibility
- **Regression Tests**: Existing functionality preservation

## Usage Instructions

When using this prompt, provide:
1. **Design specifications** from the Analyze phase
2. **Technology stack** and frameworks to use
3. **Performance requirements** and constraints
4. **Security requirements** and compliance needs
5. **Testing strategy** preferences
6. **Deployment environment** specifications

**Example Usage:**
```
Using the Multi-Agent Implement prompt:

Implement the real-time chat application based on the previous analysis with:
- Node.js backend with Express and Socket.io
- React frontend with TypeScript
- MongoDB for data persistence
- Redis for session management
- Docker containerization
- AWS deployment target
- End-to-end encryption implementation
- Support for 10,000 concurrent users
- Mobile-responsive web interface
```

The prompt will coordinate all agents to deliver production-ready code with comprehensive testing and quality assurance.
