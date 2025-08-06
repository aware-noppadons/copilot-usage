#!/bin/bash
# Start Sequential Thinking MCP Server
echo "Starting Sequential Thinking MCP Server on port 5002..."
source venv/bin/activate
python3 mcp_servers/sequential_thinking_server.py
