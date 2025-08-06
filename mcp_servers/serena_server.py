#!/usr/bin/env python3
"""
Serena MCP Server - Provides workflow orchestration and agent coordination
Named after a sophisticated AI assistant for managing complex multi-agent workflows
"""

from flask import Flask, request, jsonify
import json
import uuid
from datetime import datetime
from enum import Enum

app = Flask(__name__)

class WorkflowStatus(Enum):
    CREATED = "created"
    RUNNING = "running"
    PAUSED = "paused"
    COMPLETED = "completed"
    FAILED = "failed"

# Storage for workflows and agents
workflows = {}
agents = {}

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy", "service": "Serena MCP Server"})

@app.route('/workflow/create', methods=['POST'])
def create_workflow():
    """Create a new workflow"""
    data = request.json
    name = data.get('name')
    description = data.get('description', '')
    steps = data.get('steps', [])
    
    if not name:
        return jsonify({"error": "Workflow name is required"}), 400
    
    workflow_id = str(uuid.uuid4())
    workflows[workflow_id] = {
        "id": workflow_id,
        "name": name,
        "description": description,
        "steps": steps,
        "current_step": 0,
        "status": WorkflowStatus.CREATED.value,
        "results": [],
        "created_at": datetime.now().isoformat(),
        "started_at": None,
        "completed_at": None
    }
    
    return jsonify({
        "workflow_id": workflow_id,
        "status": "created",
        "message": f"Workflow '{name}' created successfully"
    })

@app.route('/workflow/<workflow_id>/start', methods=['POST'])
def start_workflow(workflow_id):
    """Start a workflow execution"""
    if workflow_id not in workflows:
        return jsonify({"error": "Workflow not found"}), 404
    
    workflow = workflows[workflow_id]
    workflow['status'] = WorkflowStatus.RUNNING.value
    workflow['started_at'] = datetime.now().isoformat()
    workflow['current_step'] = 0
    
    return jsonify({
        "workflow_id": workflow_id,
        "status": "started",
        "current_step": 0,
        "total_steps": len(workflow['steps'])
    })

@app.route('/workflow/<workflow_id>/next', methods=['POST'])
def execute_next_step(workflow_id):
    """Execute the next step in a workflow"""
    if workflow_id not in workflows:
        return jsonify({"error": "Workflow not found"}), 404
    
    workflow = workflows[workflow_id]
    
    if workflow['status'] != WorkflowStatus.RUNNING.value:
        return jsonify({"error": "Workflow is not running"}), 400
    
    if workflow['current_step'] >= len(workflow['steps']):
        workflow['status'] = WorkflowStatus.COMPLETED.value
        workflow['completed_at'] = datetime.now().isoformat()
        return jsonify({
            "workflow_id": workflow_id,
            "status": "completed",
            "message": "All workflow steps completed"
        })
    
    current_step = workflow['steps'][workflow['current_step']]
    data = request.json
    step_result = data.get('result')
    
    # Record step execution
    step_execution = {
        "step_index": workflow['current_step'],
        "step": current_step,
        "result": step_result,
        "executed_at": datetime.now().isoformat()
    }
    
    workflow['results'].append(step_execution)
    workflow['current_step'] += 1
    
    return jsonify({
        "workflow_id": workflow_id,
        "step_completed": workflow['current_step'] - 1,
        "next_step": workflow['current_step'] if workflow['current_step'] < len(workflow['steps']) else None,
        "status": "step_completed"
    })

@app.route('/workflow/<workflow_id>/status', methods=['GET'])
def get_workflow_status(workflow_id):
    """Get workflow status and progress"""
    if workflow_id not in workflows:
        return jsonify({"error": "Workflow not found"}), 404
    
    workflow = workflows[workflow_id]
    progress = (workflow['current_step'] / len(workflow['steps']) * 100) if workflow['steps'] else 0
    
    return jsonify({
        "workflow": workflow,
        "progress_percentage": progress,
        "steps_completed": len(workflow['results']),
        "steps_remaining": max(0, len(workflow['steps']) - workflow['current_step'])
    })

