#!/usr/bin/env python3
"""
Context7 MCP Server - Provides context management and retrieval
Maintains contextual awareness across agent interactions with 7-layer context model
"""

from flask import Flask, request, jsonify
import json
import uuid
from datetime import datetime, timedelta
from collections import deque

app = Flask(__name__)

# Context storage with 7 layers
context_layers = {
    "immediate": deque(maxlen=10),      # Last 10 immediate interactions
    "session": deque(maxlen=50),        # Current session context
    "task": {},                         # Task-specific context
    "project": {},                      # Project-level context
    "domain": {},                       # Domain knowledge context
    "user": {},                         # User preferences and patterns
    "global": {}                        # Global system context
}

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy", "service": "Context7 MCP Server"})

@app.route('/context/add', methods=['POST'])
def add_context():
    """Add context to a specific layer"""
    data = request.json
    layer = data.get('layer', 'immediate')
    content = data.get('content')
    context_id = data.get('id', str(uuid.uuid4()))
    
    if not content:
        return jsonify({"error": "Content is required"}), 400
    
    if layer not in context_layers:
        return jsonify({"error": "Invalid layer"}), 400
    
    context_entry = {
        "id": context_id,
        "content": content,
        "timestamp": datetime.now().isoformat(),
        "metadata": data.get('metadata', {})
    }
    
    if layer in ['immediate', 'session']:
        context_layers[layer].append(context_entry)
    else:
        context_layers[layer][context_id] = context_entry
    
    return jsonify({
        "status": "success",
        "layer": layer,
        "context_id": context_id,
        "message": "Context added successfully"
    })

@app.route('/context/get/<layer>', methods=['GET'])
def get_context_layer(layer):
    """Get all context from a specific layer"""
    if layer not in context_layers:
        return jsonify({"error": "Invalid layer"}), 400
    
    if layer in ['immediate', 'session']:
        return jsonify({
            "layer": layer,
            "context": list(context_layers[layer])
        })
    else:
        return jsonify({
            "layer": layer,
            "context": dict(context_layers[layer])
        })

@app.route('/context/search', methods=['POST'])
def search_context():
    """Search for context across all layers"""
    data = request.json
    query = data.get('query', '').lower()
    layers = data.get('layers', list(context_layers.keys()))
    
    if not query:
        return jsonify({"error": "Query is required"}), 400
    
    results = {}
    
    for layer in layers:
        if layer not in context_layers:
            continue
            
        layer_results = []
        
        if layer in ['immediate', 'session']:
            for entry in context_layers[layer]:
                if query in str(entry.get('content', '')).lower():
                    layer_results.append(entry)
        else:
            for context_id, entry in context_layers[layer].items():
                if query in str(entry.get('content', '')).lower():
                    layer_results.append(entry)
        
        if layer_results:
            results[layer] = layer_results
    
    return jsonify({
        "query": query,
        "results": results,
        "total_matches": sum(len(matches) for matches in results.values())
    })

@app.route('/context/relevant', methods=['POST'])
def get_relevant_context():
    """Get relevant context based on current situation"""
    data = request.json
    current_task = data.get('task')
    context_size = data.get('size', 20)
    
    relevant_context = []
    
    # Add recent immediate context
    relevant_context.extend(list(context_layers['immediate'])[-5:])
    
    # Add session context
    relevant_context.extend(list(context_layers['session'])[-10:])
    
    # Add task-specific context if task is specified
    if current_task:
        for context_id, entry in context_layers['task'].items():
            if current_task.lower() in str(entry.get('content', '')).lower():
                relevant_context.append(entry)
    
    # Sort by timestamp (most recent first)
    relevant_context.sort(key=lambda x: x.get('timestamp', ''), reverse=True)
    
    return jsonify({
        "relevant_context": relevant_context[:context_size],
        "total_available": len(relevant_context)
    })

@app.route('/context/summary', methods=['GET'])
def get_context_summary():
    """Get a summary of all context layers"""
    summary = {}
    
    for layer, content in context_layers.items():
        if layer in ['immediate', 'session']:
            summary[layer] = {
                "count": len(content),
                "latest": list(content)[-1] if content else None
            }
        else:
            summary[layer] = {
                "count": len(content),
                "keys": list(content.keys())[:5]  # Show first 5 keys
            }
    
    return jsonify({
        "summary": summary,
        "total_contexts": sum(summary[layer]["count"] for layer in summary)
    })

@app.route('/context/clear/<layer>', methods=['DELETE'])
def clear_context_layer(layer):
    """Clear all context from a specific layer"""
    if layer not in context_layers:
        return jsonify({"error": "Invalid layer"}), 400
    
    if layer in ['immediate', 'session']:
        context_layers[layer].clear()
    else:
        context_layers[layer].clear()
    
    return jsonify({
        "status": "success",
        "layer": layer,
        "message": f"Context layer '{layer}' cleared"
    })

@app.route('/context/layers', methods=['GET'])
def get_available_layers():
    """Get list of available context layers"""
    return jsonify({
        "layers": list(context_layers.keys()),
        "descriptions": {
            "immediate": "Last 10 immediate interactions",
            "session": "Current session context (last 50)",
            "task": "Task-specific context",
            "project": "Project-level context",
            "domain": "Domain knowledge context",
            "user": "User preferences and patterns",
            "global": "Global system context"
        }
    })

if __name__ == '__main__':
    print("Starting Context7 MCP Server on port 5003...")
    app.run(host='0.0.0.0', port=5003, debug=True)
