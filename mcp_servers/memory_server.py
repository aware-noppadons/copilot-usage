#!/usr/bin/env python3
"""
Memory MCP Server - Provides persistent memory capabilities for multi-agent workflows
Stores and retrieves contextual information across agent interactions
"""

from flask import Flask, request, jsonify
import sqlite3
import json
import os
from datetime import datetime

app = Flask(__name__)

# Initialize database
DB_PATH = 'memory.db'

def init_db():
    """Initialize the memory database"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS memory_entries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            key TEXT NOT NULL UNIQUE,
            value TEXT NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            metadata TEXT
        )
    ''')
    conn.commit()
    conn.close()

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy", "service": "Memory MCP Server"})

@app.route('/memory/store', methods=['POST'])
def store_memory():
    """Store a memory entry"""
    data = request.json
    key = data.get('key')
    value = data.get('value')
    metadata = data.get('metadata', {})
    
    if not key or not value:
        return jsonify({"error": "Key and value are required"}), 400
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
            INSERT OR REPLACE INTO memory_entries (key, value, metadata)
            VALUES (?, ?, ?)
        ''', (key, json.dumps(value), json.dumps(metadata)))
        conn.commit()
        return jsonify({"status": "success", "message": "Memory stored"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        conn.close()

@app.route('/memory/retrieve/<key>', methods=['GET'])
def retrieve_memory(key):
    """Retrieve a memory entry by key"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
            SELECT value, metadata, timestamp FROM memory_entries WHERE key = ?
        ''', (key,))
        result = cursor.fetchone()
        
        if result:
            return jsonify({
                "key": key,
                "value": json.loads(result[0]),
                "metadata": json.loads(result[1]) if result[1] else {},
                "timestamp": result[2]
            })
        else:
            return jsonify({"error": "Memory entry not found"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        conn.close()

@app.route('/memory/list', methods=['GET'])
def list_memories():
    """List all memory entries"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    try:
        cursor.execute('SELECT key, timestamp FROM memory_entries ORDER BY timestamp DESC')
        results = cursor.fetchall()
        
        memories = [{"key": row[0], "timestamp": row[1]} for row in results]
        return jsonify({"memories": memories})
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        conn.close()

@app.route('/memory/delete/<key>', methods=['DELETE'])
def delete_memory(key):
    """Delete a memory entry"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    try:
        cursor.execute('DELETE FROM memory_entries WHERE key = ?', (key,))
        if cursor.rowcount > 0:
            conn.commit()
            return jsonify({"status": "success", "message": "Memory deleted"})
        else:
            return jsonify({"error": "Memory entry not found"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        conn.close()

if __name__ == '__main__':
    init_db()
    print("Starting Memory MCP Server on port 5001...")
    app.run(host='0.0.0.0', port=5001, debug=True)
