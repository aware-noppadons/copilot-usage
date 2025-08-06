#!/usr/bin/env python3
"""
Task-Master MCP Server - Advanced task management and coordination
Provides sophisticated task scheduling, dependency management, and execution tracking
"""

from flask import Flask, request, jsonify
import json
import uuid
from datetime import datetime, timedelta
from enum import Enum
import heapq

app = Flask(__name__)

class TaskStatus(Enum):
    PENDING = "pending"
    READY = "ready"
    RUNNING = "running"
    BLOCKED = "blocked"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"

class Priority(Enum):
    LOW = 1
    MEDIUM = 2
    HIGH = 3
    CRITICAL = 4

# Storage for tasks and dependencies
tasks = {}
task_queue = []
dependencies = {}

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy", "service": "Task-Master MCP Server"})

@app.route('/task/create', methods=['POST'])
def create_task():
    """Create a new task"""
    data = request.json
    name = data.get('name')
    description = data.get('description', '')
    priority = data.get('priority', 'MEDIUM')
    estimated_duration = data.get('estimated_duration', 3600)  # seconds
    dependencies_list = data.get('dependencies', [])
    deadline = data.get('deadline')
    
    if not name:
        return jsonify({"error": "Task name is required"}), 400
    
    try:
        priority_enum = Priority[priority.upper()]
    except KeyError:
        return jsonify({"error": "Invalid priority level"}), 400
    
    task_id = str(uuid.uuid4())
    
    task = {
        "id": task_id,
        "name": name,
        "description": description,
        "priority": priority_enum.name,
        "priority_value": priority_enum.value,
        "estimated_duration": estimated_duration,
        "actual_duration": None,
        "status": TaskStatus.PENDING.value,
        "dependencies": dependencies_list,
        "deadline": deadline,
        "created_at": datetime.now().isoformat(),
        "started_at": None,
        "completed_at": None,
        "assigned_agent": None,
        "progress": 0,
        "result": None,
        "metadata": data.get('metadata', {})
    }
    
    tasks[task_id] = task
    dependencies[task_id] = dependencies_list
    
    # Update task status based on dependencies
    _update_task_status(task_id)
    
    return jsonify({
        "task_id": task_id,
        "status": "created",
        "message": f"Task '{name}' created successfully"
    })

def _update_task_status(task_id):
    """Update task status based on dependencies"""
    if task_id not in tasks:
        return
    
    task = tasks[task_id]
    task_deps = dependencies.get(task_id, [])
    
    # Check if all dependencies are completed
    all_deps_completed = True
    for dep_id in task_deps:
        if dep_id not in tasks or tasks[dep_id]['status'] != TaskStatus.COMPLETED.value:
            all_deps_completed = False
            break
    
    if task['status'] == TaskStatus.PENDING.value:
        if all_deps_completed:
            task['status'] = TaskStatus.READY.value
            # Add to priority queue
            heapq.heappush(task_queue, (-task['priority_value'], task['created_at'], task_id))
        else:
            task['status'] = TaskStatus.BLOCKED.value

@app.route('/task/<task_id>/start', methods=['POST'])
def start_task(task_id):
    """Start executing a task"""
    if task_id not in tasks:
        return jsonify({"error": "Task not found"}), 404
    
    task = tasks[task_id]
    
    if task['status'] != TaskStatus.READY.value:
        return jsonify({"error": f"Task is not ready to start (current status: {task['status']})"}), 400
    
    data = request.json
    assigned_agent = data.get('assigned_agent')
    
    task['status'] = TaskStatus.RUNNING.value
    task['started_at'] = datetime.now().isoformat()
    task['assigned_agent'] = assigned_agent
    
    return jsonify({
        "task_id": task_id,
        "status": "started",
        "started_at": task['started_at'],
        "assigned_agent": assigned_agent
    })

@app.route('/task/<task_id>/progress', methods=['POST'])
def update_task_progress(task_id):
    """Update task progress"""
    if task_id not in tasks:
        return jsonify({"error": "Task not found"}), 404
    
    task = tasks[task_id]
    data = request.json
    progress = data.get('progress', 0)
    status_update = data.get('status')
    
    if not 0 <= progress <= 100:
        return jsonify({"error": "Progress must be between 0 and 100"}), 400
    
    task['progress'] = progress
    
    if status_update and status_update in [s.value for s in TaskStatus]:
        task['status'] = status_update
    
    return jsonify({
        "task_id": task_id,
        "progress": progress,
        "status": task['status']
    })

@app.route('/task/<task_id>/complete', methods=['POST'])
def complete_task(task_id):
    """Mark a task as completed"""
    if task_id not in tasks:
        return jsonify({"error": "Task not found"}), 404
    
    task = tasks[task_id]
    data = request.json
    result = data.get('result')
    
    task['status'] = TaskStatus.COMPLETED.value
    task['completed_at'] = datetime.now().isoformat()
    task['progress'] = 100
    task['result'] = result
    
    # Calculate actual duration
    if task['started_at']:
        start_time = datetime.fromisoformat(task['started_at'])
        end_time = datetime.fromisoformat(task['completed_at'])
        task['actual_duration'] = (end_time - start_time).total_seconds()
    
    # Update dependent tasks
    for other_task_id in tasks:
        _update_task_status(other_task_id)
    
    return jsonify({
        "task_id": task_id,
        "status": "completed",
        "completed_at": task['completed_at'],
        "actual_duration": task['actual_duration'],
        "result": result
    })

