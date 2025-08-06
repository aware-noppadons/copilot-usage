#!/bin/bash
# Start Context7 MCP Server
echo "Starting Context7 MCP Server on port 5003..."
source venv/bin/activate
python3 mcp_servers/context7_server.py
