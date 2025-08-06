#!/usr/bin/env python3
"""
Time MCP Server - Provides time-based scheduling and triggers
Manages temporal aspects of agent workflows and task scheduling
"""

from flask import Flask, request, jsonify
import json
import uuid
from datetime import datetime, timedelta
import threading
import time

app = Flask(__name__)

# Storage for scheduled tasks and triggers
scheduled_tasks = {}
running_timers = {}

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy", "service": "Time MCP Server"})

@app.route('/schedule/add', methods=['POST'])
def add_scheduled_task():
    """Add a new scheduled task"""
    data = request.json
    task_name = data.get('name')
    schedule_time = data.get('schedule_time')  # ISO format
    task_data = data.get('task_data', {})
    repeat = data.get('repeat', False)
    interval = data.get('interval', 3600)  # seconds
    
    if not task_name or not schedule_time:
        return jsonify({"error": "Task name and schedule time are required"}), 400
    
    try:
        scheduled_datetime = datetime.fromisoformat(schedule_time.replace('Z', '+00:00'))
    except ValueError:
        return jsonify({"error": "Invalid datetime format"}), 400
    
    task_id = str(uuid.uuid4())
    scheduled_tasks[task_id] = {
        "id": task_id,
        "name": task_name,
        "schedule_time": schedule_time,
        "task_data": task_data,
        "repeat": repeat,
        "interval": interval,
        "status": "scheduled",
        "created_at": datetime.now().isoformat(),
        "last_executed": None
    }
    
    return jsonify({
        "task_id": task_id,
        "status": "scheduled",
        "message": f"Task '{task_name}' scheduled successfully"
    })

@app.route('/schedule/list', methods=['GET'])
def list_scheduled_tasks():
    """List all scheduled tasks"""
    tasks = []
    current_time = datetime.now()
    
    for task_id, task in scheduled_tasks.items():
        task_time = datetime.fromisoformat(task['schedule_time'].replace('Z', '+00:00'))
        time_until = (task_time - current_time).total_seconds()
        
        task_info = task.copy()
        task_info['time_until_execution'] = max(0, time_until)
        task_info['is_overdue'] = time_until < 0
        tasks.append(task_info)
    
    return jsonify({"scheduled_tasks": tasks})

@app.route('/schedule/<task_id>/status', methods=['GET'])
def get_task_status(task_id):
    """Get status of a specific scheduled task"""
    if task_id not in scheduled_tasks:
        return jsonify({"error": "Task not found"}), 404
    
    task = scheduled_tasks[task_id]
    current_time = datetime.now()
    task_time = datetime.fromisoformat(task['schedule_time'].replace('Z', '+00:00'))
    time_until = (task_time - current_time).total_seconds()
    
    return jsonify({
        "task": task,
        "time_until_execution": max(0, time_until),
        "is_overdue": time_until < 0,
        "current_time": current_time.isoformat()
    })

@app.route('/schedule/<task_id>/execute', methods=['POST'])
def execute_task(task_id):
    """Manually execute a scheduled task"""
    if task_id not in scheduled_tasks:
        return jsonify({"error": "Task not found"}), 404
    
    task = scheduled_tasks[task_id]
    task['status'] = 'executed'
    task['last_executed'] = datetime.now().isoformat()
    
    # If it's a repeating task, schedule the next execution
    if task['repeat']:
        next_time = datetime.now() + timedelta(seconds=task['interval'])
        task['schedule_time'] = next_time.isoformat()
        task['status'] = 'scheduled'
    
    return jsonify({
        "task_id": task_id,
        "status": "executed",
        "executed_at": task['last_executed'],
        "task_data": task['task_data']
    })

@app.route('/timer/start', methods=['POST'])
def start_timer():
    """Start a countdown timer"""
    data = request.json
    timer_name = data.get('name')
    duration = data.get('duration')  # seconds
    
    if not timer_name or not duration:
        return jsonify({"error": "Timer name and duration are required"}), 400
    
    timer_id = str(uuid.uuid4())
    start_time = datetime.now()
    end_time = start_time + timedelta(seconds=duration)
    
    running_timers[timer_id] = {
        "id": timer_id,
        "name": timer_name,
        "duration": duration,
        "start_time": start_time.isoformat(),
        "end_time": end_time.isoformat(),
        "status": "running"
    }
    
    return jsonify({
        "timer_id": timer_id,
        "status": "started",
        "end_time": end_time.isoformat()
    })

@app.route('/timer/<timer_id>/status', methods=['GET'])
def get_timer_status(timer_id):
    """Get status of a running timer"""
    if timer_id not in running_timers:
        return jsonify({"error": "Timer not found"}), 404
    
    timer = running_timers[timer_id]
    current_time = datetime.now()
    end_time = datetime.fromisoformat(timer['end_time'])
    
    time_remaining = (end_time - current_time).total_seconds()
    
    if time_remaining <= 0:
        timer['status'] = 'expired'
        time_remaining = 0
    
    return jsonify({
        "timer": timer,
        "time_remaining": max(0, time_remaining),
        "is_expired": time_remaining <= 0
    })

@app.route('/timer/list', methods=['GET'])
def list_timers():
    """List all active timers"""
    timers = []
    current_time = datetime.now()
    
    for timer_id, timer in running_timers.items():
        end_time = datetime.fromisoformat(timer['end_time'])
        time_remaining = (end_time - current_time).total_seconds()
        
        timer_info = timer.copy()
        timer_info['time_remaining'] = max(0, time_remaining)
        timer_info['is_expired'] = time_remaining <= 0
        
        if timer_info['is_expired'] and timer['status'] == 'running':
            timer['status'] = 'expired'
            timer_info['status'] = 'expired'
        
        timers.append(timer_info)
    
    return jsonify({"timers": timers})

@app.route('/time/now', methods=['GET'])
def get_current_time():
    """Get current server time"""
    return jsonify({
        "current_time": datetime.now().isoformat(),
        "timestamp": datetime.now().timestamp(),
        "timezone": "UTC"
    })

@app.route('/time/format', methods=['POST'])
def format_time():
    """Format a timestamp"""
    data = request.json
    timestamp = data.get('timestamp')
    format_string = data.get('format', '%Y-%m-%d %H:%M:%S')
    
    if not timestamp:
        return jsonify({"error": "Timestamp is required"}), 400
    
    try:
        if isinstance(timestamp, (int, float)):
            dt = datetime.fromtimestamp(timestamp)
        else:
            dt = datetime.fromisoformat(timestamp.replace('Z', '+00:00'))
        
        formatted = dt.strftime(format_string)
        return jsonify({
            "original": timestamp,
            "formatted": formatted,
            "format": format_string
        })
    except Exception as e:
        return jsonify({"error": f"Invalid timestamp: {str(e)}"}), 400

if __name__ == '__main__':
    print("Starting Time MCP Server on port 5004...")
    app.run(host='0.0.0.0', port=5004, debug=True)
