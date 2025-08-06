#!/bin/bash
# Start Task-Master MCP Server
echo "Starting Task-Master MCP Server on port 5006..."
source venv/bin/activate
python3 mcp_servers/taskmaster_server.py