@app.route('/workflow/list', methods=['GET'])
def list_workflows():
    """List all workflows"""
    workflow_list = []
    for workflow_id, workflow in workflows.items():
        workflow_list.append({
            "id": workflow_id,
            "name": workflow['name'],
            "status": workflow['status'],
            "progress": (workflow['current_step'] / len(workflow['steps']) * 100) if workflow['steps'] else 0,
            "created_at": workflow['created_at']
        })
    
    return jsonify({"workflows": workflow_list})

@app.route('/agent/register', methods=['POST'])
def register_agent():
    """Register a new agent"""
    data = request.json
    agent_name = data.get('name')
    capabilities = data.get('capabilities', [])
    agent_type = data.get('type', 'general')
    
    if not agent_name:
        return jsonify({"error": "Agent name is required"}), 400
    
    agent_id = str(uuid.uuid4())
    agents[agent_id] = {
        "id": agent_id,
        "name": agent_name,
        "type": agent_type,
        "capabilities": capabilities,
        "status": "available",
        "current_task": None,
        "registered_at": datetime.now().isoformat()
    }
    
    return jsonify({
        "agent_id": agent_id,
        "status": "registered",
        "message": f"Agent '{agent_name}' registered successfully"
    })

@app.route('/agent/<agent_id>/assign', methods=['POST'])
def assign_task_to_agent(agent_id):
    """Assign a task to an agent"""
    if agent_id not in agents:
        return jsonify({"error": "Agent not found"}), 404
    
    data = request.json
    task = data.get('task')
    workflow_id = data.get('workflow_id')
    
    if not task:
        return jsonify({"error": "Task is required"}), 400
    
    agent = agents[agent_id]
    agent['status'] = 'busy'
    agent['current_task'] = {
        "task": task,
        "workflow_id": workflow_id,
        "assigned_at": datetime.now().isoformat()
    }
    
    return jsonify({
        "agent_id": agent_id,
        "status": "task_assigned",
        "task": task
    })

@app.route('/agent/<agent_id>/complete', methods=['POST'])
def complete_agent_task(agent_id):
    """Mark an agent's task as complete"""
    if agent_id not in agents:
        return jsonify({"error": "Agent not found"}), 404
    
    data = request.json
    result = data.get('result')
    
    agent = agents[agent_id]
    agent['status'] = 'available'
    completed_task = agent['current_task']
    agent['current_task'] = None
    
    return jsonify({
        "agent_id": agent_id,
        "status": "task_completed",
        "completed_task": completed_task,
        "result": result
    })

@app.route('/agent/list', methods=['GET'])
def list_agents():
    """List all registered agents"""
    return jsonify({"agents": list(agents.values())})

@app.route('/orchestration/coordinate', methods=['POST'])
def coordinate_agents():
    """Coordinate multiple agents for a complex task"""
    data = request.json
    task_name = data.get('task_name')
    subtasks = data.get('subtasks', [])
    
    if not task_name or not subtasks:
        return jsonify({"error": "Task name and subtasks are required"}), 400
    
    # Find available agents
    available_agents = [agent for agent in agents.values() if agent['status'] == 'available']
    
    if len(available_agents) < len(subtasks):
        return jsonify({"error": "Not enough available agents"}), 400
    
    coordination_id = str(uuid.uuid4())
    assignments = []
    
    for i, subtask in enumerate(subtasks):
        agent = available_agents[i]
        agent['status'] = 'busy'
        agent['current_task'] = {
            "task": subtask,
            "coordination_id": coordination_id,
            "assigned_at": datetime.now().isoformat()
        }
        
        assignments.append({
            "agent_id": agent['id'],
            "agent_name": agent['name'],
            "subtask": subtask
        })
    
    return jsonify({
        "coordination_id": coordination_id,
        "task_name": task_name,
        "assignments": assignments,
        "status": "coordinated"
    })

if __name__ == '__main__':
    print("Starting Serena MCP Server on port 5005...")
    app.run(host='0.0.0.0', port=5005, debug=True)
