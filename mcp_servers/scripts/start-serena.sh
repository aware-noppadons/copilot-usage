#!/bin/bash
# Start Serena MCP Server
echo "Starting Serena MCP Server on port 5005..."
source venv/bin/activate
python3 mcp_servers/serena_server.py
