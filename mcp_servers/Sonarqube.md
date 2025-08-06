# MCP Server: SonarQube (Container)

## Purpose
Performs code quality analysis and reporting.

## Configuration
- Container Image: sonarqube:latest
- Scan Triggers: Manual / CI

## Integration Points
- Used by Code-Reviewer agent
- Supports code review and reporting

## Example Usage
```
POST /sonarqube/scan
GET /sonarqube/report
```
