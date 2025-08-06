#!/usr/bin/env python3
"""
Sequential Thinking MCP Server - Provides step-by-step reasoning and task execution
Breaks down complex tasks into manageable sequential steps
"""

from flask import Flask, request, jsonify
import json
import uuid
from datetime import datetime

app = Flask(__name__)

# In-memory storage for thinking processes
thinking_processes = {}

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy", "service": "Sequential Thinking MCP Server"})

@app.route('/thinking/start', methods=['POST'])
def start_thinking():
    """Start a new sequential thinking process"""
    data = request.json
    problem = data.get('problem')
    context = data.get('context', {})
    
    if not problem:
        return jsonify({"error": "Problem description is required"}), 400
    
    process_id = str(uuid.uuid4())
    thinking_processes[process_id] = {
        "id": process_id,
        "problem": problem,
        "context": context,
        "steps": [],
        "current_step": 0,
        "status": "active",
        "created_at": datetime.now().isoformat()
    }
    
    return jsonify({
        "process_id": process_id,
        "status": "started",
        "message": "Sequential thinking process initiated"
    })

@app.route('/thinking/<process_id>/step', methods=['POST'])
def add_step(process_id):
    """Add a step to the thinking process"""
    if process_id not in thinking_processes:
        return jsonify({"error": "Thinking process not found"}), 404
    
    data = request.json
    step_description = data.get('step')
    step_result = data.get('result')
    
    if not step_description:
        return jsonify({"error": "Step description is required"}), 400
    
    process = thinking_processes[process_id]
    step_number = len(process["steps"]) + 1
    
    step = {
        "number": step_number,
        "description": step_description,
        "result": step_result,
        "timestamp": datetime.now().isoformat()
    }
    
    process["steps"].append(step)
    process["current_step"] = step_number
    
    return jsonify({
        "process_id": process_id,
        "step_number": step_number,
        "status": "step_added"
    })

@app.route('/thinking/<process_id>/next', methods=['GET'])
def get_next_step(process_id):
    """Get the next recommended step in the thinking process"""
    if process_id not in thinking_processes:
        return jsonify({"error": "Thinking process not found"}), 404
    
    process = thinking_processes[process_id]
    current_steps = len(process["steps"])
    
    # Simple logic to suggest next steps based on current progress
    suggestions = {
        0: "Break down the problem into smaller components",
        1: "Identify the key variables and constraints",
        2: "Consider different approaches or solutions",
        3: "Evaluate the pros and cons of each approach",
        4: "Choose the best approach and create an action plan",
        5: "Execute the plan step by step",
        6: "Review and validate the results"
    }
    
    next_suggestion = suggestions.get(current_steps, "Continue with detailed analysis")
    
    return jsonify({
        "process_id": process_id,
        "current_step": current_steps,
        "next_suggestion": next_suggestion,
        "total_steps": len(process["steps"])
    })

@app.route('/thinking/<process_id>/status', methods=['GET'])
def get_process_status(process_id):
    """Get the current status of a thinking process"""
    if process_id not in thinking_processes:
        return jsonify({"error": "Thinking process not found"}), 404
    
    return jsonify(thinking_processes[process_id])

@app.route('/thinking/<process_id>/complete', methods=['POST'])
def complete_thinking(process_id):
    """Mark a thinking process as complete"""
    if process_id not in thinking_processes:
        return jsonify({"error": "Thinking process not found"}), 404
    
    data = request.json
    conclusion = data.get('conclusion')
    
    process = thinking_processes[process_id]
    process["status"] = "completed"
    process["conclusion"] = conclusion
    process["completed_at"] = datetime.now().isoformat()
    
    return jsonify({
        "process_id": process_id,
        "status": "completed",
        "conclusion": conclusion
    })

@app.route('/thinking/list', methods=['GET'])
def list_processes():
    """List all thinking processes"""
    processes = []
    for process_id, process in thinking_processes.items():
        processes.append({
            "id": process_id,
            "problem": process["problem"],
            "status": process["status"],
            "steps_count": len(process["steps"]),
            "created_at": process["created_at"]
        })
    
    return jsonify({"processes": processes})

if __name__ == '__main__':
    print("Starting Sequential Thinking MCP Server on port 5002...")
    app.run(host='0.0.0.0', port=5002, debug=True)
