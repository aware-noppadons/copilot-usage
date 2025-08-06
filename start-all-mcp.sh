#!/bin/bash
# Master script to start all MCP servers

echo "Setting up Python virtual environment and installing dependencies..."
if [ ! -d "venv" ]; then
  python3 -m venv venv
fi
source venv/bin/activate
pip install --upgrade pip
pip install flask

echo "Setting up Node.js dependencies..."
if [ -f "package.json" ]; then
  npm install express
fi

echo "Starting all MCP servers..."
echo "==============================="

# Make all scripts executable
chmod +x mcp_servers/scripts/*.sh

# Start each MCP server in background
echo "Starting Memory MCP Server..."
./mcp_servers/scripts/start-memory.sh &
sleep 2

echo "Starting Sequential Thinking MCP Server..."
./mcp_servers/scripts/start-sequential-thinking.sh &
sleep 2

echo "Starting Context7 MCP Server..."
./mcp_servers/scripts/start-context7.sh &
sleep 2

echo "Starting Time MCP Server..."
./mcp_servers/scripts/start-time.sh &
sleep 2

echo "Starting Serena MCP Server..."
./mcp_servers/scripts/start-serena.sh &
sleep 2

echo "Starting Task-Master MCP Server..."
./mcp_servers/scripts/start-taskmaster.sh &
sleep 2

echo "Starting Playwright MCP Server..."
./mcp_servers/scripts/start-playwright.sh &
sleep 2

echo ""
echo "==============================="
echo "All MCP servers are starting up!"
echo "==============================="
echo ""
echo "Server endpoints:"
echo "- Memory:              http://localhost:5001"
echo "- Sequential Thinking: http://localhost:5002"
echo "- Context7:            http://localhost:5003"
echo "- Time:                http://localhost:5004"
echo "- Serena:              http://localhost:5005"
echo "- Task-Master:         http://localhost:5006"
echo "- Playwright:          http://localhost:5007"
echo ""
echo "Optional:"
echo "- SonarQube:           http://localhost:9000 (run ./mcp_servers/scripts/start-sonarqube.sh)"
echo ""
echo "Health check all servers:"
echo "for port in 5001 5002 5003 5004 5005 5006 5007; do"
echo "  echo \"Port \$port: \$(curl -s --connect-timeout 10 --max-time 10 http://localhost:\$port/health | jq -r '.service // \"Not responding\"')\""
echo "done"
echo ""
echo "Press Ctrl+C to stop all servers"
wait
