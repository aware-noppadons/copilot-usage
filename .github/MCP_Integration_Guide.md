# MCP Integration Guide for Multi-Agent Prompts

## Overview
This guide explains how all prompts in `.github/prompts/` leverage the Model Context Protocol (MCP) servers available in the `mcp_servers/` directory for enhanced multi-agent collaboration, knowledge management, and workflow automation.

## Available MCP Servers

### 1. Memory Server (`memory_server.py`)
**Purpose**: Persistent and ephemeral memory for agents and tasks
**Port**: 8001 (configurable)
**Key Capabilities**:
- Store and retrieve agent knowledge, decisions, and patterns
- Cross-session memory persistence
- Pattern matching and similarity search
- Knowledge inheritance between projects

**API Endpoints**:
```http
POST /memory/store
GET /memory/query
GET /memory/search
DELETE /memory/clear
GET /health
```

**Integration in Prompts**:
- **Analyze**: Store requirements patterns, architectural decisions, technical specifications
- **Brainstorm**: Retrieve similar problems, store innovative solutions, pattern matching
- **Implement**: Code pattern library, framework templates, best practices storage
- **Review**: Quality patterns, security vulnerability database, compliance templates
- **Test**: Test pattern library, automation scripts, validation methodologies

### 2. Context7 Server (`context7_server.py`)
**Purpose**: Advanced context management for multi-agent collaboration
**Port**: 8002 (configurable)
**Key Capabilities**:
- Real-time context sharing between agents
- Context handoff management
- Conversation state tracking
- Multi-agent coordination

**API Endpoints**:
```http
POST /context7/update
GET /context7/fetch
POST /context7/handoff
GET /context7/status
```

**Integration in Prompts**:
- **Analyze**: Requirements → Planning → Architecture → Technical handoffs
- **Brainstorm**: Real-time idea sharing and collaborative context
- **Implement**: Design context → Code context → Testing context
- **Review**: Code context → Quality findings → Security assessment context
- **Test**: Requirements context → Test coverage → Validation results

### 3. Sequential Thinking Server (`sequential_thinking_server.py`)
**Purpose**: Step-by-step reasoning and task execution orchestration
**Port**: 8003 (configurable)
**Key Capabilities**:
- Break down complex problems into sequential steps
- Validate reasoning chains
- Process decomposition and analysis
- Logical flow management

**API Endpoints**:
```http
POST /thinking/start
POST /thinking/step
POST /thinking/validate
GET /thinking/status
```

**Integration in Prompts**:
- **Analyze**: Requirements decomposition, system design breakdown, technical specification validation
- **Brainstorm**: Problem decomposition, solution development, decision trees
- **Implement**: Code architecture breakdown, implementation sequencing, dependency management
- **Review**: Systematic code analysis, security threat modeling, quality assessment flows
- **Test**: Test case design, validation sequences, user journey breakdown

### 4. Serena Server (`serena_server.py`)
**Purpose**: Workflow automation and orchestration
**Port**: 8004 (configurable)
**Key Capabilities**:
- Automate multi-agent workflows
- Process orchestration and coordination
- Event-driven automation
- Workflow state management

**API Endpoints**:
```http
POST /serena/workflow/create
POST /serena/workflow/trigger
GET /serena/workflow/status
POST /serena/workflow/complete
```

**Integration in Prompts**:
- **Analyze**: Automate analysis workflow, coordinate agent handoffs, trigger next phases
- **Brainstorm**: Orchestrate brainstorming sessions, automate idea collection and evaluation
- **Implement**: Automate development workflows, CI/CD integration, deployment coordination
- **Review**: Automate code scanning, quality gates, compliance checks
- **Test**: Automate test execution, continuous testing, quality validation workflows

### 5. Playwright Server (`playwright_server.js`)
**Purpose**: Browser automation and end-to-end testing
**Port**: 8005 (configurable)
**Key Capabilities**:
- Automated browser testing
- User interface validation
- Cross-browser compatibility testing
- Performance testing automation

**API Endpoints**:
```http
POST /playwright/test/create
POST /playwright/test/run
GET /playwright/test/results
POST /playwright/test/screenshot
```

**Integration in Prompts**:
- **Test**: Primary integration for UI testing, user journey validation, cross-platform testing
- **Review**: UI/UX validation, accessibility testing
- **Implement**: UI component testing, integration validation

### 6. Time Server (`time_server.py`)
**Purpose**: Temporal tracking and scheduling coordination
**Port**: 8006 (configurable)
**Key Capabilities**:
- Schedule tracking and management
- Time-based coordination
- Milestone management
- Performance timing analysis

**API Endpoints**:
```http
POST /time/schedule/create
GET /time/schedule/list
POST /time/milestone/track
GET /time/performance/analyze
```

**Integration in Prompts**:
- **Analyze**: Project timeline planning, milestone scheduling
- **Brainstorm**: Session scheduling, time-boxed activities
- **Implement**: Sprint planning, development milestones, delivery tracking
- **Review**: Review scheduling, quality gate timing
- **Test**: Test execution scheduling, performance analysis

### 7. Taskmaster Server (`taskmaster_server.py`)
**Purpose**: Task coordination and dependency management
**Port**: 8007 (configurable)
**Key Capabilities**:
- Task dependency management
- Work coordination between agents
- Progress tracking
- Resource allocation

**API Endpoints**:
```http
POST /taskmaster/task/create
GET /taskmaster/task/status
POST /taskmaster/task/assign
POST /taskmaster/task/complete
```

