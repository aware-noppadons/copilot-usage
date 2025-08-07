# Multi-Agent Prompt: Implement

## Purpose
Coordinate multiple agents to implement source code and comprehensive test scripts based on analysis phase outputs. Ensure all code passes unit tests and system tests before completion.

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
