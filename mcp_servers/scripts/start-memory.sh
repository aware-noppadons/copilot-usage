#!/bin/bash
# Start Memory MCP Server
echo "Starting Memory MCP Server on port 5001..."
source venv/bin/activate
python3 mcp_servers/memory_server.py