**Integration in Prompts**:
- **Analyze**: Coordinate analysis tasks between agents
- **Brainstorm**: Manage brainstorming activities and decision points
- **Implement**: Development task coordination, code integration management
- **Review**: Review task assignment, quality validation coordination
- **Test**: Test execution coordination, defect tracking, validation task management

## MCP Integration Patterns

### Pattern 1: Knowledge Inheritance
```markdown
**MCP Knowledge Retrieval:**
- Memory Query: `GET /memory/query?tags=domain_specific,project_type`
- Context Fetch: `GET /context7/previous_phase`
- Sequential Reference: `GET /thinking/pattern_library`

[Agent performs enhanced analysis using retrieved knowledge]

**MCP Knowledge Storage:**
- Memory Store: `POST /memory/store?tags=phase_complete,decision_made`
- Context Update: `POST /context7/handoff/next_agent`
- Sequential Complete: `POST /thinking/complete`
```

### Pattern 2: Cross-Agent Coordination
```markdown
**MCP Coordination Setup:**
- Context Initialize: `POST /context7/session/start`
- Serena Workflow: `POST /serena/workflow/multi_agent`
- Taskmaster Assign: `POST /taskmaster/assign/parallel_tasks`

[Multiple agents work with shared context]

**MCP Coordination Completion:**
- Context Merge: `POST /context7/merge/agent_outputs`
- Serena Complete: `POST /serena/workflow/phase_complete`
- Taskmaster Update: `POST /taskmaster/progress/update`
```

### Pattern 3: Automated Quality Gates
```markdown
**MCP Automated Validation:**
- Sequential Validate: `POST /thinking/validate/requirements_complete`
- Serena Quality Gate: `POST /serena/quality_gate/check`
- Memory Pattern Match: `GET /memory/validate/against_patterns`

[Quality validation with automated checks]

**MCP Quality Results:**
- Memory Store: `POST /memory/store/quality_metrics`
- Context Update: `POST /context7/quality_status`
- Serena Proceed: `POST /serena/quality_gate/pass`
```

## Prompt Enhancement Guidelines

### For Analyze Prompt
1. **Memory Integration**: Query for similar projects, store architectural patterns
2. **Context7 Integration**: Manage requirements → design → technical handoffs
3. **Sequential Thinking**: Break down complex system analysis
4. **Serena Integration**: Automate analysis workflow progression

### For Brainstorm Prompt
1. **Memory Integration**: Retrieve similar problems, store innovative solutions
2. **Context7 Integration**: Real-time collaborative context sharing
3. **Sequential Thinking**: Structured problem decomposition
4. **Serena Integration**: Orchestrate brainstorming session workflow

### For Implement Prompt
1. **Memory Integration**: Code pattern library, framework templates
2. **Context7 Integration**: Design → code → test context flow
3. **Sequential Thinking**: Implementation task breakdown
4. **Serena Integration**: CI/CD workflow automation
5. **Taskmaster Integration**: Development task coordination

### For Review Prompt
1. **Memory Integration**: Quality patterns, security vulnerability database
2. **Context7 Integration**: Code → review findings → remediation context
3. **Sequential Thinking**: Systematic security and quality analysis
4. **Serena Integration**: Automated code scanning workflows

### For Test Prompt
1. **Memory Integration**: Test pattern library, automation scripts
2. **Context7 Integration**: Requirements → test coverage → results context
3. **Sequential Thinking**: Test case design and execution planning
4. **Playwright Integration**: Automated UI and E2E testing
5. **Serena Integration**: Continuous testing workflows

## Starting MCP Servers

### Manual Start
```bash
# Start all MCP servers
cd mcp_servers/scripts
./start-memory.sh
./start-context7.sh
./start-sequential-thinking.sh
./start-serena.sh
./start-playwright.sh
./start-time.sh
./start-taskmaster.sh
```

### Automated Start
```bash
# Start all MCP servers at once
./start-all-mcp.sh
```

### Health Check
```bash
# Verify all servers are running
./health-check.sh
```

## Best Practices

### 1. Always Query First
Before any agent begins work, query relevant MCP servers for existing knowledge and context.

### 2. Store Knowledge for Reuse
Every significant decision, pattern, or solution should be stored in the Memory Server for future use.

### 3. Maintain Context Flow
Use Context7 for seamless handoffs between agents and phases.

### 4. Automate Where Possible
Leverage Serena for workflow automation to reduce manual coordination overhead.

### 5. Validate with Sequential Thinking
Use Sequential Thinking for complex problem decomposition and validation.

### 6. Track Progress
Use Taskmaster and Time Server for progress tracking and coordination.

## Troubleshooting

### MCP Server Not Responding
1. Check server status: `GET /health`
2. Restart specific server: `./start-{server-name}.sh`
3. Check logs in `mcp_servers/logs/`

### Context Not Transferring
1. Verify Context7 handoff calls
2. Check agent attribution format
3. Validate context payload structure

### Memory Queries Empty
1. Check if knowledge was properly stored in previous sessions
2. Verify query tags and parameters
3. Review Memory Server storage logs

## Future Enhancements

### Planned MCP Integrations
1. **Code Generation Server**: Automated code scaffolding based on specifications
2. **Documentation Server**: Automated documentation generation and maintenance
3. **Metrics Server**: Real-time quality and performance metrics collection
4. **Notification Server**: Automated stakeholder communication and alerts
