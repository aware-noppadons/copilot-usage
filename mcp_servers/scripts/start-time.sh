#!/bin/bash
# Start Time MCP Server
echo "Starting Time MCP Server on port 5004..."
source venv/bin/activate
python3 mcp_servers/time_server.py