@app.route('/task/<task_id>/fail', methods=['POST'])
def fail_task(task_id):
    """Mark a task as failed"""
    if task_id not in tasks:
        return jsonify({"error": "Task not found"}), 404
    
    task = tasks[task_id]
    data = request.json
    error_message = data.get('error_message')
    
    task['status'] = TaskStatus.FAILED.value
    task['completed_at'] = datetime.now().isoformat()
    task['result'] = {"error": error_message}
    
    return jsonify({
        "task_id": task_id,
        "status": "failed",
        "error_message": error_message
    })

@app.route('/task/list', methods=['GET'])
def list_tasks():
    """List all tasks with optional filtering"""
    status_filter = request.args.get('status')
    priority_filter = request.args.get('priority')
    
    filtered_tasks = []
    
    for task in tasks.values():
        if status_filter and task['status'] != status_filter:
            continue
        if priority_filter and task['priority'] != priority_filter.upper():
            continue
        
        # Add computed fields
        task_info = task.copy()
        if task['deadline']:
            deadline_dt = datetime.fromisoformat(task['deadline'])
            time_to_deadline = (deadline_dt - datetime.now()).total_seconds()
            task_info['time_to_deadline'] = time_to_deadline
            task_info['is_overdue'] = time_to_deadline < 0
        
        filtered_tasks.append(task_info)
    
    # Sort by priority and creation time
    filtered_tasks.sort(key=lambda x: (-x['priority_value'], x['created_at']))
    
    return jsonify({"tasks": filtered_tasks})

@app.route('/task/queue', methods=['GET'])
def get_task_queue():
    """Get the current task queue (ready tasks sorted by priority)"""
    ready_tasks = [task for task in tasks.values() if task['status'] == TaskStatus.READY.value]
    ready_tasks.sort(key=lambda x: (-x['priority_value'], x['created_at']))
    
    return jsonify({
        "ready_tasks": ready_tasks,
        "queue_length": len(ready_tasks)
    })

@app.route('/task/next', methods=['GET'])
def get_next_task():
    """Get the next highest priority ready task"""
    ready_tasks = [task for task in tasks.values() if task['status'] == TaskStatus.READY.value]
    
    if not ready_tasks:
        return jsonify({"message": "No ready tasks available"}), 404
    
    # Sort by priority and creation time
    ready_tasks.sort(key=lambda x: (-x['priority_value'], x['created_at']))
    next_task = ready_tasks[0]
    
    return jsonify({
        "next_task": next_task,
        "queue_position": 0,
        "total_ready": len(ready_tasks)
    })

@app.route('/task/<task_id>/dependencies', methods=['GET'])
def get_task_dependencies(task_id):
    """Get task dependencies and dependents"""
    if task_id not in tasks:
        return jsonify({"error": "Task not found"}), 404
    
    task_deps = dependencies.get(task_id, [])
    
    # Find tasks that depend on this task
    dependents = []
    for other_task_id, other_deps in dependencies.items():
        if task_id in other_deps:
            dependents.append(other_task_id)
    
    dependency_details = []
    for dep_id in task_deps:
        if dep_id in tasks:
            dependency_details.append({
                "id": dep_id,
                "name": tasks[dep_id]['name'],
                "status": tasks[dep_id]['status']
            })
    
    dependent_details = []
    for dep_id in dependents:
        dependent_details.append({
            "id": dep_id,
            "name": tasks[dep_id]['name'],
            "status": tasks[dep_id]['status']
        })
    
    return jsonify({
        "task_id": task_id,
        "dependencies": dependency_details,
        "dependents": dependent_details
    })

@app.route('/analytics/summary', methods=['GET'])
def get_analytics_summary():
    """Get task analytics summary"""
    total_tasks = len(tasks)
    
    status_counts = {}
    priority_counts = {}
    
    total_estimated = 0
    total_actual = 0
    
    for task in tasks.values():
        status = task['status']
        priority = task['priority']
        
        status_counts[status] = status_counts.get(status, 0) + 1
        priority_counts[priority] = priority_counts.get(priority, 0) + 1
        
        total_estimated += task['estimated_duration']
        if task['actual_duration']:
            total_actual += task['actual_duration']
    
    completion_rate = (status_counts.get('completed', 0) / total_tasks * 100) if total_tasks > 0 else 0
    
    return jsonify({
        "total_tasks": total_tasks,
        "status_breakdown": status_counts,
        "priority_breakdown": priority_counts,
        "completion_rate": completion_rate,
        "total_estimated_time": total_estimated,
        "total_actual_time": total_actual,
        "time_accuracy": (total_actual / total_estimated * 100) if total_estimated > 0 else 0
    })

if __name__ == '__main__':
    print("Starting Task-Master MCP Server on port 5006...")
    app.run(host='0.0.0.0', port=5006, debug=True)
