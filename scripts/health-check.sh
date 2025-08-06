#!/bin/bash
# Health check script for all MCP servers with proper timeouts

echo "Checking MCP Server Health..."
echo "================================"

#!/bin/bash
# Health check script for all MCP servers with proper timeouts

echo "Checking MCP Server Health..."
echo "================================"

# Server definitions (port:name)
servers="5001:Memory 5002:Sequential_Thinking 5003:Context7 5004:Time 5005:Serena 5006:Task-Master 5007:Playwright"

for server in $servers; do
    port=$(echo $server | cut -d: -f1)
    name=$(echo $server | cut -d: -f2 | tr '_' ' ')
    
    echo -n "[$port] $name MCP Server: "
    
    # Use curl with 10 second timeouts
    response=$(curl -s --connect-timeout 10 --max-time 10 http://localhost:$port/health 2>/dev/null)
    
    if [ $? -eq 0 ] && [ -n "$response" ]; then
        # Try to parse the service name from JSON
        service_name=$(echo "$response" | python3 -c "import sys, json; print(json.load(sys.stdin).get('service', 'Unknown'))" 2>/dev/null)
        if [ $? -eq 0 ] && [ "$service_name" != "Unknown" ]; then
            echo "✅ $service_name"
        else
            echo "✅ Responding"
        fi
    else
        echo "❌ Not responding"
    fi
done

echo ""
echo "Optional:"
echo "[9000] SonarQube: Run ./mcp_servers/scripts/start-sonarqube.sh to start"
echo ""
echo "To start all servers: ./start-all-mcp.sh"
