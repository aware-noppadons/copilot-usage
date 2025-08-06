#!/bin/bash
# Start SonarQube MCP Server
echo "Starting SonarQube Server..."
if [ -d "sonarqube" ]; then
    cd sonarqube
    ./bin/macosx-universal-64/sonar.sh start
    echo "SonarQube started. Access it at http://localhost:9000"
    echo "Default credentials: admin/admin"
else
    echo "SonarQube not found. Please run ./scripts/download-artifacts.sh first."
    exit 1
fi
