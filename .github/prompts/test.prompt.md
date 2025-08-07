# Multi-Agent Prompt: Test

## Purpose
Coordinate multiple agents to execute comprehensive functional testing since unit and system tests are handled during implementation. Focus on end-to-end validation, user experience, and acceptance testing.

## CRITICAL RESPONSE FORMAT
**YOU MUST respond as multiple distinct agents with clear attribution. Each agent section MUST start with:**
```markdown
## **[Agent-Name]** [Section Title]
```
**Use horizontal rules (---) to separate agent responses.**

## Expected Deliverables

**IMPORTANT**: All generated testing documents MUST be placed in `./generated_doc/testing/` with appropriate file organization:

### Testing Documents → `./generated_doc/testing/`
- `test_strategy.md` - Comprehensive functional testing strategy
- `test_scenarios.md` - User acceptance test scenarios and scripts
- `traceability_matrix.md` - Requirements to test case mapping
- `cross_platform_plan.md` - Multi-platform testing approach
- `automation_scripts.md` - Robot Framework and Cypress test automation
- `performance_test_plan.md` - Load and performance testing strategy
- `accessibility_checklist.md` - Accessibility compliance testing
- `user_experience_validation.md` - UX testing and validation results
- `test_execution_report.md` - Complete testing results and outcomes

## Agent Coordination Framework

### Primary Agents Involved
1. **Automated-Tester (AT)** - Lead for functional testing
2. **System-Tester (ST)** - System validation and performance testing
3. **Business-Analyst (BA)** - Requirements validation

### Secondary Supporting Agents
- **Project-Coordinator (PC)** - Test execution coordination
- **Security-Reviewer** - Security testing validation
- **System-Analyst (SA)** - Technical testing guidance

## Multi-Agent Workflow

### Phase 1: Test Planning (AT Lead)
**Automated-Tester Tasks:**
- Create comprehensive test strategy for functional testing
- Design user acceptance test scenarios
- Create requirement traceability matrix
- Plan cross-platform and cross-browser testing
- Define test data management strategy

**Collaboration Points:**
- BA validates business requirement coverage
- ST provides system testing context
- PC coordinates test environment setup

### Phase 2: Functional Test Design (AT Lead)
**Automated-Tester Tasks:**
- Create Robot Framework test scripts
- Develop Cypress end-to-end test suites
- Design user journey test scenarios
- Create accessibility testing procedures
- Implement visual regression testing

**Test Categories:**
- **User Interface Testing**: Form validation, navigation, responsiveness
- **Workflow Testing**: Complete business process flows
- **Data Flow Testing**: Input validation, data transformation
- **Integration Testing**: External system interactions
- **API Testing**: RESTful services and endpoints

### Phase 3: User Experience Validation (BA Lead)
**Business-Analyst Tasks:**
- Validate user story acceptance criteria
- Conduct usability testing scenarios
- Verify business rule implementations
- Test user workflow completeness
- Validate data accuracy and consistency

**User Experience Focus:**
- User journey completeness
- Business process efficiency
- Data integrity validation
- Error message clarity
- Help and documentation adequacy

### Phase 4: System Validation (ST Support)
**System-Tester Tasks:**
- Validate system performance under load
- Verify error handling and recovery
- Test system boundaries and limits
- Confirm monitoring and logging
- Validate backup and recovery procedures

### Phase 5: Security Testing Validation (Security-Reviewer Support)
**Security Testing Focus:**
- Authentication and authorization flows
- Input validation and sanitization
- Session management security
- Data encryption verification
- OWASP Top 10 vulnerability checks

## Expected Deliverables

### 1. Functional Test Results (AT)
- Comprehensive test execution reports
- User acceptance test results
- Cross-platform compatibility reports
- Performance benchmark results
- Visual regression test results

### 2. User Experience Validation (BA)
- Business requirement compliance report
- User workflow validation results
- Data accuracy verification reports
- Usability testing feedback
- Acceptance criteria validation

### 3. System Validation Reports (ST)
- System performance test results
- Error handling verification
- Boundary testing results
- Recovery testing validation
- Monitoring system verification

### 4. Security Testing Results (Security-Reviewer)
- Security test execution results
- Vulnerability assessment report
- Authentication/authorization validation
- Data protection verification
- Compliance checklist results

## Testing Strategy by Agent

### Automated-Tester (AT) Focus Areas

#### Functional Testing Categories
1. **User Interface Testing**
   - Form validation and submission
   - Navigation and menu functionality
   - Responsive design verification
   - Browser compatibility testing

2. **API Functional Testing**
   - RESTful endpoint validation
   - Request/response data verification
   - Error handling testing
   - Rate limiting validation

3. **Workflow Testing**
   - End-to-end business processes
   - Multi-step user journeys
   - State transitions
   - Data flow validation

4. **Integration Testing**
   - Third-party service integration
   - Database connectivity
   - External API interactions
   - File system operations

#### Test Automation Tools
- **Robot Framework**: Keyword-driven testing
- **Cypress**: Modern web application testing
- **Selenium**: Cross-browser automation
- **Postman/Newman**: API testing automation
- **Playwright**: Cross-browser testing

### Business-Analyst (BA) Validation

#### Acceptance Testing Focus
1. **Business Rule Validation**
   - Complex business logic verification
   - Calculation accuracy testing
   - Workflow compliance checking
   - Data validation rules

2. **User Experience Testing**
   - User story acceptance criteria
   - Workflow efficiency validation
   - Error message clarity
   - Help documentation accuracy

## Agent Interaction Protocol

### Response Format Requirements
**CRITICAL**: Each agent MUST format their responses with clear attribution headers:

```markdown
## **Automated-Tester** Functional Testing

[Automated-Tester content here]

---

## **System-Tester** Performance Validation

[System-Tester content here]

---

## **Business-Analyst** Requirements Validation

[Business-Analyst content here]

---

## **Project-Coordinator** Test Coordination

[Project-Coordinator content here]
```

### Agent Persona Instructions
When responding, you MUST:
1. **Switch agent personas** throughout your response
2. **Use the exact agent attribution format** shown above
3. **Speak from each agent's perspective** using first-person when appropriate
4. **Include the agent name in bold with double asterisks** in section headers
5. **Separate each agent's contribution** with horizontal rules (---)
6. **Create actual files** in the specified `./generated_doc/testing/` directory
7. **Reference the created files** in your response with proper file paths

### File Creation Requirements
Each agent MUST create their deliverable files using the file paths specified in the Expected Deliverables section. Example:
- Automated-Tester creates `./generated_doc/testing/test_strategy.md`
- System-Tester creates `./generated_doc/testing/performance_test_plan.md`
- Business-Analyst creates `./generated_doc/testing/user_experience_validation.md`

### Test Execution Workflow
```mermaid
graph TD
    A[PC: Test Environment Setup] --> B[AT: Functional Test Execution]
    B --> C[BA: Business Validation]
    C --> D[ST: Performance Validation]
    D --> E[Security-Reviewer: Security Tests]
    E --> F[AT: Regression Testing]
    F --> G[PC: Test Results Compilation]
    G --> H[All Agents: Test Review Meeting]
```

### Defect Management Process
1. **AT discovers functional defect → Reports to SA**
2. **BA identifies business rule violation → Reports to SA**
3. **ST finds performance issue → Reports to SA and Architect**
4. **Security-Reviewer finds vulnerability → Reports to SA and Security team**
5. **PC tracks all defects → Coordinates resolution**

### Quality Gates
- **Functional Test Pass Rate**: ≥ 95%
- **User Acceptance Criteria**: 100% coverage
- **Performance Benchmarks**: Meet defined SLAs
- **Security Tests**: Zero critical vulnerabilities

## Test Environment Management

### Environment Coordination (PC)
- Test data setup and maintenance
- Environment configuration management
- Test execution scheduling
- Resource allocation and monitoring

### Test Data Strategy
- Realistic test data creation
- Data privacy and masking
- Test data versioning
- Cleanup and reset procedures

## Usage Instructions

When using this prompt, specify:
1. **Application or system** to be tested
2. **Business requirements** and acceptance criteria
3. **User scenarios** and workflows to validate
4. **Performance expectations** and benchmarks
5. **Security requirements** to verify
6. **Cross-platform requirements** (browsers, devices)

**Example Usage:**
```
Using the Multi-Agent Test prompt:

Execute comprehensive functional testing for the real-time chat application with:
- Web and mobile client testing
- User registration and authentication flows
- Real-time messaging functionality
- File sharing and download capabilities
- Group chat and private messaging
- Push notification testing
- Cross-browser compatibility (Chrome, Firefox, Safari, Edge)
- Performance testing with 1000 concurrent users
- Security testing for encryption and data protection
- Integration testing with existing user management system
```

The prompt will coordinate all testing agents to provide comprehensive functional validation and user acceptance verification.
